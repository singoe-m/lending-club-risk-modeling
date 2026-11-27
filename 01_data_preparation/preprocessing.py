"""Shared preprocessing implementation for the approved active configurations.

Fit independently on each training population and inside each tuning fold.
Source configuration approval does not imply that existing artifacts are current.
"""

from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.compose import ColumnTransformer, make_column_selector
from sklearn.impute import MissingIndicator, SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler
from sklearn.utils.validation import check_is_fitted


@dataclass(frozen=True)
class PreprocessingConfig:
    """Explicit feature definitions and train-fitted treatment settings."""

    excluded_features: tuple[str, ...] = (
        'id', 'target', 'loan_status', 'url', 'emp_title', 'title',
        'issue_d', 'earliest_cr_line', 'sec_app_earliest_cr_line', 'zip_code',
    )
    derive_credit_history: bool = True
    derive_fico_score: bool = False
    numeric_strategy: str = 'median'
    categorical_strategy: str = 'constant'
    categorical_fill_value: str = '__MISSING__'
    add_missing_indicators: bool = True
    scale_numeric: bool = True
    minimum_category_frequency: float | int | None = None
    maximum_categories: int | None = None
    clip_quantiles: tuple[float, float] | None = None


class FeatureBuilder(TransformerMixin, BaseEstimator):
    """Apply deterministic, configurable feature definitions without fitting statistics."""

    def __init__(self, config=None):
        self.config = config

    def fit(self, X, y=None):
        if not isinstance(X, pd.DataFrame) or not X.columns.is_unique:
            raise ValueError('Predictors must be a DataFrame with unique column names.')
        post_origination_fields = {
            'total_pymnt', 'total_pymnt_inv', 'recoveries', 'collection_recovery_fee',
            'last_pymnt_d', 'last_pymnt_amnt', 'next_pymnt_d', 'last_credit_pull_d',
            'pymnt_plan', 'deferral_term', 'payment_plan_start_date',
            'orig_projected_additional_accrued_interest', 'funded_amnt_inv',
        }
        unsafe = [column for column in X if (
            column in post_origination_fields
            or column.startswith(('hardship_', 'settlement_', 'debt_settlement_',
                                      'total_rec_', 'out_prncp', 'last_fico_'))
        )]
        if unsafe:
            raise ValueError(f'Previously excluded high-risk fields entered predictors: {unsafe}')
        self.config_ = self.config or PreprocessingConfig()
        self.feature_names_in_ = np.asarray(X.columns, dtype=object)
        self.output_features_ = [
            column for column in X if column not in self.config_.excluded_features
        ]
        # Identification and outcome columns are always excluded, even if a config changes.
        self.output_features_ = [
            column for column in self.output_features_ if column not in {'id', 'target', 'loan_status'}
        ]
        self.derive_credit_history_ = self.config_.derive_credit_history and {
            'issue_d', 'earliest_cr_line'
        }.issubset(X.columns)
        if self.derive_credit_history_:
            if 'credit_history_months' in X:
                raise ValueError('credit_history_months already exists; avoid overwriting source evidence.')
            self.output_features_ = [column for column in self.output_features_
                                     if column not in {'issue_d', 'earliest_cr_line'}]
            self.output_features_.append('credit_history_months')
        self.derive_fico_score_ = self.config_.derive_fico_score
        if self.derive_fico_score_:
            if not {'fico_range_low', 'fico_range_high'}.issubset(X.columns):
                raise ValueError('Both FICO bounds are required to calculate fico_score.')
            if 'fico_score' in X:
                raise ValueError('fico_score already exists; avoid overwriting source evidence.')
            self.output_features_ = [column for column in self.output_features_
                                     if column not in {'fico_range_low', 'fico_range_high'}]
            self.output_features_.append('fico_score')
        return self

    def transform(self, X):
        check_is_fitted(self, 'output_features_')
        if set(X.columns) != set(self.feature_names_in_):
            raise ValueError('Predictor columns differ from the fitted training schema.')
        # Select a new frame and assign whole Series; do not mutate the caller's data.
        # Existing engineered columns survive when their derivation is disabled.
        derived = set()
        if self.derive_credit_history_:
            derived.add('credit_history_months')
        if getattr(self, 'derive_fico_score_', False):
            derived.add('fico_score')
        columns = [column for column in self.output_features_ if column not in derived]
        features = X[columns]
        if 'term' in features:
            features = features.assign(term=features['term'].astype('string').str.strip())
        if self.derive_credit_history_:
            origination = pd.to_datetime(X['issue_d'], format='%b-%Y', errors='coerce')
            earliest = pd.to_datetime(X['earliest_cr_line'], format='%b-%Y', errors='coerce')
            history = (origination.dt.year - earliest.dt.year) * 12 + origination.dt.month - earliest.dt.month
            # Negative durations are undefined for this derived feature; source rows remain intact.
            features = features.assign(credit_history_months=history.where(history.ge(0)))
        if getattr(self, 'derive_fico_score_', False):
            # This is the interval midpoint, not the borrower's exact score.
            # Arithmetic propagates missingness if either bound is absent.
            features = features.assign(fico_score=(X['fico_range_low'] + X['fico_range_high']) / 2)
        return features

    def get_feature_names_out(self, input_features=None):
        check_is_fitted(self, 'output_features_')
        return np.asarray(self.output_features_, dtype=object)


class QuantileClipper(TransformerMixin, BaseEstimator):
    """Optional clipping using bounds estimated exclusively from the fit population."""

    def __init__(self, quantiles=(0.005, 0.995)):
        self.quantiles = quantiles

    def fit(self, X, y=None):
        lower, upper = self.quantiles
        if not 0 <= lower < upper <= 1:
            raise ValueError('Clipping quantiles must satisfy 0 <= lower < upper <= 1.')
        self.lower_ = X.quantile(lower)
        self.upper_ = X.quantile(upper)
        self.feature_names_in_ = np.asarray(X.columns, dtype=object)
        return self

    def transform(self, X):
        check_is_fitted(self, 'lower_')
        # Missing bounds from an entirely absent training field impose no clipping.
        return X.clip(lower=self.lower_, upper=self.upper_, axis=1)

    def get_feature_names_out(self, input_features=None):
        check_is_fitted(self, 'feature_names_in_')
        return self.feature_names_in_


def categorical_missing_to_nan(X):
    """Make Pandas nullable strings compatible with the categorical imputer."""
    return X.astype(object).where(X.notna(), np.nan)


def build_preprocessor(config=None):
    """Return an unfitted Pipeline; call fit/fit_transform on training predictors only.

    Numeric indicators are selected from missingness during fit and remain
    unscaled. New missingness is imputed without adding new output columns.
    """
    config = config or PreprocessingConfig()
    numeric_steps = []
    if config.clip_quantiles is not None:
        numeric_steps.append(('clip', QuantileClipper(config.clip_quantiles)))
    numeric_steps.append(('impute', SimpleImputer(
        strategy=config.numeric_strategy,
        keep_empty_features=True,
    )))
    if config.scale_numeric:
        # Preserve zeros and avoid unnecessary centering before sparse combination.
        numeric_steps.append(('scale', StandardScaler(with_mean=False)))
    categorical_steps = [
        ('missing', FunctionTransformer(categorical_missing_to_nan, feature_names_out='one-to-one')),
        ('impute', SimpleImputer(
            strategy=config.categorical_strategy,
            fill_value=config.categorical_fill_value,
            keep_empty_features=True,
        )),
        ('encode', OneHotEncoder(
            handle_unknown='ignore',
            min_frequency=config.minimum_category_frequency,
            max_categories=config.maximum_categories,
            sparse_output=True,
        )),
    ]
    transformers = [
        ('numeric', Pipeline(numeric_steps), make_column_selector(dtype_include=np.number)),
    ]
    if config.add_missing_indicators:
        transformers.append(('missing', MissingIndicator(
            features='missing-only', error_on_new=False, sparse=True
        ), make_column_selector(dtype_include=np.number)))
    transformers.append((
        'categorical', Pipeline(categorical_steps), make_column_selector(dtype_exclude=np.number)
    ))
    columns = ColumnTransformer(
        transformers,
        remainder='drop', sparse_threshold=1.0, n_jobs=1,
    )
    return Pipeline([('features', FeatureBuilder(config)), ('columns', columns)])

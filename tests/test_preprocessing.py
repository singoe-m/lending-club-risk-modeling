"""Integrity checks for train-only fitting and stable preprocessing behavior."""

from dataclasses import replace
import io
from pathlib import Path
import sys
import unittest

import joblib
import numpy as np
import pandas as pd
from scipy import sparse

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '01_data_preparation/support'))
from preprocessing import FeatureBuilder, PreprocessingConfig, build_preprocessor


class PreprocessingIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.train = pd.DataFrame({
            'id':['1','2','3','4'],
            'amount':[1.0,3.0,np.nan,5.0],
            'category':pd.Series(['a','b',pd.NA,'a'], dtype='string'),
            'empty_numeric':[np.nan]*4,
            'empty_category':pd.Series([pd.NA]*4, dtype='string'),
        })
        self.config = PreprocessingConfig(scale_numeric=False, minimum_category_frequency=0.25)

    def test_imputation_is_fitted_only_on_training_data(self):
        pipeline = build_preprocessor(self.config).fit(self.train)
        imputer = pipeline.named_steps['columns'].named_transformers_['numeric'].named_steps['impute']
        self.assertEqual(imputer.statistics_[0], 3.0)
        before = imputer.statistics_.copy()
        heldout = self.train.copy()
        heldout['amount'] = [1_000_000.0,np.nan,2_000_000.0,3_000_000.0]
        pipeline.transform(heldout)
        np.testing.assert_array_equal(imputer.statistics_, before)

    def test_unknown_categories_and_empty_features_keep_output_schema(self):
        pipeline = build_preprocessor(self.config)
        fitted = pipeline.fit_transform(self.train)
        heldout = self.train.copy()
        heldout['category'] = 'unseen'
        heldout['empty_category'] = 'now_observed'
        heldout['empty_numeric'] = 42.0
        transformed = pipeline.transform(heldout)
        self.assertEqual(fitted.shape, transformed.shape)
        values = transformed.data if sparse.issparse(transformed) else transformed
        self.assertTrue(np.isfinite(values).all())

    def test_input_is_not_mutated_and_id_is_excluded(self):
        original = self.train.copy(deep=True)
        pipeline = build_preprocessor(self.config).fit(self.train)
        pd.testing.assert_frame_equal(self.train, original)
        self.assertNotIn('id', pipeline.named_steps['features'].get_feature_names_out())

    def test_post_origination_evidence_is_rejected(self):
        contaminated = self.train.assign(recoveries=0.0)
        with self.assertRaisesRegex(ValueError, 'high-risk fields'):
            build_preprocessor(self.config).fit(contaminated)

    def test_column_order_is_stable_and_missing_columns_fail(self):
        pipeline = build_preprocessor(self.config).fit(self.train)
        before = pipeline.transform(self.train)
        after = pipeline.transform(self.train[self.train.columns[::-1]])
        before = before.toarray() if sparse.issparse(before) else before
        after = after.toarray() if sparse.issparse(after) else after
        np.testing.assert_allclose(before, after)
        with self.assertRaises(ValueError):
            pipeline.transform(self.train.drop(columns='amount'))

    def test_clipping_uses_training_bounds(self):
        pipeline = build_preprocessor(replace(self.config, clip_quantiles=(0.25,0.75))).fit(self.train)
        clipper = pipeline.named_steps['columns'].named_transformers_['numeric'].named_steps['clip']
        self.assertEqual(clipper.upper_['amount'], 4.0)
        heldout = pd.DataFrame({'amount':[1000.0], 'empty_numeric':[np.nan]})
        self.assertEqual(clipper.transform(heldout)['amount'].iloc[0], 4.0)
        self.assertEqual(clipper.upper_['amount'], 4.0)

    def test_credit_history_uses_origination_not_current_date(self):
        frame = pd.DataFrame({'issue_d':['Jan-2010','Feb-2010'], 'earliest_cr_line':['Jan-2000','Mar-2010']})
        built = FeatureBuilder(self.config).fit_transform(frame)
        self.assertEqual(built['credit_history_months'].iloc[0], 120)
        self.assertTrue(pd.isna(built['credit_history_months'].iloc[1]))
        self.assertNotIn('issue_d', built)

    def test_existing_engineered_feature_is_preserved_when_derivation_is_disabled(self):
        frame = pd.DataFrame({'credit_history_months':[12.0,24.0], 'amount':[1.0,2.0]})
        builder = FeatureBuilder(replace(self.config, derive_credit_history=False))
        built = builder.fit_transform(frame)
        pd.testing.assert_frame_equal(built, frame)
        self.assertEqual(list(built.columns), list(builder.get_feature_names_out()))

    def test_serialization_round_trip(self):
        pipeline = build_preprocessor(self.config).fit(self.train)
        buffer = io.BytesIO()
        joblib.dump(pipeline, buffer)
        buffer.seek(0)
        restored = joblib.load(buffer)
        expected, actual = pipeline.transform(self.train), restored.transform(self.train)
        expected = expected.toarray() if sparse.issparse(expected) else expected
        actual = actual.toarray() if sparse.issparse(actual) else actual
        np.testing.assert_allclose(expected, actual)

    def test_fico_midpoint_replaces_bounds_without_mutating_source(self):
        frame = pd.DataFrame({'fico_range_low': [660.0, 845.0, np.nan],
                              'fico_range_high': [664.0, 850.0, 700.0]})
        original = frame.copy(deep=True)
        config = replace(self.config, derive_credit_history=False, derive_fico_score=True)
        built = FeatureBuilder(config).fit_transform(frame)
        np.testing.assert_allclose(built['fico_score'], [662.0, 847.5, np.nan], equal_nan=True)
        self.assertNotIn('fico_range_low', built)
        self.assertNotIn('fico_range_high', built)
        pd.testing.assert_frame_equal(frame, original)

    def test_combined_engineering_removes_raw_dates_and_preserves_missingness(self):
        frame = pd.DataFrame({
            'issue_d': ['Jan-2010', 'Feb-2010', None],
            'earliest_cr_line': ['Jan-2000', None, 'Jan-2000'],
            'fico_range_low': [660.0, 670.0, np.nan],
            'fico_range_high': [664.0, np.nan, 684.0],
        })
        config = replace(self.config, excluded_features=(), derive_fico_score=True)
        builder = FeatureBuilder(config).fit(frame)
        built = builder.transform(frame)
        self.assertEqual(list(built.columns), ['credit_history_months', 'fico_score'])
        self.assertEqual(list(built.columns), list(builder.get_feature_names_out()))
        np.testing.assert_allclose(built['credit_history_months'], [120.0, np.nan, np.nan], equal_nan=True)
        np.testing.assert_allclose(built['fico_score'], [662.0, np.nan, np.nan], equal_nan=True)

    def test_engineered_missingness_is_imputed_and_indicators_are_fit_selected(self):
        frame = pd.DataFrame({
            'issue_d': ['Jan-2010'] * 3,
            'earliest_cr_line': ['Jan-2000', None, 'Jan-2005'],
            'fico_range_low': [660.0, 670.0, 680.0],
            'fico_range_high': [664.0, 674.0, 684.0],
            'zip_code': ['100xx', '200xx', '300xx'],
            'addr_state': pd.Series(['NY', 'CA', 'NY'], dtype='string'),
        })
        config = replace(self.config, derive_fico_score=True)
        pipeline = build_preprocessor(config).fit(frame)
        names = list(pipeline.get_feature_names_out())
        self.assertIn('missing__missingindicator_credit_history_months', names)
        self.assertNotIn('missing__missingindicator_fico_score', names)
        self.assertFalse(any('zip_code' in name for name in names))
        self.assertTrue(any('addr_state' in name for name in names))
        numeric = pipeline.named_steps['columns'].named_transformers_['numeric']
        statistics = numeric.named_steps['impute'].statistics_.copy()
        probe = frame.head(1).copy()
        probe['fico_range_low'] = np.nan
        transformed = pipeline.transform(probe)
        values = transformed.toarray() if sparse.issparse(transformed) else transformed
        self.assertTrue(np.isfinite(values).all())
        self.assertEqual(values[0, names.index('numeric__fico_score')], 672.0)
        np.testing.assert_array_equal(statistics, numeric.named_steps['impute'].statistics_)
        buffer = io.BytesIO()
        joblib.dump(pipeline, buffer)
        buffer.seek(0)
        restored = joblib.load(buffer)
        actual = restored.transform(probe)
        actual = actual.toarray() if sparse.issparse(actual) else actual
        np.testing.assert_allclose(values, actual)

    def test_fico_derivation_requires_both_bounds_and_does_not_overwrite(self):
        config = replace(self.config, derive_credit_history=False, derive_fico_score=True)
        with self.assertRaisesRegex(ValueError, 'Both FICO bounds'):
            FeatureBuilder(config).fit(pd.DataFrame({'fico_range_low': [660.0]}))
        frame = pd.DataFrame({'fico_range_low': [660.0], 'fico_range_high': [664.0], 'fico_score': [662.0]})
        with self.assertRaisesRegex(ValueError, 'already exists'):
            FeatureBuilder(config).fit(frame)

    def test_existing_fico_score_is_preserved_when_derivation_is_disabled(self):
        frame = pd.DataFrame({'fico_score': [662.0, 672.0]})
        config = replace(self.config, derive_credit_history=False, derive_fico_score=False)
        pd.testing.assert_frame_equal(FeatureBuilder(config).fit_transform(frame), frame)


if __name__ == '__main__':
    unittest.main()

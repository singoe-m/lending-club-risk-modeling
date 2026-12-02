# Cierre técnico — Entrega parcial LendingClub, Grupo 1

Fecha: 2 de diciembre de 2026. **Resultado global: PASS.** Preparación cerrada;
ningún clasificador, búsqueda ni fold predictivo fue ejecutado. No se reescribió
historial ni se subió contenido a Paideia. Los commits de este cierre son nuevos.

## Controles

| Control | Estado | Evidencia |
| --- | --- | --- |
| Sincronización metodológica | PASS | ROC-AUC principal, Gini equivalente, AP/PR complementarias, calidad probabilística, tres folds por protocolo, semilla 42 y hasta 15 configuraciones iniciales por algoritmo/brazo/protocolo. |
| Comparación de versiones | PASS | Archivo local idéntico a HEAD anterior. Drive tenía el mismo código salvo rutas y ocho celdas ejecutadas. Se eligió por contenido/ejecución, no por fecha; se preservaron fuentes. |
| Notebook portátil | PASS | Configuraciones, implementación y 14 pruebas incluidas; tres insumos por nombre junto al notebook; bibliotecas externas declaradas; ocho celdas con salidas reales del cierre limpio. |
| Población y objetivo | PASS | Todos los conteos de aceptación y los metadatos por ID coinciden con la población original. |
| Particiones | PASS | Las nueve particiones son exhaustivas y disjuntas en cada configuración; las asignaciones por ID coinciden exactamente con los tres manifiestos originales. |
| Preprocesamiento efectivo | PASS | 69/68 predictores, 246/242 características, 53 indicadores por protocolo; nombres coincidentes con los CSV originales, valores finitos para todas las filas, ajuste independiente. |
| Regresión | PASS | 14 pruebas del módulo: 0,206 s. Las 14 pruebas incorporadas también pasaron durante la ejecución limpia. |
| Aislamiento y fuga | PASS | EDA/ajuste solo en entrenamiento activo; ID, objetivo y campos de fuga fuera de predictores. Sin explorar atributos de holdouts ni configurar la población reservada para EDA/modelado. |
| Soporte de ventanas futuras | PASS | Metadatos del entrenamiento cronológico muestran ambas clases y ambos plazos en entrenamiento/validación para 2011, 2012 y 2013. No se ejecutaron folds ni búsquedas. |
| Esquemas y temporalidad | PASS | Se reconoce selección sobre entrenamiento externo, sin aislamiento estricto del esquema en folds internos; evaluación retrospectiva por disponibilidad histórica desconocida de etiquetas. |
| Ejecución limpia | PASS | Ocho celdas portátiles y auditoría independiente posterior; 60.510 s; cero errores y cero advertencias en salidas del notebook. |
| Conservación de insumos | PASS | 58 archivos de datos/artefactos conservan SHA-256, tamaño y mtime; `GUARDAR = False`, sin datasets ni objetos aprobados sobrescritos. |
| Informe | PASS | PDF español de cuatro páginas A4, estilo IEEE en dos columnas, revisión visual de todas las páginas. |
| Presentación | PASS | PDF actualizado de Canva de 12 diapositivas, revisión visual de las 12, hash coincidente con el registro actual de Drive; no se utilizó el PDF antiguo. |
| Autoevaluación | PASS | Cuatro integrantes: Marcelo 100 %; Victoria, Edward y Jose 75 % cada uno; PDF revisado visualmente. |
| Versionado y serialización | PASS | Commits nuevos, sin reescritura; el notebook usa LF mediante una regla específica de `.gitattributes` y coincide byte a byte entre Git, archivo canónico y miembro del ZIP. |
| ZIP | PASS | Cuatro archivos exactos en raíz; sin directorios, borradores ni versiones antiguas; CRC, extracción y SHA-256 comprobados. |

## Conteos verificados

| Etapa | Resultado |
| --- | ---: |
| Registros originales | 2.260.701 |
| Agregados eliminados | 33 |
| Préstamos válidos | 2.260.668 |
| Etiquetados inicialmente | 1.348.059 |
| Elegibles por cobertura estricta >99,9 % | 676.459 |
| Excluidos sin etiqueta | 157 |
| Población final | 676.302 |
| Fully Paid / Charged Off | 575.756 / 100.546 |
| Prevalencia | 14.86702686 % (14,87 % redondeado) |
| Aleatoria: entrenamiento / validación / test | 473.411 / 101.445 / 101.446 |
| Cronológica: entrenamiento / validación / test | 230.706 / 162.570 / 283.026 |
| Reservada 60 meses | 20.898 / 12.250 / 22.132 |

Arrays CSR: aleatoria 338,929 MiB; cronológica 179,602 MiB. No son memoria pico
de ajuste. El monitor observó el PID lanzador, por lo que no permite informar
un pico fiable del proceso Python hijo. La memoria disponible mínima del sistema
muestreada fue 3.983 GiB; el límite de recursos no se activó.

## Entorno y reproducibilidad

Python 3.13.3; Pandas 3.1.1;
NumPy 2.5.5; SciPy 1.18.1;
scikit-learn 1.9.1; joblib 1.6.0.
Kernel nuevo, dos hilos numéricos, prioridad reducida en el PID lanzador, insumos enlazados en una
carpeta temporal para probar los nombres portátiles sin duplicar datos grandes.
El notebook del paquete no depende del repositorio ni de la auditoría temporal.

Colocar los dos CSV originales comprimidos y el TSV original sin encabezado junto
al notebook; iniciar el kernel en esa carpeta, instalar las versiones declaradas
y ejecutar en orden. Los datos no se incluyen. Se preservan los hashes de entrada.
Los guardados opcionales siguen desactivados y no se verificó de nuevo esa rama;
el cierre valida el modo no destructivo, no autoriza sobrescribir exportaciones.

## Incidencias registradas

- La primera tentativa de arranque dentro del sandbox quedó detenida antes de generar salidas y se interrumpió; no se presenta como ejecución exitosa. Se repitió con permiso de ejecución local y completó la verificación.
- Crear enlaces de entrada requirió permiso adicional; no se modificaron los archivos originales.
- El lanzamiento de IPython emitió un aviso de transporte TCP sin cifrar, en el arranque local; no fue una advertencia del análisis ni se ocultó. Las salidas del notebook no contienen advertencias.
- La fuente histórica de Drive conservaba un aviso por bottleneck 1.4.2 frente a requisito >=1.5.0. Ese aviso no apareció en la ejecución local. Las 91 advertencias de fragmentación de un ensayo anterior tampoco reaparecieron.
- Poppler advirtió falta de fuentes de sustitución Symbol/ArialUnicode al renderizar; se inspeccionaron los PNG finales y no se observaron defectos de texto en el informe ni la autoevaluación.
- El cotejo final detectó CRLF en el archivo de Windows frente a LF en el blob de Git. Se normalizó únicamente la serialización, se fijó LF para el notebook y se reconstruyeron ZIP/checksums; el código, los resultados y la ejecución no cambiaron. El manifiesto y ZIP previos se conservan bajo `tmp/`.
- No hay bloqueos pendientes para el ensamblaje. La carga a Paideia corresponde al usuario y no se realizó. No se ejecutó push.

## Archivos y trazabilidad

Notebook canónico: `Notebook_Grupo_1.ipynb`. ZIP local (ignorado por Git):
`P1_Grupo_1.zip`, en esta misma carpeta. Copias individuales de los cuatro archivos
y extracción comprobada: `tmp/release_2026-12-02/package/` y `zip_readback/`.
Huellas completas: [RELEASE_SHA256SUMS.txt](RELEASE_SHA256SUMS.txt).

Fuentes definitivas: [carpeta de Drive](https://drive.google.com/drive/folders/1wwnIftNQZKtObbywWhmCJm0lXPuLUu1W).
IDs: informe `1xpjv9a4qGXLgm4qZBoK_-XMJ2IQ4WBzu`; autoevaluación
`1fFeTbEsWa74pv96qzgBALX2Iy_1B_7r3`; presentación
`1_EK2A_KcEqm8AZdkiCXEJd1nvueuFXwu` (revisión actualizada 2026-12-02 14:37 UTC);
notebook fuente `13COzHgHFdf8mftj4yb4JWOkcthcnVEEZ`. Se conserva el SHA-256
de cada candidato y la diferencia de código en `tmp/release_2026-12-02/`.

La evidencia temporal incluye `version_comparison.json`, `scientific_checks.json`,
`execution.json`, `release_manifest.json`, los PDF originales descargados y sus
renderizados. El commit de cierre se comunica junto al informe final; no se incluye
un identificador circular del propio commit en este documento.

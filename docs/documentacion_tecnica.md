# Documentación técnica del TFM

## 1. Descripción del proyecto

Proyecto de Inteligencia Artificial para clasificar objetos de interés Kepler (KOI) según su disposición (`koi_disposition`): `CONFIRMED`, `CANDIDATE` o `FALSE POSITIVE`.

## 2. Dataset

- **Archivo**: `cumulative.csv`
- **Dimensiones**: 9564 filas × 50 columnas
- **Variable objetivo**: `koi_disposition`
- **Fuente**: NASA Exoplanet Archive (misión Kepler)

### Distribución de clases

(Completar tras el análisis exploratorio)

### Valores nulos relevantes

- `koi_teq_err1` y `koi_teq_err2`: 100% nulos → se eliminarán.
- `kepler_name`: 76% nulos → no es feature, se eliminará.
- `koi_score`: 15.8% nulos → a decidir según el modelo.
- Resto de columnas: menos del 5% de nulos.

## 3. Metodología

(Completar: limpieza, ingeniería de características, selección de modelo, validación)

## 4. Modelos probados

(Completar: baseline, modelos candidatos, métricas)

## 5. Resultados

(Completar: tablas comparativas, matrices de confusión, curvas ROC)

## 6. Conclusiones

(Completar)

## 7. Referencias

- NASA Exoplanet Archive: https://exoplanetarchive.ipac.caltech.edu/
- Documentación de Kepler: https://kepler.nasa.gov/
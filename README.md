# TFM: Clasificación de candidatos a exoplanetas (Kepler) — MIOTI

## Descripción
Proyecto de Inteligencia Artificial para clasificar objetos de interés Kepler (KOI) según su disposición (`koi_disposition`): `CONFIRMED`, `CANDIDATE` o `FALSE POSITIVE`.

## Datos
Dataset `cumulative.csv` (9564 filas, 50 columnas). Consulta `data/README.md` para las instrucciones de descarga y preparación del entorno.

## Estructura del proyecto
- `notebooks/`: exploración y experimentos
- `src/`: código reutilizable (carga, preprocesamiento, modelado)
- `data/`: datos locales (no versionados en Git)
- `docs/`: documentación del TFM (memoria, figuras, referencias)

## Entorno
```bash
pip install -r requirements.txt
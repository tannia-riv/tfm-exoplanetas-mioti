
### `data/README.md` 

```markdown
# Datos

Esta carpeta contiene los datos del proyecto. **Los archivos de datos no se versionan** en Git (ver `.gitignore` en la raíz).

## Dataset principal

- **Archivo**: `cumulative.csv`
- **Descripción**: Catálogo acumulativo de Objetos de Interés Kepler (KOI) con 9564 filas y 50 columnas.
- **Fuente**: Archivo de la misión Kepler de la NASA (NASA Exoplanet Archive).
- **Enlace de descarga**: https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=cumulative

## Cómo preparar el entorno

1. Descarga `cumulative.csv` desde el enlace anterior.
2. Colócalo en esta carpeta con el nombre exacto `cumulative.csv`.
3. Verifica que el archivo está en la ruta `data/cumulative.csv` antes de ejecutar los notebooks.

## Notas

- No subas el CSV al repositorio (está en `.gitignore`).
- Si generas datasets derivados (por ejemplo, datos limpios o con features), guárdalos también aquí; tampoco se versionarán.
- El archivo `.gitkeep` existe solo para que Git mantenga esta carpeta vacía en el repositorio.
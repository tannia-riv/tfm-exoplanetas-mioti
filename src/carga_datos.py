"""Funciones de carga de datos del proyecto."""

from pathlib import Path
import pandas as pd


def cargar_cumulative(data_dir: str = "data") -> pd.DataFrame:
    """
    Carga el dataset cumulative.csv desde la carpeta data.

    Parameters
    ----------
    data_dir : str
        Ruta a la carpeta que contiene cumulative.csv.

    Returns
    -------
    pd.DataFrame
        DataFrame con los datos del catálogo KOI.
    """
    ruta = Path(data_dir) / "cumulative.csv"
    if not ruta.exists():
        raise FileNotFoundError(
            f"No se encontró {ruta}. Descarga cumulative.csv y colócalo en data/."
        )
    return pd.read_csv(ruta)
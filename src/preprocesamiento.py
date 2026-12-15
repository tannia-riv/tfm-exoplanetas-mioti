"""Funciones de preprocesamiento del proyecto."""

import pandas as pd


def eliminar_columnas_inutiles(df: pd.DataFrame) -> pd.DataFrame:
    """Elimina columnas con 100% nulos o que no aportan al modelo."""
    columnas = ["koi_teq_err1", "koi_teq_err2", "kepler_name"]
    return df.drop(columns=[c for c in columnas if c in df.columns])
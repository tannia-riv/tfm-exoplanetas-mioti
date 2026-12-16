"""Modelo de clasificación para determinar si un KOI es un exoplaneta confirmado."""

from typing import Dict, List, Tuple
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


FEATURES_FISICAS = [
    "koi_period", "koi_time0bk", "koi_duration", "koi_depth",
    "koi_prad", "koi_teq", "koi_insol", "koi_model_snr",
    "koi_impact", "koi_steff", "koi_slogg", "koi_srad",
]


def preparar_datos(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:
    """
    Filtra el dataframe a las clases binarias CONFIRMED / FALSE POSITIVE,
    selecciona las features físicas y elimina filas con nulos.
    """
    df_binario = df[df["koi_disposition"].isin(["CONFIRMED", "FALSE POSITIVE"])].copy()
    df_model = df_binario[FEATURES_FISICAS + ["koi_disposition"]].dropna().copy()
    X = df_model[FEATURES_FISICAS]
    y = (df_model["koi_disposition"] == "CONFIRMED").astype(int)
    return X, y


def dividir_y_escalar(X: pd.DataFrame, y: pd.Series, test_size: float = 0.2, random_state: int = 42):
    """Divide train/test estratificado y escala las features."""
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    return X_train, X_test, y_train, y_test, X_train_scaled, X_test_scaled, scaler


def entrenar_logistica(X_train_scaled, y_train) -> LogisticRegression:
    """Entrena una regresión logística como baseline."""
    modelo = LogisticRegression(max_iter=1000, random_state=42)
    modelo.fit(X_train_scaled, y_train)
    return modelo


def entrenar_random_forest(X_train, y_train) -> RandomForestClassifier:
    """Entrena un Random Forest como modelo principal."""
    modelo = RandomForestClassifier(
        n_estimators=200,
        max_depth=15,
        random_state=42,
        n_jobs=-1,
    )
    modelo.fit(X_train, y_train)
    return modelo


def evaluar_modelo(modelo, X_test, y_test) -> Dict:
    """Calcula AUC y devuelve el reporte de clasificación como diccionario."""
    y_pred = modelo.predict(X_test)
    y_proba = modelo.predict_proba(X_test)[:, 1]
    auc = roc_auc_score(y_test, y_proba)
    reporte = classification_report(
        y_test, y_pred, target_names=["FALSE POSITIVE", "CONFIRMED"], output_dict=True
    )
    return {"auc": auc, "reporte": reporte, "y_pred": y_pred, "y_proba": y_proba}
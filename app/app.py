"""Interfaz Gradio para el modelo de clasificación de exoplanetas Kepler."""

import os
import joblib
import numpy as np
import pandas as pd
import gradio as gr

# Rutas relativas a la raíz del proyecto
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RUTA_MODELO = os.path.join(RAIZ, "models", "clasificacion_rf.pkl")
RUTA_SCALER = os.path.join(RAIZ, "models", "clasificacion_scaler.pkl")

FEATURES = [
    "koi_period", "koi_time0bk", "koi_duration", "koi_depth",
    "koi_prad", "koi_teq", "koi_insol", "koi_model_snr",
    "koi_impact", "koi_steff", "koi_slogg", "koi_srad",
]

modelo = None
scaler = None


def cargar_modelo():
    global modelo, scaler
    if modelo is None:
        if not os.path.exists(RUTA_MODELO):
            raise FileNotFoundError(
                f"No se encontró el modelo en {RUTA_MODELO}. "
                "Ejecuta el notebook y guarda los .pkl en models/."
            )
        modelo = joblib.load(RUTA_MODELO)
        scaler = joblib.load(RUTA_SCALER)
    return modelo, scaler


def predecir(*valores):
    m, _ = cargar_modelo()
    X = pd.DataFrame([valores], columns=FEATURES)
    proba = m.predict_proba(X)[0, 1]
    etiqueta = "CONFIRMED (candidato real)" if proba >= 0.5 else "FALSE POSITIVE (no es planeta)"
    return {
        "etiqueta": etiqueta,
        "probabilidad_confirmado": round(float(proba), 4),
    }


with gr.Blocks(title="EXO Planet — Clasificador KOI") as demo:
    gr.Markdown(
        "# 🪐 EXO Planet — Clasificador de candidatos a exoplaneta\n"
        "Introduce los parámetros físicos del KOI para estimar si es un planeta confirmado o un falso positivo."
    )

    with gr.Row():
        with gr.Column():
            koi_period = gr.Number(label="koi_period (días)", value=10.0)
            koi_time0bk = gr.Number(label="koi_time0bk", value=137.0)
            koi_duration = gr.Number(label="koi_duration (horas)", value=3.0)
            koi_depth = gr.Number(label="koi_depth (ppm)", value=500.0)
            koi_prad = gr.Number(label="koi_prad (R⊕)", value=2.0)
            koi_teq = gr.Number(label="koi_teq (K)", value=800.0)
            koi_insol = gr.Number(label="koi_insol (S⊕)", value=100.0)
            koi_model_snr = gr.Number(label="koi_model_snr", value=30.0)
            koi_impact = gr.Number(label="koi_impact", value=0.5)
            koi_steff = gr.Number(label="koi_steff (K)", value=5700.0)
            koi_slogg = gr.Number(label="koi_slogg", value=4.4)
            koi_srad = gr.Number(label="koi_srad (R☉)", value=1.0)
            btn = gr.Button("Clasificar", variant="primary")

        with gr.Column():
            salida = gr.JSON(label="Resultado")

    btn.click(
        fn=predecir,
        inputs=[
            koi_period, koi_time0bk, koi_duration, koi_depth,
            koi_prad, koi_teq, koi_insol, koi_model_snr,
            koi_impact, koi_steff, koi_slogg, koi_srad,
        ],
        outputs=salida,
    )

if __name__ == "__main__":
    demo.launch()
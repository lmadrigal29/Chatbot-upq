import json
import re
import unicodedata
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

BASE = Path(__file__).parent
RUTA_MODELO = BASE / "modelo.pkl"
RUTA_VECTORIZADOR = BASE / "vectorizador.pkl"
RUTA_CONFIG = BASE / "config.json"
RUTA_CORPUS = BASE / "data" / "corpus_upq.csv"

MENSAJE_FALLBACK = (
    "Lo siento, no tengo información sobre eso. "
    "Intenta reformular tu pregunta o revisa los temas que puedo responder en el panel a tu izquierda."
)

def limpiar_texto(texto: str) -> str:
    texto = str(texto).lower().strip()
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    texto = re.sub(r"[^a-z0-9ñ\s]", " ", texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    return texto


@st.cache_resource
def cargar_recursos():
    modelo = joblib.load(RUTA_MODELO)
    vectorizador = joblib.load(RUTA_VECTORIZADOR)
    with open(RUTA_CONFIG, encoding="utf-8") as f:
        umbral = float(json.load(f)["umbral"])
    corpus = pd.read_csv(RUTA_CORPUS, encoding="utf-8-sig")
    respuestas = corpus.drop_duplicates("intencion").set_index("intencion")["respuesta"].to_dict()
    return modelo, vectorizador, umbral, respuestas


def responder(pregunta, modelo, vectorizador, umbral, respuestas):
    """Devuelve (intención o None, confianza, respuesta)."""
    texto = limpiar_texto(pregunta)
    if not texto:
        return None, 0.0, MENSAJE_FALLBACK
    probabilidades = modelo.predict_proba(vectorizador.transform([texto]))[0]
    i = probabilidades.argmax()
    confianza = float(probabilidades[i])
    if confianza < umbral:
        return None, confianza, MENSAJE_FALLBACK
    intencion = modelo.classes_[i]
    return intencion, confianza, respuestas[intencion]


# Interfaz
st.set_page_config(page_title="Chat-UPQ | FIA")
st.title("Tu asistente virtual de la UPQ :)")
st.caption("Preguntas frecuentes de la Universidad Politécnica de Querétaro")

try:
    modelo, vectorizador, UMBRAL, respuestas = cargar_recursos()
except FileNotFoundError as e:
    st.error(
        f"No se encontró el archivo: {e.filename}. "
        "Ejecuta primero el notebook de entrenamiento para generar modelo.pkl, "
        "vectorizador.pkl y config.json."
    )
    st.stop()

with st.sidebar:
    st.header("Temas que puedo responder")
    for tema in sorted(modelo.classes_):
        st.markdown(f"- {tema.replace('_', ' ').capitalize()}")
    st.divider()
    mostrar_debug = st.checkbox("Mostrar intención y confianza", value=False)
    st.caption(f"Umbral de confianza: {UMBRAL:.2f}")
    if st.button("Limpiar conversación"):
        st.session_state.mensajes = []
        st.rerun()

if "mensajes" not in st.session_state:
    st.session_state.mensajes = [
        {"rol": "assistant", "texto": "¡Hola! Soy el asistente de la UPQ. ¿En qué puedo ayudarte?", "detalle": None}
    ]

for m in st.session_state.mensajes:
    with st.chat_message(m["rol"]):
        st.write(m["texto"])
        if mostrar_debug and m["detalle"]:
            st.caption(m["detalle"])

if pregunta := st.chat_input("Escribe tu pregunta sobre la UPQ..."):
    intencion, confianza, respuesta = responder(pregunta, modelo, vectorizador, UMBRAL, respuestas)
    detalle = f"Intención: {intencion or 'fallback (no reconocida)'} | Confianza: {confianza:.2f}"
    st.session_state.mensajes.append({"rol": "user", "texto": pregunta, "detalle": None})
    st.session_state.mensajes.append({"rol": "assistant", "texto": respuesta, "detalle": detalle})
    st.rerun()
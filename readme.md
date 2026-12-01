# Asistente virtual UPQ

**Tarea Especial | FIA | Universidad Politécnica de Querétaro**

Sistema de recuperación y clasificación de texto que responde preguntas frecuentes sobre información oficial de la UPQ. Un modelo de aprendizaje supervisado, el cual busca identificar la intención de la pregunta y la interfaz devuelve la respuesta asociada. Si el modelo no está suficientemente seguro, activa un fallback por umbral de confianza.

## Integrantes

| Nombre | Matrícula |
|---|---|
| _Leonardo Garcia Luna_ | _124049701_ |
| _Isaac López Madrigal_ | _124049777_ |
| _Javier Gutiérrez Rico_ | _124049764_ |
| _José Abel Pozas Rangel_ | _124049923_ |

---

## Estructura del proyecto

```
.
├── app.py                         # Interfaz de chat hecha en Streamlit 
├── requirements.txt               # Dependencias para replicar el entorno
├── README.md
├── data/
│   ├── corpus_upq.csv             # Conjunto de datos
│   └── fuera_de_dominio.csv       # Preguntas ajenas
└── notebooks/
    └── entrenamiento.ipynb        # Generador de modelos y metricas del chatbot
```

---

## Requisitos

- Python 3.10 o superior
- git y pip
- Instalar las dependencias listadas


## ¿Cómo instalar?

### 1. Clonar el repositorio

```bash
git clone <https://github.com/lmadrigal29/Chatbot-upq/>
cd <Chatbot-upq>
```

### 2. Crear y activar el entorno virtual

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

---

## ¿Cómo entreno el modelo?

El entrenamiento se hace en el notebook, el cual hace lo siguiente:

1. Carga y valida el corpus 
2. Limpia el texto
4. Separación de entrenamiento y prueba 
5. Vectorización TF-IDF
6. Entrena y compara la regresión Logística y SVM lineal
7. Métricas y matrices de confusión
8. Validación cruzada de 5 pliegues y análisis de errores
9. Selección del modelo y calibración del umbral de fallback
10. Exportación de modelo.pkl, vectorizador.pkl y config.json

### Abrir el notebook 

```bash
jupyter notebook notebooks/entrenamiento.ipynb
```

Luego, en el menú, selecciona Run -> Run All Cells.
Al terminar, los archivos deben ser creados

---

## ¿Cómo abro la interfaz?

Desde la raíz del repositorio:

```bash
streamlit run app.py
```

Streamlit abrirá el navegador en `http://localhost:8501`. 

**Funciones**
- Chat con historial de la conversación
- Panel lateral con los temas que el asistente puede responder
- Opción para ver la intención y la confianza de cada respuesta
- Botón para limpiar la conversación

---

## ¿Cómo funciona?

Primero se procesa la pregunta del usuario, esta pregunta pasa por una limpieza de texto, para posteriormente ser vectorizada en unigramas y bigramas, luego el clasificador calcula la probabilidad por intención y en respecto al umbral determina si la pregunta es adecuada. 

### Corpus de datos 

| Columna | Descripción |
|---|---|
| `texto` | Variante de pregunta del usuario |
| `intencion` | Categoría a la que pertenece |
| `respuesta` | Respuesta oficial asociada a la intención |


### Fallback por umbral de confianza

El umbral se calibra en el notebook comparando la confianza del modelo en preguntas válidas contra la confianza en preguntas fuera de dominio. 

---

## Resultados


| Modelo | Accuracy | F1 macro (prueba) | F1 macro (validación cruzada) |
|---|---|---|---|
| Regresión Logística | 0.7361 | 0.7306 | 0.7437 ± 0.0380 |
| SVM lineal | 0.7361 | 0.7293 | 0.7595 ± 0.0257 |

**Modelo seleccionado:** 

SVM lineal

**Justificación:** 

Se seleccionó **SVM lineal** porque obtuvo el mejor rendimiento promedio en la validación cruzada de 5 pliegues (`0.7595 ± 0.0257`) con menor variación entre pliegues que Regresión Logística (`0.7437 ± 0.0380`), manteniendo un empate en exactitud (`0.7361`) sobre el conjunto de prueba.


## Tecnologías Usadas

Python · pandas · NumPy · scikit-learn (TF-IDF, Regresión Logística, SVM) · matplotlib · seaborn · joblib · Streamlit · Jupyter

---

## Créditos

* **Información institucional:** Preguntas y respuestas recopiladas del portal oficial de la [Universidad Politécnica de Querétaro (UPQ)](https://www.upq.mx) (secciones de oferta educativa, trámites escolares y servicios).
* **Librerías principales:** Clasificación de texto implementada con [scikit-learn](https://scikit-learn.org/stable/) e interfaz web desarrollada con [Streamlit](https://docs.streamlit.io/).
* **Contexto académico:** Proyecto desarrollado para la asignatura de Fundamentos de Inteligencia Artificial (FIA) en la UPQ.
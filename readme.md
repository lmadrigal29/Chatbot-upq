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

## Estructura del proyecto (Hasta ahora)

```
.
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

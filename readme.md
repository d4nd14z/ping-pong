# 🏓 Ping Pong Analytics

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-3.0.2-150458?logo=pandas&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-0.13.2-4C72B0)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.10.8-11557c)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

Análisis exploratorio de datos sobre **100 partidos sintéticos de ping pong** — generados con lógica táctica real — con el objetivo de practicar técnicas de EDA, visualización y analítica deportiva.

---

## 🗂️ Estructura del proyecto

```
ping-pong/
│
├── data/
│   └── pingpong_dataset.csv        # Dataset sintético (4,396 puntos)
│
├── src/
│   ├── analytics1.ipynb            # Análisis exploratorio (Parte 1)
│   └── utils/
│       └── graphics.py             # Clase de utilidades para visualización
│
├── requirements.txt                # Dependencias del proyecto
└── README.md
```

---

## 🎯 Descripción

El dataset simula **4,396 puntos** jugados en **100 partidos** entre un pool de **10 jugadores** con estilos y habilidades distintas (atacante, defensivo, all-around). Cada punto registra información táctica detallada incluyendo tipo de golpe, lado de ejecución, zona de impacto en la mesa y tipo de error.

---

## 🏓 Heatmap de la mesa

Las zonas de impacto están divididas en un grid de **3×3 por lado** (9 zonas por jugador):

```
LADO P1              |    LADO P2
                     |
┌───────┬───────┬───────┐    ┌───────┬───────┬───────┐
│   1   │   2   │   3   │    │   1   │   2   │   3   │  ← Fondo
├───────┼───────┼───────┤    ├───────┼───────┼───────┤
│   4   │   5   │   6   │    │   4   │   5   │   6   │  ← Medio
├───────┼───────┼───────┤    ├───────┼───────┼───────┤
│   7   │   8   │   9   │    │   7   │   8   │   9   │  ← Red
└───────┴───────┴───────┘    └───────┴───────┴───────┘
              RED / NET
```

> 🔥 La zona más caliente es la **zona 3 (fondo derecha)** — diagonal natural del golpe de forehand.

---

## 📊 Hallazgos principales

- **57% forehand vs 43% backhand** — el golpe de derecha domina en todos los jugadores atacantes.
- **Topspin y loop** son los golpes más frecuentes y efectivos.
- **~68% de los puntos** terminan sin error (winners limpios).
- Los sets 1 y 2 concentran el 83% de los puntos — solo el 43% de los partidos llegan a un tercer set.

---

## 🏆 Ranking real (win rate)

| # | Jugador | Win Rate | Estilo |
|---|---------|----------|--------|
| 🥇 | Carlos | 55.3% | Atacante |
| 🥈 | Felipe | 54.4% | Atacante |
| 🥉 | Andrés | 53.1% | Atacante |
| 4 | Sofía | 50.9% | Defensivo |
| 5 | Laura | 50.5% | Atacante |
| 6 | Isabela | 48.5% | Defensivo |
| 7 | Tomás | 48.5% | All-around |
| 8 | Daniel | 48.1% | All-around |
| 9 | Miguel | 47.8% | Defensivo |
| 10 | Valentina | 44.9% | All-around |

---

## 🚀 Cómo ejecutar

```bash
# 1. Clonar el repositorio
git clone https://github.com/d4nd14z/ping-pong.git
cd ping-pong

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Abrir el notebook
jupyter notebook src/analytics1.ipynb
```

---

## 🛠️ Tecnologías

- **Python 3.12** — lenguaje principal
- **Pandas** — manipulación y análisis de datos
- **Seaborn + Matplotlib** — visualización
- **Jupyter Notebook** — entorno de análisis interactivo

---

## 👤 Autor

**Daniel** — [@d4nd14z](https://github.com/d4nd14z)

> *"El que menos erra, gana."* 🏓

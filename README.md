# 📊 Análisis Exploratorio: Mercado de Airbnb en Bangkok

## 1) Objetivo
Investigar el mercado de alojamientos turísticos en Bangkok mediante datos de **Inside Airbnb**, analizando patrones de precios, disponibilidad y calidad para entender la dinámica del mercado de corto plazo en la capital tailandesa.

## 2) Dataset
- **Fuente:** [Inside Airbnb](http://insideairbnb.com/) - Bangkok
- **Nº filas/columnas:** 28806 / 79
- **Variables clave:**
  - `price`: Precio por noche (THB)
  - `room_type`: Tipo de alojamiento (Entire home, Private room, Shared room, Hotel room)
  - `neighbourhood_cleansed`: Barrio o distrito
  - `availability_365`: Días disponibles al año
  - `review_scores_rating`: Puntuación de reseñas (0-5)
  - `host_since`: Fecha de registro del anfitrión
  - `minimum_nights`: Noches mínimas requeridas

## 3) Preguntas de Investigación
1. **¿Cómo varía el precio medio por noche según el barrio?**
   - Identificar barrios premium vs económicos y su concentración geográfica

2. **¿Qué tipo de habitación predomina y cómo afecta a la disponibilidad?**
   - Analizar la gestión estacional y ocupación por tipo de propiedad

3. **¿Existe relación entre precio y puntuación de reseñas?**
   - Validar si la calidad se mantiene en todos los rangos de precio

4. **¿Cómo ha evolucionado la oferta de alojamientos a lo largo del tiempo?**
   - Detectar ciclos de crecimiento y recuperación (especialmente post-COVID)

## 4) Data Issues & Fixes
| Problema | Solución |
|----------|----------|
| Valores nulos y faltantes | Imputación selectiva según contexto (media de barrio o eliminación) |
| Precios con formato texto (THB) | Conversión a numérico limpiando caracteres especiales |
| Outliers extremos en precios (< 200, > 3300 THB) | Filtrado con umbral P_MIN y P_MAX definidos en `config.py` |
| Fechas en formato inconsistente | Normalización a datetime con `pd.to_datetime()` |
| Nombres de barrios inconsistentes | Mappeo y limpieza en columna `neighbourhood_cleansed` |

## 5) Pipeline
```
data/raw/listings_bangkok.csv
    ↓
[1. Carga] load_csv()
    ↓
[2. Auditoría] quality_report() → Validar calidad de datos
    ↓
[3. Limpieza] clean_data() → Selección de columnas, conversión tipos, valores nulos
    ↓
[4. Features] categorize_price() → Crear rangos (Budget, Mid-range, Luxury)
    ↓
[5. Visualización] sns.barplot(), sns.boxplot(), sns.scatterplot()
    ↓
data/processed/listings_bangkok_clean.csv (exportado)
```

## 6) Hallazgos Clave

### 📍 Insight 1: Concentración Premium en Centro Económico
- **Barrios líderes:** Pathum Wan, Vadhana y Watthana dominan con precios > 1,355 THB (media)
- **Implicación:** El mercado de lujo está geográficamente concentrado en el centro comercial de Bangkok
- **Referencia:** Gráfico "Top 15 Barrios con Mayor Precio Promedio"

### 📦 Insight 2: Gestión de Disponibilidad por Tipo
- **Apartamentos completos:** Mayor disponibilidad anual (gestión flexible)
- **Habitaciones compartidas:** Ocupación cercana al 100% (gestión intensiva)
- **Implicación:** Diferentes estrategias comerciales según tipo de propiedad
- **Referencia:** Gráfico "Distribución de Disponibilidad Anual por Tipo"

### ⭐ Insight 3: Relación Calidad-Precio Consistente
- **Ratings estables (4.5-5.0)** en todos los rangos de precio (Budget a Luxury)
- **Implicación:** El mercado de Bangkok prioriza calidad en todos segmentos; no hay correlación precio-calidad
- **Referencia:** Gráfico "Relación: Precio vs Puntuación de Reseñas"

### 📈 Insight 4: Recuperación Robusta Post-COVID
- **2020-2021:** Caída dramática de nuevos alojamientos
- **2024+:** Superación de niveles pre-pandemia
- **Implicación:** El mercado ha madurado y consolidado su oferta
- **Referencia:** Gráfico "Evolución Histórica: Nuevos Alojamientos en Bangkok"

## 7) Estructura del Proyecto
```
proyecto_airbnb/
├── data/
│   ├── raw/                          # Datos originales sin procesar
│   │   ├── listings_bangkok.csv      # Dataset original (10K registros)
│   │   
│   └── processed/
│       └── listings_bangkok_clean.csv # Dataset limpio y procesado
│
├── notebooks/                         # Análisis interactivos
│   ├── 01_eda_bangkok_airbnb.ipynb  # EDA principal (preguntas + visualizaciones)
│   ├── 02_test_pepeline.ipynb
│   └── 03_test_function.ipynb
│
├── src/                              # Pipeline reutilizable
│   ├── config.py                     # Configuración (rutas, parámetros de filtrado)
│   ├── io.py                         # Funciones de lectura/escritura
│   ├── audit.py                      # Reporte de calidad de datos
│   ├── cleaning.py                   # Limpieza y transformación
│   ├── features.py                   # Ingeniería de features
│   
│
├── main.py                           # Pipeline end-to-end automatizado
├── requirements.txt                  # Dependencias del proyecto
└── README.md                         # Este archivo
```

## 8) Cómo Ejecutar

### 🔧 Instalación y Configuración
```bash
# 1. Clonar/descargar el proyecto
cd proyecto_airbnb

# 2. Crear entorno virtual (recomendado)
python -m venv venv
venv\Scripts\activate  # En Windows

# 3. Instalar dependencias
pip install -r requirements.txt
```

### ▶️ Ejecución

**Opción A: Pipeline automático (genera CSV procesado)**
```bash
python main.py
```
Genera: `data/processed/listings_bangkok_clean.csv`

**Opción B: Exploración interactiva en Jupyter**
```bash
jupyter notebook notebooks/01_eda_bangkok_airbnb.ipynb
```
Incluye gráficos, análisis y respuestas a las 4 preguntas de investigación

---



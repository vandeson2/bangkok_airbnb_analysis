from pathlib import Path
import numpy as np


root = Path(__file__).resolve().parent.parent
raw_path = root / "data" / "raw" / "listings_bangkok.csv"
out_path = root / "data" / "processed" / "listings_bangkok_clean.csv"

''' PARÁMETROS '''
#Limites para el filtrado de outlines
P_MIN = 200
P_MAX = 3300

#Configuración para cut()
PRICE_BINS = [P_MIN, 1000, 2000, np.inf]
PRICE_LABELS = ['Budget', 'Mid-range', 'Luxury']
# Selección de columnas para limpiar el area de trabajo
selected_columns = [
    'id',
    'name',
    'neighbourhood_cleansed',
    'latitude',
    'longitude',
    'room_type',
    'property_type',
    'price',
    'minimum_nights',
    'availability_365',
    'number_of_reviews',
    'review_scores_rating',
    'reviews_per_month',
    'host_id',
    'host_listings_count',
    'host_since'
]

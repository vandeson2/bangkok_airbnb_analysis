import pandas as pd
import unicodedata
import re
from src.config import P_MIN, P_MAX

'''Limpieza de string de monedas y transformación a float'''
def clean_currency_column (df, column_name): 
    df = df.copy()
    if column_name in df.columns:
        series = df[column_name].astype(str).str.strip()
        series = series.str.replace(r'[^\d.,]', '', regex=True)
        series = series.str.replace(',', '', regex=False)
        return pd.to_numeric(series, errors="coerce")
    return df[column_name]
'''
    FUNCIONES PARA EL ARREGLO DE TIPOS
'''
'''Convertir ids en string'''
def convert_ids_to_string(df, column_list):
    df = df.copy()
    for col in column_list:
        if col in df.columns:
            df[col] = df[col].astype(str)
    return df

'''Convertir tipos de columnas a category para optimizar recursos'''
def convert_type_to_category(df, column_list):
    df = df.copy()
    for col in column_list:
        if col in df.columns:
            df[col] = df[col].astype('category')
    return df


'''     TRATAMIENTO DE NULOS       '''

'''Rellenar con 0 los Ratings y reseñas null'''
def fill_missing_ratings(df):
    df = df.copy()
    if 'review_scores_rating' in df.columns:
        df['review_scores_rating'] = df['review_scores_rating'].fillna(0)
    if 'reviews_per_month' in df.columns:
        df['reviews_per_month'] = df['reviews_per_month'].fillna(0)
    return df

'''
    Función para convertir texto a minúscula, elimina espacios en blancos,
    elimina tildes y elimina cualquier carácter que no sea letra
'''
def normalized_text (df, column_list):
    df = df.copy()
    for col in column_list:
        if col in df.columns:
            df[col] = df[col].str.lower().str.strip()
            df[col] = df[col].apply(
                lambda x: ''.join(
                    c for c in unicodedata.normalize('NFD', x)
                    if unicodedata.category(c) != 'Mn'
                )
            )
            df[col] = df[col].apply(lambda x: re.sub(r'[^\w\s]', '', x))
            
    return df

def format_to_datetime(df,column):
    df = df.copy()
    for col in column:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')
    return df

'''Transforma los valores nulos en la columan precio por la media según la categoria de habitación'''
def fill_null_with_mean(df, group_col = 'room_type', column_name='price'):
    df = df.copy()
    if group_col in df.columns and column_name in df.columns:
        df[column_name] = df[column_name].fillna(
            df.groupby(group_col)[column_name].transform('median')
        )
    return df

'''Función para eliminar valores atipicos'''
def remove_outliers_iqr(df, column_list):
    df_clean = df.copy()
    for col in column_list:
        if col in df.columns:
            Q1 = df_clean[col].quantile(0.25)
            Q3 = df_clean[col].quantile(0.75)
            IQR = Q3 - Q1

            lower_blound = Q1 - 1.5 * IQR 
            upper_blound = Q3 + 1.5 * IQR

            #mantener solo los valores dentro de los límites
            df_clean = df_clean[(df_clean[col] >= lower_blound) & (df_clean[col] <= upper_blound)]
    return df_clean


'''Función que elimina los valores fuera de un rango realista.
    Por defecto: entre 200 a 4000 BTH.'''
def filter_price_outliers(df, p_min=P_MIN, p_max=P_MAX):
    filtered_df = df.copy()
    filtered_df = df[(df['price'] >= p_min) & (df['price'] <=p_max)]
    return filtered_df

'''Función para tratar los valores nulos de 'host_listings_count'''
def fill_host_listings_count(df):
    df = df.copy()
    if 'host_listings_count' in df.columns:
        df['host_listings_count'] = df['host_listings_count'].fillna(1)
    return df

'''Eliminación de valores null'''
def drop_null_rows(df, column_list):
    df = df.copy()
    return df.dropna(subset=[col for col in column_list if col in df.columns])

'''Filtrado de valores fuera de rango  '''
def filter_out_range(df):
    df = df.copy()
    #rango de dias de 0 a 365
    if 'availability_365' in df.columns:
        df = df[(df['availability_365'] >= 0) & (df['availability_365'] <= 365)]
    # elimina registros de 0 noches o mas de un años
    if 'minimum_nights' in df.columns:
        df = df[(df['minimum_nights'] > 0) & (df['minimum_nights'] <= 365)]

    return df

'''  
    Orquestador interno de limpieza.
    Aplica todas las funciones de limpieza en orden
'''
def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df_clean = df.copy()

    #Limpieza de formato
    df_clean['price'] = clean_currency_column(df_clean, 'price')
    df_clean = convert_ids_to_string(df_clean, ['id', 'host_id'])
    df_clean= convert_type_to_category(df_clean, ['room_type', 'property_type'])
    df_clean = normalized_text(df_clean, ['name', 'neighbourhood_cleansed'])
    df_clean = format_to_datetime(df_clean, ['host_since'])


    #Gestión de nulos
    df_clean = fill_missing_ratings(df_clean)
    df_clean = fill_null_with_mean(df_clean)
    df_clean = remove_outliers_iqr(df_clean, ['price', 'minimum_nights'])
    df_clean = fill_host_listings_count(df_clean)

    #Eliminar filas
    df_clean = drop_null_rows(df_clean, ['host_since'])
    
    #Filtros
    df_clean = filter_price_outliers(df_clean)
    df_clean = filter_out_range(df_clean)
    return df_clean



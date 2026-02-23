import pandas as pd
from src.config import PRICE_BINS, PRICE_LABELS

def categorize_price(df, column_name='price'):
    df= df.copy()
    if column_name in df.columns:
        df['price_range'] = pd.cut(
            df[column_name], 
            bins=PRICE_BINS, 
            labels=PRICE_LABELS, 
            include_lowest=True)
    return df

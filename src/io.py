from pathlib import Path

def load_csv(path: str | Path):
    import pandas as pd
    #Cargamos el csv
    return pd.read_csv(path)
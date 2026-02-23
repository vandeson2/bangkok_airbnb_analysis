from pathlib import Path
import sys

file_path = Path(__file__).resolve()
proj_root = file_path.parent 
if str(proj_root) not in sys.path:
    sys.path.insert(0, str(proj_root))

#importación de funciones
from src.io import load_csv
from src.config import raw_path, out_path, selected_columns
from src.audit import quality_report
from src.cleaning import clean_data
from src.features import categorize_price


def main():

    #Carga de datos
    df_raw = load_csv(raw_path)

    #Auditoría de dataset original
    quality_report(df_raw)

    #Seleción de columnas, limpieza y feature
    df_reduced = df_raw[selected_columns].copy()
    df_clean = clean_data(df_reduced)
    df_result = categorize_price(df_clean)

    #Guardado
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df_result.to_csv(out_path, index=False)
    print(f"Saved: {out_path}")

if __name__ == "__main__" : 
    main()
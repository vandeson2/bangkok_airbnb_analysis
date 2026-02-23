import pandas as pd
from IPython.display import display

'''
    Funcción para la auditoria del dataset
'''
def  quality_report(df):

    print("  ---- AUDITORIA DE DATOS ---- ")

    display(df.head())
   
    #Dimensiones del dataset
    print("\n--- Dimensiones ---")
    print("Filas: ", df.shape[0])
    print("Columnas", df.shape[1])
    
    print("\n--- Info ---")
    display(df.info())

    #Duplicados
    print("\n--- Valores duplicados ---")
    duplicates = df.duplicated().sum()
    print(f"Total de filas duplicadas: {duplicates}")

    #Analisís de nulos
    null_count = df.isna().sum()
    null_pct = (null_count / len(df)) * 100
    report_nulls = pd.DataFrame({'Total': null_count, 'Porcentaje': null_pct}) 
    null_detected = report_nulls[report_nulls['Total'] > 0].sort_values(by='Total', ascending=False)

    print("\n--- Valores nulos ---")
    if null_detected.empty:
        print("No se ha encontrado valores nulos.")
    else:
        print(null_detected)


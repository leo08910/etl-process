import pandas as pd
import os
from etl.config.db_connection import get_db_connection
conn = get_db_connection()

pd.set_option('display.max_columns', None)

# Extraer datos de CSV
def extract_data(file_path):
    try:
        data = pd.read_csv(file_path)
        print("¡Extracción de datos exitosa!")
        
        
        # Eliminar filas duplicadas basadas en 'Cliente', manteniendo la primera aparición
        data = data.drop_duplicates(subset=['Cliente'], keep='first')
        return data
    except Exception as e:
        print(f"Error al extraer datos: {e}")
        return None
# Ejemplo de uso
file_path = 'etl/data/ventas.csv'  
data = extract_data(file_path)
print(data)

base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # sube de /scripts a /etl a raíz
output_path = os.path.join(base_path, "data/transformed-data", "int_ventas.csv")

data.to_csv(output_path, index=False)



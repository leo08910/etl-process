import pandas as pd
import os

# Extraer datos de CSV
def extract_data(file_path):
    try:
        data = pd.read_csv(file_path)
        print("¡Extracción de datos exitosa!")
        # Convertir la columna a string (texto)
        data['CP'] = data['CP'].astype(str)
        data['CP'] = data['CP'].str.replace(r'\.0$', '', regex=True)
        # Rellenar valores nulos en 'CP' con 'Desconocido'
        for cp in data['CP']:
            if cp in ['nan', 'None', '', '0']:
                data['CP'] = data['CP'].replace(cp, 'Desconocido')

        data.fillna('Desconocido', inplace=True)        

        return data
    except Exception as e:
        print(f"Error al extraer datos: {e}")
        return None

# Ejemplo de uso
file_path = 'etl/data/tiendas.csv'
data = extract_data(file_path)

print(data)

base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # sube de /scripts a /etl a raíz
output_path = os.path.join(base_path, "data/transformed-data", "int_tiendas.csv")
data.to_csv(output_path, index=False)
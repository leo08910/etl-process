import pandas as pd
import os

# Extraer datos de CSV
def extract_data(file_path):
    try:
        data = pd.read_csv(file_path)
        print("¡Extracción de datos exitosa!")
        
        # Rellenar valores nulos en 'PrecioCosto' con valores de 'PrecioVentaSugerido'
        data['PrecioCosto'] = data['PrecioCosto'].fillna(data['PrecioVentaSugerido'])

        # Rellenar valores nulos en 'PrecioVentaSugerido' con valores de 'PrecioCosto'
        data['PrecioVentaSugerido'] = data['PrecioVentaSugerido'].fillna(data['PrecioCosto'])

        # Rellenar valores nulos en las columnas con 'Desconocido'
        data = data.fillna('Desconocido')

        return data
    except Exception as e:
        print(f"Error al extraer datos: {e}")
        return None

# Ejemplo de uso
file_path = 'etl/data/productos.csv'
data = extract_data(file_path)

print(data)

base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # sube de /scripts a /etl a raíz
output_path = os.path.join(base_path, "data/transformed-data", "int_productos.csv")
data.to_csv(output_path, index=False)
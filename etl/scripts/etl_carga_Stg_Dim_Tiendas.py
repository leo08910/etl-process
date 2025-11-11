import pandas as pd

# Extraer datos de CSV
def extract_data(file_path):
    try:
        data = pd.read_csv(file_path)
        print("¡Extracción de datos exitosa!")
        # Rellenar valores nulos en las columnas con 'Desconocido'
        data.fillna('Desconocido', inplace=True)

        return data
    except Exception as e:
        print(f"Error al extraer datos: {e}")
        return None

# Ejemplo de uso
file_path = 'etl/data/tiendas.csv'
data = extract_data(file_path)
print(data)
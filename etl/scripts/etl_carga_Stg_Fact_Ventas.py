import pandas as pd
pd.set_option('display.max_columns', None)

# Extraer datos de CSV
def extract_data(file_path):
    try:
        data = pd.read_csv(file_path)
        print("¡Extracción de datos exitosa!")
        

        return data
    except Exception as e:
        print(f"Error al extraer datos: {e}")
        return None
# Ejemplo de uso
file_path = 'etl/data/ventas.csv'  
data = extract_data(file_path)
print(data)
import pandas as pd
import os
pd.set_option('display.max_columns', None)

# Extraer datos de CSV
def extract_data(file_path):
    try:
        data = pd.read_csv(file_path)
        print("¡Extracción de datos exitosa!")

        # Convertir la columna a string (texto)
        data['Telefono'] = data['Telefono'].astype(str)
        data['CP'] = data['CP'].astype(str)


        # Quitar los ".0" del final (que vienen del float)
        data['Telefono'] = data['Telefono'].str.replace(r'\.0$', '', regex=True)
        data['CP'] = data['CP'].str.replace(r'\.0$', '', regex=True)

        # Rellenar valores nulos en 'CP' con 'Desconocido'
        for cp in data['CP']:
            if cp in ['nan', 'None', '']:
                data['CP'] = data['CP'].replace(cp, 'Desconocido')


        # Rellenar valores nulos en 'Telefono' con 'Desconocido'
        for telefono in data['Telefono']:
            if telefono in ['nan', 'None', '']:
                data['Telefono'] = data['Telefono'].replace(telefono, 'Desconocido')

        # Eliminar filas duplicadas basadas en 'RazonSocial', manteniendo la primera aparición
        data = data.drop_duplicates(subset=['RazonSocial'], keep='first')

        # Rellenar resto de valores nulos en las columnas con 'Desconocido'
        data.fillna('Desconocido', inplace=True)        

        return data
    except Exception as e:
        print(f"Error al extraer datos: {e}")
        return None
    
# Ejemplo de uso
file_path = 'etl/data/clientes.csv'
data = extract_data(file_path)
print(data)

base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # sube de /scripts a /etl a raíz
output_path = os.path.join(base_path, "data/transformed-data", "int_clientes.csv")
data.to_csv(output_path, index=False)
import pyodbc
import os
from etl.config.db_connection import get_db_connection

def run_bulk_insert():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Rutas absolutas a los CSV
        base_path = r"C:\Users\usuario\OneDrive\Escritorio\programacion utn\quales\trabajo-integrador-modulo2\etl\data\generated-data"

        path_productos = os.path.join(base_path, "stg_dim_productos.csv")
        path_clientes = os.path.join(base_path, "stg_dim_clientes.csv")
        path_tiendas = os.path.join(base_path, "stg_dim_tiendas.csv")
        path_ventas = os.path.join(base_path, "stg_fact_ventas.csv")
        path_precios = os.path.join(base_path, "stg_fact_precios_productos.csv")

        print("Ejecutando SP con parámetros...")

        cursor.execute("""
            EXEC SP_Cargar_STG_DesdeCSV
                @PathProductos = ?,
                @PathClientes = ?,
                @PathTiendas = ?,
                @PathVentas = ?,
                @PathPrecios = ?
        """, (path_productos, path_clientes, path_tiendas, path_ventas, path_precios))

        conn.commit()

        print("✔ Bulk Insert ejecutado correctamente.")

    except pyodbc.Error as e:
        print("❌ Error al ejecutar el SP:")
        print(e)

    finally:
        try:
            cursor.close()
            conn.close()
        except:
            pass


if __name__ == "__main__":
    run_bulk_insert()
#Ejecutar con python -m etl.scripts.cargar_data
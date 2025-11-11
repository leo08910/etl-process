import pyodbc

def get_db_connection():
    server = 'DESKTOP-0OLM93H\\SQLEXPRESS01'  
    database = 'DW_DataShop'  
    driver = 'ODBC Driver 17 for SQL Server'  

    connection_string = (
        f'DRIVER={{{driver}}};'
        f'SERVER={server};'
        f'DATABASE={database};'
        f'Trusted_Connection=yes;'
    )

    try:
        conn = pyodbc.connect(connection_string)
        print("Conexión exitosa a la base de datos.")
        return conn
    except Exception as e:
        print(f"Error al conectar a la base de datos: {e}")
        return None

if __name__ == "__main__":
    conn = get_db_connection()
    if conn:
        conn.close()
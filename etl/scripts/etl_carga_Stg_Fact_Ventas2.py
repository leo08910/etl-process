import pandas as pd
import random
from etl.config.db_connection import get_db_connection

conn = get_db_connection()

# 1. Traer toda la tabla a Pandas (solo para generar el mapping)
df = pd.read_sql("SELECT * FROM stg.fact_ventas", conn)

# 2. Dummy base
dummy_productos = ["Televisor LED", "Notebook 15", "Celular", "Aspiradora", "Microondas"]
dummy_clientes  = ["Juan Pérez", "María López", "Ana Torres", "Carlos Gómez", "Sofía Díaz", "Esmeralda Nieto"]
dummy_tiendas   = ["Sucursal Centro", "Sucursal Norte", "Sucursal Sur", "Sucursal Oeste"]

# 3. Mapping consistente
producto_map = {}
cliente_map  = {}
tienda_map   = {}

for idx in range(20, len(df)):

    cod_prod = df.at[idx, "CodigoProducto"]
    cod_cli  = df.at[idx, "CodigoCliente"]
    cod_tie  = df.at[idx, "CodigoTienda"]

    # Producto
    if cod_prod not in producto_map:
        producto_map[cod_prod] = random.choice(dummy_productos)

    # Cliente
    if cod_cli not in cliente_map:
        cliente_map[cod_cli] = random.choice(dummy_clientes)

    # Tienda
    if cod_tie not in tienda_map:
        tienda_map[cod_tie] = random.choice(dummy_tiendas)

# 4. Aplicar solo a las filas NULL en SQL Server
cursor = conn.cursor()

# PRODUCTO
for cod, prod in producto_map.items():
    print("Actualizando Producto:", prod, "para el código:", cod)
    cursor.execute("""
        UPDATE stg.fact_ventas
        SET Producto = ?
        WHERE Producto IS NULL AND CodigoProducto = ?
    """, prod, cod)

# CLIENTE
for cod, cli in cliente_map.items():
    print("Actualizando Producto:", prod, "para el código:", cod)
    cursor.execute("""
        UPDATE stg.fact_ventas
        SET Cliente = ?
        WHERE Cliente IS NULL AND CodigoCliente = ?
    """, cli, cod)

# TIENDA
for cod, tie in tienda_map.items():
    print("Actualizando Producto:", prod, "para el código:", cod)
    cursor.execute("""
        UPDATE stg.fact_ventas
        SET Tienda = ?
        WHERE Tienda IS NULL AND CodigoTienda = ?
    """, tie, cod)

conn.commit()
cursor.close()
conn.close()

print("✔ Dummy data aplicado sin borrar la tabla.")
 #Ejecutar con python -m etl.scripts.etl_carga_Stg_Fact_Ventas2
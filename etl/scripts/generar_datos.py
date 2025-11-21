from etl.config.db_connection import get_db_connection
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os
from dotenv import load_dotenv
load_dotenv()
get_db_connection()



random.seed(42)
np.random.seed(42)

# Directorio de salida, puede ser configurado vía variable de entorno OUTSIDE_PATH
outdir = os.environ.get('OUTSIDE_PATH')
if outdir is None:
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # sube de /scripts a /etl a raíz
    outdir = os.path.join(base_path, "data/generated-data")
os.makedirs(outdir, exist_ok=True)

# 1) Productos (60)
categorias = ["Electrónica", "Electrodomésticos", "Informática", "Hogar", "Audio", "Video", "Telefonía", "Pequeños Electrodomésticos"]
marcas = ["Samsung", "LG", "Philips", "Sony", "Bosh", "Whirlpool", "Xiaomi", "Intel", "AMD", "Sanyo"]

productos = []
for i in range(1, 61):
    cat = random.choice(categorias)
    marca = random.choice(marcas)
    descripcion = f"{marca} {cat} Modelo {100 + i}"
    if cat in ["Electrónica","Informática","Video","Audio","Telefonía"]:
        precio_costo = round(random.uniform(5000, 120000), 2)
    else:
        precio_costo = round(random.uniform(2000, 60000),2)
    precio_venta = round(precio_costo * random.uniform(1.1, 1.6), 2)
    productos.append({
        "CodigoProducto": i,
        "Descripcion": descripcion,
        "Categoria": cat,
        "Marca": marca,
        "PrecioCosto": precio_costo,
        "PrecioVentaSugerido": precio_venta
    })

df_productos = pd.DataFrame(productos)
productos_csv = os.path.join(outdir, "stg_dim_productos.csv")
df_productos.to_csv(productos_csv, index=False)

# 2) Clientes (300)
provincias = ["Buenos Aires","Córdoba","Santa Fe","Mendoza","Tucumán","Salta","Neuquén","Entre Ríos","Chaco","San Juan"]
localidades = ["Capital","Centro","Norte","Sur","Este","Oeste","Villa María","San Martín","General Roca","Las Flores"]

clientes = []
for i in range(1, 301):
    razon = f"Cliente {i:03d} S.A."
    telefono = f"11{random.randint(20000000,99999999)}"
    mail = f"cliente{i:03d}@empresa.com"
    direccion = f"Calle {random.choice(['Belgrano','San Martin','Mitre','Sarmiento','Rivadavia'])} {random.randint(1,2000)}"
    localidad = random.choice(localidades)
    provincia = random.choice(provincias)
    cp = f"{random.randint(1000,9999)}"
    clientes.append({
        "CodCliente": i,
        "RazonSocial": razon,
        "Telefono": telefono,
        "Mail": mail,
        "Direccion": direccion,
        "Localidad": localidad,
        "Provincia": provincia,
        "CP": cp
    })

df_clientes = pd.DataFrame(clientes)
clientes_csv = os.path.join(outdir, "stg_dim_clientes.csv")
df_clientes.to_csv(clientes_csv, index=False)

# 3) Tiendas (20)
tipos = ["ElectroShop Online","Tienda Central","Outlet","Tienda Premium","Tienda Express","Mayorista"]
tiendas = []
for i in range(1,21):
    desc = f"Tienda {i:02d} - {random.choice(['ElectroShop','SuperTienda','Outlet','Local'])}"
    direccion = f"Avenida {random.choice(['Libertador','Corrientes','9 de Julio','Santa Fe'])} {random.randint(1,3000)}"
    localidad = random.choice(localidades)
    provincia = random.choice(provincias)
    cp = f"{random.randint(1000,9999)}"
    tipo = random.choice(tipos)
    tiendas.append({
        "CodigoTienda": i,
        "Descripcion": desc,
        "Direccion": direccion,
        "Localidad": localidad,
        "Provincia": provincia,
        "CP": cp,
        "TipoTienda": tipo
    })

df_tiendas = pd.DataFrame(tiendas)
tiendas_csv = os.path.join(outdir, "stg_dim_tiendas.csv")
df_tiendas.to_csv(tiendas_csv, index=False)



# 5) Ventas (~50,000) entre 2023-01-01 y 2024-12-31
N_VENTAS = 50000

productos = {
    1: "Televisor LED 55",
    2: "Lavadora 8kg",
    3: "Refrigerador Doble Puerta",
    4: "Microondas 20L",
    5: "Aspiradora Sin Bolsa",
    6: "Licuadora 600W",
    7: "Home Theater 5.1",
    8: "Computadora Portátil 15",
    9: "Tablet 10",
    10: "Smartwatch"
}

clientes = {
    1: "ACME Corp",
    2: "Globex Corporation",
    3: "Initech",
    4: "Umbrella Corp",
    5: "Weyland-Yutani",
    6: "Stark Industries",
    7: "Wayne Enterprises",
    8: "Dunder Mifflin",
    9: "Pied Piper",
    10: "Hooli"
}

tiendas = {
    1: "ElectroShop Online",
    2: "Tienda Central",
    3: "Outlet Norte",
    4: "ElectroShop Sur",
    5: "Tienda Premium",
    6: "ElectroShop Oeste",
    7: "Tienda Express",
    8: "ElectroShop Este",
    9: "Tienda Online Plus",
    10: "ElectroShop California"
}

# Rango de fechas: 2 años (2023 + 2024)

start_date = datetime(2023, 1, 1)
end_date = datetime(2024, 12, 31)
total_days = (end_date - start_date).days

rows = []

for _ in range(N_VENTAS):
    fecha = start_date + timedelta(days=random.randint(0, total_days))

    cod_prod = random.randint(1, 10)
    cod_cli = random.randint(1, 10)
    cod_tienda = random.randint(1, 10)

    cantidad = random.randint(1, 5)

    # precios coherentes con tu ejemplo
    precio_venta = round(random.uniform(8000, 200000), 2)

    rows.append({
        "FechaVenta": fecha.strftime("%Y-%m-%d"),
        "CodigoProducto": cod_prod,
        "Producto": productos[cod_prod],
        "Cantidad": cantidad,
        "PrecioVenta": precio_venta,
        "CodigoCliente": cod_cli,
        "Cliente": clientes[cod_cli],
        "CodigoTienda": cod_tienda,
        "Tienda": tiendas[cod_tienda]
    })

# ------------------------------------------
# Exportar CSV
# ------------------------------------------

df_ventas = pd.DataFrame(rows)
ventas_csv = os.path.join(outdir, "stg_fact_ventas.csv")
df_ventas.to_csv(ventas_csv, index=False)


# 6) Crear scripts SQL (bulk insert + ETL)
load_stg_sql = f"""
-- Script para cargar CSVs en STG (ajustá las rutas si es necesario)

-- Productos
BULK INSERT stg.dim_productos
FROM '{productos_csv.replace("'", "''")}'
WITH (FIRSTROW = 2, FIELDTERMINATOR = ',', ROWTERMINATOR = '\\n', CODEPAGE = '65001');

-- Clientes
BULK INSERT stg.dim_clientes
FROM '{clientes_csv.replace("'", "''")}'
WITH (FIRSTROW = 2, FIELDTERMINATOR = ',', ROWTERMINATOR = '\\n', CODEPAGE = '65001');

-- Tiendas
BULK INSERT stg.dim_tiendas
FROM '{tiendas_csv.replace("'", "''")}'
WITH (FIRSTROW = 2, FIELDTERMINATOR = ',', ROWTERMINATOR = '\\n', CODEPAGE = '65001');

-- Ventas
BULK INSERT stg.fact_ventas
FROM '{ventas_csv.replace("'", "''")}'
WITH (FIRSTROW = 2, FIELDTERMINATOR = ',', ROWTERMINATOR = '\\n', CODEPAGE = '65001');

"""

etl_int_sql = """
/* ETL ejemplo: de STG -> INT */
BEGIN TRAN;

-- (scripts as previously provided by the assistant)
-- Insert categorias, marcas, direcciones, tipos de tienda, clientes, productos, tiendas, precios, ventas.

COMMIT;
"""

etl_script_path = os.path.join(outdir, "etl_stg_to_int.sql")
load_script_path = os.path.join(outdir, "load_stg.sql")

with open(load_script_path, "w", encoding="utf-8") as f:
    f.write(load_stg_sql)

with open(etl_script_path, "w", encoding="utf-8") as f:
    f.write(etl_int_sql)

files_created = {
    "productos_csv": productos_csv,
    "clientes_csv": clientes_csv,
    "tiendas_csv": tiendas_csv,
    "ventas_csv": ventas_csv,
    "load_script": load_script_path,
    "etl_script": etl_script_path
}


print("Archivos generados:")
for k,v in files_created.items():
    print(f"{k}: {v}")


#Ejecutar con python -m etl.scripts.generar_datos
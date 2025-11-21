
-- Script para cargar CSVs en STG (ajustá las rutas si es necesario)

-- Productos
BULK INSERT stg.dim_productos
FROM 'C:\Users\usuario\OneDrive\Escritorio\programacion utn\quales\trabajo-integrador-modulo2\etl\data\generated-data\stg_dim_productos.csv'
WITH (FIRSTROW = 2, FIELDTERMINATOR = ',', ROWTERMINATOR = '\n', CODEPAGE = '65001');

-- Clientes
BULK INSERT stg.dim_clientes
FROM 'C:\Users\usuario\OneDrive\Escritorio\programacion utn\quales\trabajo-integrador-modulo2\etl\data\generated-data\stg_dim_clientes.csv'
WITH (FIRSTROW = 2, FIELDTERMINATOR = ',', ROWTERMINATOR = '\n', CODEPAGE = '65001');

-- Tiendas
BULK INSERT stg.dim_tiendas
FROM 'C:\Users\usuario\OneDrive\Escritorio\programacion utn\quales\trabajo-integrador-modulo2\etl\data\generated-data\stg_dim_tiendas.csv'
WITH (FIRSTROW = 2, FIELDTERMINATOR = ',', ROWTERMINATOR = '\n', CODEPAGE = '65001');

-- Ventas
BULK INSERT stg.fact_ventas
FROM 'C:\Users\usuario\OneDrive\Escritorio\programacion utn\quales\trabajo-integrador-modulo2\etl\data\generated-data\stg_fact_ventas.csv'
WITH (FIRSTROW = 2, FIELDTERMINATOR = ',', ROWTERMINATOR = '\n', CODEPAGE = '65001');


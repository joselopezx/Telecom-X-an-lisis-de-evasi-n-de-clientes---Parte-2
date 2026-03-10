import pandas as pd

df = pd.read_json('Graficos/Desafio/TelecomX_Data.json')
print(df.head())
print(df.info())

df_internet = pd.json_normalize(df['internet'])
df_account = pd.json_normalize(df['account'])
df_customer = pd.json_normalize(df['customer'])
df_phone = pd.json_normalize(df['phone'])
df = pd.concat([
    df.drop(['internet', 'account', 'customer', 'phone'], axis=1), 
    df_internet, 
    df_account, 
    df_customer, 
    df_phone
], axis=1)
df['Charges.Total'] = pd.to_numeric(df['Charges.Total'], errors='coerce')

# 2. Llenar nulos con 0 (es obligatorio para poder pasar a int64)
df['Charges.Total'] = df['Charges.Total'].fillna(0)

# 3. Convertir a int64
df['Charges.Total'] = df['Charges.Total'].astype('int64')

# Crear la nueva columna dividiendo el cargo mensual por 30
df['Cuentas_Diarias'] = df['Charges.Monthly'] / 30

# Redondear a 2 decimales para que sea legible (opcional)
df['Cuentas_Diarias'] = df['Cuentas_Diarias'].round(2)

columnas_numericas = ['tenure', 'Charges.Monthly', 'Charges.Total', 'Cuentas_Diarias']

# Añadimos la mediana explícitamente (que es el percentil 50)


print(f'-----COLUMNAS DEL DATAFRAME----\n{df.columns}')
print(f'-----HEAD DEL DATAFRAME--------\n{df.head()}')
print(f'-----INFO DEL DATAFRAME--------\n{df.info()}')
print(f'---MEDIA, MEDIANA, DESVIACION ESTANDAR--\n{df[columnas_numericas].describe()}')
import pandas as pd
import numpy as np
import os 

# 1. Configurar pastas
caminho_raw = 'data/raw/'
caminho_processed = 'data/processed/'
os.makedirs(caminho_raw, exist_ok=True)
os.makedirs(caminho_processed, exist_ok=True)

print("A carregar os arquivos CSV...")
print("---------------------------------")

# 2. Leitura dos dados (Atletas)
df_atletas = pd.read_csv(f'{caminho_raw}judo_atle.csv')
print(df_atletas.head(10))
df_atletas.info()

print("---------------------------------")
# 3. Leitura dos dados (Lutas)
df_lutas = pd.read_csv(f'{caminho_raw}judo_compt.csv', low_memory=False)
print(df_lutas.head(10))
df_lutas.info()
print("---------------------------------")

print("A transformar os dados de Atletas ...")
# 4. Transformação : Tabela Dimensão (Atletas)
df_atletas['height'] = df_atletas['height'].replace(0.0, np.nan)
df_atletas['height'] = df_atletas.groupby(['weight_category', 'gender'])['height'].transform(lambda x: x.fillna(x.mean()))

df_atletas['first_name'] = df_atletas['first_name'].str.title()
df_atletas['last_name'] = df_atletas['last_name'].str.title()
df_atletas['country'] = df_atletas['country'].str.upper()

# Cálculo do IMC (Índice de Massa Corporal)
df_atletas['imc'] = round(df_atletas['weight'] / (df_atletas['height'] / 100) ** 2, 2)

print(df_atletas.head(10))
print(df_atletas.info())
print("---------------------------------")

print("A transformar os dados de Lutas (Competições) ...")
# 5. Transformação : Tabela Fato (Lutas)
# Garantir que a coluna de data é reconhecida como data válida
df_lutas['date'] = pd.to_datetime(df_lutas['date'], errors='coerce')

print(df_lutas.head(10))
print(df_lutas.info())
print("---------------------------------")

# 5. Carga (Load) : Salvar os dados transformados em arquivos CSV
arquivo_atletas_limpo = f'{caminho_processed}dim_atletas.csv'
arquivo_lutas_limpo = f'{caminho_processed}fato_lutas.csv'

df_atletas.to_csv(arquivo_atletas_limpo, index=False)
df_lutas.to_csv(arquivo_lutas_limpo, index=False)

print(f"ETL concluído com sucesso! Os arquivos transformados foram salvos em '{caminho_processed}'.")
print(f"Arquivo {arquivo_atletas_limpo} salvo com sucesso!")
print(f"Arquivo {arquivo_lutas_limpo} salvo com sucesso!")
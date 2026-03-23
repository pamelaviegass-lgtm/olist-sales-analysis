# ==========================================
# ETL - Extração, Transformação e Carga
# Dataset Olist (E-commerce)
# ==========================================

# Importação da biblioteca principal para manipulação de dados
import pandas as pd

# ==========================================
# EXTRAÇÃO (leitura dos dados brutos)
# ==========================================

# Carrega os datasets principais
orders = pd.read_csv("data/raw/olist_orders_dataset.csv")
order_items = pd.read_csv("data/raw/olist_order_items_dataset.csv")
products = pd.read_csv("data/raw/olist_products_dataset.csv")
customers = pd.read_csv("data/raw/olist_customers_dataset.csv")

# Blocos comentados utilizados para exploração inicial dos dados
# (visualização, tipos de dados e valores nulos)

#print(orders.head())
#print(orders.info())
#print(orders.isnull().sum())

#print(order_items.head())
#print(order_items.info())
#print(order_items.isnull().sum())

#print(products.head())
#print(products.info())
#print(products.isnull().sum())

#print(customers.head())
#print(customers.info())
#print(customers.isnull().sum())

# ==========================================
# TRANSFORMAÇÃO
# ==========================================

# Remove registros com valores nulos em colunas importantes de dimensão do produto
products = products.dropna(
    subset=["product_weight_g", "product_length_cm", "product_height_cm", "product_width_cm"]
)

# Verificação de nulos após limpeza
#print(products.isnull().sum())

# Lista de colunas de datas para conversão
cols = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

# Converte colunas de data para formato datetime
# errors="coerce" transforma valores inválidos em NaT
for col in cols:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

# Verificação dos tipos de dados após conversão
#print(orders.dtypes)

# ==========================================
# INTEGRAÇÃO DOS DADOS (JOINs)
# ==========================================

# Junta os datasets em um único DataFrame
df = orders.merge(order_items, on="order_id", how="left")
df = df.merge(products, on="product_id", how="left")
df = df.merge(customers, on="customer_id", how="left")

# ==========================================
# CRIAÇÃO DE VARIÁVEIS
# ==========================================

# Cria variável de receita (preço do produto + frete)
df["revenue"] = df["price"] + df["freight_value"]

# Receita total por cliente (não utilizada diretamente depois, mas útil para análise)
customer_revenue = df.groupby("customer_unique_id")["revenue"].sum()

# ==========================================
# ANÁLISE TEMPORAL
# ==========================================

# Cria coluna de mês (período mensal)
df["month"] = df["order_purchase_timestamp"].dt.to_period("M")

# Calcula vendas totais por mês
vendas_por_mes = (
    df.groupby("month")["revenue"]
    .sum()
    .reset_index()
    .sort_values("month")
)

# Exibe resultado
print(vendas_por_mes)

# ==========================================
# ANÁLISE POR CATEGORIA
# ==========================================

# Soma da receita por categoria de produto
vendas_por_categoria = (
    df.groupby("product_category_name")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

#print(vendas_por_categoria)

# Calcula percentual de participação de cada categoria
total = vendas_por_categoria["revenue"].sum()
vendas_por_categoria["percentual"] = (
    vendas_por_categoria["revenue"] / total * 100
    ).round(2)

# Exibe top 10 categorias
print(vendas_por_categoria.head(10))

# ==========================================
# ANÁLISE POR ESTADO
# ==========================================

# Soma da receita por estado do cliente
vendas_por_estado = ( 
    df.groupby("customer_state")["revenue"] 
    .sum() 
    .reset_index() 
    .sort_values("revenue", ascending=False) 
    ) 

#print(vendas_por_estado) 

# Calcula percentual de participação por estado
total_estado = vendas_por_estado["revenue"].sum() 
vendas_por_estado["percentual_estado"] = ( 
    vendas_por_estado["revenue"] / total_estado * 100 
    ).round(2) 

# Exibe top 10 estados
print(vendas_por_estado.head(10))

# ==========================================
# ANÁLISE DE CLIENTES
# ==========================================

# Identifica os clientes com maior receita gerada
top_clientes = (
    df.groupby("customer_unique_id")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

#print(top_clientes)

# Calcula percentual de contribuição por cliente
total_clientes = top_clientes["revenue"].sum()
top_clientes["percentual_clientes"] = (
    top_clientes["revenue"] / total_clientes * 100
).round(2)

# Exibe top 10 clientes
print(top_clientes.head(10))

# ==========================================
# ANÁLISE DE TEMPO DE ENTREGA
# ==========================================

# Calcula o tempo de entrega em dias
df["tempo_entrega"] = (
    df["order_delivered_customer_date"] - df["order_purchase_timestamp"]
).dt.days

# Remove registros com valores nulos nessa métrica
df_limpo = df.dropna(subset=["tempo_entrega"])

# Exibe exemplos
print(df_limpo["tempo_entrega"].head(10))

# Calcula tempo médio de entrega
media_tempo = df_limpo["tempo_entrega"].mean()
print(media_tempo)

# ==========================================
# CARGA (salvamento dos dados tratados)
# ==========================================

# Salva dataset final tratado para uso no dashboard
df_limpo.to_csv("data/processed/clean_dataset.csv", index=False)
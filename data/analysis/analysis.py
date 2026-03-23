import pandas as pd

# carregar dados já tratados
df = pd.read_csv("data/processed/clean_dataset.csv")

# =========================
# 📊 VENDAS POR MÊS
# =========================
df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])

df["month"] = df["order_purchase_timestamp"].dt.to_period("M")

vendas_por_mes = (
    df.groupby("month")["revenue"]
    .sum()
    .reset_index()
    .sort_values("month")
)

print("\nVendas por mês:")
print(vendas_por_mes)


# =========================
#  VENDAS POR CATEGORIA
# =========================
vendas_por_categoria = (
    df.groupby("product_category_name")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

total = vendas_por_categoria["revenue"].sum()

vendas_por_categoria["percentual"] = (
    vendas_por_categoria["revenue"] / total * 100
).round(2)

print("\nTop 10 categorias:")
print(vendas_por_categoria.head(10))


# =========================
#  VENDAS POR ESTADO
# =========================
vendas_por_estado = (
    df.groupby("customer_state")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

total_estado = vendas_por_estado["revenue"].sum()

vendas_por_estado["percentual_estado"] = (
    vendas_por_estado["revenue"] / total_estado * 100
).round(2)

print("\nTop 10 estados:")
print(vendas_por_estado.head(10))


# =========================
#  TOP CLIENTES
# =========================
top_clientes = (
    df.groupby("customer_unique_id")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

total_clientes = top_clientes["revenue"].sum()

top_clientes["percentual_clientes"] = (
    top_clientes["revenue"] / total_clientes * 100
).round(2)

print("\nTop 10 clientes:")
print(top_clientes.head(10))


# =========================
#  TEMPO DE ENTREGA
# =========================
df["order_delivered_customer_date"] = pd.to_datetime(df["order_delivered_customer_date"])

df["tempo_entrega"] = (
    df["order_delivered_customer_date"] - df["order_purchase_timestamp"]
).dt.days

df_limpo = df.dropna(subset=["tempo_entrega"])

media_tempo = df_limpo["tempo_entrega"].mean()

print("\nTempo médio de entrega:")
print(media_tempo)
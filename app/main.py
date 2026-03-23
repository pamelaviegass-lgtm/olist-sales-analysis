# ===================== IMPORTAÇÕES =====================

import streamlit as st              # cria o dashboard web
import pandas as pd                # manipulação de dados
import plotly.express as px        # criação dos gráficos


# ===================== TÍTULO DO DASHBOARD =====================

# Título principal centralizado (usando HTML)
st.markdown(
    "<h1 style='text-align: center;'>Análise de vendas Olist</h1>",
    unsafe_allow_html=True
)

# Subtítulo explicando o objetivo do dashboard
st.markdown(
    "<p style='text-align: center;'>Dashboard interativo com dados de e-commerce</p>",
    unsafe_allow_html=True
)


# ===================== CARREGAMENTO DOS DADOS =====================

# Lê o dataset já tratado (ETL pronto)
clean_dataset = pd.read_csv("data/processed/clean_dataset.csv")

# Linhas usadas para debug (ver dados e colunas)
#st.write(clean_dataset.head(10))
#st.write(clean_dataset.columns)


# ===================== SIDEBAR (FILTROS) =====================

# Título da barra lateral
st.sidebar.header("🔎 Filtros")

# Filtro de estados (permite selecionar vários)
estados = st.sidebar.multiselect(
    "Estado",
    options=clean_dataset["customer_state"].unique(),
    placeholder="Selecione os estados"
)

# Filtro de categorias
categorias = st.sidebar.multiselect(
    "Categoria",
    options=clean_dataset["product_category_name"].unique(),
    placeholder="Selecione as categorias"
)


# ===================== TRATAMENTO DE DATA =====================

# Converte a coluna para datetime (necessário para filtrar por data)
clean_dataset["order_purchase_timestamp"] = pd.to_datetime(
    clean_dataset["order_purchase_timestamp"]
)

# Define limites mínimo e máximo do dataset
data_min = clean_dataset["order_purchase_timestamp"].min().date()
data_max = clean_dataset["order_purchase_timestamp"].max().date()

# Filtro de período (intervalo de datas)
data_range = st.sidebar.date_input(
    "Período",
    value=(data_min, data_max),
    min_value=data_min,
    max_value=data_max
)


# ===================== FILTRAGEM DOS DADOS =====================

# Cria cópia do dataset original
df_filtrado = clean_dataset.copy()

# Aplica filtro de estado (se houver seleção)
if estados:
    df_filtrado = df_filtrado[df_filtrado["customer_state"].isin(estados)]

# Aplica filtro de categoria
if categorias:
    df_filtrado = df_filtrado[df_filtrado["product_category_name"].isin(categorias)]

# Aplica filtro de data (intervalo)
if len(data_range) == 2:
    df_filtrado = df_filtrado[
        (df_filtrado["order_purchase_timestamp"] >= pd.to_datetime(data_range[0])) &
        (df_filtrado["order_purchase_timestamp"] <= pd.to_datetime(data_range[1]))
    ]


# ===================== KPIs (INDICADORES PRINCIPAIS) =====================

# Receita total
receita_total = round(df_filtrado["revenue"].sum(), 2)

# Número de clientes únicos
total_clientes = df_filtrado["customer_unique_id"].nunique()

# Ticket médio (com proteção contra divisão por zero)
ticket_medio = round(receita_total / total_clientes, 2) if total_clientes > 0 else 0

# Tempo médio de entrega
media_tempo = round(df_filtrado["tempo_entrega"].mean(), 2)

# Formatação da receita no padrão brasileiro
receita_formatada = f"R$ {receita_total:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ===================== EXIBIÇÃO DOS KPIs =====================

# Cria duas colunas (linha de cima)
col1, col2 = st.columns(2)

# KPI Receita (com card estilizado)
with col1:
   st.markdown(
    f"""
    <div style='
        background-color: #111827;
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.4);
    '>
        <p style='color: #9CA3AF;'>Receita total (R$ - estimado)</p>
        <h2 style='color: #3A86FF;'>{receita_formatada}</h2>
    </div>
    """,
    unsafe_allow_html=True
)

# KPI Total de clientes (também em card)
with col2:
    st.markdown(
    f"""
    <div style='
        background-color: #111827;
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.4);
    '>
        <p style='color: #9CA3AF;'>Total de clientes</p>
        <h2 style='color: #3A86FF;'>{total_clientes}</h2>
    </div>
    """,
    unsafe_allow_html=True
)

# Espaçamento entre linhas de KPIs
st.markdown("<br>", unsafe_allow_html=True)

# Segunda linha de KPIs (sem destaque em card)
col3, col4 = st.columns(2)

# Ticket médio
with col3:
    st.markdown(
        f"""
        <div style='text-align: center;'>
            <p>Ticket médio</p>
            <h2>{ticket_medio}</h2>
        </div>
        """,
        unsafe_allow_html=True
    )

# Tempo médio
with col4:
    st.markdown(
        f"""
        <div style='text-align: center;'>
            <p>Tempo médio (dias)</p>
            <h2>{media_tempo}</h2>
        </div>
        """,
        unsafe_allow_html=True
    )


# ===================== GRÁFICO: VENDAS POR MÊS =====================

# Linha separadora visual
st.markdown("---")

# Título
st.markdown(
    "<h3 style='text-align: center;'>Análise de Vendas por Mês</h3>",
    unsafe_allow_html=True
)

# Garante que mês é string (para eixo categórico)
df_filtrado["month"] = df_filtrado["month"].astype(str)

# Agrupamento por mês
vendas_por_mes = (
    df_filtrado.groupby("month")["revenue"]
    .sum()
    .reset_index()
    .sort_values("month")
)

# Gráfico de barras
fig = px.bar(
    data_frame=vendas_por_mes,
    x="month",
    y="revenue",
    color_discrete_sequence=["#5DADE2"]
)

# Exibição
st.plotly_chart(fig)


# ===================== GRÁFICO: CATEGORIAS =====================

# Agrupamento por categoria
vendas_por_categoria = (
    df_filtrado.groupby("product_category_name")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

# Top 10 categorias
top_categorias = vendas_por_categoria.head(10)

# Gráfico horizontal
fig_cat = px.bar(
    data_frame=top_categorias,
    x="revenue",
    y="product_category_name",
    orientation="h",
    height=500,
    color_discrete_sequence=["#3A86FF"]
)

# Ajuste de margem
fig_cat.update_layout(
    margin=dict(l=150, r=20, t=40, b=40)
)


# ===================== GRÁFICO: ESTADOS =====================

# Agrupamento por estado
vendas_por_estado = (
    df_filtrado.groupby("customer_state")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

# Top 10 estados
top_estados = vendas_por_estado.head(10)

# Gráfico
fig_estado = px.bar(
    data_frame=top_estados,
    x="customer_state",
    y="revenue",
    height=500,
    color_discrete_sequence=["#3A86FF"]
)


# ===================== EXIBIÇÃO LADO A LADO =====================

st.markdown("---")

col1, col2 = st.columns(2)

# Categorias
with col1:
    st.markdown(
    "<h3 style='text-align: center;'>Top 10 Categorias por Receita</h3>",
    unsafe_allow_html=True
)
    st.plotly_chart(fig_cat, use_container_width=True)

# Estados
with col2:
    st.markdown(
    "<h3 style='text-align: center;'>Top 10 Estados por Receita</h3>",
    unsafe_allow_html=True
)
    st.plotly_chart(fig_estado, use_container_width=True)


# ===================== GRÁFICO: FAIXA DE CLIENTES =====================

st.markdown("---")

# Receita por cliente
receita_por_cliente = (
    df_filtrado.groupby("customer_unique_id")["revenue"]
    .sum()
    .reset_index()
)

# Criação de faixas (quartis)
receita_por_cliente["faixa"] = pd.qcut(
    receita_por_cliente["revenue"],
    q=4,
    labels=["Baixo", "Médio", "Alto", "Muito Alto"]
)

# Soma por faixa
distribuicao = (
    receita_por_cliente.groupby("faixa", observed=False)["revenue"]
    .sum()
    .reset_index()
)

# Gráfico (destaque em roxo)
fig_dist = px.bar(
    data_frame=distribuicao,
    x="faixa",
    y="revenue",
    color_discrete_sequence=["#9B5DE5"]
)

# Título
st.markdown(
    "<h3 style='text-align: center;'>Distribuição de Receita por Faixa de Clientes</h3>",
    unsafe_allow_html=True
)

# Exibição
st.plotly_chart(fig_dist)













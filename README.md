# 📊 Análise de Vendas - Olist

## 📌 Sobre o projeto

Este projeto tem como objetivo analisar dados de um e-commerce brasileiro (Olist), utilizando Python para construção de um pipeline de dados (ETL) e desenvolvimento de um dashboard interativo.

Os dados brutos são tratados, transformados e organizados para gerar insights relevantes sobre vendas, clientes e desempenho comercial.

---

## 🎯 Objetivos do projeto

* Realizar limpeza e transformação de dados (ETL)
* Integrar múltiplos datasets
* Criar métricas de negócio (ex: receita, tempo de entrega)
* Desenvolver um dashboard interativo
* Facilitar a análise de vendas por diferentes dimensões

---

## 🛠️ Tecnologias utilizadas

* Python
* Pandas
* Plotly
* Streamlit

---

## ⚙️ Pipeline de dados (ETL)

O projeto segue as etapas clássicas de ETL:

**Extração:**

* Leitura de múltiplos arquivos CSV (orders, products, customers, order_items)

**Transformação:**

* Tratamento de valores nulos
* Conversão de colunas de data
* Criação de variáveis (ex: receita, tempo de entrega)
* Agrupamentos e agregações

**Carga:**

* Geração de dataset limpo para análise
* Salvamento em `data/processed/clean_dataset.csv`

---

## 📊 Análises realizadas

* Receita total por mês
* Receita por categoria de produto
* Receita por estado
* Top clientes por faturamento
* Tempo médio de entrega

---

## 📈 Dashboard interativo

O dashboard foi desenvolvido com Streamlit e permite:

* Filtrar por estado
* Filtrar por categoria
* Filtrar por período de tempo
* Visualizar KPIs de receita
* Analisar vendas de forma dinâmica

---

## ▶️ Como executar o projeto

1. Clone o repositório:

```bash
git clone https://github.com/pamelaviegass-lgtm/olist-sales-analysis.git
```

2. Acesse a pasta do projeto:

```bash
cd olist-sales-analysis
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Execute o dashboard:

```bash
streamlit run app/app.py
```

---

## 📁 Estrutura do projeto

```bash
olist-sales-analysis/
│
├── app/                # Aplicação Streamlit (dashboard)
├── data/
│   ├── analysis/       # Análises exploratórias e insights
│   ├── processed/      # Dados tratados
│   └── raw/            # Dados brutos
├── scripts/            # Pipeline ETL
└── README.md
```

---

## 🚀 Possíveis melhorias

* Deploy do dashboard em nuvem (Streamlit Cloud)
* Criação de modelo de previsão de vendas
* Integração com banco de dados
* Otimização do pipeline de dados

---

## 👩‍💻 Autora

Pâmela Viégas  
Estudante de Engenharia da Computação  
Interesse em Data Science, Machine Learning e BI  

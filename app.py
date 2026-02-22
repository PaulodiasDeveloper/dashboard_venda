import streamlit as st
import plotly.express as px
from dataset import df
from utils import format_number
from graficos import grafico_map_estado, grafico_rec_mensal, grafico_rec_estado, grafico_rec_categoria,grafico_rec_vendedores, grafico_vendas_vendedores


st.set_page_config(page_title="Dashboard de Vendas", page_icon=":bar_chart:", layout="wide")
st.title("Dashboard de Vendas 🛒")

st.sidebar.title("Filtro de Vendedores")

filtro_vendedores = st.sidebar.multiselect(
    "Selecione os vendedores:",
    options=df['Vendedor'].unique()
)

if filtro_vendedores:
    df = df[df['Vendedor'].isin(filtro_vendedores)]


fitro_estados = st.sidebar.multiselect(
    "Selecione os estados:",
    options=df['Local da compra'].unique()
)

if fitro_estados:
    df = df[df['Local da compra'].isin(fitro_estados)]





aba1, aba2, aba3 = st.tabs(["Dataset", "Receita", "Vendedores"])
with aba1:
    st.header("Dataset de Vendas")
    st.dataframe(df)

with aba2:
    coluna1, coluna2 = st.columns(2)
    with coluna1:
        st.metric('Receita Total', format_number(df['Preço'].sum(), 'R$'))
        st.plotly_chart(grafico_map_estado, use_container_width=True)
        st.plotly_chart(grafico_rec_estado, use_container_width=True)
    with coluna2:
        st.metric('Quantidade de Vendas', format_number(df.shape[0]))
        st.plotly_chart(grafico_rec_mensal, use_container_width=True)
        st.plotly_chart(grafico_rec_categoria, use_container_width=True)
with aba3:
    coluna1, coluna2 = st.columns(2)
    with coluna1:
        st.plotly_chart(grafico_rec_vendedores)
    with coluna2:
        st.plotly_chart(grafico_vendas_vendedores)
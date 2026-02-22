import streamlit as st
from dataset import df
from utils import convert_df, mensagem_sucesso

st.title("Dataset de Vendas")
with st.expander("Colunas"):
    colunas = st.multiselect(
    "Selecione as colunas para exibir:",
    list(df.columns),
    list(df.columns)
    )
st.sidebar.title("Filtro da Tabela")
with st.sidebar.expander("Categoria do Produto"):
    categorias = st.multiselect(
    "Selecione as categorias: ",
    options=df['Categoria do Produto'].unique(),
    default=df['Categoria do Produto'].unique()
    )
with st.sidebar.expander('Preço do Produto'):
    preco = st.slider(
    "Selecione a faixa de preço:",
    0, 5000,
    (0, 5000)
    )
with st.sidebar.expander('Data da Compra'):
    data_compra = st.date_input(
    "Selecione o período de compra:",
    value=(df['Data da Compra'].min(), 
           df['Data da Compra'].max())
    )

query = '''
`Categoria do Produto` in @categorias and \
@preco[0] <= Preço <= @preco[1] and \
@data_compra[0] <= `Data da Compra` <= @data_compra[1]
'''

filtro_dados = df.query(query)
filtro_dados = filtro_dados[colunas]

st.dataframe(filtro_dados)

st.markdown(f'A tabela possui: :blue[{filtro_dados.shape[0]}] linha e :blue[{filtro_dados.shape[1]}] colunas')

st.markdown('Escreva o nome do arquivo para download:')

coluna1, coluna2 = st.columns(2)
with coluna1:
    nome_arquivo = st.text_input(
        '',
        label_visibility='collapsed',
    )
    nome_arquivo += '.csv'
with coluna2:
    st.download_button(
        'Baixar CSV',
        data=convert_df(filtro_dados),
        file_name=nome_arquivo,
        mime='text/csv',
        on_click=mensagem_sucesso,
    )
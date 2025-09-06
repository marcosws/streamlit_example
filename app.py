import streamlit as st
import pandas as pd
import numpy as np

# Set page title
st.title('Meu Aplicativo Streamlit')

# Add a header
st.header('Demonstração de Funcionalidades')

# Add text
st.write('Bem-vindo ao exemplo de aplicativo Streamlit!')

# Create sidebar
st.sidebar.header('Configurações')
nome = st.sidebar.text_input('Digite seu nome:')
idade = st.sidebar.slider('Selecione sua idade:', 0, 100, 25)

# Display input values
if nome:
    st.write(f'Olá, {nome}!')
st.write(f'Idade selecionada: {idade} anos')

# Create a DataFrame with sample data
data = pd.DataFrame({
    'Data': pd.date_range('2025-01-01', periods=10),
    'Valores': np.random.randn(10).cumsum()
})

# Display chart
st.subheader('Gráfico de Exemplo')
st.line_chart(data.set_index('Data'))

# Display data table
st.subheader('Tabela de Dados')
st.dataframe(data)

# Add interactive widgets
if st.button('Gerar Números Aleatórios'):
    numeros = np.random.randint(1, 100, 5)
    st.write('Números aleatórios gerados:', numeros)

# Add selectbox
opcao = st.selectbox(
    'Escolha uma opção:',
    ['Opção 1', 'Opção 2', 'Opção 3']
)
st.write('Você selecionou:', opcao)

# Add checkbox
if st.checkbox('Mostrar mais informações'):
    st.info('Esta é uma informação adicional que aparece quando a caixa é marcada!')

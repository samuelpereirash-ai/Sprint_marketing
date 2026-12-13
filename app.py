# Importar as bibliotecas
import pandas as pd
import plotly.express as px
import streamlit as st

# Configurar a página
st.set_page_config(
    page_title='Marketing Performance Dashboard',
    page_icon='📊',
    layout='wide'
)

# Carregar a base de dados
df = pd.read_csv('marketing-campaigns.csv')
# Criar menu lateral de filtros
st.sidebar.header('Filtros de campanhas')

# Identificar os canais disponíveis
channels = sorted(df['channel'].unique())

# Criar filtro de seleção
selected_channels = st.sidebar.multiselect(
    'Selecione os canais de marketing',
    options=channels,
    default=channels
)

# Filtrar os dados
df = df[df['channel'].isin(selected_channels)]

# Verificar se existem campanhas selecionadas
if df.empty:
    st.warning('Selecione pelo menos um canal de marketing.')
    st.stop()
# Cabeçalho do aplicativo
st.title('📊 Marketing Performance Dashboard')

st.header('Análise de campanhas de marketing digital')

st.write(
    'Painel interativo para análise de investimentos, '
    'receitas e desempenho das campanhas de marketing.'
)

# Calcular os indicadores
total_investment = df['spend'].sum()
total_revenue = df['revenue'].sum()
total_clicks = df['clicks'].sum()
total_conversions = df['conversions'].sum()

# Calcular o ROAS geral
roas = (
    total_revenue / total_investment
    if total_investment > 0 else 0
)

# Calcular a taxa de conversão
conversion_rate = (
    total_conversions / total_clicks * 100
    if total_clicks > 0 else 0
)

# Indicadores de desempenho
st.subheader('Indicadores de desempenho - KPIs')

# Criar quatro colunas
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    'Investimento total',
    f'US$ {total_investment:,.2f}'
)

col2.metric(
    'Receita total',
    f'US$ {total_revenue:,.2f}'
)

col3.metric(
    'ROAS geral',
    f'{roas:.2f}x'
)

col4.metric(
    'Taxa de conversão',
    f'{conversion_rate:.2f}%'
)

# Linha divisória
st.divider()
# Seção de gráficos interativos
st.subheader('Análise visual das campanhas')


# Criar checkbox para exibir o histograma
show_histogram = st.checkbox(
    'Exibir histograma de investimentos',
    value=True
)

# Criar histograma
if show_histogram:
    fig_hist = px.histogram(
        df,
        x='spend',
        nbins=30,
        title='Distribuição dos investimentos',
        labels={'spend': 'Investimento (US$)'},
        color_discrete_sequence=['#2563EB']
    )

    st.plotly_chart(fig_hist, width='stretch')

    # Criar checkbox para exibir o gráfico de dispersão
show_scatter = st.checkbox(
    'Exibir gráfico de dispersão',
    value=True
)

# Criar gráfico de dispersão
if show_scatter:
    fig_scatter = px.scatter(
        df,
        x='spend',
        y='revenue',
        color='channel',
        hover_name='campaign_name',
        title='Relação entre investimento e receita',
        labels={
            'spend': 'Investimento (US$)',
            'revenue': 'Receita (US$)',
            'channel': 'Canal de marketing'
        }
    )

    st.plotly_chart(fig_scatter, width='stretch')

    # Criar checkbox para exibir o gráfico de ROAS
show_roas = st.checkbox(
    'Exibir ROAS por canal',
    value=True
)

# Criar gráfico comparativo de ROAS
if show_roas:

    # Agrupar investimento e receita por canal
    roas_channel = df.groupby('channel', as_index=False).agg(
        spend=('spend', 'sum'),
        revenue=('revenue', 'sum')
    )

    # Calcular o ROAS de cada canal
    roas_channel['roas'] = (
        roas_channel['revenue'] /
        roas_channel['spend'].replace(0, float('nan'))
    )

    # Ordenar do maior para o menor ROAS
    roas_channel = roas_channel.sort_values(
        'roas', ascending=False
    )

    # Criar gráfico de barras
    fig_roas = px.bar(
        roas_channel,
        x='channel',
        y='roas',
        color='channel',
        text_auto='.2f',
        title='Retorno sobre investimento por canal (ROAS)',
        labels={
            'channel': 'Canal de marketing',
            'roas': 'ROAS'
        }
    )

    # Exibir o gráfico
    st.plotly_chart(fig_roas, width='stretch')

# Exibir a base de dados
st.subheader('Base de dados das campanhas')

st.dataframe(df)

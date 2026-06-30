import pandas as pd
from dash import Dash, dcc, html
import plotly.express as px

# ==========================
# Carregar os dados
# ==========================
df = pd.read_csv('ecommerce_estatistica.csv')

# ==========================
# Criar os gráficos
# ==========================

# 1. Histograma
fig_hist = px.histogram(
    df,
    x='Preço',
    nbins=30,
    title='Distribuição de Preços dos Produtos'
)

# 2. Dispersão
fig_scatter = px.scatter(
    df,
    x='Preço',
    y='N_Avaliações',
    title='Preço x Número de Avaliações'
)

# 3. Heatmap
corr = df[['Nota',
           'N_Avaliações',
           'Desconto',
           'Preço',
           'Qtd_Vendidos_Cod']].corr()

fig_heatmap = px.imshow(
    corr,
    text_auto=".2f",
    color_continuous_scale='RdBu_r',
    title='Mapa de Correlação'
)

# 4. Barras
top_marcas = (
    df['Marca']
    .value_counts()
    .head(5)
    .reset_index()
)

top_marcas.columns = ['Marca', 'Quantidade']

fig_bar = px.bar(
    top_marcas,
    x='Quantidade',
    y='Marca',
    orientation='h',
    title='Top 5 Marcas'
)

# 5. Pizza
genero = (
    df['Gênero']
    .value_counts()
    .head(4)
    .reset_index()
)

genero.columns = ['Gênero', 'Quantidade']

fig_pie = px.pie(
    genero,
    names='Gênero',
    values='Quantidade',
    title='Distribuição por Gênero'
)

# 6. Densidade
fig_density = px.density_contour(
    df,
    x='Nota',
    title='Densidade das Notas'
)

# 7. Regressão
fig_reg = px.scatter(
    df,
    x='Desconto',
    y='Nota',
    trendline='ols',
    title='Desconto x Nota'
)

# ==========================
# Aplicação Dash
# ==========================

app = Dash(__name__)

app.layout = html.Div([

    html.H1(
        "Dashboard - Análise Estatística E-commerce",
        style={
            'textAlign': 'center'
        }
    ),

    dcc.Graph(figure=fig_hist),

    dcc.Graph(figure=fig_scatter),

    dcc.Graph(figure=fig_heatmap),

    dcc.Graph(figure=fig_bar),

    dcc.Graph(figure=fig_pie),

    dcc.Graph(figure=fig_density),

    dcc.Graph(figure=fig_reg)

])

if __name__ == '__main__':
    app.run(debug=True)
import plotly.express as px
from dash import Dash, dcc, html

app = Dash(__name__)

# Cargar datos gapminder
datos = px.data.gapminder()

# Filtrar el año 2007
datos_2007 = datos[datos["year"] == 2007]

# --- Gráfico de Torta ---
figura_pie = px.pie(
    datos_2007,
    names="continent",
    values="pop",
    title="Distribución de población por continente (2007)"
)

# --- Gráfico de Barras ---
# Calcular promedio de esperanza de vida por continente
promedio_vida = datos_2007.groupby("continent", as_index=False)["lifeExp"].mean()

figura_bar = px.bar(
    promedio_vida,
    x="continent",
    y="lifeExp",
    color="continent",
    title="Promedio de esperanza de vida por continente (2007)"
)

# --- Layout ---
app.layout = html.Div([
    html.H1("Aplicación usando Dash y Gapminder", style={"textAlign": "center"}),

    html.Div([
        html.H3("Gráfico de Torta"),
        dcc.Graph(figure=figura_pie)
    ], style={"width": "48%", "display": "inline-block"}),

    html.Div([
        html.H3("Gráfico de Barras"),
        dcc.Graph(figure=figura_bar)
    ], style={"width": "48%", "display": "inline-block", "float": "right"})
])

# --- Ejecutar ---
if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)

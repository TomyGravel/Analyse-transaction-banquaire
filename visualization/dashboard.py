
# dashboard.py
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px
import sqlite3
import pandas as pd
from pathlib import Path
import time

# Chemin vers la base de données
# Base de données située dans le dossier storage à la racine du projet
DB_PATH = Path(__file__).resolve().parent.parent / "storage/transactions.db"

# Initialisation de l'application Dash
app = dash.Dash(__name__)

# Mise en page du dashboard
app.layout = html.Div([
    html.H1("Tableau de bord de détection de fraudes en temps réel"),
    dcc.Graph(id='fraud-count-graph'),
    dcc.Interval(
        id='interval-component',
        interval=5*1000,  # Met à jour toutes les 5 secondes
        n_intervals=0
    )
])

# Fonction pour récupérer le nombre de fraudes depuis la base de données
def get_fraud_count():
    with sqlite3.connect(DB_PATH) as conn:
        df = pd.read_sql_query("SELECT COUNT(*) as count FROM frauds", conn)
    return df['count'].iloc[0]

# Callback pour mettre à jour le graphique
@app.callback(
    Output('fraud-count-graph', 'figure'),
    [Input('interval-component', 'n_intervals')]
)
def update_graph(n):
    fraud_count = get_fraud_count()
    df = pd.DataFrame({'Type': ['Fraudes détectées'], 'Nombre': [fraud_count]})
    fig = px.bar(df, x='Type', y='Nombre', title=f'Nombre total de fraudes détectées : {fraud_count}')
    return fig

# Lancer l'application
if __name__ == '__main__':
    app.run(debug=True, port=8050)
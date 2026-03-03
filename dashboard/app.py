# dashboard/app.py

import dash
from dash import dcc, html, Input, Output, callback
import dash_bootstrap_components as dbc
import plotly.graph_objs as go
import plotly.express as px
import pandas as pd
from datetime import datetime, timedelta
import sys
import os

# Agregar el directorio padre al path para importaciones
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.db_manager import DatabaseManager
from data_collection.etf_list import COMPLETE_ETF_LIST

# Initialize
db_manager = DatabaseManager()
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
app.title = "ETF Dynamic Ranking - Patricio Alvial"

current_year = datetime.now().year

def get_total_etfs():
    """Get total number of ETFs"""
    return len(COMPLETE_ETF_LIST)

# Layout
app.layout = dbc.Container([
    # Header
    dbc.Row([
        dbc.Col([
            html.H1("📊 ETF DYNAMIC RANKING SYSTEM", 
                   className="text-center text-primary mt-4"),
            html.H4("Los mejores ETFs seleccionados automáticamente por métricas de rendimiento",
                   className="text-center text-muted mb-4"),
            html.Hr()
        ])
    ]),
    
    # Last update info
    dbc.Row([
        dbc.Col([
            dbc.Alert([
                html.I(className="fas fa-sync-alt me-2"),
                f"Última actualización: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
                html.Br(),
                html.Small("Los rankings se actualizan automáticamente cada día")
            ], color="info", className="text-center")
        ], width=12)
    ]),
    
    # Top ETFs Table
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardHeader([
                    html.H3("🏆 TOP 20 ETFs DEL MOMENTO", 
                           className="text-center mb-0")
                ]),
                dbc.CardBody([
                    html.Div(id='top-etfs-table')
                ])
            ], className="mb-4 shadow")
        ], width=12)
    ]),
    
    # Performance Charts
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardHeader([
                    html.H4("📈 Comparación de Rendimiento", className="mb-0")
                ]),
                dbc.CardBody([
                    dcc.Dropdown(
                        id='etf-selector',
                        multi=True,
                        placeholder="Selecciona ETFs para comparar...",
                        className="mb-3"
                    ),
                    dcc.Graph(id='performance-chart')
                ])
            ], className="mb-4 shadow")
        ], width=8),
        
        dbc.Col([
            dbc.Card([
                dbc.CardHeader([
                    html.H4("📊 Distribución de Puntajes", className="mb-0")
                ]),
                dbc.CardBody([
                    dcc.Graph(id='score-distribution')
                ])
            ], className="mb-4 shadow")
        ], width=4)
    ]),
    
    # Category Distribution
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardHeader([
                    html.H4("📂 Distribución por Categoría", className="mb-0")
                ]),
                dbc.CardBody([
                    dcc.Graph(id='category-chart')
                ])
            ], className="mb-4 shadow")
        ], width=6),
        
        dbc.Col([
            dbc.Card([
                dbc.CardHeader([
                    html.H4("🏢 Distribución por Proveedor", className="mb-0")
                ]),
                dbc.CardBody([
                    dcc.Graph(id='provider-chart')
                ])
            ], className="mb-4 shadow")
        ], width=6)
    ]),
    
    # Metrics Overview
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardHeader([
                    html.H4("📊 Métricas Clave", className="mb-0")
                ]),
                dbc.CardBody([
                    html.Div(id='metrics-cards')
                ])
            ], className="mb-4 shadow")
        ], width=12)
    ]),
    
    # FOOTER
    dbc.Row([
        dbc.Col([
            html.Hr(),
            html.Footer([
                html.P([
                    "Por: ",
                    html.Strong("Patricio Alvial"),
                    f" © {current_year} - Todos los derechos reservados"
                ], className="text-center"),
                html.P([
                    html.Small("Sistema de Ranking Dinámico de ETFs | "),
                    html.Small(f"Total ETFs monitoreados: {get_total_etfs()}")
                ], className="text-center text-muted"),
                html.P([
                    html.Small("Los rankings se actualizan automáticamente basados en: "),
                    html.Small("Liquidez (35%), Costo (40%), Tracking Error (25%)")
                ], className="text-center text-muted")
            ])
        ], width=12)
    ], className="mt-4")
    
], fluid=True)

# Callbacks
@callback(
    [Output('top-etfs-table', 'children'),
     Output('etf-selector', 'options'),
     Output('category-chart', 'figure'),
     Output('provider-chart', 'figure')],
    [Input('top-etfs-table', 'id')]
)
def update_dashboard(_):
    # Get top ETFs
    df = db_manager.get_top_etfs(limit=20)
    
    if df.empty:
        return html.Div("No hay datos disponibles. Ejecuta primero la actualización de rankings.", 
                       className="alert alert-warning"), [], {}, {}
    
    # Create table
    table = dbc.Table([
        html.Thead([
            html.Tr([
                html.Th("Rank"),
                html.Th("Símbolo"),
                html.Th("Nombre"),
                html.Th("Proveedor"),
                html.Th("Categoría"),
                html.Th("Gastos"),
                html.Th("AUM (B)"),
                html.Th("Puntaje")
            ])
        ]),
        html.Tbody([
            html.Tr([
                html.Td(i+1),
                html.Td(html.A(row['symbol'], href=f"https://finance.yahoo.com/quote/{row['symbol']}", 
                              target="_blank")),
                html.Td(row['name'][:40] + "..." if len(row['name']) > 40 else row['name']),
                html.Td(row['provider']),
                html.Td(row['category']),
                html.Td(f"{row['expense_ratio']:.3f}%"),
                html.Td(f"${row['aum']:.2f}"),
                html.Td([
                    dbc.Progress(
                        value=row['overall_score'] * 100,
                        label=f"{row['overall_score']:.3f}",
                        color="success",
                        style={"height": "20px"}
                    )
                ])
            ]) for i, (_, row) in enumerate(df.iterrows())
        ])
    ], striped=True, bordered=True, hover=True, responsive=True, size="sm")
    
    # Dropdown options
    dropdown_options = [
        {'label': f"{row['symbol']} - {row['name'][:30]}", 'value': row['symbol']}
        for _, row in df.iterrows()
    ]
    
    # Category chart
    category_counts = df['category'].value_counts()
    category_fig = px.pie(
        values=category_counts.values,
        names=category_counts.index,
        title="Distribución por Categoría"
    )
    
    # Provider chart
    provider_counts = df['provider'].value_counts()
    provider_fig = px.bar(
        x=provider_counts.index,
        y=provider_counts.values,
        title="ETFs por Proveedor",
        labels={'x': 'Proveedor', 'y': 'Cantidad'}
    )
    
    return table, dropdown_options, category_fig, provider_fig

@callback(
    Output('performance-chart', 'figure'),
    [Input('etf-selector', 'value')]
)
def update_performance_chart(selected_etfs):
    if not selected_etfs:
        return go.Figure()
    
    fig = go.Figure()
    
    for symbol in selected_etfs[:5]:
        df = db_manager.get_historical_performance(symbol, days=90)
        if not df.empty:
            # Normalize to 100
            df['normalized'] = df['close'] / df['close'].iloc[0] * 100
            
            fig.add_trace(go.Scatter(
                x=df['date'],
                y=df['normalized'],
                mode='lines',
                name=symbol,
                line=dict(width=2)
            ))
    
    fig.update_layout(
        title="Rendimiento Normalizado (Base 100)",
        xaxis_title="Fecha",
        yaxis_title="Valor",
        hovermode='x unified',
        template='plotly_white',
        height=400
    )
    
    return fig

@callback(
    Output('score-distribution', 'figure'),
    [Input('top-etfs-table', 'id')]
)
def update_score_distribution(_):
    df = db_manager.get_top_etfs(limit=20)
    
    if df.empty:
        return go.Figure()
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=df['symbol'],
        y=df['liquidity_score'],
        name='Liquidez',
        marker_color='#1f77b4'
    ))
    
    fig.add_trace(go.Bar(
        x=df['symbol'],
        y=df['cost_score'],
        name='Costo',
        marker_color='#ff7f0e'
    ))
    
    fig.add_trace(go.Bar(
        x=df['symbol'],
        y=df['tracking_score'],
        name='Tracking',
        marker_color='#2ca02c'
    ))
    
    fig.update_layout(
        title="Componentes del Puntaje por ETF",
        xaxis_title="ETF",
        yaxis_title="Puntaje",
        barmode='group',
        template='plotly_white',
        height=400
    )
    
    return fig

@callback(
    Output('metrics-cards', 'children'),
    [Input('top-etfs-table', 'id')]
)
def update_metrics_cards(_):
    df = db_manager.get_top_etfs(limit=20)
    
    if df.empty:
        return html.Div("No data available")
    
    # Calculate metrics
    avg_expense = df['expense_ratio'].mean()
    avg_aum = df['aum'].mean()
    total_volume = df['avg_volume_30d'].sum() if 'avg_volume_30d' in df.columns else 0
    avg_score = df['overall_score'].mean()
    
    cards = dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Gastos Promedio", className="card-title"),
                    html.H3(f"{avg_expense:.3f}%", className="card-text text-primary"),
                    html.Small("Menor es mejor", className="text-muted")
                ])
            ], color="light")
        ], width=3),
        
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("AUM Promedio", className="card-title"),
                    html.H3(f"${avg_aum:.2f}B", className="card-text text-success"),
                    html.Small("Mayor es más estable", className="text-muted")
                ])
            ], color="light")
        ], width=3),
        
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Volumen Total", className="card-title"),
                    html.H3(f"{total_volume/1e6:.1f}M", className="card-text text-info"),
                    html.Small("Liquidez total", className="text-muted")
                ])
            ], color="light")
        ], width=3),
        
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Puntaje Promedio", className="card-title"),
                    html.H3(f"{avg_score:.3f}", className="card-text text-warning"),
                    html.Small("Sobre 1.0", className="text-muted")
                ])
            ], color="light")
        ], width=3)
    ])
    
    return cards

if __name__ == '__main__':
    app.run_server(debug=True, host='0.0.1', port=8050)
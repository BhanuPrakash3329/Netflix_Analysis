import dash
from dash import html, dcc
import dash_bootstrap_components as dbc
from dash.dependencies import Input, Output
import plotly.express as px

from src.data_loader import NetflixDataLoader
from src.preprocess import NetflixPreprocessor
from src.visualizer import NetflixVisualizer

# Initialize the data components
data_loader = NetflixDataLoader()
preprocessor = NetflixPreprocessor()
visualizer = NetflixVisualizer()

# Load and preprocess the data
print("Loading data...")
df = data_loader.load_cleaned_data()
if df is None:
    print("Cleaned data not found, loading raw data...")
    df = data_loader.load_raw_data()
    if df is None:
        print("Error: Could not load any data!")
        raise Exception("No data available")
    print("Preprocessing raw data...")
    df = preprocessor.preprocess(df)

print(f"Data loaded successfully. Shape: {df.shape}")
print("Columns:", df.columns.tolist())

# Initialize the Dash app
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

# Define the layout
app.layout = dbc.Container([
    dbc.Row([
        dbc.Col(html.H1("Netflix Content Analysis Dashboard", 
                       className="text-center mb-4"), 
                width=12)
    ]),
    
    dbc.Row([
        dbc.Col([
            dcc.Graph(id='content-type-distribution')
        ], width=6),
        dbc.Col([
            dcc.Graph(id='rating-distribution')
        ], width=6)
    ]),
    
    dbc.Row([
        dbc.Col([
            dcc.Graph(id='release-year-trend')
        ], width=12)
    ]),
    
    dbc.Row([
        dbc.Col([
            dcc.Graph(id='top-genres')
        ], width=6),
        dbc.Col([
            dcc.Graph(id='monthly-additions')
        ], width=6)
    ]),
    
    dbc.Row([
        dbc.Col([
            dcc.Graph(id='duration-distribution')
        ], width=12)
    ])
], fluid=True)

# Callback to update all graphs
@app.callback(
    [Output('content-type-distribution', 'figure'),
     Output('rating-distribution', 'figure'),
     Output('release-year-trend', 'figure'),
     Output('top-genres', 'figure'),
     Output('monthly-additions', 'figure'),
     Output('duration-distribution', 'figure')],
    [Input('content-type-distribution', 'id')]  # Dummy input to trigger initial load
)
def update_graphs(_):
    try:
        print("Updating graphs...")
        content_type_fig = visualizer.create_content_type_distribution(df)
        rating_fig = visualizer.create_rating_distribution(df)
        year_fig = visualizer.create_release_year_trend(df)
        genres_fig = visualizer.create_top_genres(df)
        monthly_fig = visualizer.create_monthly_additions(df)
        duration_fig = visualizer.create_duration_distribution(df)
        print("Graphs updated successfully")
        return content_type_fig, rating_fig, year_fig, genres_fig, monthly_fig, duration_fig
    except Exception as e:
        print(f"Error updating graphs: {str(e)}")
        # Return empty figures in case of error
        empty_fig = px.scatter(title="Error loading data")
        return [empty_fig] * 6

if __name__ == '__main__':
    app.run_server(debug=True)

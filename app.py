"""Main Dash application for the Memory Map Viewer."""

import json
import base64
from io import StringIO
from dash import Dash, dcc, html, callback, Input, Output, State
import dash_bootstrap_components as dbc

from memory_map import MemoryMapParser, MemoryRegion
from visualizer import MemoryMapVisualizer


# Initialize the Dash app with Bootstrap theme
app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

# Define the app layout
app.layout = dbc.Container([
    dbc.Row([
        dbc.Col([
            html.H1("Memory Map Viewer", className="mb-4 mt-4")
        ])
    ]),
    
    dbc.Row([
        dbc.Col([
            dcc.Upload(
                id='upload-file',
                children=dbc.Button(
                    "📁 Upload Memory Map (JSON)",
                    color="primary",
                    size="lg",
                    className="w-100"
                ),
                className="mb-3"
            )
        ], width=12, lg=6),
        
        dbc.Col([
            dcc.Dropdown(
                id='view-selector',
                options=[
                    {'label': '🌅 Sunburst View', 'value': 'sunburst'},
                    {'label': '📊 Treemap View', 'value': 'treemap'},
                ],
                value='sunburst',
                clearable=False,
                className="mb-3"
            )
        ], width=12, lg=3),
        
        dbc.Col([
            dcc.Input(
                id='search-box',
                type='text',
                placeholder='🔍 Search regions...',
                className="form-control mb-3"
            )
        ], width=12, lg=3),
    ]),
    
    dbc.Row([
        dbc.Col([
            dcc.Graph(id='memory-graph')
        ], width=12)
    ]),
    
    dbc.Row([
        dbc.Col([
            html.Div(id='stats-panel', className="mt-4 p-4 bg-light rounded")
        ], width=12)
    ]),
    
    # Store for holding parsed memory map data
    dcc.Store(id='memory-data-store'),
    dcc.Store(id='current-root-store'),
    
], fluid=True, className="bg-white")


@callback(
    [Output('memory-data-store', 'data'),
     Output('upload-file', 'disabled')],
    Input('upload-file', 'contents'),
    State('upload-file', 'filename'),
    prevent_initial_call=True
)
def handle_file_upload(contents, filename):
    """Handle JSON file uploads."""
    if contents is None:
        return None, False
    
    try:
        # Decode the uploaded file
        content_type, content_string = contents.split(',')
        decoded = base64.b64decode(content_string)
        data = json.loads(decoded.decode('utf-8'))
        
        return data, False
    except Exception as e:
        print(f"Error uploading file: {e}")
        return None, False


@callback(
    Output('current-root-store', 'data'),
    Input('memory-data-store', 'data')
)
def parse_memory_data(data):
    """Parse the memory map data."""
    if data is None:
        return None
    
    try:
        root = MemoryMapParser.from_dict(data)
        # Convert back to dict for storage
        return data
    except Exception as e:
        print(f"Error parsing data: {e}")
        return None


@callback(
    [Output('memory-graph', 'figure'),
     Output('stats-panel', 'children')],
    [Input('view-selector', 'value'),
     Input('current-root-store', 'data'),
     Input('search-box', 'value')],
    prevent_initial_call=True
)
def update_visualization(view_type, data, search_term):
    """Update the visualization based on selected view and filters."""
    if data is None:
        # Return empty figure
        empty_fig = dbc.Alert(
            "📂 Upload a memory map JSON file to get started",
            color="info",
            className="text-center"
        )
        return {}, empty_fig
    
    try:
        root = MemoryMapParser.from_dict(data)
        
        # Apply search filter if provided
        if search_term and search_term.strip():
            filtered_root = root.find_region(search_term.strip())
            if filtered_root is None:
                return {}, dbc.Alert(
                    f"No region found: {search_term}",
                    color="warning"
                )
            root = filtered_root
        
        # Generate visualization
        if view_type == 'sunburst':
            fig = MemoryMapVisualizer.sunburst(root)
        else:
            fig = MemoryMapVisualizer.treemap(root)
        
        # Generate statistics
        stats = MemoryMapVisualizer.statistics(root)
        stats_html = dbc.Row([
            dbc.Col([
                html.H5("Statistics"),
                html.P([
                    html.Strong("Total Size: "),
                    stats['total_size']
                ]),
                html.P([
                    html.Strong("Region Count: "),
                    str(stats['region_count'])
                ]),
            ], width=12, md=4),
            dbc.Col([
                html.H5("Breakdown by Type"),
                html.Ul([
                    html.Li([
                        html.Strong(f"{t}: "),
                        s
                    ]) for t, s in stats['type_breakdown'].items()
                ]),
            ], width=12, md=8),
        ])
        
        return fig, stats_html
        
    except Exception as e:
        return {}, dbc.Alert(
            f"Error: {str(e)}",
            color="danger"
        )


if __name__ == '__main__':
    app.run_server(debug=True)

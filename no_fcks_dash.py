import dash
from dash import dcc, html
import plotly.graph_objects as go

# The font we want to use
font_name = "Comic Sans MS, bold"

# Create a Plotly Figure
fig = go.Figure()

# Add the horizontal line as a shape
fig.add_shape(
    type="line",
    x0=-0.05, y0=0, x1=1, y1=0, # Line coordinates
    line=dict(color="darkred", width=3),
)

# Add an arrowhead manually as an annotation
fig.add_annotation(
    x=1, y=0,
    ax=0.98, ay=0, # Puts the arrowhead at the end of the line
    xref='x', yref='y',
    axref='x', ayref='y',
    showarrow=True,
    arrowhead=3,
    arrowsize=2,
    arrowwidth=1.5,
    arrowcolor="darkred"
)

# --- Update Layout for Styling ---
fig.update_layout(
    # --- Font and Title ---
    font_family=font_name,
    title={
        'text': '<b>HOW MUCH SCIENCE CARES<br>WHETHER YOU "BELIEVE IN IT"</b>',
        'y':0.95, 'x':0.5, 'xanchor': 'center', 'yanchor': 'top',
        'font': {'size': 20}
    },
    # --- X-Axis Configuration ---
    xaxis=dict(
        showgrid=False,
        zeroline=False,
        showticklabels=True,
        tickvals=[0, 1], # Positions for the labels
        ticktext=['<b>3500 B.C.</b>', '<b>PRESENT</b>'], # The labels
        range=[-0.05, 1.05]
    ),
    # --- Y-Axis Configuration ---
    yaxis=dict(
        showgrid=False,
        zeroline=False,
        showticklabels=True,
        tickvals=[-1, 0, 1], # Positions
        ticktext=['<b>NEGATIVE<br>FUCK</b>', '<b>ZERO<br>FUCKS</b>', '<b>GIVES<br>A FUCK</b>'], # Labels
        range=[-1.5, 1.5]
    ),
    plot_bgcolor='white', # White background
    margin=dict(t=80) # Add top margin for title
)


# --- Create the Dash App ---
app = dash.Dash(__name__)

app.layout = html.Div(style={'fontFamily': font_name, 'textAlign': 'center'}, children=[
    dcc.Graph(figure=fig, style={'height': '60vh'})
])

if __name__ == '__main__':
    app.run(debug=True)
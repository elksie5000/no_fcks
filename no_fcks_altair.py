import altair as alt
import pandas as pd

# The font we want to use
font_name = "Comic Sans MS"

# Data for the line. The y-value of 0 will correspond to "ZERO FUCKS"
data = pd.DataFrame([{'y_level': 0}])

# Create the chart using a rule mark for a horizontal line
chart = alt.Chart(data).mark_rule(
    size=4,  # Line thickness
    color='darkred'
).encode(
    y=alt.Y(
        'y_level:Q',
        # --- Custom Axis Configuration ---
        scale=alt.Scale(domain=[-2, 2]), # CHANGED: Expanded the domain to spread out labels
        axis=alt.Axis(
            title=None,
            values=[-1, 0, 1],
            labelExpr="datum.value === 1 ? 'GIVES A FUCK' : datum.value === 0 ? 'ZERO FUCKS' : 'NEGATIVE FUCK'",
            labelFont=font_name,
            labelFontSize=16, # CHANGED: Increased font size
            labelFontWeight='bold',
            ticks=True,
            domain=True
        )
    ),
    x=alt.X(
        # --- Custom X-Axis for time ---
        axis=alt.Axis(
            title=None,
            values=[0, 1],
            labelExpr="datum.value === 0 ? '3500 B.C.' : 'PRESENT'",
            labelFont=font_name,
            labelFontSize=16, # CHANGED: Increased font size
            labelFontWeight='bold',
            ticks=False,
            domain=True
        )
    )
).properties(
    # --- Chart Title ---
    title=alt.TitleParams(
        text='HOW MUCH SCIENCE CARES',
        subtitle='WHETHER YOU "BELIEVE IN IT"',
        font=font_name,
        fontSize=24, # CHANGED: Increased font size
        fontWeight='bold',
        color='black',
        subtitleFont=font_name,
        subtitleFontSize=18, # CHANGED: Increased font size
        subtitleFontWeight='bold',
        dy=-10,
        dx=20
    ),
    width=800,  # CHANGED: Increased width
    height=500  # CHANGED: Increased height
).configure_view(
    stroke=None
)


# To display the chart
chart


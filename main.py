import pandas as pd
import plotly.graph_objects as go
from plotly.colors import qualitative

# Load CSV file
df = pd.read_csv('EEG and ECG data_02_raw.csv', skiprows=14)

# grabbing all the Channels,Time colu,m and scaling ECG to units to same as EEG
timeCol = 'Time'
eegCols = ['P3','C3','F3','Fz','F4','C4','P4','Cz','A1','Fp1','Fp2','T3','T5',
'O1','O2','X3:','F7','F8','A2','T6','T4','Pz']
ecgCols = ['X1:LEOG', 'X2:REOG']
df[ecgCols] = df[ecgCols] * 1000
allCols = eegCols + ecgCols

# Normalizing between -1 to 1 scale for plotting
for channel in allCols:
    df[channel+'_normalized'] = df[channel] / df[channel].abs().max()

colors = qualitative.Plotly * ((len(allCols) // len(qualitative.Plotly)) + 1)
fig = go.Figure()

for i, channel in enumerate(allCols):
    line_style = dict(width=1.5)
    if channel in ecgCols:
        line_style['dash'] = 'dot'
    
    fig.add_trace(go.Scatter(
        x=df[timeCol],
        y=df[channel+'_normalized'],
        mode='lines',
        name=channel,
        line={**line_style, 'color': colors[i]},
        hovertemplate=f"Channel: {channel}<br>Time: %{{x:.2f}}s<br>Value: %{{y:.3f}}<extra></extra>",
        visible='legendonly' if i >= 2 else True
    ))

fig.update_layout(
    title='EEG + ECG Channels vs Time Interactive Plot',
    xaxis_title='Time (s)',
    yaxis_title='Normalized Amplitude',
    hovermode='x unified',
    template='plotly_white',
    legend=dict(
        itemsizing='constant',
        borderwidth=1,
        orientation='v',
        yanchor='top',
        xanchor='left',
        x=1,
        y=1
    ),
    xaxis=dict(
        rangeslider=dict(visible=True),
        rangeselector=dict(
            buttons=list([
                dict(count=10, label="10s", step="second", stepmode="backward"),
                dict(step="all")
            ])
        )
    )
)

fig.show()

import plotly.graph_objects as go

def allocation_comparison_chart(current, optimized):

    fig = go.Figure()

    fig.add_bar(name="Current", x=list(current.keys()), y=list(current.values()))
    fig.add_bar(name="Optimized", x=list(optimized.keys()), y=list(optimized.values()))

    fig.update_layout(
        title="Before vs After Allocation",
        barmode='group'
    )

    return fig
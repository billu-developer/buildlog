"""
Graph generation for BuildLog
Uses kivy.garden.graph for mobile compatibility
"""
from kivy.uix.label import Label
from kivy.metrics import dp

try:
    from kivy_garden.graph import Graph, MeshLinePlot
    GRAPH_AVAILABLE = True
except ImportError:
    try:
        from kivy.garden.graph import Graph, MeshLinePlot
        GRAPH_AVAILABLE = True
    except ImportError:
        GRAPH_AVAILABLE = False
        print("⚠ kivy.garden.graph not available - install with: pip install kivy_garden.graph")

def create_progress_graph_widget(progress_data):
    """
    Create a beautiful progress graph widget
    
    Args:
        progress_data: List of dicts with 'percent', 'note', 'created_at'
    
    Returns:
        Kivy Widget with the graph
    """
    
    if not GRAPH_AVAILABLE:
        return Label(
            text="Install kivy.garden.graph\nto view progress charts\n\npip install kivy_garden.graph",
            halign="center",
            color=(0.5, 0.5, 0.5, 1)
        )
    
    if not progress_data or len(progress_data) == 0:
        return Label(
            text="No progress data yet!\n\nAdd your first progress entry\nto see the graph 📊",
            halign="center",
            font_size=dp(14),
            color=(0.6, 0.6, 0.6, 1)
        )
    
    # Create the graph
    graph = Graph(
        xlabel='Entry #',
        ylabel='Progress %',
        x_ticks_minor=1,
        x_ticks_major=max(1, len(progress_data) // 4),
        y_ticks_major=25,
        y_grid_label=True,
        x_grid_label=True,
        padding=10,
        x_grid=True,
        y_grid=True,
        xmin=0,
        xmax=max(len(progress_data) + 1, 5),
        ymin=0,
        ymax=100,
        border_color=[0.96, 0.64, 0.38, 1],  # Orange border
        label_options={'color': [0.3, 0.3, 0.3, 1]},
    )
    
    # Prepare data points: (x, y) = (entry_number, percentage)
    plot_points = []
    for i, entry in enumerate(progress_data):
        percent = int(entry['percent'])
        plot_points.append((i + 1, percent))
    
    # Create the line plot with orange color
    plot = MeshLinePlot(color=[0.96, 0.64, 0.38, 1])  # Orange line
    plot.points = plot_points
    
    # Add the plot to the graph
    graph.add_plot(plot)
    
    print(f"✓ Graph created with {len(plot_points)} data points")
    return graph

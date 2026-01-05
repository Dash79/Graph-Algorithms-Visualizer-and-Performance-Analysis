import networkx as nx
import matplotlib.pyplot as plt

def draw_graph(graph, highlight_edges=None, filename=None):
    """
    Draw the graph. Optionally highlight certain edges.
    highlight_edges: list of (u, v) tuples
    """
    G = nx.Graph()
    for u in graph.vertices():
        for v, w in graph.neighbors(u):
            G.add_edge(u, v, weight=w)

    pos = nx.spring_layout(G)  # nice layout
    edge_labels = nx.get_edge_attributes(G, 'weight')

    nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=600, font_size=10)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    if highlight_edges:
        nx.draw_networkx_edges(G, pos, edgelist=highlight_edges, edge_color="red", width=2)

    if filename:
        plt.savefig(filename)
    else:
        plt.show()
    plt.clf()

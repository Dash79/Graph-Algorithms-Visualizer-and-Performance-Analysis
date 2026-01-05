class Graph:
    """Undirected weighted graph using an adjacency list."""

    def __init__(self):
        self.adj = {}  # {vertex: [(neighbor, weight), ...]}

    def add_vertex(self, v):
        if v not in self.adj:
            self.adj[v] = []

    def add_edge(self, u, v, w=1):
        """Add an undirected edge with weight w."""
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u].append((v, w))
        self.adj[v].append((u, w))

    def vertices(self):
        return list(self.adj.keys())

    def neighbors(self, v):
        return self.adj.get(v, [])

if __name__ == "__main__":
    g = Graph()
    g.add_edge("A", "B", 3)
    print("Vertices:", g.vertices())
    print("Neighbors of A:", g.neighbors("A"))


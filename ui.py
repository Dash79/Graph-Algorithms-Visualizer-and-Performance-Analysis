from graph import Graph

def build_graph_from_input():
    g = Graph()
    print("Enter edges in format: u v w (blank line to finish)")
    while True:
        line = input("> ").strip()
        if not line:
            break
        parts = line.split()
        if len(parts) != 3:
            print("Invalid input. Use: u v w")
            continue
        u, v, w = parts[0], parts[1], int(parts[2])
        g.add_edge(u, v, w)
    return g

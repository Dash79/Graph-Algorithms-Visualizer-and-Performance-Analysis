from ui import build_graph_from_input
from dijkstra import dijkstra_heap, dijkstra_linked
from prim import prim_heap, prim_linked
from visualize import draw_graph

def main():
    print("Build your graph:")
    g = build_graph_from_input()
    print("\nGraph created with vertices:", g.vertices())

    start = input("Enter start vertex for algorithms: ")

    print("\nDijkstra (heap):")
    print(dijkstra_heap(g, start))

    print("\nDijkstra (linked list):")
    print(dijkstra_linked(g, start))

    print("\nPrim (heap):")
    print(prim_heap(g, start))

    print("\nPrim (linked list):")
    print(prim_linked(g, start))

    print("\nVisualizing MST from Prim (heap)...")
    mst_edges = [(u, v) for u, v, _ in prim_heap(g, start)]
    draw_graph(g, highlight_edges=mst_edges, filename="animations/mst.png")

if __name__ == "__main__":
    main()

import heapq

def prim_heap(graph, start):
    """Prim's MST using a binary heap."""
    mst = []
    visited = {v: False for v in graph.vertices()}
    pq = [(0, start, None)]  # (weight, vertex, parent)

    while pq:
        w, u, parent = heapq.heappop(pq)
        if visited[u]:
            continue
        visited[u] = True
        if parent is not None:
            mst.append((parent, u, w))
        for v, weight in graph.neighbors(u):
            if not visited[v]:
                heapq.heappush(pq, (weight, v, u))
    return mst


def prim_linked(graph, start):
    """Prim's MST using a linked list (naive O(V^2))."""
    dist = {v: float('inf') for v in graph.vertices()}
    parent = {v: None for v in graph.vertices()}
    visited = {v: False for v in graph.vertices()}
    dist[start] = 0
    mst = []

    for _ in range(len(graph.vertices())):
        u = min((v for v in graph.vertices() if not visited[v]), key=lambda v: dist[v])
        visited[u] = True
        if parent[u] is not None:
            mst.append((parent[u], u, dist[u]))
        for v, w in graph.neighbors(u):
            if not visited[v] and w < dist[v]:
                dist[v] = w
                parent[v] = u
    return mst

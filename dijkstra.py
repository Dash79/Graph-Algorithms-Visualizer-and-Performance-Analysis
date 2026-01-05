import heapq

def dijkstra_heap(graph, source):
    """Dijkstra's algorithm using a binary heap (priority queue)."""
    dist = {v: float('inf') for v in graph.vertices()}
    dist[source] = 0
    pq = [(0, source)]  # (distance, vertex)

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in graph.neighbors(u):
            if dist[v] > d + w:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist


def dijkstra_linked(graph, source):
    """Dijkstra's algorithm using a linked list (naive O(V^2) version)."""
    dist = {v: float('inf') for v in graph.vertices()}
    visited = {v: False for v in graph.vertices()}
    dist[source] = 0

    for _ in range(len(graph.vertices())):
        # Find the unvisited vertex with smallest distance
        u = min((v for v in graph.vertices() if not visited[v]), key=lambda v: dist[v])
        visited[u] = True
        for v, w in graph.neighbors(u):
            if not visited[v] and dist[v] > dist[u] + w:
                dist[v] = dist[u] + w
    return dist

import heapq

def dijkstra(graph, source):
    """Return shortest distances and predecessor map from source."""
    if source not in graph:
        raise ValueError(f"Unknown source node: {source}")
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[source] = 0
    pq = [(0, source)]
    while pq:
        dist, node = heapq.heappop(pq)
        if dist != distances[node]:
            continue
        for neighbor, weight in graph[node].items():
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edge weights")
            new_dist = dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                previous[neighbor] = node
                heapq.heappush(pq, (new_dist, neighbor))
    return distances, previous

def reconstruct_path(previous, target):
    path, node = [], target
    while node is not None:
        path.append(node)
        node = previous.get(node)
    return list(reversed(path))

def build_distance_matrix(graph, nodes):
    matrix = {}
    for source in nodes:
        dist, _ = dijkstra(graph, source)
        matrix[source] = {target: dist[target] for target in nodes}
    return matrix

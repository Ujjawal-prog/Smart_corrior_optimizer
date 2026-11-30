def nearest_neighbor_route(distance_matrix, start):
    """Nearest-neighbor TSP approximation; visits each node once and returns to start."""
    unvisited = set(distance_matrix) - {start}
    route, current, total = [start], start, 0.0
    while unvisited:
        reachable = [(distance_matrix[current][node], node) for node in unvisited]
        distance, nxt = min(reachable)
        if distance == float("inf"):
            raise ValueError(f"Some delivery points are unreachable from {current}")
        total += distance
        route.append(nxt)
        unvisited.remove(nxt)
        current = nxt
    if len(route) > 1:
        back = distance_matrix[current][start]
        if back == float("inf"):
            raise ValueError("Cannot return to depot")
        total += back
        route.append(start)
    return route, round(total, 2)

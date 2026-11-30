import json
from pathlib import Path
from courier.sorting import merge_sort_parcels
from courier.knapsack import knapsack_select
from courier.graph import dijkstra, build_distance_matrix
from courier.planner import nearest_neighbor_route

ROOT = Path(__file__).resolve().parent

def load_data():
    parcels = json.loads((ROOT / "data/parcels.json").read_text(encoding="utf-8"))
    raw = json.loads((ROOT / "data/graph.json").read_text(encoding="utf-8"))
    graph = {}
    for a, b, w in raw["edges"]:
        graph.setdefault(a, {})[b] = float(w)
        graph.setdefault(b, {})[a] = float(w)
    return parcels, graph, raw["depot"]

def main():
    parcels, graph, depot = load_data()
    capacity = 12.0
    print("=" * 68)
    print("             SMART COURIER PLANNING & OPTIMIZATION")
    print("=" * 68)
    print(f"Depot: {depot} | Vehicle capacity: {capacity:.1f} kg")
    print(f"Total incoming parcels: {len(parcels)}")

    ordered = merge_sort_parcels(parcels)
    print("\n[1] PARCEL PRIORITIZATION — Merge Sort")
    for p in ordered:
        print(f"  {p['id']} | deadline {p['deadline']} | priority {p['priority']} | "
              f"{p['weight']} kg | value {p['value']} | destination {p['destination']}")

    result = knapsack_select(ordered, capacity)
    selected = result["selected"]
    print("\n[2] OPTIMAL TRIP LOAD — 0/1 Knapsack DP")
    print("  Selected:", ", ".join(p["id"] for p in selected) or "None")
    print(f"  Load: {result['total_weight']:.1f}/{capacity:.1f} kg")
    print(f"  Total value score: {result['total_value']}")

    print("\n[3] SHORTEST PATHS — Dijkstra")
    locations = sorted({p["destination"] for p in selected})
    depot_dist, depot_prev = dijkstra(graph, depot)
    for loc in locations:
        print(f"  {depot} -> {loc}: {depot_dist[loc]:.1f} km")

    print("\n[4] MULTI-STOP ROUTE — Nearest Neighbor TSP approximation")
    nodes = [depot] + locations
    matrix = build_distance_matrix(graph, nodes)
    route, length = nearest_neighbor_route(matrix, depot)
    print("  Route:", " -> ".join(route))
    print(f"  Approximate round-trip distance: {length:.1f} km")

    print("\n[5] SUMMARY")
    print(f"  Parcels selected: {len(selected)}/{len(parcels)}")
    print(f"  Vehicle utilization: {result['total_weight']/capacity*100:.1f}%")
    print("  Note: Nearest Neighbor is an approximation, not a guaranteed optimal TSP tour.")
    print("=" * 68)

if __name__ == "__main__":
    main()

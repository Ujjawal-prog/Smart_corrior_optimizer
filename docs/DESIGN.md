# Phase 1 — Courier Problem Design and Planning

## Problem statement
A courier company receives parcels for customers distributed across a road network. A vehicle has a fixed carrying capacity. The application must prioritize parcels, select a valuable feasible load, find shortest road distances, plan a multi-stop tour, and measure algorithm performance.

## Data model
**Parcel:** `id`, `customer`, `destination`, `weight` (kg), `value` (importance score), `priority` (1–5), `deadline` (`HH:MM`).

**Road network:** weighted graph represented by an adjacency dictionary. Each edge is `(from, to, distance_km)`. The supplied JSON stores edge triples and the loader creates an undirected adjacency list.

## Algorithm choices
| Requirement | Algorithm | Reason | Complexity |
|---|---|---|---|
| Prioritize parcels | Merge Sort | Predictable O(n log n), stable ordering | O(n log n) |
| Fill vehicle | 0/1 Knapsack DP | Finds maximum total value under capacity | O(nW) |
| Shortest paths | Dijkstra + min-heap | Non-negative weighted roads | O((V+E) log V) |
| Multi-stop route | Nearest Neighbor TSP | Simple scalable heuristic | O(k²) after distance matrix |

`W` is the integer capacity in tenths of kg in the DP table; `k` is the number of stops.

## Integration design
1. Read parcel JSON and graph JSON.
2. Merge-sort parcels by deadline ascending, priority descending, ID ascending.
3. Run 0/1 knapsack over the sorted list and vehicle capacity.
4. Collect unique destinations of selected parcels.
5. Run Dijkstra from depot and between selected stops to construct a shortest-distance matrix.
6. Run nearest-neighbor route planning and return to depot.
7. Print operational summary; separate benchmark module measures runtimes.

## Correctness and limitations
- Knapsack never exceeds capacity and maximizes integer value score for the discretized weight units.
- Dijkstra is valid only for non-negative edge weights; the implementation rejects negative edges.
- Nearest Neighbor returns a valid tour when all nodes are mutually reachable, but is not guaranteed optimal.
- This educational model does not include traffic, vehicle speed, service time, time windows, multiple vehicles or live maps.

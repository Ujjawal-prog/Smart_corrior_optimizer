# User Guide and Demonstration Notes

## Installation
1. Install Python 3.9 or newer.
2. Extract the ZIP.
3. Open a terminal in the extracted `Courier_Optimization_Project` folder.
4. Optional chart dependency: `python -m pip install -r requirements.txt`.

## Execute
- Main application: `python main.py`
- Tests: `python -m unittest discover -s tests -v`
- Benchmarks and chart: `python benchmark.py`

## Expected demonstration
The application prints:
1. Sorted parcels (deadline, priority and destination).
2. Parcels selected by knapsack and total capacity/value.
3. Depot-to-customer shortest distances.
4. A multi-stop route ending back at the depot and approximate route length.
5. Vehicle utilization and modelling note.

## Viva explanation (quick)
- **Why Merge Sort?** O(n log n) worst-case time and predictable performance; it orders urgent parcels first.
- **Why DP Knapsack?** Greedy selection can miss the best combination. DP compares including/excluding each parcel.
- **Why Dijkstra?** Road lengths are non-negative, and a priority queue efficiently finds shortest paths.
- **Why TSP approximation?** Exact TSP is computationally expensive; nearest neighbor is a simple heuristic.
- **What is benchmarked?** Wall-clock runtime in milliseconds using `time.perf_counter()`.
- **What can be improved?** Use A* for point-to-point routing, bitset/optimized knapsack, 2-opt route improvement, time windows, traffic and multiple vehicles.

## Input changes
Edit `data/parcels.json` to add or update parcels. Every destination must exist as a node in `data/graph.json`. Edit the graph's `edges` list to change road distances. Keep distances non-negative.

# Smart Courier Planning & Optimization System

A complete Python + DSA project that combines:
1. Parcel prioritization using **Merge Sort** (earliest deadline, then highest priority).
2. Delivery-trip package selection using **0/1 Knapsack Dynamic Programming** (maximize parcel value/priority within vehicle capacity).
3. Customer-network shortest paths using **Dijkstra's algorithm**.
4. Multi-stop delivery planning using a **Nearest-Neighbor TSP approximation**.
5. Runtime benchmarking and charts for algorithmic components.

> This submission intentionally does not include a separate formal report file. The documentation, design, sample data, test evidence, charts, and run instructions are included in this ZIP.

## Requirements
- Python 3.9+
- `matplotlib` (only needed to regenerate charts; install with `pip install -r requirements.txt`)

## Run
From this folder:

```bash
python main.py
```

Run automated tests:

```bash
python -m unittest discover -s tests -v
```

Regenerate benchmark data and charts:

```bash
python benchmark.py
```

## Project structure
```text
Courier_Optimization_Project/
├── main.py                  # Main integrated application
├── benchmark.py             # Runtime measurements and chart generation
├── requirements.txt
├── README.md
├── docs/
│   ├── DESIGN.md            # Problem design, algorithms, complexity
│   ├── USER_GUIDE.md        # Execution and viva guide
│   └── ALGORITHM_FLOW.md    # End-to-end workflow
├── data/
│   ├── parcels.json         # Parcel attributes
│   └── graph.json           # Road network (weighted undirected graph)
├── courier/
│   ├── __init__.py
│   ├── sorting.py
│   ├── knapsack.py
│   ├── graph.py
│   └── planner.py
├── tests/
│   └── test_algorithms.py
└── outputs/
    ├── benchmark_results.csv
    ├── runtime_comparison.png
    └── sample_run.txt
```

## What the system does
- Loads parcel and road-network data from JSON.
- Sorts all parcels by delivery deadline and priority.
- Chooses the most valuable feasible set for a vehicle trip using 0/1 knapsack.
- Uses Dijkstra to calculate shortest distances from the depot to selected delivery locations.
- Builds a practical multi-stop route using nearest-neighbor selection, then returns to the depot.
- Displays selected parcels, capacity use, shortest-path distances, route and route length.
- Benchmarks sorting, knapsack, Dijkstra and route planning at multiple input sizes.

## Important modelling assumptions
- Parcel `weight` and vehicle capacity use the same unit (kg).
- `value` is a score representing delivery importance/revenue/benefit, not currency.
- Each parcel is either selected completely or not selected (0/1 knapsack).
- Road edges are non-negative distances in kilometres.
- The graph is undirected in the sample dataset.
- Nearest Neighbor is a heuristic for TSP: fast and practical, but it does not guarantee the globally shortest tour.
- The knapsack maximizes total value under capacity. Deadline sorting is used for prioritization and display; if strict deadline feasibility is required, add time-window constraints to the model.

# End-to-End Algorithm Flow

```text
JSON INPUT
  |
  v
MERGE SORT PARCELS --------------------> urgent-first parcel list
  |
  v
0/1 KNAPSACK DP (vehicle capacity) ----> selected parcel set
  |
  v
UNIQUE DELIVERY DESTINATIONS
  |
  v
DIJKSTRA FROM EACH REQUIRED NODE -----> shortest-distance matrix
  |
  v
NEAREST-NEIGHBOR TSP -----------------> depot -> stops -> depot
  |
  v
SUMMARY + RUNTIME BENCHMARKS + CHART
```

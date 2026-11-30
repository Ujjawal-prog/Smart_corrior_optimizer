import csv, json, random, time
from pathlib import Path
from courier.sorting import merge_sort_parcels
from courier.knapsack import knapsack_select
from courier.graph import dijkstra
from courier.planner import nearest_neighbor_route

ROOT = Path(__file__).resolve().parent
random.seed(42)

def timed(fn, *args):
    start = time.perf_counter()
    fn(*args)
    return (time.perf_counter() - start) * 1000

def make_parcels(n):
    return [{"id":f"X{i:04}","deadline":f"{8+i%10:02}:00","priority":random.randint(1,5),
             "weight":random.randint(1,5),"value":random.randint(10,100)} for i in range(n)]

def make_graph(n):
    graph = {str(i):{} for i in range(n)}
    # Connected chain plus deterministic shortcut edges.
    for i in range(n-1):
        w = random.randint(1,10)
        graph[str(i)][str(i+1)] = w; graph[str(i+1)][str(i)] = w
    for i in range(n):
        j = i + 3
        if j < n:
            graph[str(i)][str(j)] = 4
            graph[str(j)][str(i)] = 4
    return graph

def run():
    rows=[]
    for n in [10, 30, 60, 100]:
        parcels=make_parcels(n)
        rows.append({"size":n,"sorting_ms":timed(merge_sort_parcels,parcels),
                     "knapsack_ms":timed(knapsack_select,parcels,25)})
    for n in [10, 30, 60, 100]:
        graph=make_graph(n)
        rows.append({"size":n,"dijkstra_ms":timed(dijkstra,graph,"0")})
    for n in [5, 10, 20, 30]:
        nodes=[str(i) for i in range(n)]
        matrix={a:{b:(0 if a==b else abs(int(a)-int(b))+1) for b in nodes} for a in nodes}
        rows.append({"size":n,"route_ms":timed(nearest_neighbor_route,matrix,"0")})
    out=ROOT/"outputs"; out.mkdir(exist_ok=True)
    keys=["size","sorting_ms","knapsack_ms","dijkstra_ms","route_ms"]
    with (out/"benchmark_results.csv").open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=keys); writer.writeheader(); writer.writerows(rows)
    try:
        import matplotlib.pyplot as plt
        fig, ax=plt.subplots(figsize=(9,5))
        for key,label in [("sorting_ms","Merge Sort"),("knapsack_ms","0/1 Knapsack DP"),("dijkstra_ms","Dijkstra"),("route_ms","Nearest Neighbor TSP")]:
            pts=[(r["size"],r[key]) for r in rows if key in r]
            if pts: ax.plot([p[0] for p in pts],[p[1] for p in pts],marker="o",label=label)
        ax.set_title("Courier Algorithms — Runtime Comparison")
        ax.set_xlabel("Input size"); ax.set_ylabel("Runtime (milliseconds)")
        ax.grid(True,alpha=.3); ax.legend(); fig.tight_layout()
        fig.savefig(out/"runtime_comparison.png",dpi=160); plt.close(fig)
        print("Chart saved to outputs/runtime_comparison.png")
    except ImportError:
        print("matplotlib not installed; CSV saved. Run pip install -r requirements.txt for chart.")
    print("Benchmark CSV saved to outputs/benchmark_results.csv")
    for r in rows: print(r)

if __name__=="__main__": run()

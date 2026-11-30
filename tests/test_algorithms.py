import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from courier.sorting import merge_sort_parcels
from courier.knapsack import knapsack_select
from courier.graph import dijkstra, reconstruct_path
from courier.planner import nearest_neighbor_route

class TestCourierAlgorithms(unittest.TestCase):
    def test_merge_sort_deadline_priority(self):
        p=[{"id":"b","deadline":"10:00","priority":2},{"id":"a","deadline":"09:00","priority":1}]
        self.assertEqual([x["id"] for x in merge_sort_parcels(p)],["a","b"])
    def test_knapsack_capacity(self):
        p=[{"id":"a","weight":4,"value":40},{"id":"b","weight":3,"value":50},{"id":"c","weight":5,"value":60}]
        r=knapsack_select(p,7)
        self.assertLessEqual(r["total_weight"],7)
        self.assertEqual(r["total_value"],90)
    def test_dijkstra_path(self):
        g={"S":{"A":2,"B":8},"A":{"S":2,"B":1},"B":{"S":8,"A":1}}
        d,prev=dijkstra(g,"S")
        self.assertEqual(d["B"],3)
        self.assertEqual(reconstruct_path(prev,"B"),["S","A","B"])
    def test_nearest_neighbor_closes_tour(self):
        nodes=["D","A","B"]
        m={a:{b:(0 if a==b else 2) for b in nodes} for a in nodes}
        route,length=nearest_neighbor_route(m,"D")
        self.assertEqual(route[0],"D"); self.assertEqual(route[-1],"D")
        self.assertEqual(len(route),4); self.assertEqual(length,6)
    def test_negative_edge_rejected(self):
        with self.assertRaises(ValueError): dijkstra({"A":{"B":-1},"B":{"A":-1}},"A")

if __name__=="__main__": unittest.main()

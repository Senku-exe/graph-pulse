import unittest
from graph_pulse.core import pagerank, shortest_path

class TestGraphPulse(unittest.TestCase):
    def test_dijkstra_and_pagerank(self):
        edges = [("A", "B", 2), ("B", "C", 3), ("A", "C", 10), ("C", "A", 1)]
        sp = shortest_path(edges, "A", "C")
        self.assertTrue(sp["reachable"])
        self.assertEqual(sp["distance"], 5.0)
        self.assertEqual(sp["path"], ["A", "B", "C"])
        pr = pagerank(edges)
        self.assertAlmostEqual(sum(pr.values()), 1.0, places=4)
        self.assertEqual(len(pr), 3)

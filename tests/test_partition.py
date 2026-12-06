import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"experiments/E-0001/run.py"
spec=importlib.util.spec_from_file_location("partition",p)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class PartitionTests(unittest.TestCase):
    def test_bell_counts(self):
        for n,b in enumerate((1,1,2,5,15,52)):
            nodes=tuple(range(n));p=list(m.partitions(nodes))
            self.assertEqual(len(p),b);self.assertEqual(set(p),m.oracle(nodes))
    def test_frozen_controls(self):
        r=m.run();self.assertEqual(r["invalid_rejected"],5)
        self.assertEqual([len(r["cases"][k]["frontier"]) for k in ("empty","uniform","paired")],[1,15,4])
    def test_ties(self):
        self.assertFalse(m.dominates((1,1),(1,1)));self.assertTrue(m.dominates((1,1),(2,1)))

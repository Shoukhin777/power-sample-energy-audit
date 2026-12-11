# Created and owned by Shoukhin.
import unittest
from tool import integrate
def run(*pairs,gap=3600):return integrate(dict(max_gap_seconds=gap,samples=[dict(at=a,power_mw=b) for a,b in pairs]))
class Tests(unittest.TestCase):
    def test_constant(self):self.assertEqual(run((0,1000),(3600,1000))["estimated_energy_mwh"],{"numerator":1000,"denominator":1})
    def test_linear(self):self.assertEqual(run((0,0),(3600,2000))["mean_power_mw"],{"numerator":1000,"denominator":1})
    def test_fraction(self):self.assertEqual(run((0,1),(1,2))["estimated_energy_mwh"],{"numerator":1,"denominator":2400})
    def test_gap(self):
        r=run((0,10),(10,10),(100,100),(110,100),gap=20)
        self.assertEqual(r["covered_seconds"],20);self.assertEqual(r["excluded_seconds"],90);self.assertEqual(r["mean_power_mw"],{"numerator":55,"denominator":1})
    def test_single(self):self.assertIsNone(run((0,10))["mean_power_mw"])
    def test_zero(self):self.assertEqual(run((0,0),(5,0))["estimated_energy_mwh"],{"numerator":0,"denominator":1})
    def test_boundary(self):self.assertEqual(run((0,1),(10,1),gap=10)["covered_seconds"],10)
    def test_invalid(self):
        for pairs in ([],[(0,-1)],[(0,1),(0,2)],[(1,1),(0,1)],[(True,1)],[(0,True)]):
            with self.assertRaises(ValueError):run(*pairs)
        with self.assertRaises(ValueError):run((0,1),gap=0)

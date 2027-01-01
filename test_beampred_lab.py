import unittest
from fractions import Fraction as F
import beampred_lab as b

class Test(unittest.TestCase):
    def test_relative_pp(self):
        self.assertEqual(b.pp_gain_if_relative(F(1,10)), F(67,100))
        self.assertEqual(b.pp_gain_if_relative(F(1,2)), F(67,20))
        self.assertEqual(b.pp_gain_if_relative(F(7,10)), F(469,100))
    def test_pp_relative(self):
        self.assertEqual(b.relative_gain_if_pp(F(1,10)), F(67,100))
        self.assertEqual(b.relative_gain_if_pp(F(1,2)), F(67,500))
    def test_error_cut(self):
        self.assertEqual(b.error_cut_pp_reading(F(1,2)), F(67,500))
        self.assertEqual(b.error_cut_pp_reading(F(7,10)), F(67,300))
        self.assertEqual(b.error_cut_relative_reading(F(1,2)), F(67,1000))
    def test_mix(self):
        self.assertEqual(b.multimodal_share(F(1,2), F(0), False), F(1,2))
        self.assertEqual(b.multimodal_share(F(1,2), F(1,10)), F(4,9))
        self.assertEqual(b.multimodal_share(F(1,2), F(1,4)), F(1,3))
    def test_stronger(self):
        self.assertEqual(b.vs_stronger_baseline(F(1067,1000)), F(0))
        self.assertLess(b.vs_stronger_baseline(F(11,10)), 0)
        self.assertAlmostEqual(float(b.vs_stronger_baseline(F(21,20))), 0.01619, places=4)
    def test_n(self):
        self.assertAlmostEqual(b.mcnemar_n(F(67,1000), F(1,5)), 171.2, delta=0.5)
        self.assertGreater(b.mcnemar_n(F(201,10000), F(1,5)), 1900)
    def test_chance(self):
        self.assertEqual(b.chance_top1(64), F(1,64))
    def test_acc_per_cost(self):
        self.assertEqual(b.acc_per_cost(F(19,20)), F(19,10))
        self.assertEqual(b.acc_per_cost(F(1,2)), F(1))
    def test_burst(self):
        self.assertEqual(b.burst_share(F(1,2), F(1)), F(1,2))
        self.assertEqual(b.burst_share(F(1,2), F(5)), F(1,10))
    def test_cost_left(self):
        self.assertEqual(b.COST_LEFT, F(1,2))
    def test_rounding(self):
        self.assertLess(F(665,10000), b.GAIN); self.assertLess(b.GAIN, F(675,10000))
    def test_full_gap_unbounded(self):
        # method 53.35% (random 50% x1.067) vs full 90% still fits headline
        self.assertEqual(F(1,2)*(1+b.GAIN), F(1067,2000))
        self.assertLess(F(1067,2000), F(9,10))
if __name__ == "__main__":
    unittest.main()

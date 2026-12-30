import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from risk_simulator import simulate
class TestSimulation(unittest.TestCase):
 def test_deterministic(self):
  r=[{'id':'R','chance_in_a_year':'1','loss_low_inr':'100','loss_high_inr':'100'}]
  self.assertEqual(simulate(r,100,7),simulate(r,100,7))
 def test_probability_zero(self):
  r=[{'id':'R','chance_in_a_year':'0','loss_low_inr':'100','loss_high_inr':'200'}]
  self.assertEqual(simulate(r,100,7)['mean'],0)
 def test_probability_one_constant_loss(self):
  r=[{'id':'R','chance_in_a_year':'1','loss_low_inr':'100','loss_high_inr':'100'}]
  self.assertAlmostEqual(simulate(r,100,7)['mean'],100)
 def test_invalid_year_count_not_silently_used(self):
  with self.assertRaises((ValueError,IndexError)): simulate([],0,1)
if __name__=='__main__':unittest.main()

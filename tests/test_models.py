import sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from cliodynamics.models import *

class Models(unittest.TestCase):
    def test_growth(self): self.assertAlmostEqual(growth(10000,.02,10),12189.9442,places=3)
    def test_population(self): self.assertEqual(population_balance(100000,2000,1000,600,400),101200)
    def test_gini(self):
        self.assertAlmostEqual(gini([10,10,30]),4/15)
        self.assertAlmostEqual(gini([0,0,15]),2/3)
        self.assertAlmostEqual(gini([5,5,5]),0)
        with self.assertRaises(ValueError): gini([0,0])
    def test_debt(self): self.assertAlmostEqual(debt_next(.5,.06,.04,-.02),.5296153846)
    def test_pressure(self):
        self.assertAlmostEqual(educational_pressure(.7,.6,.2),.5)
        with self.assertRaises(ValueError): educational_pressure(1,2,0)
    def test_euler(self):
        expected=logistic_exact(100,.25,1000,10)
        low=abs(logistic_euler(100,.25,1000,20,.5)[-1]-expected)
        high=abs(logistic_euler(100,.25,1000,80,.125)[-1]-expected)
        self.assertLess(high,low)
    def test_map(self): self.assertAlmostEqual(logistic_map(.2,3,2)[-1],.7488)
    def test_agents(self):
        h=transfer_agents(); self.assertEqual(sum(h),400); self.assertGreaterEqual(min(h),0);self.assertEqual(h,transfer_agents())
    def test_diffusion(self): self.assertEqual(diffuse([("A","B"),("B","C")],"A"),{"A":0,"B":1,"C":2})
    def test_mae(self): self.assertAlmostEqual(mae([3,4,6],[2,6,5]),4/3)
if __name__=="__main__": unittest.main()

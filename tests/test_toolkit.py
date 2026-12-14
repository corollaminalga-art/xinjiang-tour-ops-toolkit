import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),".."))
from itinerary import estimate
from settlement import settle
class T(unittest.TestCase):
    def test_route(self): self.assertEqual(estimate("urumqi","turpan")["km"],180)
    def test_reverse(self): self.assertEqual(estimate("turpan","urumqi")["km"],180)
    def test_settle(self): self.assertEqual(settle(60000,18000,6000,8000,12000,3000,600)["profit"],12400)
if __name__=="__main__": unittest.main()

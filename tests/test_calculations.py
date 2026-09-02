import sys, unittest
sys.path.insert(0,'.')
from calculations.engineering_calcs import *

class EngineeringCalculationsTest(unittest.TestCase):
    def test_bandwidth(self): self.assertAlmostEqual(network_bandwidth(8,25),240)
    def test_storage(self): self.assertAlmostEqual(recording_storage_gb(8,2),7.2)
    def test_poe(self): self.assertAlmostEqual(poe_budget_watts([30,30,15,15,13,13,8]),148.8)
    def test_viewing_distance(self): self.assertAlmostEqual(viewing_distance_ft(75),9.375)
    def test_audio_delay(self): self.assertAlmostEqual(audio_delay_ms(18),16,places=2)
    def test_display_height(self): self.assertAlmostEqual(display_height_inches(75),36.77,places=2)

if __name__=='__main__': unittest.main()


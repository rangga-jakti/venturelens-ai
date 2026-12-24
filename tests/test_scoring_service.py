import unittest
from apps.analysis.services.scoring_service import SCORE_WEIGHTS, ScoringService

class ScoringServiceTests(unittest.TestCase):
    def setUp(self): self.service=ScoringService()
    def test_weights_sum_to_one(self): self.assertAlmostEqual(sum(SCORE_WEIGHTS.values()),1.0)
    def test_all_max_scores_100(self):
        self.assertEqual(self.service.compute_overall_score({k:100 for k in SCORE_WEIGHTS}),100)
    def test_missing_dimensions_default_to_50(self):
        self.assertEqual(self.service.compute_overall_score({}),50)
    def test_scores_are_clamped(self):
        self.assertEqual(self.service.compute_overall_score({k:999 for k in SCORE_WEIGHTS}),100)
        self.assertEqual(self.service.compute_overall_score({k:-5 for k in SCORE_WEIGHTS}),0)
if __name__=="__main__": unittest.main()

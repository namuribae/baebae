import unittest
from grade_utils import RUBRIC, checksum, totals, valid_scores, minimize_identifiers

class TestRubric(unittest.TestCase):
    def test_exact_seven(self):
        self.assertEqual(len(RUBRIC), 7)
        self.assertEqual([sum(1 for a,_,_ in RUBRIC if a==name) for name in dict.fromkeys(a for a,_,_ in RUBRIC)], [2,3,2])
    def test_score_restriction(self):
        self.assertTrue(valid_scores([0,10,0,10,0,10,10]))
        self.assertFalse(valid_scores([5]*7))
        self.assertFalse(valid_scores([10]*6))
        self.assertFalse(valid_scores([None]*7))
    def test_totals(self):
        self.assertEqual(totals([10,0,10,10,0,0,10]), {'난제 탐색 및 분석':10, '융합과학기술 탐색 및 해결 방안 설계':20, '해결 방안 구체화':10, '총점':40})
        self.assertIsNone(totals([None]*7))
        self.assertEqual(totals([10]*7)['총점'],70)
    def test_hash(self):
        self.assertNotEqual(checksum(b'first'),checksum(b'second'))
    def test_redact(self):
        self.assertNotIn('20301',minimize_identifiers('학번: 20301\n이름: 홍길동\n본문'))

if __name__ == '__main__': unittest.main()

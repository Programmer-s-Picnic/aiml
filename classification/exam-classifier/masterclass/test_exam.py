import unittest
import pandas as pd
from exam import read_policy, result
from ml_helpers import features

class ExamTests(unittest.TestCase):
    def test_policy(self):
        p=read_policy("three_subjects.csv")
        self.assertEqual(result({"Maths":40,"English":35,"Science":20},p),"Pass")
        self.assertEqual(result({"Maths":100,"English":34,"Science":50},p),"Fail")
        self.assertEqual(result({"Maths":90,"English":50,"Science":19},p),"Fail")
    def test_invalid(self):
        with self.assertRaises(ValueError):
            result({"Maths":39,"English":81,"Science":20},read_policy("three_subjects.csv"))
    def test_schema(self):
        self.assertEqual(len(read_policy("one_subject.csv")),1)
        self.assertEqual(len(read_policy("five_subjects.csv")),5)
        with self.assertRaises(ValueError):
            features(pd.DataFrame({"English":[81]}),["English"],{"English":80})

if __name__ == "__main__":
    unittest.main()

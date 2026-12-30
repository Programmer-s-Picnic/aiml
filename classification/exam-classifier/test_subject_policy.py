import tempfile
import unittest
from pathlib import Path
import pandas as pd
from policy import read_policy, exact_result, maximum_marks
from common import prepare_features

class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.policy = read_policy("exam_policy.csv")

    def test_individual_thresholds(self):
        self.assertEqual(exact_result({"Maths":40,"English":35,"Science":20,"Hindi":30,"History":30},self.policy),"Pass")
        self.assertEqual(exact_result({"Maths":100,"English":34,"Science":50,"Hindi":75,"History":60},self.policy),"Fail")
        self.assertEqual(exact_result({"Maths":100,"English":80,"Science":50,"Hindi":75,"History":29},self.policy),"Fail")

    def test_different_maxima_and_invalid_marks(self):
        marks={"Maths":39,"English":81,"Science":20,"Hindi":30,"History":30}
        with self.assertRaises(ValueError):
            exact_result(marks,self.policy)
        with self.assertRaises(ValueError):
            prepare_features(pd.DataFrame([marks]),list(self.policy),max_marks=maximum_marks(self.policy))

    def test_dynamic_schema_and_validation(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/"custom.csv"
            p.write_text("Subject,MaxMarks,PassMarks\nArt,25,9\nMusic,70,35\n")
            policy=read_policy(p)
            self.assertEqual(exact_result({"Art":9,"Music":35},policy),"Pass")
            p.write_text("Subject,MaxMarks,PassMarks\nArt,25,26\n")
            with self.assertRaises(ValueError):
                read_policy(p)

if __name__ == "__main__":
    unittest.main()

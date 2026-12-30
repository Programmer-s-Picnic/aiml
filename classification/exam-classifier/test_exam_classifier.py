import tempfile
import unittest
from pathlib import Path
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from common import read_subjects, get_result, prepare_features, save_model, load_model

class Tests(unittest.TestCase):
    def test_dynamic_schema(self):
        self.assertEqual(read_subjects("single_training.csv"), ["Maths"])
        self.assertEqual(len(read_subjects("multi_examples.csv")), 3)
        self.assertEqual(len(read_subjects("five_subjects.csv")), 5)

    def test_exact_rules(self):
        self.assertEqual(get_result([39]), "Fail")
        self.assertEqual(get_result([40]), "Pass")
        self.assertEqual(get_result([32,99,99]), "Fail")
        self.assertEqual(get_result([33,42,44]), "Fail")
        self.assertEqual(get_result([33,42,45]), "Pass")

    def test_columns_and_validation(self):
        df = pd.DataFrame({"Name":["Anita"],"Science":[70],"Maths":[90],"English":[82]})
        x = prepare_features(df, ["Maths","English","Science"], True)
        self.assertEqual(list(x.columns), ["Maths","English","Science","Minimum","Average"])
        self.assertEqual(x["Minimum"].iloc[0], 70)
        with self.assertRaises(ValueError):
            prepare_features(df, ["Hindi"])
        with self.assertRaises(ValueError):
            prepare_features(pd.DataFrame({"Maths":[101]}), ["Maths"])

    def test_pickle_roundtrip(self):
        df = pd.DataFrame({"Maths":[39,40]})
        model = DecisionTreeClassifier(random_state=42).fit(df,["Fail","Pass"])
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "model.pkl"
            save_model(path, model, ["Maths"])
            package = load_model(path)
            self.assertEqual(package["subjects"], ["Maths"])
            self.assertEqual(package["model"].predict(df).tolist(), ["Fail","Pass"])

if __name__ == "__main__":
    unittest.main()

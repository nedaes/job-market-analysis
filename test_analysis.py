import unittest
import pandas as pd
from analysis import clean
class JobTests(unittest.TestCase):
    def test_imputation(self):
        d=clean(pd.read_csv("data/demo.csv"))
        self.assertGreater(int(d.SalaryImputed.sum()),0)
        self.assertTrue(d.Salary.notna().all())
        self.assertTrue(d.DataRole.any())
        self.assertTrue(d.Remote.notna().all())
    def test_missing_schema(self):
        with self.assertRaises(ValueError):
            clean(pd.DataFrame({"Salary":[1]}))
if __name__=="__main__":unittest.main()

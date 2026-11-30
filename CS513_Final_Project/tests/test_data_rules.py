"""Regression checks for label and history leakage; no synthetic scores reported.

"""
# Course: CS 513; First Name: Sneh; Last Name: Nada; ID: 20047008.
import unittest
from unittest.mock import patch

import numpy as np
import pandas as pd

from src import build_table, common, prep


class DataRules(unittest.TestCase):
    def test_violations_strictly_before_filing_and_unknown_dates(self):
        table = pd.DataFrame({'bin': ['1000001'] * 2,
                              'filing_date': pd.to_datetime(['2020-01-02', None])})
        ecb = pd.DataFrame({'bin': ['1000001'] * 4,
                            'issue_date': ['20200101', '20200102', '20200103', '20191231'],
                            'severity': ['CLASS - 1', 'CLASS - 2', 'CLASS - 1', 'Non-Hazardous'],
                            'violation_type': ['Construction'] * 4})
        with patch.object(common, 'read_raw', return_value=ecb):
            result = build_table.add_violations(table)
        self.assertEqual(result.loc[0, 'v_total'], 2)
        self.assertEqual(result.loc[0, 'v_class1'], 1)
        self.assertTrue(np.isnan(result.loc[1, 'v_total']))

    def test_initial_label_does_not_use_current_status(self):
        raw = pd.DataFrame({'bin': ['1000001'] * 2, 'cycle': ['9'] * 2,
                            'filing_type': ['Initial', 'Amended'],
                            'filing_status': ['UNSAFE', 'SAFE'], 'current_status': ['SAFE'] * 2,
                            'borough': ['MANHATTAN'] * 2, 'block': ['1'] * 2, 'lot': ['10'] * 2,
                            'filing_date': ['2020-01-01', '2020-02-01']})
        with patch.object(common, 'read_raw', return_value=raw):
            result = build_table.load_filings()
        self.assertEqual(len(result), 1)
        self.assertEqual(result.iloc[0].is_unsafe, 1)
        self.assertEqual(result.iloc[0].bbl, '1000010010')

    def test_building_disjoint_holdout(self):
        frame = pd.DataFrame({'bin': np.repeat([str(i) for i in range(30)], 3),
                              'is_unsafe': np.tile([0, 1, 0], 30)})
        train, test = prep.split_by_building(frame)
        self.assertFalse(set(train.bin) & set(test.bin))
        self.assertEqual(len(train) + len(test), len(frame))


if __name__ == '__main__':
    unittest.main()

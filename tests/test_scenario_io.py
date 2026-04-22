import unittest
from unittest.mock import patch

import pandas as pd

from services.scenario_io import (
    ScenarioImportError,
    load_bgs_from_excel,
)


class TestScenarioIO(unittest.TestCase):
    @patch("services.scenario_io.pd.read_excel")
    def test_load_bgs_from_excel_importa_solo_fsk(self, mock_read_excel):
        mock_read_excel.return_value = pd.DataFrame(
            [
                {
                    "Ente": "FSK",
                    "Distanza Progressiva (m)": 100.0,
                    "User bits": "A10280200064",
                    "Telegramma ERTMS": "",
                },
                {
                    "Ente": "RM",
                    "Distanza Progressiva (m)": 200.0,
                    "User bits": "A10280200064",
                    "Telegramma ERTMS": "",
                },
                {
                    "Ente": "FSK",
                    "Distanza Progressiva (m)": 300.0,
                    "User bits": "",
                    "Telegramma ERTMS": "A10280200064",
                },
            ]
        )

        bgs = load_bgs_from_excel("fake.xls", object())
        self.assertEqual(len(bgs), 2)
        self.assertEqual(bgs[0].world_m, 100.0)
        self.assertEqual(bgs[1].world_m, 300.0)
        self.assertTrue(bgs[0].header)
        self.assertTrue(bgs[1].header)

    @patch("services.scenario_io.pd.read_excel")
    def test_load_bgs_from_excel_colonna_mancante(self, mock_read_excel):
        mock_read_excel.return_value = pd.DataFrame(
            [
                {
                    "Ente": "FSK",
                    "Distanza Progressiva (m)": 100.0,
                    "User bits": "A10280200064",
                }
            ]
        )

        with self.assertRaises(ScenarioImportError):
            load_bgs_from_excel("fake.xls", object())


if __name__ == "__main__":
    unittest.main()

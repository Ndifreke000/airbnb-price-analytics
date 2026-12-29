import sys
import unittest
from pathlib import Path
from statistics import mean

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from check_numbers import has_extract, listing_prices


class DashboardNumbers(unittest.TestCase):
    def test_six_bedroom_average_matches_dashboard(self):
        self.assertEqual(round(mean(listing_prices()), 1), 584.8)

    def test_only_five_listings_have_six_bedrooms(self):
        self.assertEqual(len(listing_prices()), 5)

    def test_workbook_carries_its_data(self):
        self.assertTrue(has_extract())


if __name__ == "__main__":
    unittest.main()

import csv
import io
import unittest
from main import run

class ProjectTests(unittest.TestCase):
    def test_sample(self):
        rows = list(csv.DictReader(io.StringIO("date,reading_m3\n2026-01-01,10\n2026-01-02,11\n2026-01-03,15\n")))
        result = run(rows)
        assert result['daily'][0]['m3']==1.0

if __name__ == "__main__":
    unittest.main()

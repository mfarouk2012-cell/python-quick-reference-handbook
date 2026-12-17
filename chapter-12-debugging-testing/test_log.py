import logging
import unittest

log = logging.getLogger("orders")

def check(row, number):
    if "qty" not in row:
        log.warning("Row %d missing qty", number)

class TestLog(unittest.TestCase):
    def test_missing(self):
        row = {"token": "sample-only"}
        with self.assertLogs(log, "WARNING") as seen:
            check(row, 7)
        self.assertEqual(seen.output, [
            "WARNING:orders:Row 7 missing qty"
        ])

import unittest

class Check(unittest.TestCase):
    def test_sum(self):
        self.assertEqual(sum([2, 3]), 5)

result = Check("test_sum").run()
print(result.testsRun, result.wasSuccessful())

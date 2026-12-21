import unittest
from civic_pulse import BASE_URL

class TestCivicPulse(unittest.TestCase):
    def test_base_url(self):
        self.assertTrue(BASE_URL.startswith("https://"))

if __name__ == "__main__":
    unittest.main()

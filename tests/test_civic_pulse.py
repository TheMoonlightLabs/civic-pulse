import argparse
import unittest
import civic_pulse


class TestCivicPulseCLI(unittest.TestCase):
    def test_build_path_climate(self):
        args = argparse.Namespace(cmd="climate", lat="38.9072", lon="-77.0369")
        self.assertEqual(civic_pulse.build_path(args), "/climate?lat=38.9072&lon=-77.0369")

    def test_build_path_air(self):
        args = argparse.Namespace(cmd="air", lat="38.9072", lon="-77.0369")
        self.assertEqual(civic_pulse.build_path(args), "/air?lat=38.9072&lon=-77.0369")

    def test_build_path_hazards(self):
        args = argparse.Namespace(cmd="hazards")
        self.assertEqual(civic_pulse.build_path(args), "/hazards")

    def test_build_path_gov(self):
        args = argparse.Namespace(cmd="gov", query="clean energy")
        self.assertEqual(civic_pulse.build_path(args), "/gov?q=clean%20energy")


if __name__ == "__main__":
    unittest.main()

"""
Unit tests for the object detection module.

These tests check the detector module
without requiring a real camera.
"""

import unittest


class TestObjectDetector(unittest.TestCase):

    def test_detector_module_exists(self):
        """Check that the detector module can be imported."""

        try:
            from src import detector
            self.assertIsNotNone(detector)

        except ImportError:
            self.fail("Detector module could not be imported")


if __name__ == "__main__":
    unittest.main()

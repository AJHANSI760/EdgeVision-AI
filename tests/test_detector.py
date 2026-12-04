
"""
Unit tests for the object detection module.

These tests use mock objects and do not require
a real camera or downloaded YOLO model.
"""

import unittest
from unittest.mock import patch

import numpy as np

from src.detector import ObjectDetector


class TestObjectDetector(unittest.TestCase):

    def setUp(self):
        self.detector = ObjectDetector()

    def test_detector_initial_state(self):
        """Check the detector's initial state."""

        self.assertIsNone(self.detector.model)
        self.assertFalse(self.detector.is_loaded)

    def test_model_loading(self):
        """Check model loading without downloading YOLO."""

        fake_model = object()

        with patch("src.detector.YOLO", return_value=fake_model) as mock_yolo:
            self.detector.load_model("test-model.pt")

            mock_yolo.assert_called_once_with("test-model.pt")

        self.assertTrue(self.detector.is_loaded)
        self.assertIs(self.detector.model, fake_model)

    def test_detection_before_model_loading(self):
        """Detection should fail if the model is not loaded."""

        frame = np.zeros((100, 100, 3))

        with self.assertRaises(RuntimeError):
            self.detector.detect_objects(frame)

    def test_person_detection_extraction(self):
        """Check that person detections are extracted correctly."""

        class FakeBox:
            cls = [0]
            conf = [0.95]
            xyxy = [np.array([100, 120, 300, 400])]

        class FakeResult:
            names = {0: "person"}
            boxes = [FakeBox()]

        detections = self.detector.get_person_detections(
            [FakeResult()]
        )

        self.assertEqual(len(detections), 1)
        self.assertEqual(detections[0]["class"], "person")
        self.assertEqual(detections[0]["confidence"], 0.95)
        self.assertEqual(
            detections[0]["coordinates"],
            [100, 120, 300, 400]
        )

    def test_non_person_objects_are_ignored(self):
        """Check that non-person objects are ignored."""

        class FakeBox:
            cls = [2]
            conf = [0.90]
            xyxy = [np.array([50, 60, 200, 250])]

        class FakeResult:
            names = {2: "car"}
            boxes = [FakeBox()]

        detections = self.detector.get_person_detections(
            [FakeResult()]
        )

        self.assertEqual(len(detections), 0)


if __name__ == "__main__":
    unittest.main()

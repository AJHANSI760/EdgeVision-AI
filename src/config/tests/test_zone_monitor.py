
"""
Tests for the Restricted-Zone Monitoring Module.
"""

import unittest

from src.zone_monitor import ZoneMonitor


class TestZoneMonitor(unittest.TestCase):

    def setUp(self):
        # Define a restricted rectangular area.
        self.zone = ZoneMonitor((100, 100, 500, 400))

    def test_person_inside_zone(self):
        coordinates = [200, 150, 300, 350]

        result = self.zone.is_inside_zone(coordinates)

        self.assertTrue(result)

    def test_person_outside_zone(self):
        coordinates = [600, 500, 700, 650]

        result = self.zone.is_inside_zone(coordinates)

        self.assertFalse(result)

    def test_person_detection_generates_alert(self):
        detections = [
            {
                "class": "person",
                "confidence": 0.95,
                "coordinates": [200, 150, 300, 350]
            }
        ]

        alerts = self.zone.check_person(detections)

        self.assertEqual(len(alerts), 1)
        self.assertEqual(
            alerts[0]["event"],
            "Restricted Zone Entry"
        )

    def test_non_person_is_ignored(self):
        detections = [
            {
                "class": "car",
                "confidence": 0.90,
                "coordinates": [200, 150, 300, 350]
            }
        ]

        alerts = self.zone.check_person(detections)

        self.assertEqual(len(alerts), 0)


if __name__ == "__main__":
    unittest.main()

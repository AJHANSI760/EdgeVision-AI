"""
Tests for the Restricted-Zone Monitoring Module.
"""

import unittest

from src.zone_monitor import ZoneMonitor


class TestZoneMonitor(unittest.TestCase):

    def setUp(self):
        self.zone = ZoneMonitor((100, 100, 500, 400))

    def test_person_inside_zone(self):
        coordinates = [200, 150, 300, 350]
        self.assertTrue(self.zone.is_inside_zone(coordinates))

    def test_person_outside_zone(self):
        coordinates = [600, 500, 700, 650]
        self.assertFalse(self.zone.is_inside_zone(coordinates))

    def test_person_inside_zone_generates_alert(self):
        detections = [{
            "class": "person",
            "confidence": 0.95,
            "coordinates": [200, 150, 300, 350]
        }]

        alerts = self.zone.check_person(detections)

        self.assertEqual(len(alerts), 1)
        self.assertEqual(
            alerts[0]["event"],
            "Restricted Zone Entry"
        )
        self.assertEqual(alerts[0]["object"], "person")

    def test_non_person_is_ignored(self):
        detections = [{
            "class": "car",
            "confidence": 0.90,
            "coordinates": [200, 150, 300, 350]
        }]

        alerts = self.zone.check_person(detections)

        self.assertEqual(len(alerts), 0)


if __name__ == "__main__":
    unittest.main()


"""
Unit tests for the Restricted-Zone Monitoring Module.
"""

import unittest

from src.zone_monitor import ZoneMonitor


class TestZoneMonitor(unittest.TestCase):

    def setUp(self):
        """Create a sample restricted area."""

        self.zone = ZoneMonitor((100, 100, 500, 400))

    def test_person_inside_zone(self):
        """Check whether a person inside the zone is detected."""

        coordinates = [200, 150, 300, 350]

        result = self.zone.is_inside_zone(coordinates)

        self.assertTrue(result)

    def test_person_outside_zone(self):
        """Check whether a person outside the zone is ignored."""

        coordinates = [600, 500, 700, 650]

        result = self.zone.is_inside_zone(coordinates)

        self.assertFalse(result)

    def test_person_inside_zone_generates_alert(self):
        """Check whether entering the zone generates an alert."""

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
        self.assertEqual(alerts[0]["object"], "person")

    def test_non_person_is_ignored(self):
        """Check whether vehicles are ignored."""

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


"""
Restricted-Zone Monitoring Module
Checks whether a detected person enters a restricted area.
"""


class ZoneMonitor:
    """Monitors a defined restricted zone."""

    def __init__(self, zone):
        self.zone = zone

    def is_inside_zone(self, coordinates):
        """Check whether an object's center is inside the zone."""

        x1, y1, x2, y2 = coordinates

        center_x = (x1 + x2) / 2
        center_y = (y1 + y2) / 2

        zone_x1, zone_y1, zone_x2, zone_y2 = self.zone

        return (
            zone_x1 <= center_x <= zone_x2
            and zone_y1 <= center_y <= zone_y2
        )

    def check_person(self, detections):
        """Identify people entering the restricted zone."""

        alerts = []

        for detection in detections:

            if detection["class"] != "person":
                continue

            coordinates = detection["coordinates"]

            if self.is_inside_zone(coordinates):
                alerts.append({
                    "event": "Restricted Zone Entry",
                    "object": "person",
                    "confidence": detection["confidence"],
                    "coordinates": coordinates
                })

        return alerts

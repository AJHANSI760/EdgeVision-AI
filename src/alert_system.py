
"""
Alert System Module
Records restricted-zone security events.
"""

import json
from datetime import datetime
from pathlib import Path


class AlertSystem:
    """Creates and stores security alerts."""

    def __init__(self, log_file="results/alerts.json"):
        self.log_file = Path(log_file)
        self.log_file.parent.mkdir(parents=True, exist_ok=True)

    def create_alert(self, detection):
        """Create an alert from a person detection."""

        alert = {
            "event": "Restricted Zone Entry",
            "object": detection["class"],
            "confidence": detection["confidence"],
            "coordinates": detection["coordinates"],
            "timestamp": datetime.now().isoformat()
        }

        self.save_alert(alert)

        return alert

    def save_alert(self, alert):
        """Save an alert in a JSON file."""

        alerts = []

        if self.log_file.exists():
            with open(self.log_file, "r", encoding="utf-8") as file:
                try:
                    alerts = json.load(file)
                except json.JSONDecodeError:
                    alerts = []

        alerts.append(alert)

        with open(self.log_file, "w", encoding="utf-8") as file:
            json.dump(alerts, file, indent=4)

        print("Security alert recorded.")

    def get_alerts(self):
        """Retrieve previously recorded alerts."""

        if not self.log_file.exists():
            return []

        with open(self.log_file, "r", encoding="utf-8") as file:
            return json.load(file)

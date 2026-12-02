
"""
Configuration settings for EdgeVision-AI.
"""

# Project information
PROJECT_NAME = "EdgeVision-AI"
PROJECT_VERSION = "1.0.0"

# Object detection settings
CONFIDENCE_THRESHOLD = 0.50

# Restricted zone coordinates
# Format: (x_min, y_min, x_max, y_max)
ZONE_COORDINATES = (100, 100, 500, 400)

# Video input settings
VIDEO_SOURCE = 0

# Alert settings
ALERT_ENABLED = True

# Detection classes
TARGET_CLASSES = ["person"]

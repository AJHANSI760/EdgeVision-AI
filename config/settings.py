
"""
EdgeVision AI Configuration
Central location for application settings.
"""

# Project information
PROJECT_NAME = "EdgeVision-AI"
PROJECT_VERSION = "1.0.0"

# Object detection settings
MODEL_NAME = "yolov8n.pt"
CONFIDENCE_THRESHOLD = 0.50
TARGET_CLASSES = ["person"]

# Camera and video settings
CAMERA_INDEX = 0
VIDEO_SOURCE = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# Restricted-zone coordinates
# Format: (x_min, y_min, x_max, y_max)
RESTRICTED_ZONE = (100, 100, 500, 400)
ZONE_COORDINATES = RESTRICTED_ZONE

# Alert settings
ALERT_ENABLED = True
ALERT_LOG_FILE = "results/alerts.json"

# Performance settings
ENABLE_PERFORMANCE_MONITORING = True

# Output settings
SAVE_DETECTION_IMAGES = True
OUTPUT_DIRECTORY = "results"

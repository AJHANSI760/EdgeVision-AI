
"""
EdgeVision AI Configuration
Central location for application settings.
"""

# Application information
PROJECT_NAME = "EdgeVision AI"
VERSION = "1.0.0"

# Object detection settings
MODEL_NAME = "yolov8n.pt"
CONFIDENCE_THRESHOLD = 0.50

# Camera settings
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# Restricted-zone coordinates
# Format: (x1, y1, x2, y2)
RESTRICTED_ZONE = (100, 100, 500, 400)

# Performance settings
ENABLE_PERFORMANCE_MONITORING = True

# Alert settings
ALERT_LOG_FILE = "results/alerts.json"

# Output settings
SAVE_DETECTION_IMAGES = True
OUTPUT_DIRECTORY = "results"

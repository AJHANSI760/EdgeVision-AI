
"""
Object Detection Module
Responsible for detecting objects in video frames.
"""

from ultralytics import YOLO
from config.settings import CONFIDENCE_THRESHOLD, TARGET_CLASSES


class ObjectDetector:
    """Manages object detection operations."""

    def __init__(self):
        self.model = None
        self.model_name = "YOLO"
        self.is_loaded = False

    def load_model(self, model_path):
        """Load the object detection model."""

        try:
            self.model = YOLO(model_path)
            self.is_loaded = True

            print("YOLO model loaded successfully.")

        except Exception as error:
            raise RuntimeError(
                f"Unable to load YOLO model: {error}"
            ) from error

    def detect_objects(self, frame):
        """Detect objects in a video frame."""

        if not self.is_loaded:
            raise RuntimeError("Detection model is not loaded.")

        results = self.model(
            frame,
            conf=CONFIDENCE_THRESHOLD
        )

        return results

    def get_person_detections(self, results):
        """Extract target-class detections from model results."""

        detections = []

        for result in results:
            for box in result.boxes:

                class_id = int(box.cls[0])
                class_name = result.names[class_id]

                if class_name not in TARGET_CLASSES:
                    continue

                detections.append({
                    "class": class_name,
                    "confidence": float(box.conf[0]),
                    "coordinates": box.xyxy[0].tolist()
                })

        return detections


"""
Object Detection Module
Responsible for detecting objects in video frames.
"""

class ObjectDetector:
    """Manages object detection operations."""

    def __init__(self):
        self.model = None
        self.model_name = "YOLO"
        self.is_loaded = False

    def load_model(self, model_path):
        """Load the object detection model."""
        try:
            from ultralytics import YOLO

            self.model = YOLO(model_path)
            self.is_loaded = True

            print("YOLO model loaded successfully.")

        except Exception as error:
            raise RuntimeError(
                f"Unable to load YOLO model: {error}"
            )

    def detect_objects(self, frame):
        """Detect objects in a video frame."""

        if not self.is_loaded:
            raise RuntimeError("Detection model is not loaded.")

        results = self.model(frame)

        return results

    def get_person_detections(self, results):
        """Extract person detections from model results."""

        person_detections = []

        for result in results:
            for box in result.boxes:

                class_id = int(box.cls[0])

                if class_id == 0:
                    person_detections.append({
                        "class": "person",
                        "confidence": float(box.conf[0]),
                        "coordinates": box.xyxy[0].tolist()
                    })

        return person_detections

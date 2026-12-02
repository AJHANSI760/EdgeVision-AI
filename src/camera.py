
"""
Camera Module
Handles video input for EdgeVision AI.
"""

import cv2


class Camera:
    """Manages camera initialization and video frame capture."""

    def __init__(self, camera_index=0):
        self.camera_index = camera_index
        self.capture = None

    def start(self):
        """Initialize the camera."""
        self.capture = cv2.VideoCapture(self.camera_index)

        if not self.capture.isOpened():
            raise RuntimeError("Unable to access the camera.")

        print("Camera started successfully.")

    def get_frame(self):
        """Capture one video frame."""
        if self.capture is None:
            raise RuntimeError("Camera has not been started.")

        success, frame = self.capture.read()

        if not success:
            return None

        return frame

    def stop(self):
        """Release the camera."""
        if self.capture is not None:
            self.capture.release()
            self.capture = None

        print("Camera stopped.")

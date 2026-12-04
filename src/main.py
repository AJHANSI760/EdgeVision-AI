
"""
EdgeVision AI
Main application entry point.

Author: A. JHANSI
"""

import sys
import time
from pathlib import Path

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import cv2

from src.camera import Camera
from src.detector import ObjectDetector
from src.zone_monitor import ZoneMonitor
from src.alert_system import AlertSystem
from src.performance import PerformanceMonitor

from config.settings import (
    MODEL_NAME,
    CONFIDENCE_THRESHOLD,
    RESTRICTED_ZONE,
    ALERT_LOG_FILE,
    ALERT_ENABLED,
    ENABLE_PERFORMANCE_MONITORING,
    FRAME_WIDTH,
    FRAME_HEIGHT
)


def main():
    """Run the EdgeVision AI application."""

    print("=" * 45)
    print("          EDGEVISION AI")
    print("=" * 45)

    camera = Camera()
    detector = ObjectDetector()
    zone_monitor = ZoneMonitor(RESTRICTED_ZONE)
    alert_system = AlertSystem(ALERT_LOG_FILE)
    performance = PerformanceMonitor()

    try:
        # Load YOLO model
        print("\nLoading YOLO model...")
        detector.load_model(MODEL_NAME)

        # Start camera
        camera.start()

        camera.capture.set(
            cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH
        )
        camera.capture.set(
            cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT
        )

        print("\nCamera started.")
        print("EdgeVision AI is running.")
        print("Press Q to quit.")

        while True:

            frame = camera.get_frame()

            if frame is None:
                print("Unable to read camera frame.")
                break

            # Measure detection inference time
            start_time = time.perf_counter()

            results = detector.detect_objects(frame)

            inference_time = time.perf_counter() - start_time

            # Extract person detections
            detections = detector.get_person_detections(results)

            # Check restricted-zone entries
            alerts = zone_monitor.check_person(detections)

            # Save security alerts
            if ALERT_ENABLED:
                for alert in alerts:
                    alert_system.create_alert(alert)

            # Draw restricted zone
            zone_x1, zone_y1, zone_x2, zone_y2 = RESTRICTED_ZONE

            cv2.rectangle(
                frame,
                (zone_x1, zone_y1),
                (zone_x2, zone_y2),
                (0, 0, 255),
                2
            )

            cv2.putText(
                frame,
                "RESTRICTED ZONE",
                (zone_x1, max(zone_y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 255),
                2
            )

            # Draw detected people
            for detection in detections:

                x1, y1, x2, y2 = map(
                    int, detection["coordinates"]
                )

                confidence = detection["confidence"]

                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

                label = f"Person: {confidence:.2f}"

                cv2.putText(
                    frame,
                    label,
                    (x1, max(y1 - 10, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 255, 0),
                    2
                )

            # Update performance measurements
            if ENABLE_PERFORMANCE_MONITORING:

                performance.record_frame(inference_time)
                metrics = performance.get_metrics()

                cv2.putText(
                    frame,
                    f"FPS: {metrics['fps']}",
                    (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (255, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    f"Latency: {metrics['average_latency_ms']} ms",
                    (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (255, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    f"RAM: {metrics['memory_usage_mb']} MB",
                    (10, 90),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (255, 255, 0),
                    2
                )

            # Display output
            cv2.imshow("EdgeVision AI", frame)

            # Exit when Q is pressed
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    except Exception as error:
        print(f"\nApplication error: {error}")

    finally:
        camera.stop()
        cv2.destroyAllWindows()

        print("\nEdgeVision AI stopped.")


if __name__ == "__main__":
    main()

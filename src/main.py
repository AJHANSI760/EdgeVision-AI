
"""
EdgeVision AI
Main application entry point.

Author: A. JHANSI
"""

import cv2
import time

from src.camera import Camera
from src.detector import ObjectDetector
from src.zone_monitor import ZoneMonitor
from src.alert_system import AlertSystem
from src.performance import PerformanceMonitor

from config.settings import (
    MODEL_NAME,
    RESTRICTED_ZONE,
    ALERT_LOG_FILE,
    ALERT_ENABLED,
    ENABLE_PERFORMANCE_MONITORING,
    FRAME_WIDTH,
    FRAME_HEIGHT
)


def main():

    print("=" * 45)
    print("          EDGEVISION AI")
    print("=" * 45)

    camera = Camera()
    detector = ObjectDetector()
    zone_monitor = ZoneMonitor(RESTRICTED_ZONE)
    alert_system = AlertSystem(ALERT_LOG_FILE)
    performance = PerformanceMonitor()

    try:
        # Load the YOLO model
        print("\nLoading YOLO model...")
        detector.load_model(MODEL_NAME)

        # Start the camera
        camera.start()

        camera.capture.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
        camera.capture.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

        print("\nEdgeVision AI is running.")
        print("Press Q to quit.")

        while True:

            frame = camera.get_frame()

            if frame is None:
                print("Unable to read camera frame.")
                break

            # Measure detection processing time
            start_time = time.perf_counter()

            results = detector.detect_objects(frame)

            inference_time = time.perf_counter() - start_time

            detections = detector.get_person_detections(results)

            # Check restricted-zone entries
            alerts = zone_monitor.check_person(detections)

            # Record security alerts
            if ALERT_ENABLED:
                for alert in alerts:
                    alert_system.create_alert(alert)

            # Draw restricted zone
            x1, y1, x2, y2 = RESTRICTED_ZONE

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 0, 255),
                2
            )

            # Draw detected people
            for detection in detections:

                bx1, by1, bx2, by2 = map(
                    int, detection["coordinates"]
                )

                cv2.rectangle(
                    frame,
                    (bx1, by1),
                    (bx2, by2),
                    (0, 255, 0),
                    2
                )

                label = (
                    f"Person: {detection['confidence']:.2f}"
                )

                cv2.putText(
                    frame,
                    label,
                    (bx1, max(by1 - 10, 20)),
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
                    0.7,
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

            # Display camera output
            cv2.imshow("EdgeVision AI", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    except Exception as error:
        print(f"\nApplication error: {error}")

    finally:
        camera.stop()
        cv2.destroyAllWindows()

        print("\nEdgeVision AI stopped.")
        print("Thank you for using EdgeVision AI.")


if __name__ == "__main__":
    main()

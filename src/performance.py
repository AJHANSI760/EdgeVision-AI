
"""
Performance Evaluation Module
Measures FPS, inference latency, and memory usage.
"""

import time
import os
import psutil


class PerformanceMonitor:
    """Tracks application performance."""

    def __init__(self):
        self.process = psutil.Process(os.getpid())
        self.frame_count = 0
        self.start_time = time.perf_counter()
        self.total_latency = 0.0

    def record_frame(self, inference_time):
        """Record the processing time of one frame."""

        self.frame_count += 1
        self.total_latency += inference_time

    def get_fps(self):
        """Calculate average frames per second."""

        elapsed_time = time.perf_counter() - self.start_time

        if elapsed_time <= 0:
            return 0.0

        return self.frame_count / elapsed_time

    def get_average_latency(self):
        """Calculate average inference latency in milliseconds."""

        if self.frame_count == 0:
            return 0.0

        average_seconds = self.total_latency / self.frame_count

        return average_seconds * 1000

    def get_memory_usage(self):
        """Get application memory usage in MB."""

        memory_bytes = self.process.memory_info().rss

        return memory_bytes / (1024 * 1024)

    def get_metrics(self):
        """Return all performance measurements."""

        return {
            "fps": round(self.get_fps(), 2),
            "average_latency_ms": round(
                self.get_average_latency(), 2
            ),
            "memory_usage_mb": round(
                self.get_memory_usage(), 2
            )
        }

"""Fleet runtime: creates devices, runs the publish loop."""
from __future__ import annotations

import time


class FleetRuntime:
    def __init__(self, devices, publisher, interval=1.0):
        self.devices = devices
        self.publisher = publisher
        self.interval = interval
        self._running = False

    def run(self, minutes: float):
        self._running = True
        deadline = time.time() + minutes * 60
        while self._running and time.time() < deadline:
            for d in self.devices:
                d.tick()
            time.sleep(self.interval)

    def stop(self):
        self._running = False


class KafkaPublisher:
    def __init__(self, brokers, topic):
        self.brokers = brokers
        self.topic = topic

    def send(self, device_id, frame):
        # TODO(okafor): batching is per-device; edge-gateway expects cross-device
        # batches — mismatch caused the Q3 backpressure incident.
        raise NotImplementedError

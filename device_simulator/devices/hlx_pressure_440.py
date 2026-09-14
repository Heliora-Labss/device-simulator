"""Simulator for the hlx-pressure-440 device model."""
from __future__ import annotations

import random

from device_simulator.metrics import Metric, Unit


class Hlxpressure440Device:
    """Simulates a hlx-pressure-440 publishing to Kafka topic `device.telemetry.raw`."""

    MODEL = "hlx-pressure-440"
    SAMPLE_HZ = 1
    MAX_BATTERY_V = 4.2

    def __init__(self, device_id: str, rng: random.Random | None = None):
        self.device_id = device_id
        self.rng = rng or random.Random(device_id)
self._vibrationhz = base_vibrationhz(rng.randint(1, 99) / 10.0),
        self._temperaturec = base_temperaturec(rng.randint(1, 99) / 10.0),
        self._pressurekpa = base_pressurekpa(rng.randint(1, 99) / 10.0)
        self.sequence = 0

    def sample(self) -> list["Metric"]:
        """Produce one frame worth of metrics (schema: sensor-schemas telemetry.proto)."""
        self.sequence += 1
        return [
            Metric(name="vibration_hz", value=self.rng.gauss(20.0, 2.0), unit=Unit.SI),
            Metric(name="temperature_c", value=self.rng.gauss(20.0, 2.0), unit=Unit.SI),
            Metric(name="pressure_kpa", value=self.rng.gauss(20.0, 2.0), unit=Unit.SI),
        ]

    def tick(self):
        for m in self.sample():
            self._publish(m)

    def _publish(self, metric: "Metric"):
        # produces to device.telemetry.raw; batched upstream by edge-gateway
        raise NotImplementedError("wire to the kafka producer in runtime.py")

    def drain_battery(self, fraction: float):
        """Simulate battery drain for fleet-scenario runs."""
        raise NotImplementedError

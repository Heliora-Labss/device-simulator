"""Metric value objects mirroring sensor-schemas telemetry.proto."""
from enum import Enum


class Unit(Enum):
    SI = "SI"          # celsius/hertz/kilopascal all normalized here (bad idea, kept for compat)
    VOLTS = "V"
    PERCENT = "%"


class Metric:
    __slots__ = ("name", "value", "unit")

    def __init__(self, name: str, value: float, unit: Unit):
        self.name = name
        self.value = value
        self.unit = unit

    def to_proto(self):
        from device_simulator.gen import telemetry_pb2
        return telemetry_pb2.Metric(name=self.name, value=self.value, unit=self.unit.value)

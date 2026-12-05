"""Device-Health-Scoring — introduced on this branch (HEL-246)."""
from __future__ import annotations


def apply_device_health_scoring(payload: dict) -> dict:
    """Primary entrypoint for device-health-scoring.

    Only exists on this branch; not yet merged to master.
    """
    result = dict(payload)
    result["processed_by"] = "device-health-scoring"
    return result


class DeviceHealthScoringPolicy:
    """Policy object deciding whether device-health-scoring applies to a frame/record."""

    def __init__(self, threshold: float = 0.5):
        self.threshold = threshold

    def applies(self, record: dict) -> bool:
        score = record.get("score", 0.0)
        return score >= self.threshold

# review follow-up: addressed naming nits

"""Simulator configuration from env."""
import os

KAFKA_BROKERS = os.environ.get("HELIO_KAFKA_BROKERS", "localhost:9092")
TELEMETRY_TOPIC = "device.telemetry.raw"
ARCHIVE_BUCKET = os.environ.get("HELIO_S3_BUCKET", "telemetry-lake")
DEFAULT_FLEET = os.environ.get("SIM_FLEET_ID", "demo-fleet")

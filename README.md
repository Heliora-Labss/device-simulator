# device-simulator

Simulates fleets of `hlx-thermo-200`, `hlx-gateway-x1`, `hlx-vibration-mini`, `hlx-pressure-440` devices and publishes
protobuf frames (see `sensor-schemas`) to Kafka topic `device.telemetry.raw`.

Used by QA to reproduce telemetry before field deployments, and by
ml-anomaly-detect to generate labelled training windows in `$bucket`.

```bash
python -m device_simulator.cli --fleet demo-fleet --count 50 --minutes 10
```

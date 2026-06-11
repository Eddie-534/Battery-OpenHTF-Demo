# Architecture Notes

## Intent

This demo uses OpenHTF to express battery test logic as a sequence of explicit test steps.

## Core OpenHTF mapping

- `Test`: the whole battery test recipe
- `Phase`: one battery test step
- `Measurement`: threshold-based pass/fail data
- `Plug`: the battery/device access layer

## Data flow

1. `run_test.py` configures the scenario and output path.
2. `MockBatteryPlug` loads fixed scenario telemetry.
3. Each phase reads from the plug and records measurements.
4. OpenHTF validates measurements against thresholds.
5. `export_report` writes interview-friendly artifacts.

## Why this structure is interview-friendly

- The plug models how a real instrument layer would be isolated.
- The phases look like standard operating test steps.
- The criteria file makes threshold changes explicit.
- The output files make it easy to demo pass/fail behavior.

## How to extend toward real hardware

- Replace `MockBatteryPlug` methods with serial, CAN, SCPI, or BMS API calls.
- Keep the same phase structure and criteria management.
- Add device initialization, retries, and operator prompts as needed.

#!/usr/bin/env python3
"""Run the local battery OpenHTF demo."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
LOCAL_SITE_PACKAGES = PROJECT_ROOT / ".packages"
if LOCAL_SITE_PACKAGES.exists():
    sys.path.insert(0, str(LOCAL_SITE_PACKAGES))

import openhtf as htf

from battery_demo.phases.charge_step import charge_step
from battery_demo.phases.discharge_step import discharge_step
from battery_demo.phases.export_report import export_report
from battery_demo.phases.final_judgement import final_judgement
from battery_demo.phases.read_ocv import read_ocv
from battery_demo.phases.station_setup import station_setup
from battery_demo.phases.temperature_check import temperature_check
from battery_demo.plugs.mock_battery import MockBatteryPlug

try:
    from openhtf.output.callbacks.json_factory import OutputToJSON
except Exception:  # pragma: no cover - fallback for package/API differences
    OutputToJSON = None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run a local battery test step demo with OpenHTF."
    )
    parser.add_argument(
        "--scenario",
        choices=["normal", "over_temp", "low_voltage"],
        default="normal",
        help="Mock scenario to execute.",
    )
    parser.add_argument(
        "--dut-id",
        default="BATTERY-DEMO-001",
        help="Logical DUT identifier used in the test record.",
    )
    parser.add_argument(
        "--output-root",
        default=str(PROJECT_ROOT / "sample_output"),
        help="Directory that stores test records and exported summaries.",
    )
    return parser.parse_args()


def build_output_callback(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)

    if OutputToJSON is not None:
        return OutputToJSON(str(output_dir / "record.json"), indent=2)

    def fallback_callback(test_record):
        with (output_dir / "record.json").open("w", encoding="utf-8") as handle:
            json.dump(test_record.as_base_types(), handle, indent=2, ensure_ascii=False)

    return fallback_callback


def main() -> None:
    args = parse_args()

    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    run_id = f"{run_id}_{args.scenario}"
    output_dir = Path(args.output_root).expanduser().resolve() / run_id

    MockBatteryPlug.configure(
        scenario=args.scenario,
        output_dir=output_dir,
        run_id=run_id,
    )

    test = htf.Test(
        station_setup,
        read_ocv,
        charge_step,
        discharge_step,
        temperature_check,
        final_judgement,
        export_report,
        test_name="battery_openhtf_demo",
    )
    test.add_output_callbacks(build_output_callback(output_dir))
    test.execute(lambda: f"{args.dut_id}-{args.scenario}")

    print(f"Scenario: {args.scenario}")
    print(f"Output directory: {output_dir}")
    print(f"Summary file: {output_dir / 'summary.json'}")


if __name__ == "__main__":
    main()

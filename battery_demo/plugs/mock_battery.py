"""Mock battery plug for local OpenHTF development."""

from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from pathlib import Path
from typing import ClassVar

import openhtf as htf


@dataclass(frozen=True)
class ScenarioData:
    ocv_v: float
    charge_current_a: float
    charge_end_voltage_v: float
    discharge_end_voltage_v: float
    temperature_c: float


SCENARIO_FIXTURES = {
    "normal": ScenarioData(
        ocv_v=3.87,
        charge_current_a=1.12,
        charge_end_voltage_v=4.18,
        discharge_end_voltage_v=3.24,
        temperature_c=31.4,
    ),
    "over_temp": ScenarioData(
        ocv_v=3.90,
        charge_current_a=1.08,
        charge_end_voltage_v=4.16,
        discharge_end_voltage_v=3.22,
        temperature_c=49.2,
    ),
    "low_voltage": ScenarioData(
        ocv_v=3.41,
        charge_current_a=0.95,
        charge_end_voltage_v=3.92,
        discharge_end_voltage_v=2.84,
        temperature_c=29.6,
    ),
}


class MockBatteryPlug(htf.plugs.BasePlug):
    """Local mock for a battery DUT or its test interface."""

    _scenario: ClassVar[str] = "normal"
    _output_dir: ClassVar[Path] = Path("sample_output")
    _run_id: ClassVar[str] = "local-run"

    @classmethod
    def configure(cls, scenario: str, output_dir: Path, run_id: str) -> None:
        cls._scenario = scenario
        cls._output_dir = output_dir
        cls._run_id = run_id

    def __init__(self) -> None:
        self.scenario = self._scenario
        self.output_dir = self._output_dir
        self.run_id = self._run_id
        self.connected = False
        self.fixture = SCENARIO_FIXTURES[self.scenario]
        self.phase_results = {}
        self.telemetry_rows = []

    def connect(self) -> bool:
        self.connected = True
        return self.connected

    def tearDown(self) -> None:
        self.connected = False

    def record_phase(self, phase_name: str, **values) -> None:
        row = {"phase": phase_name, **values}
        self.telemetry_rows.append(row)
        self.phase_results[phase_name] = values

    def read_ocv(self) -> float:
        return self.fixture.ocv_v

    def charge(self) -> tuple[float, float]:
        return self.fixture.charge_current_a, self.fixture.charge_end_voltage_v

    def discharge(self) -> float:
        return self.fixture.discharge_end_voltage_v

    def read_temperature(self) -> float:
        return self.fixture.temperature_c

    def export_summary(self, dut_id: str, overall_pass: bool) -> None:
        self.output_dir.mkdir(parents=True, exist_ok=True)

        summary = {
            "run_id": self.run_id,
            "dut_id": dut_id,
            "scenario": self.scenario,
            "overall_pass": overall_pass,
            "phase_results": self.phase_results,
        }

        with (self.output_dir / "summary.json").open("w", encoding="utf-8") as handle:
            json.dump(summary, handle, indent=2, ensure_ascii=False)

        if self.telemetry_rows:
            fieldnames = sorted({key for row in self.telemetry_rows for key in row.keys()})
            with (self.output_dir / "telemetry.csv").open(
                "w", encoding="utf-8", newline=""
            ) as handle:
                writer = csv.DictWriter(handle, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(self.telemetry_rows)

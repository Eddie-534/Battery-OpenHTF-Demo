"""Discharge step phase."""

from __future__ import annotations

import openhtf as htf
from openhtf.util import units

from battery_demo.criteria import CRITERIA
from battery_demo.plugs.mock_battery import MockBatteryPlug


@htf.plug(battery=MockBatteryPlug)
@htf.measures(
    htf.Measurement("discharge_end_voltage_v")
    .in_range(
        CRITERIA["discharge_end_voltage_min_v"],
        CRITERIA["discharge_end_voltage_max_v"],
    )
    .with_units(units.VOLT)
    .with_precision(3)
)
def discharge_step(test, battery: MockBatteryPlug):
    discharge_end_voltage_v = battery.discharge()
    battery.record_phase(
        "discharge_step",
        discharge_end_voltage_v=discharge_end_voltage_v,
    )
    test.measurements.discharge_end_voltage_v = discharge_end_voltage_v
    test.logger.info("Discharge end voltage: %.3f V", discharge_end_voltage_v)

"""Charge step phase."""

from __future__ import annotations

import openhtf as htf
from openhtf.util import units

from battery_demo.criteria import CRITERIA
from battery_demo.plugs.mock_battery import MockBatteryPlug


@htf.plug(battery=MockBatteryPlug)
@htf.measures(
    htf.Measurement("charge_current_a")
    .in_range(
        CRITERIA["charge_current_min_a"],
        CRITERIA["charge_current_max_a"],
    )
    .with_units(units.AMPERE)
    .with_precision(3),
    htf.Measurement("charge_end_voltage_v")
    .in_range(
        CRITERIA["charge_end_voltage_min_v"],
        CRITERIA["charge_end_voltage_max_v"],
    )
    .with_units(units.VOLT)
    .with_precision(3),
)
def charge_step(test, battery: MockBatteryPlug):
    charge_current_a, charge_end_voltage_v = battery.charge()
    battery.record_phase(
        "charge_step",
        charge_current_a=charge_current_a,
        charge_end_voltage_v=charge_end_voltage_v,
    )
    test.measurements.charge_current_a = charge_current_a
    test.measurements.charge_end_voltage_v = charge_end_voltage_v
    test.logger.info(
        "Charge step complete: current=%.3f A end_voltage=%.3f V",
        charge_current_a,
        charge_end_voltage_v,
    )

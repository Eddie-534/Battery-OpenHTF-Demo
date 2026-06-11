"""Temperature check phase."""

from __future__ import annotations

import openhtf as htf
from openhtf.util import units

from battery_demo.criteria import CRITERIA
from battery_demo.plugs.mock_battery import MockBatteryPlug


@htf.plug(battery=MockBatteryPlug)
@htf.measures(
    htf.Measurement("temperature_c")
    .in_range(
        CRITERIA["temperature_min_c"],
        CRITERIA["temperature_max_c"],
    )
    .with_units(units.DEGREE_CELSIUS)
    .with_precision(2)
)
def temperature_check(test, battery: MockBatteryPlug):
    temperature_c = battery.read_temperature()
    battery.record_phase("temperature_check", temperature_c=temperature_c)
    test.measurements.temperature_c = temperature_c
    test.logger.info("Measured max temperature: %.2f C", temperature_c)

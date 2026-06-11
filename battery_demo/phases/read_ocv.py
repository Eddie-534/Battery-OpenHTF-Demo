"""Open-circuit voltage phase."""

from __future__ import annotations

import openhtf as htf
from openhtf.util import units

from battery_demo.criteria import CRITERIA
from battery_demo.plugs.mock_battery import MockBatteryPlug


@htf.plug(battery=MockBatteryPlug)
@htf.measures(
    htf.Measurement("ocv_v")
    .in_range(CRITERIA["ocv_min_v"], CRITERIA["ocv_max_v"])
    .with_units(units.VOLT)
    .with_precision(3)
)
def read_ocv(test, battery: MockBatteryPlug):
    ocv_v = battery.read_ocv()
    battery.record_phase("read_ocv", ocv_v=ocv_v)
    test.measurements.ocv_v = ocv_v
    test.logger.info("Measured OCV: %.3f V", ocv_v)

"""Final judgement phase."""

from __future__ import annotations

import openhtf as htf

from battery_demo.criteria import CRITERIA
from battery_demo.plugs.mock_battery import MockBatteryPlug


def _is_overall_pass(battery: MockBatteryPlug) -> bool:
    ocv_v = battery.fixture.ocv_v
    charge_current_a = battery.fixture.charge_current_a
    charge_end_voltage_v = battery.fixture.charge_end_voltage_v
    discharge_end_voltage_v = battery.fixture.discharge_end_voltage_v
    temperature_c = battery.fixture.temperature_c

    return all(
        [
            CRITERIA["ocv_min_v"] <= ocv_v <= CRITERIA["ocv_max_v"],
            CRITERIA["charge_current_min_a"]
            <= charge_current_a
            <= CRITERIA["charge_current_max_a"],
            CRITERIA["charge_end_voltage_min_v"]
            <= charge_end_voltage_v
            <= CRITERIA["charge_end_voltage_max_v"],
            CRITERIA["discharge_end_voltage_min_v"]
            <= discharge_end_voltage_v
            <= CRITERIA["discharge_end_voltage_max_v"],
            CRITERIA["temperature_min_c"]
            <= temperature_c
            <= CRITERIA["temperature_max_c"],
        ]
    )


@htf.plug(battery=MockBatteryPlug)
@htf.measures(htf.Measurement("overall_pass").equals(True))
def final_judgement(test, battery: MockBatteryPlug):
    overall_pass = _is_overall_pass(battery)
    battery.record_phase("final_judgement", overall_pass=overall_pass)
    test.measurements.overall_pass = overall_pass
    test.logger.info("Overall pass=%s", overall_pass)

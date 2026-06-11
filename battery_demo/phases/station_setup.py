"""Station setup phase."""

from __future__ import annotations

import openhtf as htf

from battery_demo.plugs.mock_battery import MockBatteryPlug


@htf.plug(battery=MockBatteryPlug)
@htf.measures(htf.Measurement("station_ready").equals(True))
def station_setup(test, battery: MockBatteryPlug):
    connected = battery.connect()
    battery.record_phase("station_setup", station_ready=connected)
    test.measurements.station_ready = connected
    test.logger.info("Mock station initialized for scenario=%s", battery.scenario)

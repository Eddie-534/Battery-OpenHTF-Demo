"""Report export phase."""

from __future__ import annotations

import openhtf as htf

from battery_demo.plugs.mock_battery import MockBatteryPlug


@htf.plug(battery=MockBatteryPlug)
@htf.measures(htf.Measurement("report_exported").equals(True))
def export_report(test, battery: MockBatteryPlug):
    overall_pass = battery.phase_results.get("final_judgement", {}).get("overall_pass", False)
    battery.export_summary(dut_id=test.dut_id, overall_pass=overall_pass)
    battery.record_phase("export_report", report_exported=True)
    test.measurements.report_exported = True
    test.logger.info("Artifacts exported to %s", battery.output_dir)

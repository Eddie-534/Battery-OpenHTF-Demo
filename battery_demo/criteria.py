"""Shared battery test thresholds and metadata."""

from __future__ import annotations

CRITERIA = {
    "ocv_min_v": 3.6,
    "ocv_max_v": 4.2,
    "charge_current_min_a": 0.8,
    "charge_current_max_a": 1.5,
    "charge_end_voltage_min_v": 4.0,
    "charge_end_voltage_max_v": 4.25,
    "discharge_end_voltage_min_v": 3.0,
    "discharge_end_voltage_max_v": 3.8,
    "temperature_min_c": 15.0,
    "temperature_max_c": 45.0,
}

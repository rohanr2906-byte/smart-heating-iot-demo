import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_PATH))

from heating_controller import decide_heating_state, estimate_energy_usage


def test_heating_turns_on_below_on_threshold():
    result = decide_heating_state(
        temperature_c=20.0,
        current_heating_state="OFF",
        heating_on_threshold=20.5,
        heating_off_threshold=21.5
    )

    assert result == "ON"


def test_heating_turns_off_above_off_threshold():
    result = decide_heating_state(
        temperature_c=21.7,
        current_heating_state="ON",
        heating_on_threshold=20.5,
        heating_off_threshold=21.5
    )

    assert result == "OFF"


def test_hysteresis_keeps_heating_on_inside_band():
    result = decide_heating_state(
        temperature_c=21.0,
        current_heating_state="ON",
        heating_on_threshold=20.5,
        heating_off_threshold=21.5
    )

    assert result == "ON"


def test_hysteresis_keeps_heating_off_inside_band():
    result = decide_heating_state(
        temperature_c=21.0,
        current_heating_state="OFF",
        heating_on_threshold=20.5,
        heating_off_threshold=21.5
    )

    assert result == "OFF"


def test_energy_usage_when_heating_is_on():
    result = estimate_energy_usage(
        heating_state="ON",
        heater_power_kw=2.0,
        interval_minutes=15
    )

    assert result == 0.5


def test_energy_usage_when_heating_is_off():
    result = estimate_energy_usage(
        heating_state="OFF",
        heater_power_kw=2.0,
        interval_minutes=15
    )

    assert result == 0.0
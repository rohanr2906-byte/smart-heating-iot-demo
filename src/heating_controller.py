import csv
from pathlib import Path


INPUT_FILE = Path("data/temperature_readings.csv")
OUTPUT_FILE = Path("logs/heating_log.csv")

TARGET_TEMPERATURE = 21.0

# Hysteresis control thresholds
HEATING_ON_THRESHOLD = 20.5
HEATING_OFF_THRESHOLD = 21.5

# Energy estimation settings
HEATER_POWER_KW = 2.0
READING_INTERVAL_MINUTES = 15


def decide_heating_state(
    temperature_c: float,
    current_heating_state: str,
    heating_on_threshold: float = HEATING_ON_THRESHOLD,
    heating_off_threshold: float = HEATING_OFF_THRESHOLD
) -> str:
    """
    Hysteresis control logic:
    - If temperature is below ON threshold, heating turns ON.
    - If temperature is equal to or above OFF threshold, heating turns OFF.
    - If temperature is between both thresholds, previous heating state is kept.
    """

    if temperature_c < heating_on_threshold:
        return "ON"

    if temperature_c >= heating_off_threshold:
        return "OFF"

    return current_heating_state


def estimate_energy_usage(
    heating_state: str,
    heater_power_kw: float = HEATER_POWER_KW,
    interval_minutes: int = READING_INTERVAL_MINUTES
) -> float:
    """
    Estimates energy usage for one time interval.
    Energy = Power x Time
    """

    if heating_state == "ON":
        interval_hours = interval_minutes / 60
        return round(heater_power_kw * interval_hours, 3)

    return 0.0


def get_control_action(temperature_c: float, heating_state: str) -> str:
    if heating_state == "ON" and temperature_c < HEATING_ON_THRESHOLD:
        return "Heating activated because temperature is below ON threshold"

    if heating_state == "OFF" and temperature_c >= HEATING_OFF_THRESHOLD:
        return "Heating deactivated because temperature reached OFF threshold"

    if heating_state == "ON":
        return "Heating remains ON inside hysteresis band"

    return "Heating remains OFF inside hysteresis band"


def run_heating_controller():
    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    with open(INPUT_FILE, mode="r", newline="", encoding="utf-8") as input_file:
        reader = csv.DictReader(input_file)
        rows = list(reader)

    # Separate heating state and energy usage for each room/zone
    heating_state_by_room = {}
    energy_by_room = {}

    with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8") as output_file:
        fieldnames = [
            "timestamp",
            "room",
            "temperature_c",
            "target_temperature_c",
            "heating_on_threshold_c",
            "heating_off_threshold_c",
            "heating_state",
            "energy_used_kwh",
            "cumulative_energy_kwh",
            "control_action"
        ]

        writer = csv.DictWriter(output_file, fieldnames=fieldnames)
        writer.writeheader()

        print("=" * 95)
        print("SMART HEATING IOT DEMO - MULTI-ZONE CONSOLE DASHBOARD")
        print("=" * 95)
        print(f"Target Temperature: {TARGET_TEMPERATURE} °C")
        print(f"Heating ON Threshold: {HEATING_ON_THRESHOLD} °C")
        print(f"Heating OFF Threshold: {HEATING_OFF_THRESHOLD} °C")
        print(f"Heater Power per Zone: {HEATER_POWER_KW} kW")
        print("-" * 95)

        for row in rows:
            timestamp = row["timestamp"]
            room = row["room"]
            temperature_c = float(row["temperature_c"])

            if room not in heating_state_by_room:
                heating_state_by_room[room] = "OFF"

            if room not in energy_by_room:
                energy_by_room[room] = 0.0

            previous_state = heating_state_by_room[room]

            new_heating_state = decide_heating_state(
                temperature_c,
                previous_state
            )

            heating_state_by_room[room] = new_heating_state

            energy_used_kwh = estimate_energy_usage(new_heating_state)

            energy_by_room[room] = round(
                energy_by_room[room] + energy_used_kwh,
                3
            )

            control_action = get_control_action(
                temperature_c,
                new_heating_state
            )

            writer.writerow({
                "timestamp": timestamp,
                "room": room,
                "temperature_c": temperature_c,
                "target_temperature_c": TARGET_TEMPERATURE,
                "heating_on_threshold_c": HEATING_ON_THRESHOLD,
                "heating_off_threshold_c": HEATING_OFF_THRESHOLD,
                "heating_state": new_heating_state,
                "energy_used_kwh": energy_used_kwh,
                "cumulative_energy_kwh": energy_by_room[room],
                "control_action": control_action
            })

            print(
                f"{timestamp} | {room:12} | "
                f"Temperature: {temperature_c:.1f} °C | "
                f"Heating: {new_heating_state:3} | "
                f"Energy Used: {energy_used_kwh:.3f} kWh | "
                f"Zone Total Energy: {energy_by_room[room]:.3f} kWh"
            )

        print("-" * 95)
        print("Final Energy Usage by Zone:")

        for room, energy in energy_by_room.items():
            print(f"{room:12} → {energy:.3f} kWh")

        print("-" * 95)
        print(f"Log file generated: {OUTPUT_FILE}")
        print("=" * 95)


if __name__ == "__main__":
    run_heating_controller()
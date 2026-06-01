import csv
from datetime import datetime
from pathlib import Path


INPUT_FILE = Path("data/temperature_readings.csv")
OUTPUT_FILE = Path("logs/heating_log.csv")

# Day profile: normal comfort heating
DAY_PROFILE = {
    "profile_name": "DAY",
    "start_hour": 6,
    "end_hour": 22,
    "target_temperature_c": 21.0,
    "heating_on_threshold_c": 20.5,
    "heating_off_threshold_c": 21.5
}

# Night profile: energy-saving heating
NIGHT_PROFILE = {
    "profile_name": "NIGHT",
    "target_temperature_c": 18.0,
    "heating_on_threshold_c": 17.5,
    "heating_off_threshold_c": 18.5
}

# Energy estimation settings
HEATER_POWER_KW = 2.0
READING_INTERVAL_MINUTES = 15


def get_heating_profile(timestamp_text: str) -> dict:
    """
    Automatically selects day or night heating profile based on timestamp.

    Day profile is active from 06:00 to 21:59.
    Night profile is active from 22:00 to 05:59.
    """

    timestamp = datetime.strptime(timestamp_text, "%Y-%m-%d %H:%M")
    hour = timestamp.hour

    if DAY_PROFILE["start_hour"] <= hour < DAY_PROFILE["end_hour"]:
        return DAY_PROFILE

    return NIGHT_PROFILE


def decide_heating_state(
    temperature_c: float,
    current_heating_state: str,
    heating_on_threshold: float,
    heating_off_threshold: float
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


def get_control_action(
    temperature_c: float,
    heating_state: str,
    heating_on_threshold: float,
    heating_off_threshold: float,
    profile_name: str
) -> str:
    if heating_state == "ON" and temperature_c < heating_on_threshold:
        return f"{profile_name} profile: Heating activated because temperature is below ON threshold"

    if heating_state == "OFF" and temperature_c >= heating_off_threshold:
        return f"{profile_name} profile: Heating deactivated because temperature reached OFF threshold"

    if heating_state == "ON":
        return f"{profile_name} profile: Heating remains ON inside hysteresis band"

    return f"{profile_name} profile: Heating remains OFF inside hysteresis band"


def run_heating_controller():
    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    with open(INPUT_FILE, mode="r", newline="", encoding="utf-8") as input_file:
        reader = csv.DictReader(input_file)
        rows = list(reader)

    heating_state_by_room = {}
    energy_by_room = {}

    with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8") as output_file:
        fieldnames = [
            "timestamp",
            "room",
            "temperature_c",
            "heating_profile",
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

        print("=" * 105)
        print("SMART HEATING IOT DEMO - MULTI-ZONE DAY/NIGHT CONTROL DASHBOARD")
        print("=" * 105)
        print("Day Profile   : 06:00 - 21:59 | Target 21.0 °C | ON below 20.5 °C | OFF above 21.5 °C")
        print("Night Profile : 22:00 - 05:59 | Target 18.0 °C | ON below 17.5 °C | OFF above 18.5 °C")
        print(f"Heater Power per Zone: {HEATER_POWER_KW} kW")
        print("-" * 105)

        for row in rows:
            timestamp = row["timestamp"]
            room = row["room"]
            temperature_c = float(row["temperature_c"])

            profile = get_heating_profile(timestamp)
            profile_name = profile["profile_name"]
            target_temperature = profile["target_temperature_c"]
            heating_on_threshold = profile["heating_on_threshold_c"]
            heating_off_threshold = profile["heating_off_threshold_c"]

            if room not in heating_state_by_room:
                heating_state_by_room[room] = "OFF"

            if room not in energy_by_room:
                energy_by_room[room] = 0.0

            previous_state = heating_state_by_room[room]

            new_heating_state = decide_heating_state(
                temperature_c=temperature_c,
                current_heating_state=previous_state,
                heating_on_threshold=heating_on_threshold,
                heating_off_threshold=heating_off_threshold
            )

            heating_state_by_room[room] = new_heating_state

            energy_used_kwh = estimate_energy_usage(new_heating_state)

            energy_by_room[room] = round(
                energy_by_room[room] + energy_used_kwh,
                3
            )

            control_action = get_control_action(
                temperature_c=temperature_c,
                heating_state=new_heating_state,
                heating_on_threshold=heating_on_threshold,
                heating_off_threshold=heating_off_threshold,
                profile_name=profile_name
            )

            writer.writerow({
                "timestamp": timestamp,
                "room": room,
                "temperature_c": temperature_c,
                "heating_profile": profile_name,
                "target_temperature_c": target_temperature,
                "heating_on_threshold_c": heating_on_threshold,
                "heating_off_threshold_c": heating_off_threshold,
                "heating_state": new_heating_state,
                "energy_used_kwh": energy_used_kwh,
                "cumulative_energy_kwh": energy_by_room[room],
                "control_action": control_action
            })

            print(
                f"{timestamp} | {room:12} | "
                f"Profile: {profile_name:5} | "
                f"Temp: {temperature_c:4.1f} °C | "
                f"Heating: {new_heating_state:3} | "
                f"Energy: {energy_used_kwh:.3f} kWh | "
                f"Zone Total: {energy_by_room[room]:.3f} kWh"
            )

        print("-" * 105)
        print("Final Energy Usage by Zone:")

        for room, energy in energy_by_room.items():
            print(f"{room:12} → {energy:.3f} kWh")

        print("-" * 105)
        print(f"Log file generated: {OUTPUT_FILE}")
        print("=" * 105)


if __name__ == "__main__":
    run_heating_controller()
import csv
from pathlib import Path


INPUT_FILE = Path("data/temperature_readings.csv")
OUTPUT_FILE = Path("logs/heating_log.csv")

TARGET_TEMPERATURE = 21.0


def decide_heating_state(temperature_c: float, target_temperature: float) -> str:
    """
    Simple heating control logic:
    If room temperature is below target temperature, heating is ON.
    If room temperature is equal to or above target temperature, heating is OFF.
    """
    if temperature_c < target_temperature:
        return "ON"
    return "OFF"


def run_heating_controller():
    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    with open(INPUT_FILE, mode="r", newline="", encoding="utf-8") as input_file:
        reader = csv.DictReader(input_file)
        rows = list(reader)

    with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8") as output_file:
        fieldnames = [
            "timestamp",
            "room",
            "temperature_c",
            "target_temperature_c",
            "heating_state",
            "control_action"
        ]

        writer = csv.DictWriter(output_file, fieldnames=fieldnames)
        writer.writeheader()

        print("=" * 70)
        print("SMART HEATING IOT DEMO - CONSOLE DASHBOARD")
        print("=" * 70)
        print(f"Target Temperature: {TARGET_TEMPERATURE} °C")
        print("-" * 70)

        for row in rows:
            timestamp = row["timestamp"]
            room = row["room"]
            temperature_c = float(row["temperature_c"])

            heating_state = decide_heating_state(
                temperature_c,
                TARGET_TEMPERATURE
            )

            if heating_state == "ON":
                control_action = "Heating activated because room temperature is below threshold"
            else:
                control_action = "Heating deactivated because target temperature is reached"

            writer.writerow({
                "timestamp": timestamp,
                "room": room,
                "temperature_c": temperature_c,
                "target_temperature_c": TARGET_TEMPERATURE,
                "heating_state": heating_state,
                "control_action": control_action
            })

            print(
                f"{timestamp} | {room} | "
                f"Temperature: {temperature_c:.1f} °C | "
                f"Heating: {heating_state}"
            )

        print("-" * 70)
        print(f"Log file generated: {OUTPUT_FILE}")
        print("=" * 70)


if __name__ == "__main__":
    run_heating_controller()
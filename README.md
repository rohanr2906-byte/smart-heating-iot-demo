# Smart Heating IoT Demo

This project demonstrates a simple smart heating control system using simulated IoT temperature readings, threshold-based control logic, CSV logging, and a basic HTML dashboard.

## Project Objective

The objective of this project is to demonstrate basic IoT, energy management, and control logic concepts using Python.

The system reads temperature values from a CSV file, compares each value with a target temperature threshold, switches the heating state ON or OFF, logs the result to a CSV file, and generates a simple dashboard for visualization.

## Use Case

This project represents a simplified smart heating system.

Example control logic:

```text
If room temperature is below target temperature → Heating ON
If room temperature is equal to or above target temperature → Heating OFF
```

## Tools Used

- Python
- CSV data handling
- File-based IoT simulation
- Threshold-based control logic
- HTML dashboard
- Git
- GitHub

## Project Structure

```text
smart-heating-iot-demo
│
├── data
│   └── temperature_readings.csv
│
├── src
│   ├── heating_controller.py
│   └── generate_dashboard.py
│
├── logs
│   └── heating_log.csv
│
├── dashboard
│   └── index.html
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Input Data

The input temperature readings are stored in:

```text
data/temperature_readings.csv
```

Example input:

```csv
timestamp,room,temperature_c
2026-06-01 08:00,Living Room,18.5
2026-06-01 08:15,Living Room,19.0
2026-06-01 08:30,Living Room,19.8
```

## Control Logic

The system uses a target temperature threshold of:

```text
21.0 °C
```

Heating decision:

| Condition | Heating State |
|---|---|
| Temperature below 21.0 °C | ON |
| Temperature equal to or above 21.0 °C | OFF |

## Output Log

The heating decisions are saved in:

```text
logs/heating_log.csv
```

The log contains:

- Timestamp
- Room
- Temperature
- Target temperature
- Heating state
- Control action

## Dashboard

A simple HTML dashboard is generated at:

```text
dashboard/index.html
```

The dashboard shows:

- Total temperature readings
- Number of Heating ON events
- Number of Heating OFF events
- Temperature and control action table

## How to Run

Run the heating controller:

```bash
python src/heating_controller.py
```

Generate the dashboard:

```bash
python src/generate_dashboard.py
```

Open the dashboard:

```text
dashboard/index.html
```

## Example Output

```text
SMART HEATING IOT DEMO - CONSOLE DASHBOARD
Target Temperature: 21.0 °C
2026-06-01 08:00 | Living Room | Temperature: 18.5 °C | Heating: ON
2026-06-01 09:00 | Living Room | Temperature: 21.1 °C | Heating: OFF
```

## Project Outcome

This project demonstrates:

- IoT-style sensor data simulation
- Temperature-based control logic
- Smart heating ON/OFF decision-making
- Energy management concept
- CSV logging
- Simple dashboard visualization
- GitHub-based technical documentation

## Future Improvements

- Connect real temperature sensor using Raspberry Pi
- Add MQTT communication
- Add Flask or Streamlit web dashboard
- Add database storage
- Add energy consumption estimation
- Add user-configurable temperature threshold
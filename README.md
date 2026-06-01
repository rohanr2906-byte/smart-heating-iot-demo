# Smart Heating IoT Demo

This project demonstrates a simulated multi-zone smart heating control system using Python, CSV-based temperature readings, hysteresis control logic, energy usage estimation, automated tests, CSV logging, and a simple HTML dashboard.

## Project Objective

The objective of this project is to demonstrate basic IoT, energy management, and control logic concepts using Python.

The system reads temperature values from a CSV file, applies heating ON/OFF decision-making for multiple zones, logs the output to a CSV file, estimates energy usage, and generates a dashboard with charts and control results.

## Use Case

This project represents a simplified smart heating system for multiple control zones.

The simulated zones are:

- Living Room
- Garden
- Kitchen
- Bedroom
- Parking

Each zone has its own heating state and energy usage calculation.

## Control Logic

The project uses hysteresis-based heating control.

Instead of switching heating ON/OFF at one exact temperature, two thresholds are used:

```text
Heating ON Threshold  = 20.5 °C
Heating OFF Threshold = 21.5 °C
Target Temperature    = 21.0 °C
```

Decision logic:

| Condition | Heating State |
|---|---|
| Temperature below 20.5 °C | Heating ON |
| Temperature equal to or above 21.5 °C | Heating OFF |
| Temperature between 20.5 °C and 21.5 °C | Keep previous heating state |

This avoids frequent ON/OFF switching around the target temperature.

## Energy Estimation

The project estimates energy usage using:

```text
Energy = Power × Time
```

Simulation settings:

```text
Heater Power = 2.0 kW
Reading Interval = 15 minutes
```

For every interval where heating is ON, the estimated energy usage is calculated and added to the zone total.

## Tools Used

- Python
- CSV data handling
- IoT-style data simulation
- Hysteresis control logic
- Energy usage estimation
- Matplotlib
- HTML dashboard
- pytest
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
├── tests
│   └── test_heating_controller.py
│
├── logs
│   └── heating_log.csv
│
├── dashboard
│   ├── index.html
│   ├── temperature_trend.png
│   └── latest_temperature_by_room.png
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
2026-06-01 08:00,Living Room,20.1
2026-06-01 08:15,Living Room,21.8
2026-06-01 08:00,Garden,19.4
2026-06-01 08:15,Garden,20.8
```

## Output Log

The heating decisions are saved in:

```text
logs/heating_log.csv
```

The log contains:

- Timestamp
- Room / zone
- Temperature
- Target temperature
- Heating ON threshold
- Heating OFF threshold
- Heating state
- Energy used per interval
- Cumulative energy per zone
- Control action

## Dashboard

The dashboard is generated at:

```text
dashboard/index.html
```

The dashboard shows:

- Total readings
- Number of control zones
- Heating ON events
- Heating OFF events
- Total estimated energy usage
- Multi-zone temperature trend graph
- Latest temperature by room bar chart
- Heating control log table

## Automated Tests

This project includes pytest-based unit tests for the heating control logic.

Test coverage includes:

- Heating turns ON below ON threshold
- Heating turns OFF above OFF threshold
- Heating remains ON inside hysteresis band
- Heating remains OFF inside hysteresis band
- Energy usage when heating is ON
- Energy usage when heating is OFF

Run tests:

```bash
python -m pytest
```

Expected result:

```text
6 passed
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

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

## Example Console Output

```text
SMART HEATING IOT DEMO - MULTI-ZONE CONSOLE DASHBOARD
Target Temperature: 21.0 °C
Heating ON Threshold: 20.5 °C
Heating OFF Threshold: 21.5 °C
Heater Power per Zone: 2.0 kW
Living Room  | Temperature: 20.1 °C | Heating: ON
Garden       | Temperature: 19.4 °C | Heating: ON
Kitchen      | Temperature: 21.6 °C | Heating: OFF
```

## Project Outcome

This project demonstrates:

- IoT-style sensor data simulation
- Multi-zone heating control
- Hysteresis-based control logic
- Heating ON/OFF decision-making
- Energy usage estimation
- CSV logging
- Temperature trend visualization
- Dashboard generation
- pytest-based logic validation
- GitHub-based technical documentation

## Future Improvements

- Connect a real temperature sensor using Raspberry Pi
- Add MQTT communication
- Add Flask or Streamlit live dashboard
- Add database storage
- Add user-configurable temperature thresholds
- Add automatic scheduling for day/night heating profiles
- Add GitHub Actions for automated test execution
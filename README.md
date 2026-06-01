# Smart Heating IoT Demo

This project demonstrates a simulated multi-zone smart heating control system using Python, CSV-based temperature readings, automatic day/night heating profiles, hysteresis control logic, energy usage estimation, automated tests, CSV logging, GitHub Actions CI, and a simple HTML dashboard.

## Project Objective

The objective of this project is to demonstrate basic IoT, energy management, and control logic concepts using Python.

The system reads temperature values from a CSV file, applies heating ON/OFF decision-making for multiple zones, automatically selects day or night heating profiles based on timestamp, logs the output to a CSV file, estimates energy usage, and generates a dashboard with charts and control results.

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

Instead of switching heating ON/OFF at one exact temperature, separate ON and OFF thresholds are used.

This avoids frequent ON/OFF switching around the target temperature.

## Automatic Day/Night Heating Profiles

This project includes automatic scheduling for day and night heating profiles.

The heating profile is selected automatically based on the timestamp of each temperature reading.

### Day Profile

```text
Active Time: 06:00 - 21:59
Target Temperature: 21.0 °C
Heating ON Threshold: 20.5 °C
Heating OFF Threshold: 21.5 °C
```

### Night Profile

```text
Active Time: 22:00 - 05:59
Target Temperature: 18.0 °C
Heating ON Threshold: 17.5 °C
Heating OFF Threshold: 18.5 °C
```

## Heating Decision Logic

| Condition | Heating State |
|---|---|
| Temperature below ON threshold | Heating ON |
| Temperature equal to or above OFF threshold | Heating OFF |
| Temperature between ON and OFF threshold | Keep previous heating state |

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
- Multi-zone heating control
- Automatic day/night scheduling
- Hysteresis control logic
- Energy usage estimation
- Matplotlib
- HTML dashboard
- pytest
- GitHub Actions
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
├── .github
│   └── workflows
│       └── python-tests.yml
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
2026-06-01 22:15,Living Room,18.2
2026-06-01 08:00,Garden,19.4
2026-06-01 22:15,Garden,17.2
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
- Heating profile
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

- Day profile selection
- Night profile selection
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
8 passed
```

## GitHub Actions CI

This project includes a GitHub Actions workflow for automated test execution.

The workflow runs automatically when code is pushed to the `main` branch or when a pull request is opened.

The CI workflow performs the following steps:

- Checks out the repository code
- Sets up Python
- Installs project dependencies
- Runs the heating controller
- Generates the dashboard
- Runs pytest automated tests

Workflow file:

```text
.github/workflows/python-tests.yml
```

After pushing to GitHub, the test result can be checked in the repository **Actions** tab.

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

Run automated tests:

```bash
python -m pytest
```

Open the dashboard:

```text
dashboard/index.html
```

## Example Console Output

```text
SMART HEATING IOT DEMO - MULTI-ZONE DAY/NIGHT CONTROL DASHBOARD
Day Profile   : 06:00 - 21:59 | Target 21.0 °C | ON below 20.5 °C | OFF above 21.5 °C
Night Profile : 22:00 - 05:59 | Target 18.0 °C | ON below 17.5 °C | OFF above 18.5 °C

2026-06-01 08:00 | Living Room  | Profile: DAY   | Temp: 20.1 °C | Heating: ON
2026-06-01 22:15 | Living Room  | Profile: NIGHT | Temp: 18.2 °C | Heating: ON
2026-06-01 08:00 | Garden       | Profile: DAY   | Temp: 19.4 °C | Heating: ON
2026-06-01 22:15 | Garden       | Profile: NIGHT | Temp: 17.2 °C | Heating: ON
```

## Project Outcome

This project demonstrates:

- IoT-style sensor data simulation
- Multi-zone heating control
- Automatic day/night heating profile selection
- Hysteresis-based control logic
- Heating ON/OFF decision-making
- Energy usage estimation
- CSV logging
- Temperature trend visualization
- Dashboard generation
- pytest-based logic validation
- GitHub Actions automated test execution
- GitHub-based technical documentation

## Future Improvements

- Connect a real temperature sensor using Raspberry Pi
- Add MQTT communication
- Add Flask or Streamlit live dashboard
- Add database storage
- Add user-configurable temperature thresholds
- Add automatic day/night schedule configuration from a JSON file
- Add weekly energy consumption summary
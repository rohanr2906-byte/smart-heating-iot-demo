import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt


LOG_FILE = Path("logs/heating_log.csv")
DASHBOARD_FILE = Path("dashboard/index.html")
TREND_CHART_FILE = Path("dashboard/temperature_trend.png")
BAR_CHART_FILE = Path("dashboard/latest_temperature_by_room.png")


def generate_temperature_trend_graph(rows):
    room_data = defaultdict(list)

    for row in rows:
        timestamp = datetime.strptime(row["timestamp"], "%Y-%m-%d %H:%M")
        room = row["room"]
        temperature = float(row["temperature_c"])

        room_data[room].append((timestamp, temperature))

    for room in room_data:
        room_data[room].sort(key=lambda item: item[0])

    target_temperature = float(rows[0]["target_temperature_c"])
    heating_on_threshold = float(rows[0]["heating_on_threshold_c"])
    heating_off_threshold = float(rows[0]["heating_off_threshold_c"])

    plt.figure(figsize=(12, 6))

    for room, values in room_data.items():
        timestamps = [item[0] for item in values]
        temperatures = [item[1] for item in values]

        plt.plot(
            timestamps,
            temperatures,
            marker="o",
            linewidth=2,
            label=room
        )

    plt.axhline(
        target_temperature,
        linestyle="--",
        linewidth=2,
        label=f"Target Temperature {target_temperature} °C"
    )

    plt.axhline(
        heating_on_threshold,
        linestyle=":",
        linewidth=2,
        label=f"Heating ON Threshold {heating_on_threshold} °C"
    )

    plt.axhline(
        heating_off_threshold,
        linestyle=":",
        linewidth=2,
        label=f"Heating OFF Threshold {heating_off_threshold} °C"
    )

    plt.title("Smart Heating Multi-Zone Temperature Trend")
    plt.xlabel("Time")
    plt.ylabel("Temperature in °C")
    plt.xticks(rotation=45)
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()

    TREND_CHART_FILE.parent.mkdir(exist_ok=True)
    plt.savefig(TREND_CHART_FILE)
    plt.close()


def generate_latest_temperature_bar_chart(rows):
    latest_reading_by_room = {}

    for row in rows:
        timestamp = datetime.strptime(row["timestamp"], "%Y-%m-%d %H:%M")
        room = row["room"]
        temperature = float(row["temperature_c"])

        if room not in latest_reading_by_room:
            latest_reading_by_room[room] = (timestamp, temperature)
        else:
            existing_timestamp = latest_reading_by_room[room][0]
            if timestamp > existing_timestamp:
                latest_reading_by_room[room] = (timestamp, temperature)

    rooms = list(latest_reading_by_room.keys())
    temperatures = [
        latest_reading_by_room[room][1]
        for room in rooms
    ]

    target_temperature = float(rows[0]["target_temperature_c"])

    plt.figure(figsize=(10, 5))
    plt.bar(rooms, temperatures)
    plt.axhline(
        target_temperature,
        linestyle="--",
        linewidth=2,
        label=f"Target Temperature {target_temperature} °C"
    )

    plt.title("Latest Temperature by Room")
    plt.xlabel("Room / Zone")
    plt.ylabel("Temperature in °C")
    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()

    BAR_CHART_FILE.parent.mkdir(exist_ok=True)
    plt.savefig(BAR_CHART_FILE)
    plt.close()


def generate_dashboard():
    DASHBOARD_FILE.parent.mkdir(exist_ok=True)

    with open(LOG_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    if not rows:
        print("No log data found. Please run heating_controller.py first.")
        return

    generate_temperature_trend_graph(rows)
    generate_latest_temperature_bar_chart(rows)

    total_records = len(rows)
    heating_on_count = sum(1 for row in rows if row["heating_state"] == "ON")
    heating_off_count = sum(1 for row in rows if row["heating_state"] == "OFF")

    rooms = sorted(set(row["room"] for row in rows))
    total_rooms = len(rooms)

    total_energy_kwh = round(
        sum(float(row["energy_used_kwh"]) for row in rows),
        3
    )

    table_rows = ""

    for row in rows:
        state_class = "on" if row["heating_state"] == "ON" else "off"

        table_rows += f"""
        <tr>
            <td>{row["timestamp"]}</td>
            <td>{row["room"]}</td>
            <td>{row["temperature_c"]} °C</td>
            <td>{row["heating_on_threshold_c"]} °C</td>
            <td>{row["heating_off_threshold_c"]} °C</td>
            <td class="{state_class}">{row["heating_state"]}</td>
            <td>{row["energy_used_kwh"]} kWh</td>
            <td>{row["cumulative_energy_kwh"]} kWh</td>
            <td>{row["control_action"]}</td>
        </tr>
        """

    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Smart Heating IoT Dashboard</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background: #f4f7fb;
            margin: 0;
            padding: 30px;
            color: #1f2937;
        }}

        .container {{
            max-width: 1250px;
            margin: auto;
            background: white;
            padding: 25px;
            border-radius: 18px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.12);
        }}

        h1 {{
            margin-bottom: 5px;
        }}

        .subtitle {{
            color: #6b7280;
            margin-bottom: 25px;
        }}

        .cards {{
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 15px;
            margin-bottom: 25px;
        }}

        .card {{
            padding: 18px;
            border-radius: 14px;
            background: #eef2ff;
            text-align: center;
        }}

        .card h2 {{
            margin: 0;
            font-size: 28px;
        }}

        .card p {{
            margin: 5px 0 0;
            color: #4b5563;
            font-size: 14px;
        }}

        .chart-section {{
            margin-top: 30px;
        }}

        .chart {{
            width: 100%;
            border-radius: 14px;
            margin: 15px 0 25px;
            border: 1px solid #e5e7eb;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }}

        th, td {{
            border-bottom: 1px solid #e5e7eb;
            padding: 10px;
            text-align: left;
            font-size: 13px;
        }}

        th {{
            background: #111827;
            color: white;
        }}

        .on {{
            color: #dc2626;
            font-weight: bold;
        }}

        .off {{
            color: #16a34a;
            font-weight: bold;
        }}

        .note {{
            background: #f9fafb;
            border-left: 4px solid #2563eb;
            padding: 12px;
            margin-top: 20px;
            color: #374151;
            font-size: 14px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Smart Heating IoT Dashboard</h1>
        <p class="subtitle">
            Multi-zone smart heating simulation using CSV temperature readings,
            hysteresis control logic, energy estimation, and dashboard visualization.
        </p>

        <div class="cards">
            <div class="card">
                <h2>{total_records}</h2>
                <p>Total Readings</p>
            </div>
            <div class="card">
                <h2>{total_rooms}</h2>
                <p>Control Zones</p>
            </div>
            <div class="card">
                <h2>{heating_on_count}</h2>
                <p>Heating ON Events</p>
            </div>
            <div class="card">
                <h2>{heating_off_count}</h2>
                <p>Heating OFF Events</p>
            </div>
            <div class="card">
                <h2>{total_energy_kwh}</h2>
                <p>Total Energy Used kWh</p>
            </div>
        </div>

        <div class="note">
            Control zones used in this simulation:
            {", ".join(rooms)}
        </div>

        <div class="chart-section">
            <h2>Multi-Zone Temperature Trend</h2>
            <img class="chart" src="temperature_trend.png" alt="Multi-zone temperature trend chart">
        </div>

        <div class="chart-section">
            <h2>Latest Temperature by Room</h2>
            <img class="chart" src="latest_temperature_by_room.png" alt="Latest temperature by room chart">
        </div>

        <h2>Heating Control Log</h2>
        <table>
            <thead>
                <tr>
                    <th>Timestamp</th>
                    <th>Room / Zone</th>
                    <th>Temperature</th>
                    <th>ON Threshold</th>
                    <th>OFF Threshold</th>
                    <th>Heating State</th>
                    <th>Energy Used</th>
                    <th>Zone Total Energy</th>
                    <th>Control Action</th>
                </tr>
            </thead>
            <tbody>
                {table_rows}
            </tbody>
        </table>
    </div>
</body>
</html>
"""

    with open(DASHBOARD_FILE, mode="w", encoding="utf-8") as file:
        file.write(html_content)

    print(f"Dashboard generated: {DASHBOARD_FILE}")
    print(f"Temperature trend graph generated: {TREND_CHART_FILE}")
    print(f"Latest temperature bar chart generated: {BAR_CHART_FILE}")


if __name__ == "__main__":
    generate_dashboard()
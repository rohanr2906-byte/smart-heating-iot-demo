import csv
from pathlib import Path


LOG_FILE = Path("logs/heating_log.csv")
DASHBOARD_FILE = Path("dashboard/index.html")


def generate_dashboard():
    DASHBOARD_FILE.parent.mkdir(exist_ok=True)

    with open(LOG_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    total_records = len(rows)
    heating_on_count = sum(1 for row in rows if row["heating_state"] == "ON")
    heating_off_count = sum(1 for row in rows if row["heating_state"] == "OFF")

    table_rows = ""

    for row in rows:
        state_class = "on" if row["heating_state"] == "ON" else "off"

        table_rows += f"""
        <tr>
            <td>{row["timestamp"]}</td>
            <td>{row["room"]}</td>
            <td>{row["temperature_c"]} °C</td>
            <td>{row["target_temperature_c"]} °C</td>
            <td class="{state_class}">{row["heating_state"]}</td>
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
            max-width: 1100px;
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
            display: flex;
            gap: 15px;
            margin-bottom: 25px;
        }}

        .card {{
            flex: 1;
            padding: 18px;
            border-radius: 14px;
            background: #eef2ff;
            text-align: center;
        }}

        .card h2 {{
            margin: 0;
            font-size: 32px;
        }}

        .card p {{
            margin: 5px 0 0;
            color: #4b5563;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }}

        th, td {{
            border-bottom: 1px solid #e5e7eb;
            padding: 12px;
            text-align: left;
            font-size: 14px;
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
    </style>
</head>
<body>
    <div class="container">
        <h1>Smart Heating IoT Dashboard</h1>
        <p class="subtitle">
            Simulated IoT-based heating control system using temperature readings, threshold logic, and CSV logging.
        </p>

        <div class="cards">
            <div class="card">
                <h2>{total_records}</h2>
                <p>Total Readings</p>
            </div>
            <div class="card">
                <h2>{heating_on_count}</h2>
                <p>Heating ON</p>
            </div>
            <div class="card">
                <h2>{heating_off_count}</h2>
                <p>Heating OFF</p>
            </div>
        </div>

        <table>
            <thead>
                <tr>
                    <th>Timestamp</th>
                    <th>Room</th>
                    <th>Temperature</th>
                    <th>Target</th>
                    <th>Heating State</th>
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


if __name__ == "__main__":
    generate_dashboard()
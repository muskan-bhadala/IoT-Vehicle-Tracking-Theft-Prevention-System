# IoT Vehicle Tracking & Theft Prevention System

A beginner-friendly Streamlit project demonstrating GPS telemetry, map visualization, geofence alerts, route history, and simulated remote lock/unlock.

## Safety scope
This is a **simulation-only portfolio project**. It does not implement real vehicle immobilization, ignition wiring, or real control commands. Never use a student demo to cut power to a moving vehicle. Real automotive systems require qualified automotive engineering, safety review, secure authenticated communications, and legal authorization.

## Project structure
```
IoT-Vehicle-Tracking-Theft-Prevention-System/
├── app.py
├── requirements.txt
├── README.md
└── tests/
    └── test_simulation.py
```

## Run on Windows (PowerShell)
1. Extract the ZIP.
2. Open VS Code → File → Open Folder → select the extracted project folder.
3. Open Terminal → New Terminal.
4. Run:
```powershell
py -3.13 -m venv .venv
```
If Python 3.13 is unavailable, use `py -m venv .venv`.
5. Activate:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```
6. Install packages:
```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```
7. Start dashboard:
```powershell
python -m streamlit run app.py
```
8. Browser opens at `http://localhost:8501`.

## Demo workflow
- Click **Generate simulated GPS point** to create telemetry.
- Click LOCK/UNLOCK to change the simulated state.
- Observe map, speed, route table, geofence alert, and CSV export.
- Use the sidebar radius slider to adjust geofence distance.

## Tests
```powershell
python -m pytest -q
```

## Suggested screenshots
1. `01-dashboard-overview.png` — metrics and map.
2. `02-simulated-lock.png` — locked status.
3. `03-geofence-alert.png` — sidebar alert after generated point.
4. `04-route-history.png` — table and speed chart.
5. `05-tests-passed.png` — pytest terminal result.

## GitHub
Repository name: `IoT-Vehicle-Tracking-Theft-Prevention-System`
About: `Simulation-based IoT vehicle tracking dashboard with GPS telemetry visualization, geofencing alerts, route history, and simulated theft-prevention controls using Streamlit.`
Topics: `iot, vehicle-tracking, gps, geofencing, streamlit, python, telemetry, dashboard, simulation, theft-prevention`

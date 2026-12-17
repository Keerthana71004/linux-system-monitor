# Linux System Monitoring Tool

A Python-based Linux system monitoring utility that tracks CPU utilization, memory consumption, disk usage, and running processes. It provides resource usage alerts, continuous monitoring, logging, and CSV report generation.

## Features

- **CPU Monitoring:** Tracks CPU utilization.
- **Memory Monitoring:** Displays total, used, and available RAM.
- **Disk Monitoring:** Tracks disk capacity, used space, and free space.
- **Process Monitoring:** Displays the top 5 running processes by memory consumption.
- **Threshold Alerts:** Generates warnings when CPU, RAM, or disk usage crosses configured thresholds.
- **Continuous Monitoring:** Collects system metrics repeatedly at configurable intervals.
- **Logging:** Records monitoring information, warnings, and process details in a log file.
- **CSV Reports:** Saves timestamped CPU, RAM, and disk usage data for historical tracking.

## Technologies Used

- Python 3
- Linux (Ubuntu)
- psutil
- Bash terminal
- Git and GitHub
- Python logging and CSV modules

## Project Structure

```text
linux-system-monitor/
│
├── monitor.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── system_monitor.log   (generated automatically)
└── system_report.csv    (generated automatically)
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Keerthana71004/linux-system-monitor.git
cd linux-system-monitor
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Start the monitoring tool:

```bash
python monitor.py
```

The program continuously collects system metrics and displays monitoring information in the terminal.

Press `Ctrl + C` to stop monitoring.

## Configuration

The monitoring thresholds can be modified in `monitor.py`:

```python
CPU_THRESHOLD = 80
RAM_THRESHOLD = 80
DISK_THRESHOLD = 90
```

The monitoring interval can also be adjusted in the continuous monitoring loop.

## Generated Files

- `system_monitor.log` – Stores timestamped monitoring information and alerts.
- `system_report.csv` – Stores timestamped CPU, RAM, and disk usage readings.

These files are generated automatically and excluded from Git tracking.

## Author

Developed as a personal project to explore Linux system monitoring, Python scripting, process management, and system resource tracking.
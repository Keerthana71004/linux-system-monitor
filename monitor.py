import psutil
import logging
import csv
import os
import time
from datetime import datetime

MONITOR_INTERVAL = 5
# Define usage thresholds
CPU_THRESHOLD = 80
RAM_THRESHOLD = 80
DISK_THRESHOLD = 90

# below threshold varibles keeping this,Configure logging
logging.basicConfig(
    filename="system_monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def monitor_system():
    # Get CPU utilization
    cpu_usage = psutil.cpu_percent(interval=1)

    # Get RAM information
    memory = psutil.virtual_memory()

    # Convert bytes into GB
    total_ram = memory.total / (1024 ** 3)
    used_ram = memory.used / (1024 ** 3)
    available_ram = memory.available / (1024 ** 3)
    ram_usage = memory.percent


    # Get disk information
    disk = psutil.disk_usage("/")

    # Convert bytes into GB
    total_disk = disk.total / (1024 ** 3)
    used_disk = disk.used / (1024 ** 3)
    free_disk = disk.free / (1024 ** 3)
    disk_usage = disk.percent

    # keeing this after cals, Log system metrics
    logging.info(f"CPU Usage: {cpu_usage}%")
    logging.info(f"RAM Usage: {ram_usage}%")
    logging.info(f"Disk Usage: {disk_usage}%")

    # Display system information
    print("===== LINUX SYSTEM MONITOR =====")

    print(f"CPU Usage: {cpu_usage}%")

    print("\n----- MEMORY INFORMATION -----")
    print(f"Total RAM: {total_ram:.2f} GB")
    print(f"Used RAM: {used_ram:.2f} GB")
    print(f"Available RAM: {available_ram:.2f} GB")
    print(f"RAM Usage: {ram_usage}%")

    # Display disk information
    print("\n----- DISK INFORMATION -----")
    print(f"Total Disk: {total_disk:.2f} GB")
    print(f"Used Disk: {used_disk:.2f} GB")
    print(f"Free Disk: {free_disk:.2f} GB")
    print(f"Disk Usage: {disk_usage}%")


    # Get running process information
    processes = []

    for process in psutil.process_iter(["pid", "name", "memory_info"]):
        try:
            info = process.info
            memory_info = info["memory_info"]

            if memory_info is not None:
                processes.append({
                    "pid": info["pid"],
                    "name": info["name"] or "Unknown",
                    "memory_mb": memory_info.rss / (1024 ** 2)
                })

        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue

    # Sort processes by memory usage (highest first)
    processes.sort(key=lambda p: p["memory_mb"], reverse=True)

    # Display top 5 processes
    print("\n----- TOP 5 PROCESSES BY MEMORY -----")

    for process in processes[:5]:
        print(
            f"PID: {process['pid']} | "
            f"Name: {process['name']} | "
            f"Memory: {process['memory_mb']:.2f} MB"
        )

        # Log process information
        logging.info(
            f"Process: {process['name']} | "
            f"PID: {process['pid']} | "
            f"Memory: {process['memory_mb']:.2f} MB"
        )

    # Check resource usage and display alerts
    print("\n----- SYSTEM HEALTH ALERTS -----")

    # CPU alert
    if cpu_usage >= CPU_THRESHOLD:
        print("WARNING: High CPU usage!")
        logging.warning(f"High CPU usage: {cpu_usage}%")
    else:
        print("CPU usage is normal.")
        logging.info("CPU usage is normal.")

    # RAM alert
    if ram_usage >= RAM_THRESHOLD:
        print("WARNING: High RAM usage!")
        logging.warning(f"High RAM usage: {ram_usage}%")
    else:
        print("RAM usage is normal.")
        logging.info("RAM usage is normal.")

    # Disk alert
    if disk_usage >= DISK_THRESHOLD:
        print("WARNING: High disk usage!")
        logging.warning(f"High Disk usage: {disk_usage}%")
    else:
        print("Disk usage is normal.")
        logging.info("Disk usage is normal.")

        # Generate CSV monitoring report

    report_file = "system_report.csv"

    # Get current timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Check whether the report file already exists
    #import os

    file_exists = os.path.isfile(report_file)

    # Write monitoring data into CSV
    with open(report_file, "a", newline="") as file:
        writer = csv.writer(file)

        # Add column headings only when creating the file
        if not file_exists:
            writer.writerow(["Timestamp", "CPU Usage (%)", "RAM Usage (%)", "Disk Usage (%)"])

        # Add current monitoring results
        writer.writerow([timestamp, cpu_usage, ram_usage, disk_usage])

    print("\nMonitoring report generated successfully.")

# Start continuous monitoring

print("Starting Linux System Monitor...")
print("Press Ctrl + C to stop monitoring.")

try:
    while True:
        monitor_system()
        time.sleep(MONITOR_INTERVAL)

except KeyboardInterrupt:
    print("\nMonitoring stopped by user.")
    logging.info("Monitoring stopped by user.")
import socket
import time
import csv
from datetime import datetime

HOSTS = [
    ("google.com", 80),
    ("github.com", 80),
    ("example.com", 80)
]

LOG_FILE = "network_log.csv"

def check_host(host, port, timeout=3):
    start = time.time()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            response_time = (time.time() - start) * 1000
            return "UP", round(response_time, 2)
    except OSError:
        return "DOWN", None

def write_log(rows):
    file_exists = False

    try:
        open(LOG_FILE, "r").close()
        file_exists = True
    except FileNotFoundError:
        pass

    with open(LOG_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["timestamp", "host", "port", "status", "response_time_ms"])

        for row in rows:
            writer.writerow(row)

def main():
    print("Network Monitoring System")
    print("Press Ctrl+C to stop.\n")

    try:
        while True:
            rows = []

            for host, port in HOSTS:
                status, response_time = check_host(host, port)
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                rows.append([timestamp, host, port, status, response_time])
                print(f"{timestamp} | {host}:{port} | {status} | {response_time} ms")

            write_log(rows)
            print("-" * 60)
            time.sleep(10)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")

if __name__ == "__main__":
    main()

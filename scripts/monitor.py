import subprocess
import time


def network_probe():
    URL = "https://www.google.com/robots.txt"
    try:
        result = subprocess.check_output([
            "curl",
            "-k",
            "-o", "/dev/null",
            "-s",
            "--max-time", "0.6",
            "-w",
            "%{time_connect} %{time_starttransfer} %{size_download} %{time_total}",
            URL
        ]).decode()
    except subprocess.CalledProcessError:
        return {
            "tcp_connect_ms": None,
            "ttfb_ms": None,
            "speed_mbps": 0,
            "status": "DOWN"
        }

    t_connect, t_ttfb, size, t_total = map(float, result.split())
    speed = (size * 8) / (t_total * 1024 * 1024) if t_total > 0 else 0

    return {
        "tcp_connect_ms": round(t_connect * 1000, 1),
        "ttfb_ms": round(t_ttfb * 1000, 1),
        "speed_mbps": round(speed, 3),
        "status": "UP"
    }


def classify(sample):
    if sample["status"] != "UP":
        return "UNUSABLE"

    tc = sample["tcp_connect_ms"]
    tr = sample["ttfb_ms"]
    sp = sample["speed_mbps"]

    if tc <= 30 and tr <= 150 and sp >= 0.38:
        return "EXCELLENT"

    if tc <= 60 and tr <= 250 and sp >= 0.30:
        return "GOOD"

    if tc <= 100 and tr <= 400 and sp >= 0.20:
        return "OK"

    if tc <= 200 and tr <= 700 and sp >= 0.10:
        return "POOR"

    return "UNUSABLE"

def averaged_probe():
    samples = []

    # First run (cold start) — discard
    network_probe()
    time.sleep(0.3)

    # Next 3 runs — collect
    for _ in range(3):
        s = network_probe()
        if s["status"] == "UP":
            samples.append(s)
        time.sleep(0.3)

    if not samples:
        return {
            "tcp_connect_ms": None,
            "ttfb_ms": None,
            "speed_mbps": 0,
            "status": "DOWN"
        }

    avg_sample = {
        "tcp_connect_ms": round(
            sum(s["tcp_connect_ms"] for s in samples) / len(samples), 1
        ),
        "ttfb_ms": round(
            sum(s["ttfb_ms"] for s in samples) / len(samples), 1
        ),
        "speed_mbps": round(
            sum(s["speed_mbps"] for s in samples) / len(samples), 3
        ),
        "status": "UP"
    }

    return avg_sample

import time

DURATION_SECONDS = 5 * 60   # 5 minutes
INTERVAL_SECONDS = 3       # run every 10 seconds

start_time = time.time()

while time.time() - start_time < DURATION_SECONDS:
    avg = averaged_probe()
    print(avg)
    print("STATE:", classify(avg))
    time.sleep(INTERVAL_SECONDS)


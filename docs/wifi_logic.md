# Wi-Fi Quality Detection Logic

This module is responsible for **measuring Wi-Fi quality**, **classifying network health**, and producing a **single deterministic decision** that can be used later for automation (hotspot fallback, reconnection, etc.).

The goal is to keep this logic **pure, reusable, and side-effect free**.

---

## Design Philosophy

The code follows a strict separation of concerns:

Probe network → Average samples → Classify quality → Return STATE


Key principles:
- No hotspot or network switching logic
- No long-running control loops mixed with logic
- Functions either return data or return decisions

This makes the module:
- Easy to test
- Easy to reuse
- Safe to integrate with automation later

---

## High-Level Flow

1. Perform lightweight network probes using `curl`
2. Discard the first probe (cold start)
3. Collect multiple samples
4. Average metrics
5. Classify network quality into a discrete state

---

## Metrics Collected

Each probe measures:

- **TCP Connect Time (ms)**  
  Time taken to establish a TCP connection

- **TTFB – Time To First Byte (ms)**  
  Indicates server responsiveness and congestion

- **Effective Download Speed (Mbps)**  
  Calculated from downloaded payload size and total time

The probe URL used is intentionally small and stable:
https://www.google.com/robots.txt


---

## Core Functions

### `network_probe()`

**Responsibility:**  
Perform a single network probe and return raw metrics.

**Returns:**
- `dict` with metrics if probe succeeds
- `None` if network is unreachable or probe fails

This function has **no retry logic** and **no classification logic**.

---

### `averaged_probe()`

**Responsibility:**  
Run multiple probes and return averaged metrics.

**Behavior:**
- First probe is discarded (warm-up)
- Subsequent probes are collected
- Only successful probes are included
- Returns `None` if no valid samples exist

This smooths out transient spikes and avoids false triggers.

---

### `classify(sample)`

**Responsibility:**  
Convert averaged metrics into a **single network quality state**.

**Possible States:**
- `EXCELLENT`
- `GOOD`
- `OK`
- `POOR`
- `UNUSABLE`

**Decision Rules:**
Classification is based on thresholds for:
- TCP connect latency
- TTFB
- Effective speed

This function contains **no probing or timing logic** — only decision logic.

---

## Classification Thresholds

| State       | TCP Connect (ms) | TTFB (ms) | Speed (Mbps) |
|------------|------------------|-----------|--------------|
| EXCELLENT  | ≤ 30             | ≤ 150     | ≥ 0.38       |
| GOOD       | ≤ 60             | ≤ 250     | ≥ 0.30       |
| OK         | ≤ 100            | ≤ 400     | ≥ 0.20       |
| POOR       | ≤ 200            | ≤ 700     | ≥ 0.10       |
| UNUSABLE   | otherwise        |           |              |

These thresholds are intentionally conservative to avoid rapid network switching.

---

## Execution Model

During development, the module can be run directly:

```python
if __name__ == "__main__":
    while True:
        avg = averaged_probe()
        state = classify(avg)
        print("METRICS:", avg)
        print("STATE:", state)
        time.sleep(3)


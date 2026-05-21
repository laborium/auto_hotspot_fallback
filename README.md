# Auto Hotspot Fallback

Automatically switches to a mobile hotspot when Wi-Fi speed drops below a threshold and reconnects to Wi-Fi once the network recovers (Ubuntu + Android).

---

## Motivation
Hostel Wi-Fi is often unreliable and unstable. This project automates network failover so that a laptop can seamlessly switch to a mobile hotspot when Wi-Fi performance degrades, without manual intervention.

---

## High-Level Overview
- The laptop periodically monitors Wi-Fi speed.
- If the speed drops below a configured threshold, the phone’s hotspot is enabled.
- The laptop connects to the hotspot automatically.
- Once Wi-Fi becomes stable again, the system switches back.

---

## Requirements

### Laptop
- Ubuntu (20.04 or later recommended)
- Python 3.x
- Git
### Android Phone
- Android device with mobile hotspot support
- USB debugging capability

---

## Laptop Setup

Install required packages:

```bash
sudo apt update
sudo apt install python3 python3-pip adb network-manager
```

Verify installations:

```bash
python3 --version
adb version
```
## Android Setup

### Enable Developer Options
1. Open **Settings → About phone**
2. Tap **Build number** 7 times
3. Developer options will be enabled

### Enable USB Debugging
1. Go to **Settings → Developer options**
2. Enable **USB debugging**
3. Connect the phone to the laptop using a USB cable
4. Allow the USB debugging permission prompt on the phone

### Verify Phone Connection
Run:

```bash
adb devices
```
Expected output:

```text
List of devices attached
<device_id>    device
```
If no device appears:
Reconnect the USB cable
Ensure USB debugging is enabled

Accept the authorization prompt on the phone

---

## Project Status

 Phase 0 – Environment setup and project structure

--- 

##Current Phase

Android Setup to be done

# smart-accident-detection-poc
Standalone ESP32 retrofit safety PoC for two-wheelers: multi-sensor crash detection, severity scoring, microSD black-box logging, and escalated emergency alerts.


# Smart Accident Detection & Emergency Alert System for Two-Wheelers (PoC)

An external retrofit IoT safety Proof of Concept (PoC) designed for older motorcycles and scooters that lack factory-fitted crash telematics. This repository brings together the concept documentation, hardware wiring/skeleton firmware, and software simulations for multi-sensor fusion, severity scoring, power-safe black-box logging, and escalated emergency alerts.

---

## 1. Theme and Problem

* **Official Theme:** THEME-2 — Protecting Two-Wheeler Riders and Pedestrians (Sub-theme: Two-Wheeler Rider Safety).
* **Problem Definition:** The vast majority of older two-wheelers on Indian roads lack built-in accident detection or automated emergency notification systems. When a crash occurs on an isolated, rural, or high-speed road, a rider who is dazed, trapped, or unconscious cannot operate a mobile phone to call for help—delaying critical medical intervention and leaving incidents without objective data for reconstruction or insurance verification.
* **Evidence (Context Only — Concept Stage):** According to the Ministry of Road Transport and Highways (MoRTH), *Road Accidents in India 2024*, India recorded **4,87,707** road accidents and **1,77,175** fatalities (\~485/day), with **46.2%** two-wheeler fatality share, **70.8%** fatalities in rural areas, and **29,191** two-wheeler fatalities on National Highways (+8.9% YoY from 26,801 in 2023). *These figures document the problem context and do not claim proven fatality reductions by this unvalidated prototype.*

---

## 2. Solution Overview

A compact, weatherproof, externally mountable ESP32-based unit that attaches to existing two-wheelers without major rewiring or smartphone dependence.

* **Who uses it:** Daily commuters, delivery/fleet riders, solo travellers, and owners of older two-wheelers without factory emergency telematics.
* **What it does:** Continuously monitors motion and speed, separates probable crashes from potholes/hard braking using multi-sensor fusion, freezes a 60-second CSV black-box log (30 s pre + 30 s post impact) in small power-safe chunks, sounds a local buzzer during a 20–30 second false-alarm cancel window, and escalates uncancelled emergencies via SMS, sequential phone calls, a 112 flow (subject to approval/integration), and live Google Maps tracking.

---

## 3. How It Works

### Target 7-Step Pipeline

1. **Continuous Sensing:** ESP32 samples MPU6050 (\~100 Hz) and GPS (1 Hz) into a rolling 30-second circular RAM buffer.
2. **Impact Detection:** Acceleration spike triggers multi-factor analysis combining impact force, tilt angle, pre-crash speed, and post-impact stillness.
3. **Severity Calculation:** Scores four parameters (0–10) and computes weighted severity score:

   $$
   S = 0.40I + 0.25T + 0.20M + 0.15V
   $$

   where $I$ = Impact strength (40%, accelerometer), $T$ = Vehicle tilt (25%, gyro & accel), $M$ = Post-crash stillness (20%), and $V$ = Pre-crash speed (15%, GPS). *(Weights and thresholds are preliminary design assumptions pending calibration.)*
4. **Black Box Logging:** Writes 30 s pre-crash + 30 s post-crash data (\~350 KB CSV) to microSD in small flushed chunks so the file survives sudden vehicle power loss.
5. **Alarm & Cancellation:** High-volume local buzzer sounds with a 20–30 s cancel window so an unharmed rider can abort false alarms.
6. **Emergency Alerts:** If uncancelled, GSM/LTE sends SMS to registered contacts, sequentially calls Contact 1 and Contact 2, and attempts a 112 workflow (requires official approval/integration for production). Offline alerts queue locally for retry.
7. **Live Tracking & Follow-Up:** Sends updated Google Maps links every 30–60 s until acknowledged; late cancels trigger an "I am OK" follow-up SMS.

### Repository Structure

| Path | Description |
| :--- | :--- |
| `docs/idea_submission.md` | Full concept summary, MoRTH 2024 evidence, and prototype BOM estimates. |
| `sim/working_model.py` | End-to-end **software simulation** of the 7-step pipeline (ring buffer, scoring, chunked CSV writer, offline queue, cancel & alert stubs). |
| `sim/run_replay.py` | Lightweight CSV replay script scoring sample ride/crash events. |
| `sample_data/pothole_vs_crash.csv` | 5 synthetic scenarios (`normal_commute` through `highway_crash`). |
| `firmware/esp32_crash_detector.ino` | ESP32 starter sketch for Wokwi/bench I/O verification (buzzer + SOS/Cancel buttons + I2C init). |

---

## 4. Setup and Run

### A. Software Simulation (Python 3 — No External Packages Needed)

```bash
# 1. Clone the repository
git clone https://github.com/kavya-2222/smart-accident-detection-poc
cd smart-accident-detection-poc

# 2. Run the 5-scenario CSV replay script
python3 sim/run_replay.py --input sample_data/pothole_vs_crash.csv

# 3. Run the end-to-end working software model
python3 sim/working_model.py --scenario highway_crash
python3 sim/working_model.py --scenario highway_crash --cancel
python3 sim/working_model.py --scenario highway_crash --offline
python3 sim/working_model.py --scenario highway_crash --power-cut-chunks 1
```

### B. Hardware / Wokwi Bench Simulation

1. Open the Wokwi project link in **Section 7** (or paste `firmware/esp32_crash_detector.ino` into a new ESP32 project on [wokwi.com](https://wokwi.com)).
2. Wire the MPU6050 (`SDA=21`, `SCL=22`), Buzzer (`GPIO 25`), Cancel button (`GPIO 26`), and SOS button (`GPIO 27`).
3. Click **Start Simulation** to verify boot, Serial Monitor output, buzzer activation, and manual SOS/Cancel state transitions.

---

## 5. Data and Components

### Sample Data

* `sample_data/pothole_vs_crash.csv` — synthetic event scores representing normal riding, speed breaker, deep pothole, low-speed tip-over, and highway crash.

### Prototype Bill of Materials (Planning Estimates)

| Component | Primary Engineering Role | Est. Cost (INR) |
| :--- | :--- | ---: |
| ESP32 Microcontroller | Central processing, fusion, circular buffer & alert logic | ₹375 – ₹449 |
| MPU6050 Sensor | 3-axis accel/gyro for impact, tilt & stillness (\~100 Hz) | ₹127 – ₹199 |
| GPS Module | Latitude, longitude, pre-crash speed & timestamp (1 Hz) | ₹250 – ₹329 |
| GSM/LTE Module | Emergency SMS, sequential calls & live GPS tracking | ₹345 – ₹459 |
| microSD Module & Card | Power-safe 60 s CSV black-box storage (\~350 KB/incident) | ₹330 – ₹550 |
| Buzzer & SOS/Cancel Button | High-volume local alarm, manual SOS & false-alarm cancel | ₹59 – ₹136 |
| Battery & Power Regulation | Backup power for chunk writes & alerts on power loss | ₹400 – ₹800 |
| Waterproof Enclosure | Protects electronics & SD slot from rain, dust, vibration | ₹186 – ₹394 |
| Wires, PCB, Connectors & SIM | Integration hardware & initial data/SMS allowance | ₹350 – ₹700 |
| **Total Estimated Prototype Cost** | **Planning range (excluding taxes and shipping)** | **₹2,422 – ₹4,016** |

---

## 6. Results (Simulated PoC Output & Known Limitations)

### Replay Script Output (`sim/run_replay.py`)

```text
EVT-01 (normal_commute):    S=1.45/10 [LOW]    -> Log 60s CSV only; no external alert
EVT-02 (speed_breaker):     S=2.28/10 [LOW]    -> Log 60s CSV only; no external alert
EVT-03 (deep_pothole):      S=3.70/10 [MEDIUM] -> SMS + sequential calls to emergency contacts
EVT-04 (low_speed_tipover): S=4.90/10 [MEDIUM] -> SMS + sequential calls to emergency contacts
EVT-05 (highway_crash):     S=9.23/10 [HIGH]   -> Priority SMS, repeated calls, 112 flow & live tracking
```

### Scope Honesty & Where It Fails

* **Simulation vs. Hardware:** `sim/working_model.py` validates the software pipeline (ring buffer, scoring, chunked CSV logging, offline queuing, cancel logic) using synthetic data. Wokwi validates ESP32 boot, buzzer, and SOS/Cancel I/O only. Live MPU6050 sampling, GPS UART, microSD SPI, and GSM/LTE AT commands are not yet integrated in firmware.
* **False-Positive Gap Identified:** In the replay test, `EVT-03 (deep_pothole)` scored `3.70/10 [MEDIUM]`, which would trigger an alert before threshold/stillness calibration.
* **Real-World Limitations:** GPS signal dropouts in tunnels/dense areas, high peak current draw during GSM transmission, ongoing SIM/data costs, and regulatory approval required for automated 112/108 emergency dispatch.

---

## Demo and Pitch Links
- **Live ESP32 Hardware/UI Simulation (Wokwi):** https://wokwi.com/projects/483933223500445697
- **Idea Submission / Pitch PDF:** 
- **Demo Video:** Not recorded for this concept-stage submission; interactive simulation and replay scripts are provided above.

## Team
| Member | Role & Contributions |
| :--- | :--- |
| `ADAPA KAVYA SREE` | System architecture, severity scoring formula, and `README.md` documentation |
| `BHAMIDIPATI VENKATA SNIGDHA` | Python simulation & replay scripts (`sim/run_replay.py`, `sim/working_model.py`, `sample_data/`) |
| `SAHASRA KOORA` | ESP32 Wokwi simulation & pinout wiring (`firmware/esp32_crash_detector.ino`) |
| `MALEESE LIKHITHA SREE` | Road-safety evidence (MoRTH 2024), BOM cost breakdown, and submission PDF (`docs/`) |

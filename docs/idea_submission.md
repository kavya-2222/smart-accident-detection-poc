# Smart Accident Detection & Emergency Alert System for Two-Wheelers

**Concept:** External Retrofit Safety Device — Multi-Sensor Fusion, Black Box Logging & Escalated Emergency Alerts

## Theme
- **Selected Theme:** THEME-2: Protecting Two-Wheeler Riders and Pedestrians (Sub-theme: Two-Wheeler Rider Safety)
- **Why it fits:** Adds externally mountable crash detection, black-box logging, and automated emergency location alerts to older motorcycles and scooters without factory telematics, shortening post-crash communication delays.

## Problem Definition
Older two-wheelers on Indian roads generally lack built-in crash detection or automated emergency notifications. When a rider is dazed, trapped, or unconscious on an isolated, rural, or high-speed road, they may be unable to call for help—delaying rescue and leaving no objective pre-crash record for reconstruction or insurance claims.

## Road Users & Context
- **Who:** Motorcycle and scooter commuters, delivery riders, solo travelers, and owners of older two-wheelers (especially working-age riders aged 18–45).
- **Where:** Urban roads, National Highways, rural roads, and low-traffic accident-prone routes across India.
- **When:** High-impact collisions, night skids/falls, and solo crashes without bystanders.

## Proposed Solution
A compact, weatherproof ESP32-based retrofit unit that mounts without major rewiring:
1. Samples MPU6050 (~100 Hz) and GPS (1 Hz) into a 30 s rolling RAM buffer.
2. Detects abnormal impacts/tilt and computes severity score `S = 0.40I + 0.25T + 0.20M + 0.15V` (0–10 inputs; preliminary design assumptions).
3. Freezes a 60 s CSV black-box log (30 s pre + 30 s post, ~350 KB) on microSD using chunked, power-safe writes.
4. Sounds a local buzzer with a 20–30 s cancel window before escalating via GSM/LTE SMS, sequential calls, 112 attempt (pending official integration/approval), and periodic live location links.

## Evidence (Context Only — Concept Stage)
Source: Ministry of Road Transport and Highways (MoRTH), *Road Accidents in India 2024* (problem context only; does not claim proven fatality reductions):
- **Total Road Accidents (2024):** 4,87,707
- **Total Fatalities (2024):** 1,77,175 (~485/day)
- **Two-Wheeler Fatality Share:** 46.2%
- **Rural Fatalities Share:** 70.8%
- **National Highway Two-Wheeler Fatalities:** 26,801 (2023) → 29,191 (2024, +8.9% YoY)

## Feasibility & Prototype Cost Estimates (Planning Range)
Deployment channels: aftermarket retrofit via local garages/service centers, delivery/fleet operators, or road-safety programs.

| Component | Role | Est. Cost (INR) |
| :--- | :--- | :--- |
| ESP32 Microcontroller | Fusion, buffer, scoring & alert state machine | ₹375 – ₹449 |
| MPU6050 Sensor | 3-axis accel/gyro (~100 Hz) | ₹127 – ₹199 |
| GPS Module | Location, speed & timestamp (1 Hz) | ₹250 – ₹329 |
| GSM/LTE Module | SMS, sequential calls & tracking | ₹345 – ₹459 |
| microSD Module & Card | 60 s CSV black-box storage | ₹330 – ₹550 |
| Buzzer & SOS/Cancel Button | Local alarm, manual trigger & cancel | ₹59 – ₹136 |
| Battery & Power Regulation | Backup power for writes & alerts | ₹400 – ₹800 |
| Waterproof Enclosure | IP-rated dust/rain/vibration housing | ₹186 – ₹394 |
| Wires, PCB, Connectors & SIM | Integration hardware & initial allowance | ₹350 – ₹700 |
| **Total (excl. taxes & shipping)** | **Planning estimate** | **₹2,422 – ₹4,016** |

*Note: Automated 112/108 ambulance dispatch requires official approval/integration, and ongoing SIM/SMS costs should be accounted for in deployment.*

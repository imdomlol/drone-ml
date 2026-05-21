# /docs — Project Documentation

Everything that isn't code lives here.

## Purpose

Capture the *why* behind decisions, the design of the system, and the knowledge that someone new (including future-you) would need to pick the project up.

## What lives here

- **Architecture diagrams** (`architecture.md`), how `/sim`, `/model`, and `/onboard` connect. Data flow from training to deployment.
- **Hardware spec** (`hardware.md`), full bill of materials (motors, ESCs, frame, Pi model, flight controller, sensors, battery). Wiring diagrams.
- **Safety envelope** (`safety-envelope.md`), numeric limits the system must respect: geofence radius, max altitude, tilt, wind, battery floor, max descent rate.
- **Sensor calibration procedures** (`calibration.md`), IMU calibration, GPS setup, camera intrinsics. Easy to forget and painful to redo without notes.
- **Hardware characterization data** (`hardware-characterization.md`), measured motor response, sensor noise, battery sag. Feeds back into sim modeling.
- **Training runbook** (`training-runbook.md`), how to reproduce a training run from scratch: env setup, command to run, expected wall-clock time, where checkpoints land.
- **Deployment runbook** (`deployment-runbook.md`), how to flash a new model onto the Pi, how to verify it loaded correctly, rollback procedure.
- **Flight checklist** (`flight-checklist.md`), pre-flight, in-flight, post-flight steps. Print this and tape it to a clipboard. Hardware pre-flight items live here.
- **Incident files** (`incidents/`), one file per incident. Records what happened, root cause, and fix. Builds institutional memory.
- **Research notes** (`research/`), papers, blog posts, videos that informed design decisions. Link aggressively.

## Suggested files (create as needed)

```
docs/
├── README.md                       ← this file
├── architecture.md                 ← system overview + diagrams
├── hardware.md                     ← BOM, wiring, specs
├── safety-envelope.md              ← numeric limits (geofence, altitude, tilt, wind, battery floor)
├── calibration.md                  ← IMU, compass, ESC, camera procedures
├── hardware-characterization.md    ← measured motor response, sensor noise, battery sag
├── training-runbook.md             ← how to train a new model
├── deployment-runbook.md           ← how to deploy a model to the Pi
├── flight-checklist.md             ← pre/in/post-flight procedures
├── incidents/                      ← one file per incident
│   ├── template.md                 ← copy to start a new incident entry
│   └── 2026-MM-DD-short-title.md
└── research/                       ← summaries of relevant papers
    └── *.md
```

## What does NOT belong here

- Code (goes in `/sim`, `/model`, or `/onboard`)
- Live experiment results (those live next to the training scripts in `/sim`)
- Secrets, API keys, vehicle telemetry data

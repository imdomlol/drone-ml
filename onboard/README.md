# /onboard — Drone Flight Software

This is the code that actually runs on the Raspberry Pi while the drone is flying.

## Purpose

Load a trained policy from `/model`, read sensor data, run inference, and send motor commands to the flight controller. **No training, no learning — pure inference.**

## What lives here

- **Inference engine** — loads the TFLite/ONNX model and runs the policy forward pass on each control tick.
- **Sensor I/O** — reads IMU (gyroscope + accelerometer), GPS, and camera. Handles preprocessing (filtering, normalization) so model inputs match what was used during training.
- **Motor I/O** — translates policy output (motor commands) into PWM signals for the ESCs (electronic speed controllers).
- **Flight controller interface** — most likely MAVLink/MAVSDK to talk to a low-level flight controller (e.g., Pixhawk/PX4) if one is present. If the Pi is the only controller, this layer talks directly to the ESCs.
- **Mission manager** — high-level state machine: pre-flight checks → arm → takeoff → mission → land → disarm.
- **Safety / failsafe logic** — kill switch, geofence, low-battery return, loss-of-GPS handling. **This code matters more than the ML.**
- **Logging** — record sensor data, model outputs, and control actions to disk. Essential for debugging after a flight and for collecting real-world data to improve `/sim`.

## Control loop architecture

A typical loop runs at ~50–100 Hz:

```
sensors  →  preprocess  →  policy.infer()  →  postprocess  →  motors
                                                     ↓
                                                  log to disk
```

If model inference is too slow to fit in this budget, run the policy at a lower rate (e.g., 20 Hz for high-level commands) and use a classical PID controller at higher rate for low-level stabilization. **This hybrid approach is common and often more reliable than pure ML control.**

## Hardware assumptions

- Raspberry Pi 4 or 5 (Pi 5 strongly preferred for inference headroom)
- IMU (probably onboard the flight controller)
- GPS module
- Camera (Pi Camera or USB)
- ESCs + brushless motors
- Optional: USB Coral TPU for faster inference

## Safety rules

1. **Always have a manual override / kill switch.** Hardware-level if possible.
2. **Test indoors with props off** before any flight.
3. **First outdoor flights should be tethered or in a netted area.**
4. **Log everything.** When (not if) something goes wrong, the logs are the only thing that will tell you why.

## Deployment

This directory will eventually be deployed to the Pi via SSH/rsync or baked into a Pi OS image. Keep the runtime dependencies minimal — fewer moving parts means fewer things to debug on hardware.

# Hardware Characterization

Measurements of the real airframe used to tighten the sim model. See [[Phases]] Phase 7.

Update sections as data comes in.

## Motor response

- **Method:** TBD (step input, log RPM and thrust over time).
- **Rig:** TBD (thrust stand, ESC test bench).
- **Results:**
  - Rise time: TBD ms.
  - Steady-state thrust at full throttle: TBD N.
  - Thrust vs throttle curve: TBD (table or plot).
  - Time constant: TBD ms.
- **Sim model update:** TBD (which file, which parameter).

## Sensor noise

### IMU
- **Static bench test:** TBD seconds.
- **Accelerometer noise (1-sigma):** TBD m/s^2 per axis.
- **Gyro noise (1-sigma):** TBD deg/s per axis.
- **Bias drift over TBD minutes:** TBD.

### GPS
- **Stationary log duration:** TBD.
- **Position standard deviation:** TBD m horizontal, TBD m vertical.
- **Update rate (actual):** TBD Hz.

### Magnetometer
- **Heading noise (1-sigma):** TBD degrees.
- **Disturbance from onboard wiring:** TBD.

## Battery sag

- **Cell voltage vs throttle:** TBD (table or plot).
- **Sag at hover:** TBD V drop from rest voltage.
- **Sag at peak draw:** TBD V drop.
- **Voltage recovery time after high draw:** TBD s.

## Latency

- **Sensor read to actuator command, end to end:** TBD ms.
- **Inference time (quantized model):** TBD ms.
- **Slack relative to control loop period:** TBD ms.

## Open

- Whether to feed motor curves back into sim as a lookup table or fit a parametric model.
- How often to re-characterize (per build, per flight, when prop swapped).

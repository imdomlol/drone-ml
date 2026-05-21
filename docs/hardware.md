# Hardware

Bill of materials, wiring, and specifications for the as-built drone.

Source of truth for what is physically installed. Update when anything changes.

## Frame

- Type: quad-rotor, custom-built.
- Arm length: TBD.
- Total mass (with battery): TBD.
- Center of mass offset: TBD.

## Propulsion

- Motors: TBD (model, KV).
- ESCs: TBD (model, protocol: PWM / DShot / OneShot).
- Propellers: TBD (size, pitch, material).
- Battery: TBD (chemistry, cells, capacity, C rating).

## Compute

- Main: Raspberry Pi class. Model TBD.
- Storage: TBD (SD card class, size).
- Power to Pi: TBD (BEC, voltage rail).

## Sensors

- IMU: TBD (model, interface).
- GPS: TBD (model, update rate).
- Camera: TBD (model, resolution, frame rate, mount orientation).
- Magnetometer: TBD (if separate from IMU).
- Barometer: TBD (if used).

## Wiring

(insert wiring diagram or photo reference)

- Power distribution: TBD.
- Signal lines: TBD.
- Common ground: TBD.

## Safety hardware

- Kill switch: TBD (channel, type, fail-safe behavior).
- Manual override: TBD (RC receiver model, channel mapping).
- Geofence enforcement layer: software, see [[safety-envelope]].

## Notes

- Wiring photos and diagrams should be added inline as the build progresses.
- Update [[safety-envelope]] whenever mass, battery, or motor changes (envelope numbers depend on these).

# Calibration

Procedures for sensors and actuators. Easy to forget, painful to redo without notes.

Update each section the first time the procedure is run for real.

## IMU

- **When to recalibrate:** first install, after a hard landing, when bias drift exceeds TBD.
- **Procedure:** TBD.
- **Validation:** TBD (e.g. flat surface gyro reading near zero, accelerometer reads 1g down).

## Magnetometer / Compass

- **When:** first install, after location change beyond TBD, after nearby ferrous material added.
- **Procedure:** TBD.
- **Validation:** TBD.

## ESC

- **When:** first install, after ESC swap, after firmware update.
- **Procedure:** TBD (throttle range learn).
- **Validation:** TBD (motor spin start equal across all four).

## Camera

- **Intrinsics:** focal length, principal point, distortion. Calibration target TBD (checkerboard size, capture count).
- **Extrinsics:** mount orientation relative to body frame. Procedure TBD.
- **Validation:** TBD.

## GPS

- **Cold start verification:** time to fix TBD seconds in clear sky.
- **Position drift while stationary:** record TBD seconds, report standard deviation.

## Battery

- **Voltage telemetry calibration:** match telemetered voltage against bench multimeter at TBD cells.
- **Capacity calibration:** drain test, record actual mAh delivered.

## Open

- Which calibrations need to be redone before every flight vs once per build.
- Where calibration artifacts (camera matrix, IMU biases) are stored.

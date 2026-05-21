# Safety Envelope

Hard limits the system must respect. Enforced in the safety layer between policy and actuators, not as soft rewards.

If any value is violated, the safety layer overrides the policy.

## Numeric limits

Starting values. Hardware-dependent rows flagged; revise once airframe, battery, and GPS module are finalized in [[Drone Details]].

| Limit | Value | Notes |
|---|---|---|
| Geofence radius | 100 m default, 2000 m for mission attempts | Centered on takeoff GPS coordinate. Tighten to 30 m for first tethered flights. Mission needs >1 mile envelope. |
| Max altitude AGL | 50 m | Above ground level at takeoff. Well under FAA Part 107 (120 m). Mission cruise is 30 m. |
| Max tilt (roll, pitch) | 45° | Beyond this, lift falls off fast and recovery is hard. |
| Max angular rate | 180 deg/s | Per axis. Catches policy blowups, leaves room for waypoint nav. |
| Max descent rate | 3 m/s | Higher triggers throttle limit. Avoids vortex ring state. |
| Max ground speed | 8 m/s | Cruise target is 3–5 m/s. |
| Battery floor (voltage) | 3.5 V/cell triggers RTL, 3.3 V/cell triggers hard land | Assumes LiPo. Revise if chemistry changes. |
| Battery floor (capacity) | 30% remaining triggers RTL, 20% triggers hard land | Backup if voltage telemetry is noisy. Leaves ~25% reserve after return. |
| Wind ceiling | 5 m/s | Operational, not enforced in flight. No-go if exceeded pre-flight. |

## Behaviors on violation

- **Altitude ceiling hit:** clamp climb command, log event.
- **Geofence breach imminent:** velocity command reversed toward home.
- **Battery floor:** initiate RTL, non-overridable by policy.
- **Tilt cutoff:** attempt level recovery, log event.

## Pre-flight gates (not enforced in air, but block takeoff)

- Wind above 5 m/s: no-go.
- GPS satellites <8 (or equivalent HDOP threshold once receiver chosen): no-go.
- Battery voltage <4.1 V/cell (~90% charge): no-go for autonomous flight.
- Kill switch not responding on bench test: no-go.

## Open

- Recovery behavior if RTL itself fails (low battery + GPS dropout).
- Whether to allow temporary geofence breaches for landing approach.

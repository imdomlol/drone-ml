# Flight Checklist

Print this. Tape it to a clipboard. Do not skip items.

If any item fails, do not fly.

## Pre-flight, hardware

- [ ] Frame and arms intact, no cracks.
- [ ] Props secure, correct rotation per arm.
- [ ] Motors free, no debris in bell.
- [ ] All wiring secure, no chafing.
- [ ] Battery charged, voltage above pre-flight floor (see [[safety-envelope]]).
- [ ] Battery secured in mount.
- [ ] SD card seated, mounted, writable.
- [ ] Antennas attached and unobstructed.

## Pre-flight, software

- [ ] Correct model loaded (filename and hash recorded in flight log).
- [ ] Safety envelope file loaded, values match current build.
- [ ] Kill switch bench-tested: command sent, motors stop within TBD ms.
- [ ] Geofence center set to current GPS position.
- [ ] Logging enabled, free space sufficient.
- [ ] Time synced (GPS or manual).

## Pre-flight, environment

- [ ] Wind below ceiling (see [[safety-envelope]]).
- [ ] No precipitation.
- [ ] Visual line of sight clear.
- [ ] No people inside geofence besides crew.
- [ ] Observer present, role briefed.
- [ ] Regulatory check for flight area complete.

## Arming

- [ ] All four motors spin on idle command, equal pitch.
- [ ] Pilot has kill switch in hand.
- [ ] Pilot announces arm.

## In-flight

- [ ] Watch for unexpected attitude or descent.
- [ ] Watch battery voltage. If RTL triggers, do not override.
- [ ] If anything looks wrong: kill switch, then debrief.

## Post-flight

- [ ] Disarm before approaching.
- [ ] Touch motors with bare hand (briefly): not excessively hot.
- [ ] Battery voltage recorded.
- [ ] Pull logs from SD.
- [ ] Visual inspection of frame, props, wiring.
- [ ] Flight log entry created. If anything anomalous, create an incident file in [[incidents/template]].

## Notes

- Update this list the first time it is used. Real-world surprises go here.
- If a step is added because of an incident, link the incident file.

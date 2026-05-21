# Architecture

System overview for the custom quadrotor.

## Modules

- **/sim** — PyBullet environment, RL training, reward functions, classical PID baseline.
- **/model** — export from PyTorch to ONNX, quantization, validation.
- **/onboard** — Raspberry Pi runtime, sensor and motor I/O, safety logic, policy inference.
- **/docs** — this directory. Architecture, runbooks, hardware, flight checklist, incidents, research.

## Tool stack

Locked in Phase 0. Revisit triggers noted per row.

| Layer | Choice | Revisit if |
|---|---|---|
| Simulation | PyBullet | Sim physics gap too large after Phase 7 domain randomization. |
| ML framework | PyTorch | (not expected) |
| RL library | Stable-Baselines3 | Need to modify PPO internals, or gymnasium dependency clashes with env. |
| RL algorithm (default) | PPO | Sample efficiency unacceptable; consider SAC. |
| Export format | ONNX | Op set mismatch with on-device runtime, or PTQ accuracy regression too large. |
| On-device runtime | ONNX Runtime (ARM build) | Quantized model misses Pi control-loop latency budget; TFLite is the fallback. |
| Quantization | Post-training INT8 via ONNX Runtime tools | PTQ tanks policy performance; switch to quant-aware training. |
| Artifact storage | Local-only working runs in `/sim/runs/` (gitignored). Milestone artifacts archived manually. | Project gains a third contributor or a milestone is lost. Then set up shared folder or S3. |

## Data flow

```
[sim env] -> [policy training] -> [checkpoint]
                                      |
                                      v
                              [/model: export + quantize]
                                      |
                                      v
                              [quantized model file]
                                      |
                                      v
                       [/onboard: load + run inference]
                                      |
                                      v
                              [sensors -> policy -> actuators]
```

## Training loop (sim, offline)

1. PyBullet runs the quad and sensor stubs.
2. PID baseline produces low-level commands.
3. RL policy outputs residuals on top of PID.
4. Reward computed per step, gradients applied off-policy or on-policy depending on algorithm.

## Inference loop (onboard, online)

1. Sensors read at fixed rate.
2. State filtered.
3. PID produces baseline command.
4. Policy outputs residual.
5. Safety layer clips command (max tilt, max descent rate, geofence).
6. Command sent to ESCs.

## Cross-cutting

- Safety layer sits between policy and actuators. Policy cannot bypass it.
- Manual kill switch is hardware, not software.
- Logging on-device per flight, post-flight pull for review.

## Open

- Filter choice (complementary, EKF, none).
- Whether the policy sees raw IMU or filtered state.
- Whether to keep a float fallback model alongside the quantized one.

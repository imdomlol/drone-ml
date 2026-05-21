# drone-ml

Custom quad-rotor with ML-based autonomous stabilization, navigation, and landing. Train offline, infer on-device.

## Goal

Train a reinforcement learning policy in simulation, quantize and export it, run inference on a Raspberry Pi while the drone flies. No external connections during flight besides GPS.

## Approach

- Hybrid classical control plus ML, not pure end-to-end.
- Simulation-first (sim-to-real pipeline with domain randomization).
- Lightweight quantized models for on-device inference.
- Safety logic before ML cleverness.

## Repo Layout

| Directory | Purpose |
|-----------|---------|
| [`/sim`](sim/) | Training environment, RL scripts, reward functions |
| [`/model`](model/) | PyTorch to ONNX/TFLite export, quantization, validation |
| [`/onboard`](onboard/) | Raspberry Pi inference, sensor and motor I/O, safety logic |
| [`/docs`](docs/) | Architecture, runbooks, hardware specs, flight checklist, incidents |

Each directory has its own README with details.

## Stack

- Python, PyTorch, Stable-Baselines3
- gym-pybullet-drones (PyBullet) for simulation
- ONNX / TFLite for deployment
- Raspberry Pi 4 or 5 for onboard compute

## Status

In active development. Currently scaffolding the sim environment. See [`docs/`](docs/) for design docs and runbooks.

## License

[MIT](LICENSE)

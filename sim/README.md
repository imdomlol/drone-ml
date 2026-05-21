# /sim — Simulation & Training

This is where the drone learns to fly.

## Purpose

Train reinforcement learning (RL) policies inside a physics simulator. All compute-heavy work happens here on a PC or workstation — **never on the drone itself**.

## What lives here

- **Environment wrappers** — code that sets up the simulated drone (gym-pybullet-drones recommended) and exposes it as a Gymnasium environment.
- **Training scripts** — RL training loops using Stable-Baselines3 (PPO is the recommended starting algorithm for continuous control).
- **Reward functions** — define what "success" means for each task (stable hover, point-to-point flight, soft landing). Reward shaping is where most of the project's difficulty will live.
- **Domain randomization configs** — randomize mass, motor strength, wind, sensor noise, etc. during training. This is the single most important technique for closing the **sim-to-real gap**.
- **Checkpoints & logs** — TensorBoard logs and saved model weights from training runs.

## Recommended stack

| Component | Choice |
|-----------|--------|
| Simulator | gym-pybullet-drones (PyBullet under the hood) |
| RL library | Stable-Baselines3 |
| Framework | PyTorch |
| Logging | TensorBoard |

## Workflow

1. Define the task as a Gymnasium environment (observation space = sensor readings, action space = motor commands).
2. Write a reward function for that task.
3. Train a PPO agent with domain randomization enabled.
4. Evaluate in simulation. Save the trained policy as a `.pt` file.
5. Hand the saved policy off to `/model` for export and quantization.

## Tasks (in suggested order)

1. **Hover** — drone holds position against gravity.
2. **Waypoint navigation** — fly to a target XYZ coordinate.
3. **Landing** — descend safely to a target point on the ground.
4. **Composite mission** — chain the above into a 1-mile autonomous flight.

Start simple. Master hover before adding navigation.

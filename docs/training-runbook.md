# Training Runbook

How to reproduce a training run from scratch.

## Environment setup

- **Python:** TBD (version).
- **Venv / conda:** TBD.
- **Install:** TBD (`pip install -r requirements.txt` or similar).
- **GPU:** TBD (used / not used, CUDA version).
- **PyBullet version:** TBD.
- **RL library:** TBD (Stable-Baselines3 or CleanRL).

## Repo state

- Branch: TBD.
- Commit: record before training starts.
- Config file path: TBD.

## Command

```
TBD: exact command to launch training
```

## What to expect

- **Wall-clock time:** TBD per task (hover, navigation, landing).
- **Memory:** TBD.
- **Disk:** TBD per run (logs + checkpoints).
- **Reward curve shape:** TBD (description of healthy vs unhealthy).

## Outputs

- **Checkpoints land in:** TBD path.
- **TensorBoard / wandb logs in:** TBD.
- **Config snapshot copied to run dir:** yes / no, TBD.

## Validation after training

- [ ] Eval suite run (held-out perturbations).
- [ ] Reward and behavior metrics within target.
- [ ] Checkpoint hash recorded.
- [ ] Run summary appended to [[MEMORY]].

## Common failure modes

- TBD (fill in as encountered, also log to [[ERRORS]]).

## Open

- Seed strategy (fixed seed for reproducibility vs multiple seeds for variance).
- Whether to store checkpoints locally only or sync somewhere.

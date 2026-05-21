# Deployment Runbook

How to put a model on the Pi and verify it loaded correctly.

## Pre-deploy

- [ ] Model passed validation in /model.
- [ ] Quantized model latency within control loop budget (see [[hardware-characterization]]).
- [ ] Eval suite passes within regression bound on quantized model.
- [ ] Checkpoint hash and config recorded in [[MEMORY]].

## Deploy

1. Build artifact: TBD path to quantized model file.
2. Transfer to Pi: TBD (scp, rsync, USB).
3. Place at: TBD path on Pi.
4. Update active-model pointer: TBD (symlink, config file, env var).

## Verify on Pi (props off)

- [ ] Inference loads without error.
- [ ] Inference latency measured, within budget.
- [ ] Output range looks sane on a known input.
- [ ] Hash of loaded model matches expected.

## HIL test (props off)

- [ ] Pi runs control loop against sim.
- [ ] Safety layer clips out-of-range commands.
- [ ] Kill switch still works.

## Bench test (props off)

- [ ] Motor commands match expected sign and ordering.
- [ ] No unexpected oscillation in static state.

## Rollback

- [ ] Previous model file preserved at TBD path.
- [ ] One-step rollback: TBD command.
- [ ] Verify rollback by hash.

## Post-deploy log

- Date.
- Model hash, source commit, config.
- Test results.
- Notes.

## Open

- Whether to keep N previous models or just one.
- Whether deploys require a second person review for flight-critical changes.

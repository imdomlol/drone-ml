# /model — Export, Quantize, Package

This is the bridge between a model trained in `/sim` and a model that runs on the drone in `/onboard`.

## Purpose

Take a trained PyTorch policy and convert it into something that runs fast and small on a Raspberry Pi.

## What lives here

- **Export scripts** — convert PyTorch `.pt` checkpoints to **ONNX** or **TFLite** format.
- **Quantization scripts** — reduce model precision (FP32 → INT8) to shrink size and speed up inference. INT8 quantization typically gives 4× smaller models and 2–3× faster inference on ARM CPUs.
- **Validation scripts** — confirm the quantized model produces near-identical outputs to the original on a set of representative inputs. Quantization can silently degrade behavior; always verify.
- **Final artifacts** — the deployable model files (e.g., `policy_int8.tflite`) that `/onboard` will load.

## Recommended pipeline

```
PyTorch (.pt)  →  ONNX (.onnx)  →  TFLite (.tflite, INT8 quantized)
```

| Step | Tool |
|------|------|
| PyTorch → ONNX | `torch.onnx.export` |
| ONNX → TFLite | `onnx-tf` then `tf.lite.TFLiteConverter` |
| Quantization | TFLite post-training INT8 quantization with a calibration dataset |

## Why TFLite

TFLite has the best ARM CPU runtime for the Pi, plus optional support for the Coral Edge TPU if you want to add a USB accelerator later. ONNX Runtime is a solid alternative if you prefer to stay in the ONNX ecosystem.

## Validation checklist

Before declaring a model "deployment-ready":

- [ ] Quantized model outputs match FP32 model within tolerance
- [ ] Inference latency measured on actual Pi hardware (not desktop)
- [ ] Model size is reasonable for the Pi's storage
- [ ] Inputs/outputs documented (shape, dtype, normalization)

## A note on the sim-to-real gap

Even a perfectly quantized model can fail on real hardware if the simulation training didn't account for real-world physics. If the on-drone behavior diverges from sim, the fix is almost always in `/sim` (better domain randomization, more realistic sensor noise), not here.

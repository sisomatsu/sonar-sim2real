# Sonar Sim-to-Real Transfer Study

A controlled experiment testing whether synthetic sonar images generated in OceanSim can train a real underwater object detector without requiring expensive real sonar data collection.

## Overview

Collecting labeled sonar data requires a boat, a $10,000+ sonar unit, and expert annotators. This project tests whether a physics-based simulator (OceanSim) can replace that data collection pipeline.

We run a 5-condition experiment using the UATD dataset (9,200 real sonar images from a Tritech Gemini 1200ik) as our real-world benchmark.

## Experiment Conditions

| Condition | Training Data | mAP50 |
|---|---|---|
| 1 - Vanilla baseline | None (COCO pretrained) | 0.09% |
| 2 - Real data ceiling | 7,600 real UATD images | 83.6% |
| 3 - Small synthetic | 500 OceanSim frames | TBD |
| 4 - Large synthetic | 5,000 OceanSim frames | TBD |
| 5 - Synthetic + real | 5,000 synthetic + 50 real | TBD |

Test set: UATD_Test_2 (800 real sonar images, never seen during training)

## Stack

- Simulator: OceanSim (NVIDIA Isaac Sim 5.1)
- Detector: YOLOv8n
- Real dataset: UATD (Tritech Gemini 1200ik)
- GPU: NVIDIA L40S 44GB
- Sonar config: 120 degree FOV, 1200kHz, 5-25m range

## Repo Structure

scripts/generate_sonar_data.py   - OceanSim synthetic data generation
scripts/convert_to_yolo.py       - Convert UATD XML to YOLO format
configs/uatd.yaml                - UATD dataset config
results/results.md               - Experiment results
docs/setup.md                    - Setup instructions

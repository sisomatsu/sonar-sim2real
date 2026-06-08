# Setup Guide

## Requirements

- NVIDIA GPU with RT cores (L40S, A6000, RTX 3090+)
- NVIDIA Isaac Sim 5.1 via Brev isaac-launchable
- 256GB storage
- Ubuntu 20.04/22.04

## Key Paths

- Isaac Sim: /isaac-sim/
- OceanSim: /isaac-sim/extsUser/OceanSim/
- OceanSim assets: /isaac-sim/extsUser/OceanSim/OceanSim_assets/
- UATD data: /isaac-sim/UATD_Training/ and UATD_Test_1/ and UATD_Test_2/
- Synthetic data output: /isaac-sim/synthetic_data/
- Model weights: /isaac-sim/runs/

## Common Issues

Shared memory error during YOLOv8 training: add workers=0 to all train/val calls

OceanSim wont enable: run register_asset_path.py first

gdown fails partway: most files downloaded, run register_asset_path.py anyway

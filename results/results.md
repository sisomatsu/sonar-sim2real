# Experiment Results

| Condition | Training Data | mAP50 | mAP50-95 | ROV mAP50 |
|---|---|---|---|---|
| 1 - Vanilla | None | 0.09% | 0.04% | ~0% |
| 2 - Real ceiling | 7,600 real | 83.6% | 35.2% | 98.6% |
| 3 - Small synthetic | 500 synthetic | TBD | TBD | TBD |
| 4 - Large synthetic | 5,000 synthetic | TBD | TBD | TBD |
| 5 - Synthetic + real | 5,000 + 50 real | TBD | TBD | TBD |

## Notes
- Baseline matches UATD paper benchmark (Faster-RCNN: 83.9%)
- Test set: UATD_Test_2, 800 images, never used in training
- All conditions use identical hyperparameters: YOLOv8n, 50 epochs, batch 16, imgsz 640

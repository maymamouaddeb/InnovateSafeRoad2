
# InnovateSafe Road — TSYP11 RAS Technical Challenge Deliverables

This repository contains a **prototype and documentation** for an AI/IoT + Computer Vision solution to improve road safety, aligned with the TSYP11 RAS requirements.

## Structure
```
InnovateSafeRoad/
  cv/        -> demo.ipynb (object detection on traffic video => detections.csv)
  predict/   -> risk_demo.ipynb (synthetic telemetry => risk_score.csv)
  iot/       -> mqtt_sim.py (simulated V2V alerts => alerts.log)
  rl/        -> traffic_sim.ipynb (intersection timing heuristic)
  dashboard/ -> app.py (reads outputs and prints summary)
  docs/      -> images/schematics (optional)
  pitch/     -> InnovateSafe_Road_Pitch_TSYP11.pptx
  README.md  -> this file
```

## Quickstart
1. **CV Demo**: open `cv/demo.ipynb` and run all cells → creates `detections.csv`.
2. **Risk Prediction**: open `predict/risk_demo.ipynb` and run all cells → creates `risk_score.csv`.
3. **IoT Alerts**: `python iot/mqtt_sim.py` → generates `iot/alerts.log`.
4. **Dashboard**: `python dashboard/app.py` → prints summaries.

## Pitch Deck
The 5‑minute pitch deck is in `pitch/InnovateSafe_Road_Pitch_TSYP11.pptx`.

## Mapping to TSYP Requirements
- **GitHub repository + detailed README** ✅
- **Presentation (.pptx)** ✅
- **Prototype/PoC** ✅ (simulation notebooks/scripts)
- **Added value (optional)** ➜ link Kaggle notebooks if created.

Generated on 2025-12-11 15:59:37

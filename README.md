# PulseLens AI — Precision Pro Cross-Platform Web App (Windows & macOS)

Zero-hardware contactless vitals & stress scanner built with **FastAPI**, **SQLite**, **SQLAlchemy**, **Token Authentication**, and **468-Point MediaPipe Face Mesh + POS + 100 Hz Resampling + Spectral SNR-Gated rPPG**.

## What's Upgraded in Precision Pro (v6)
- **3-Zone Facial Mesh Tracking:** Tracks forehead + left cheek + right cheek landmark polygons in real time (with automatic YCbCr skin ROI fallback if offline).
- **SNR Signal Quality Index (SQI) Gate:** Measures spectral peak-to-noise ratio (`SQI: 52%–99%`) and holds the last stable reading during sudden head movement.
- **Rolling 5-Sample Median Stabilization:** Smooths beat-to-beat fluctuations so displayed BPM locks tightly to a finger pulse oximeter.
- **Cross-Platform Launchers:** Works identically on Windows (`Start_Windows.bat` / `python start.py`) and macOS (`python3 start.py` / `Start_Mac.command`).

## Quick Start
- **macOS:** Open Terminal inside `PulseLens_AI_Precision_Pro-v6` and run `python3 start.py`
- **Windows:** Double-click `Start_Windows.bat` or run `python start.py`
- **Demo Login:** Click **Use Demo Account** (`demo@pulselens.ai` / `demo1234`)

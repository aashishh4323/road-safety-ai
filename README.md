# AI-Based Intelligent Road & Vehicle Safety Monitoring System

A modular software foundation for road and vehicle safety monitoring using computer vision pipelines.

## Current Status

This repository is at the **software foundation** stage.
- Detection/tracking/accident modules expose interfaces and placeholder logic.
- **No trained model metrics are claimed.**
- Mock mode is supported for end-to-end API/dashboard development.

## Features

- FastAPI backend with modular routes
- SQLite + SQLAlchemy event/alert/detection persistence
- Detector abstractions for vehicle, pothole, helmet, seat-belt
- Tracker abstraction and simple placeholder tracker
- Movement analysis and rule-based accident scoring placeholder
- Context engine + risk engine + alert manager (dedupe/cooldown)
- React + Vite monitoring dashboard
- Unit/integration tests runnable without GPU

## Architecture

```
Frame/Input
 -> Detectors
 -> Tracker
 -> Movement Analyzer
 -> Accident Detector
 -> Context Engine
 -> Risk Engine
 -> Alert Manager
 -> Event Service/Repository
 -> API/Dashboard
```

## Repository Structure

- `backend/` FastAPI app, domain modules, tests
- `frontend/` Vite React dashboard
- `configs/` config examples
- `docs/` architecture/API/development docs
- `data/` dataset placement policy

## Installation

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Frontend
```bash
cd frontend
npm install
```

## Configuration

Copy `.env.example` to `.env` and update values.

Key variables:
- `MOCK_MODE=true`
- `DATABASE_URL=sqlite:///./road_safety.db`
- model paths: `VEHICLE_MODEL_PATH`, `POTHOLE_MODEL_PATH`, `HELMET_MODEL_PATH`, `SEATBELT_MODEL_PATH`

## Run

### Backend
```bash
cd backend
uvicorn app.main:app --reload
```

### Dashboard
```bash
cd frontend
npm run dev
```

## Testing

```bash
cd backend
pytest
```

## AI Model Integration (Future)

Replace detector placeholders by implementing `BaseDetector` subclasses with real inference code (PyTorch/YOLO compatible), keep normalized detection output unchanged, and preserve detector-to-context-engine separation.

## Future Improvements

- Integrate real detectors and trackers (YOLO + ByteTrack/BoT-SORT)
- Add calibrated speed estimation
- Add production auth, RBAC, and deployment hardening
- Add advanced dashboard analytics and charts

## Limitations / TODOs

- Current detections are mock placeholders for development
- Accident logic is transparent rule-based scoring, not a trained temporal model
- Notification channels are stubs (dashboard-focused)

## License

MIT (see `LICENSE`)

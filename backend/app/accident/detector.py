from dataclasses import dataclass
from datetime import datetime

from app.movement.analyzer import MovementEvent
from app.tracking.base import TrackedVehicle


@dataclass
class AccidentSignal:
    name: str
    score: float


@dataclass
class AccidentAssessment:
    event_type: str
    accident_score: float
    severity: str
    timestamp: datetime
    supporting_signals: list[AccidentSignal]


class AccidentDetector:
    def __init__(self, weights: dict[str, float] | None = None, threshold: float = 0.7):
        self.weights = weights or {
            "sudden_stop": 0.3,
            "abnormal_trajectory": 0.2,
            "collision_overlap": 0.3,
            "prolonged_stationary": 0.2,
        }
        self.threshold = threshold

    def assess(self, tracks: list[TrackedVehicle], movement_events: list[MovementEvent], overlap_indicator: float = 0.0) -> AccidentAssessment | None:
        if not tracks:
            return None

        signals: list[AccidentSignal] = []
        if any(event.event_type == "sudden_stop" for event in movement_events):
            signals.append(AccidentSignal(name="sudden_stop", score=self.weights["sudden_stop"]))
        if any(event.event_type == "moving_vehicle" and event.observations.get("direction") in {"left", "right"} for event in movement_events):
            signals.append(AccidentSignal(name="abnormal_trajectory", score=self.weights["abnormal_trajectory"]))
        if overlap_indicator > 0:
            signals.append(AccidentSignal(name="collision_overlap", score=self.weights["collision_overlap"] * min(overlap_indicator, 1.0)))
        if any(event.event_type == "stationary_vehicle" for event in movement_events):
            signals.append(AccidentSignal(name="prolonged_stationary", score=self.weights["prolonged_stationary"]))

        accident_score = sum(signal.score for signal in signals)
        if accident_score < self.threshold:
            return None

        severity = "critical" if accident_score >= 0.85 else "high"
        return AccidentAssessment(
            event_type="possible_accident",
            accident_score=accident_score,
            severity=severity,
            timestamp=datetime.utcnow(),
            supporting_signals=signals,
        )

from dataclasses import dataclass
from datetime import datetime

from app.tracking.base import TrackedVehicle


@dataclass
class MovementEvent:
    event_type: str
    track_id: str
    timestamp: datetime
    confidence: float
    severity: str
    observations: dict[str, float | str]


class MovementAnalyzer:
    def __init__(self, sudden_stop_threshold: float = 1.0):
        self.sudden_stop_threshold = sudden_stop_threshold
        self._last_velocity: dict[str, float | None] = {}

    def analyze(self, tracks: list[TrackedVehicle]) -> list[MovementEvent]:
        events: list[MovementEvent] = []
        for track in tracks:
            velocity = track.pixel_velocity or 0.0
            prev_velocity = self._last_velocity.get(track.track_id)

            if velocity == 0:
                event_type = "stationary_vehicle"
                severity = "low"
            else:
                event_type = "moving_vehicle"
                severity = "info"

            events.append(
                MovementEvent(
                    event_type=event_type,
                    track_id=track.track_id,
                    timestamp=track.timestamp,
                    confidence=track.confidence,
                    severity=severity,
                    observations={"pixel_velocity": velocity, "direction": track.direction or "unknown"},
                )
            )

            if prev_velocity is not None and prev_velocity > self.sudden_stop_threshold and velocity == 0:
                events.append(
                    MovementEvent(
                        event_type="sudden_stop",
                        track_id=track.track_id,
                        timestamp=track.timestamp,
                        confidence=track.confidence,
                        severity="medium",
                        observations={"previous_pixel_velocity": prev_velocity, "pixel_velocity": velocity},
                    )
                )
            self._last_velocity[track.track_id] = velocity
        return events

from datetime import datetime

from app.schemas.detection import DetectionResponse
from app.tracking.base import BaseTracker, TrackedVehicle


class SimpleTracker(BaseTracker):
    """Placeholder tracker to keep temporal state until ByteTrack/BoT-SORT is integrated."""

    def __init__(self):
        self._tracks: dict[str, TrackedVehicle] = {}

    def update(self, detections: list[DetectionResponse], timestamp: datetime | None = None) -> list[TrackedVehicle]:
        ts = timestamp or datetime.utcnow()
        updated: list[TrackedVehicle] = []
        for index, detection in enumerate(detections):
            track_id = detection.track_id or f"track_{index}_{int(ts.timestamp())}"
            center = ((detection.bbox.x1 + detection.bbox.x2) / 2, (detection.bbox.y1 + detection.bbox.y2) / 2)
            previous = self._tracks.get(track_id)
            previous_positions = list(previous.previous_positions) if previous else []
            previous_positions.append(center)
            previous_positions = previous_positions[-10:]

            velocity = None
            if len(previous_positions) >= 2:
                x1, y1 = previous_positions[-2]
                x2, y2 = previous_positions[-1]
                velocity = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

            direction = None
            if len(previous_positions) >= 2:
                dx = previous_positions[-1][0] - previous_positions[-2][0]
                dy = previous_positions[-1][1] - previous_positions[-2][1]
                if abs(dx) > abs(dy):
                    direction = "right" if dx >= 0 else "left"
                else:
                    direction = "down" if dy >= 0 else "up"

            track = TrackedVehicle(
                track_id=track_id,
                class_name=detection.class_name,
                current_bbox=detection.bbox,
                previous_positions=previous_positions,
                pixel_velocity=velocity,
                direction=direction,
                timestamp=ts,
                confidence=detection.confidence,
            )
            self._tracks[track_id] = track
            updated.append(track)
        return updated

import logging
from datetime import datetime

from app.accident.detector import AccidentDetector
from app.alerts.manager import AlertManager
from app.detection.helmet import HelmetDetector
from app.detection.pothole import PotholeDetector
from app.detection.seatbelt import SeatBeltDetector
from app.detection.vehicle import VehicleDetector
from app.intelligence.context_engine import ContextEngine
from app.intelligence.risk_engine import RiskEngine
from app.movement.analyzer import MovementAnalyzer
from app.tracking.tracker import SimpleTracker

logger = logging.getLogger(__name__)


class ProcessingPipeline:
    """Modular processing chain with graceful failure for detector modules."""

    def __init__(self, mock_mode: bool = True, alert_cooldown_seconds: int = 60):
        self.vehicle_detector = VehicleDetector()
        self.pothole_detector = PotholeDetector()
        self.helmet_detector = HelmetDetector()
        self.seatbelt_detector = SeatBeltDetector()
        self.tracker = SimpleTracker()
        self.movement = MovementAnalyzer()
        self.accident = AccidentDetector()
        self.context = ContextEngine()
        self.risk = RiskEngine()
        self.alerts = AlertManager(cooldown_seconds=alert_cooldown_seconds)
        self.mock_mode = mock_mode

    def process_frame(self, frame: object, source_id: str) -> dict:
        timestamp = datetime.utcnow()
        detections = []
        for detector_name, detector in [
            ("vehicle", self.vehicle_detector),
            ("pothole", self.pothole_detector),
            ("helmet", self.helmet_detector),
            ("seatbelt", self.seatbelt_detector),
        ]:
            try:
                detections.extend(detector.detect(frame=frame, source_id=source_id, timestamp=timestamp))
            except Exception as exc:  # noqa: BLE001
                logger.error("detector_failure module=%s error=%s", detector_name, exc)

        tracks = self.tracker.update(detections, timestamp=timestamp)
        movement_events = self.movement.analyze(tracks)
        accident_assessment = self.accident.assess(tracks, movement_events)

        context_result = None
        risk_result = None
        if accident_assessment:
            context_result = self.context.evaluate(
                event_type=accident_assessment.event_type.upper(),
                context={"severity": accident_assessment.severity},
            )
            risk_result = self.risk.calculate(
                event_type=accident_assessment.event_type,
                confidence=min(accident_assessment.accident_score, 1.0),
                persistence_count=1,
                supporting_signal_count=len(accident_assessment.supporting_signals),
                severity=accident_assessment.severity,
                repeated_occurrence=0,
            )

        return {
            "timestamp": timestamp,
            "source_id": source_id,
            "mock_mode": self.mock_mode,
            "detections": [d.model_dump() for d in detections],
            "tracks": [track.__dict__ for track in tracks],
            "movement_events": [event.__dict__ for event in movement_events],
            "accident_assessment": accident_assessment.__dict__ if accident_assessment else None,
            "context": context_result.__dict__ if context_result else None,
            "risk": risk_result.__dict__ if risk_result else None,
        }

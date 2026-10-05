from dataclasses import dataclass


RISK_LEVELS = ["INFO", "LOW", "MEDIUM", "HIGH", "CRITICAL"]


@dataclass
class RiskResult:
    score: int
    level: str
    reasons: list[str]


class RiskEngine:
    def __init__(self, high_threshold: int = 70, critical_threshold: int = 85):
        self.high_threshold = high_threshold
        self.critical_threshold = critical_threshold

    def calculate(
        self,
        event_type: str,
        confidence: float | None,
        persistence_count: int,
        supporting_signal_count: int,
        severity: str,
        repeated_occurrence: int,
    ) -> RiskResult:
        score = 0
        reasons: list[str] = [f"event={event_type}"]

        if confidence is not None:
            score += int(confidence * 30)
            reasons.append(f"confidence={confidence:.2f}")

        score += min(persistence_count * 5, 20)
        score += min(supporting_signal_count * 7, 21)
        score += min(repeated_occurrence * 4, 16)

        severity_boost = {"info": 0, "low": 5, "medium": 12, "high": 20, "critical": 30}.get(severity.lower(), 0)
        score += severity_boost
        reasons.append(f"severity={severity.lower()}")

        if score >= self.critical_threshold:
            level = "CRITICAL"
        elif score >= self.high_threshold:
            level = "HIGH"
        elif score >= 50:
            level = "MEDIUM"
        elif score >= 25:
            level = "LOW"
        else:
            level = "INFO"

        return RiskResult(score=min(score, 100), level=level, reasons=reasons)

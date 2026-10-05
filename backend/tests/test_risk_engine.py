from app.intelligence.risk_engine import RiskEngine


def test_risk_engine_classifies_high():
    engine = RiskEngine(high_threshold=60, critical_threshold=80)
    result = engine.calculate(
        event_type="POSSIBLE_ACCIDENT",
        confidence=0.95,
        persistence_count=3,
        supporting_signal_count=3,
        severity="high",
        repeated_occurrence=2,
    )
    assert result.level in {"HIGH", "CRITICAL"}
    assert result.score >= 60

from app.intelligence.context_engine import ContextEngine


def test_context_rule_match():
    engine = ContextEngine()
    result = engine.evaluate("HELMET_VIOLATION", {"movement": "normal"})
    assert result.should_alert is True
    assert result.matched_rule_id == "helmet_violation_normal_motion"

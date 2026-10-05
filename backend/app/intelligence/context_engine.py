from dataclasses import dataclass
from datetime import datetime

from app.intelligence.rules import ContextRule, default_rules


@dataclass
class ContextEvaluation:
    matched_rule_id: str | None
    severity: str
    should_alert: bool
    supporting_signals: list[str]
    timestamp: datetime


class ContextEngine:
    def __init__(self, rules: list[ContextRule] | None = None):
        self.rules = rules or default_rules()

    def evaluate(self, event_type: str, context: dict[str, str]) -> ContextEvaluation:
        for rule in self.rules:
            if not rule.enabled:
                continue
            if rule.conditions.get("event_type") and rule.conditions["event_type"] != event_type:
                continue
            condition_matches = [
                key for key, value in rule.conditions.items()
                if key == "event_type" or context.get(key) == value
            ]
            if len(condition_matches) == len(rule.conditions):
                return ContextEvaluation(
                    matched_rule_id=rule.rule_id,
                    severity=rule.severity,
                    should_alert=True,
                    supporting_signals=condition_matches,
                    timestamp=datetime.utcnow(),
                )

        return ContextEvaluation(
            matched_rule_id=None,
            severity=context.get("severity", "info"),
            should_alert=False,
            supporting_signals=[],
            timestamp=datetime.utcnow(),
        )

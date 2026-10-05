from dataclasses import dataclass, field


@dataclass
class ContextRule:
    rule_id: str
    name: str
    conditions: dict[str, str]
    severity: str
    cooldown_seconds: int
    enabled: bool = True
    metadata: dict[str, str] = field(default_factory=dict)


def default_rules() -> list[ContextRule]:
    return [
        ContextRule(
            rule_id="helmet_violation_normal_motion",
            name="Helmet Violation with Vehicle Presence",
            conditions={"event_type": "HELMET_VIOLATION", "movement": "normal"},
            severity="medium",
            cooldown_seconds=60,
        ),
        ContextRule(
            rule_id="possible_accident",
            name="Possible Accident",
            conditions={"event_type": "POSSIBLE_ACCIDENT"},
            severity="critical",
            cooldown_seconds=30,
        ),
    ]

from datetime import datetime, timedelta

from app.alerts.manager import AlertManager


def test_alert_cooldown_deduplicates():
    manager = AlertManager(cooldown_seconds=60)
    t0 = datetime.utcnow()
    assert manager.should_generate("evt_1", now=t0)
    assert not manager.should_generate("evt_1", now=t0 + timedelta(seconds=30))
    assert manager.should_generate("evt_1", now=t0 + timedelta(seconds=61))

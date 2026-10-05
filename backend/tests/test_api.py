from datetime import datetime


def test_health_endpoint(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_event_create_and_list(client, sample_event_payload):
    create = client.post("/api/events", json=sample_event_payload)
    assert create.status_code == 201
    event_id = create.json()["id"]

    get_one = client.get(f"/api/events/{event_id}")
    assert get_one.status_code == 200

    list_response = client.get("/api/events")
    assert list_response.status_code == 200
    assert len(list_response.json()) >= 1


def test_alert_lifecycle(client, sample_event_payload):
    event_create = client.post("/api/events", json=sample_event_payload)
    event_id = event_create.json()["id"]

    alert_payload = {
        "event_id": event_id,
        "severity": "high",
        "title": "Possible incident",
        "message": "Investigate immediately",
        "timestamp": datetime.utcnow().isoformat(),
        "source": "camera_01",
        "status": "generated",
        "metadata": {"source": "mock"},
    }
    alert_create = client.post("/api/alerts", json=alert_payload)
    assert alert_create.status_code == 201
    alert_id = alert_create.json()["id"]

    ack = client.post(f"/api/alerts/{alert_id}/acknowledge")
    assert ack.status_code == 200
    assert ack.json()["status"] == "acknowledged"

    resolved = client.post(f"/api/alerts/{alert_id}/resolve")
    assert resolved.status_code == 200
    assert resolved.json()["status"] == "resolved"


def test_dashboard_endpoints(client, sample_event_payload):
    client.post("/api/events", json=sample_event_payload)

    summary = client.get("/api/dashboard/summary")
    assert summary.status_code == 200

    recent = client.get("/api/dashboard/recent-events")
    assert recent.status_code == 200
    assert "items" in recent.json()

    active = client.get("/api/dashboard/active-alerts")
    assert active.status_code == 200
    assert "items" in active.json()

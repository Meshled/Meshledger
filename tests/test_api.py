from fastapi.testclient import TestClient

from app.main import create_app


def make_client(tmp_path):
    app = create_app(tmp_path / "test.db")
    return TestClient(app)


def agent_payload():
    return {
        "name": "Internal research assistant",
        "operator": "Example team",
        "environment": "development",
        "claimed_provider": "Example provider",
        "claimed_model": "Example model",
    }


def test_health_and_create_agent(tmp_path):
    client = make_client(tmp_path)

    assert client.get("/health").json() == {"status": "ok"}

    response = client.post("/api/agents", json=agent_payload())
    assert response.status_code == 201

    agent = response.json()
    assert agent["status"] == "unverified"
    assert agent["name"] == "Internal research assistant"
    assert agent["agent_id"]

    listed = client.get("/api/agents").json()
    assert len(listed) == 1
    assert listed[0]["agent_id"] == agent["agent_id"]


def test_evidence_is_recorded_but_not_verified(tmp_path):
    client = make_client(tmp_path)
    agent = client.post("/api/agents", json=agent_payload()).json()

    response = client.post(
        f"/api/agents/{agent['agent_id']}/evidence",
        json={
            "issuer": "Example issuer",
            "claim": "Example evidence claim",
            "reference": "https://example.invalid/evidence",
        },
    )
    assert response.status_code == 201
    assert response.json()["verification_status"] == "not_verified"

    detail = client.get(f"/api/agents/{agent['agent_id']}").json()
    assert len(detail["evidence"]) == 1
    assert detail["evidence"][0]["issuer"] == "Example issuer"


def test_revoke_adds_audit_event(tmp_path):
    client = make_client(tmp_path)
    agent = client.post("/api/agents", json=agent_payload()).json()

    response = client.post(f"/api/agents/{agent['agent_id']}/revoke")
    assert response.status_code == 200
    assert response.json()["status"] == "revoked"

    detail = client.get(f"/api/agents/{agent['agent_id']}").json()
    assert detail["status"] == "revoked"

    events = client.get("/api/audit-events").json()
    assert any(event["action"] == "agent.revoked" for event in events)


def test_unknown_agent_returns_404(tmp_path):
    client = make_client(tmp_path)

    response = client.get("/api/agents/not-a-real-id")
    assert response.status_code == 404

# Martyslog

Auditable catalog for AI agents, assets, findings, ownership, and change history.

Named from the Greek *martys* (μάρτυς, "witness") + *log* — a witness log for what agents claim.

The first release is a local-only inventory and audit API. It records claims and evidence; it does not independently verify them or prove that an agent is safe.

## Current status

This is an early prototype. It does not yet include:

- User authentication or authorization
- Multi-tenant access controls
- A web dashboard
- External provider connectors
- Credential verification
- Automated remediation

Do not expose this application to a network as-is.

## Requirements

- Python 3.11 or later
- pip

## Run locally

From the repository folder:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Then check:

```bash
curl http://127.0.0.1:8000/health
```

The SQLite database is created at `data/agents.db` by default. Override the location with the `MARTYSLOG_DB_PATH` environment variable.

## API

| Method | Path | Description |
|---|---|---|
| GET | `/health` | Liveness check |
| POST | `/api/agents` | Register a new agent |
| GET | `/api/agents` | List agents |
| GET | `/api/agents/{agent_id}` | Agent detail with evidence |
| POST | `/api/agents/{agent_id}/evidence` | Record an evidence claim |
| POST | `/api/agents/{agent_id}/revoke` | Revoke an agent |
| GET | `/api/audit-events` | Full audit trail |

## Tests

```bash
pip install -r requirements.txt
pytest -q
```

## Security

See [SECURITY.md](SECURITY.md) for the deployment boundary and vulnerability reporting.

## License

Apache License 2.0 — see [LICENSE](LICENSE).

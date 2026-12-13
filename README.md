# Meshledger
Auditable catalog for AI agents, assets, findings, ownership, and changehistory.
The first release is a local-only inventory and audit API. It recordsclaims and evidence; it does not independently verify them or prove thatan agent is safe.
## Current status
This is an early prototype. It does not yet include:
- User authentication or authorization- Multi-tenant access controls- A web dashboard- External provider connectors- Credential verification- Automated remediation
Do not expose this application to a network as-is.
## Requirements
- Python 3.11 or later- pip
## Run locally
From the repository folder:
```bashpython -m venv .venv

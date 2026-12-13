# Security policy
## Current deployment boundary
This initial release is a local-development prototype. It has noauthentication, authorization, or tenant isolation.
Run it bound to `127.0.0.1` only. Do not expose it to the internet oran untrusted network.
## Reporting a vulnerability
Please do not post secrets, customer data, or a working exploit in apublic issue. Use GitHub's private vulnerability reporting feature if itis enabled for this repository. Otherwise, contact the maintainersprivately before disclosing details publicly.
## Data handling
The application stores agent records, evidence claims, and audit eventsin a local SQLite database. Do not add real customer data or credentialsto this repository.

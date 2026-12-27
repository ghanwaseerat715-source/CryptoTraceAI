# Architecture
FastAPI exposes modular routers. Service functions contain deterministic analysis logic. SQLAlchemy stores cases and bug records. Evidence copies are stored separately under `data/evidence`; generated reports use `data/reports` when extended.

## Evidence handling
The intake endpoint writes a uniquely named copy and marks it read-only where supported. It returns intake hashes. The analysis endpoint reads the stored copy and calculates hashes again. This starter does not implement signed, externally witnessed chain-of-custody events or forensic disk imaging.

## Threat scoring
`/api/anomaly/score` is an explainable rule-based scoring baseline, not a trained AI model. It must be described as heuristic scoring in reports.

## Authentication
Authentication and role-based access control are not implemented in this starter. Do not expose it to an untrusted network or use it for sensitive production investigations until authentication, authorization, audit integrity, encryption-at-rest, retention, and deployment hardening are added.

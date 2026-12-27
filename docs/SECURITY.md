# Security Notes
- Uploaded content is treated as untrusted bytes and never executed.
- File-size limits are enforced for uploads.
- Evidence filenames are reduced to a basename and stored under a generated UUID.
- This starter has no authentication; keep it local.
- Configure a reverse proxy, authentication, authorization, TLS, secrets, rate limits, audit retention, and encrypted storage before any multi-user deployment.
- Do not use the service to bypass access controls or decrypt files without authorization.

# Deployment, testing and security

Use these prompts to plan a release. Keep only relevant decisions in the PRD. Assign an accountable role and evidence to each gate. An unassigned critical responsibility blocks readiness.

## Interview before choosing infrastructure

Ask where the application runs, who maintains it, existing domain and DNS access, downtime tolerance, budget, connectivity, supported runtimes, persistent volumes, backups and operating experience. Resolve any dependency that could invalidate the proposal before selection.

| Possible environment | Evidence to ask for |
|---|---|
| Managed plan, including Hostinger | Exact plan, build commands, runtime version, long-running services, database access, quotas, logs, TLS and restoration. A provider name alone establishes none of these. |
| Private VPS | Public or private addresses, firewall, OS maintenance owner, storage budget, process restart, reverse proxy and patch schedule. |
| NAT VPS | Confirm forwarded ports, public route, upstream proxy ownership and end-to-end reachability. DNS alone does not forward traffic. Verify HTTPS access from outside before accepting a public launch. DNS validation of a certificate does not establish application reachability. |
| Offline device | Installation, local-only binding, package verification, restart, asset availability, external backup media, restore and upgrade while disconnected. Do not require public DNS or a public certificate for loopback. |

## Selected deployment plan

- Sketch the path from client through ingress to runtime and storage, marking trust boundaries. Document the chosen environment and any external processor. For a public service assign registrar, DNS, renewal and recovery ownership. Specify relevant records, propagation checks, HTTP redirect, certificate issuer, validation method, renewal automation, expiry alert and a renewal test. Never request private keys in chat.
- Record a reproducible build, lockfile, separate environment configuration, migration order, health check, smoke test, monitored rollout and rollback trigger. Consider Docker when supported and useful. Name image version, unprivileged runtime, persistent volumes, secret injection and restart policy. For direct installs specify artifact, service manager and restart strategy. Distinguish restoring application files from restoring compatible data. Test a failed migration on a copy.
- Define retention, backup location, restore drill, acceptable data loss and recovery time with the owner. Identify alerts for service failures, capacity and expired certificates. State who responds and how to recover when a dependency is unavailable.

## Release evidence

1. Trace each critical requirement to a test with input, expected result and environment. Plan lint, type check, production build, unit tests for business rules, integration tests against the database and migrations, and browser tests per role. Include duplicate requests, interrupted writes, empty states, accessibility, realistic device widths and load targets where applicable.
2. Map sensitive data, identities and trust boundaries. Plan a scoped defensive review using applicable [OWASP ASVS](https://asvs.owasp.org/) controls. Check server-side permissions for every privileged action and resource, session expiry, input validation, output handling, anti-CSRF for cookie-based writes, secret handling, dependency review, redacted logs, audit records, backup access and transport protection. Include denied operations with unchanged data. Avoid claiming certification.
3. Record each gate as planned, blocked, passed or failed with evidence and date when executed. Block release for unresolved critical access or integrity failures, missing required audit evidence, failed restore, or unreachable public HTTPS. Assign remediation and retest. Define exception authority for lower risks. Keep document validation separate from application testing and deployment.

For certificate planning consult [Let’s Encrypt challenge types](https://letsencrypt.org/docs/challenge-types/). Verify provider-specific claims with the selected plan's official documentation.

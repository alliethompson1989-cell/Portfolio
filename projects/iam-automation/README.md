# IAM automation lab

Three related demonstrations using synthetic HR and directory records. This is an AI-assisted learning and portfolio prototype, not a claim of production AD or Entra deployment. All outputs are review-only; nothing changes real accounts.

| Demonstration | Tool | Purpose |
| --- | --- | --- |
| Joiner/mover/leaver planner | PowerShell | Propose provisioning, role alignment and disabling actions |
| Access audit | Python | Flag stale accounts, unusual groups, duplicate usernames and missing MFA registration |
| HR/directory reconciliation | Python | Identify missing, orphaned, terminated and misaligned identities |

## Professional context

This lab is a new synthetic demonstration inspired by my previous identity administration and integration support work. It is not a copy of employer code.

My experience at Accenture supporting a healthcare insurance environment included creating employee accounts, using scripts for bulk account updates, assigning access by job role, comparing employee and directory records, reviewing accounts for deactivation, troubleshooting synchronization, testing scripts and automating access reports.

Across my integration and technical support roles, I have also worked with automated data extraction, field mapping, reusable import templates, duplicate and missing record checks, source-to-target reconciliation, scheduled jobs, automatic notifications and verification after synchronization failures.

The lab connects those experiences: a stable employee identifier joins records; role mappings establish expected access; exceptions are reported rather than silently corrected; proposed account changes require human review.

## How I approach automation

I start by understanding what the process is supposed to accomplish and which steps are repetitive, risky or error-prone. I map inputs, outputs and decision points before choosing a tool. My scripting experience includes writing smaller scripts from scratch, adapting existing scripts, combining reusable code, consulting documentation, and using AI assistance where useful. I work with conditional logic, report generation, application calls and troubleshooting.

I test normal and unusual scenarios against sample data, compare actual and expected results, investigate failures, document the workflow and monitor for further improvements. For identity automation in particular, I favor explicit approval for sensitive changes and clear exception reports over silent correction.

## Run locally

From this directory, with Python 3.10+ and PowerShell 7:

```sh
python identity_lab.py audit
python identity_lab.py reconcile
python -m unittest -v
pwsh -File lifecycle.ps1
```

Expected reconciliation: E02 review disable, E03 review role alignment, E04 review create, E05 review orphan. E01 is aligned but has a duplicate username; E02 has stale sign-in, extra group and missing MFA registration. The PowerShell planner proposes changes only for HR-known identities.

## Design decisions

Employee ID is the stable join key; usernames can change. Duplicate IDs stop processing rather than silently overwrite records. A fixed audit date makes the sample repeatable. Role mappings are an illustrative allowlist, not proof of unauthorized access. MFA registration is not proof of enforcement. Orphans may be service accounts or exceptions; review before acting. No secrets, external packages or tenant access required.

## Production considerations

A real implementation would need approved HR and directory connectors, least-privilege credentials, pagination, reliable sign-in data, exception handling, protected logs, explicit approvals, dry runs, retry/idempotency controls, rollback plans and tenant-specific testing. Termination handling must follow organizational policy, including session revocation and retention requirements. Group assignment must account for nested groups, privileged roles and legitimate exceptions.

## Interview discussion

- Why automate? Reduce manual work and make exceptions visible and repeatable.
- Why not immediately disable an account? Data can be stale or incomplete; review and authorization prevent accidental lockouts.
- Why PowerShell and Python? PowerShell is common for Microsoft administration; Python is useful for data comparison, validation and reporting.
- What would I improve next? Add contract tests, approval gates, structured audit logs and a mock connector before connecting to any real directory.

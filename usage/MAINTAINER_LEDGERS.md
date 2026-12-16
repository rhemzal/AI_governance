# Maintainer ledgers (upstream only)

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

Kit-repo audit and fix ledgers stay in the upstream checkout. They are listed under
`kit-manifest.yml` **exclude** so copy imports do not receive them:

- `usage/AUDIT_REPORT.md`
- `usage/FIX_PLAN.md`

Read them on the public kit repository:

- [AUDIT_REPORT.md](https://github.com/rhemzal/AI_governance/blob/main/usage/AUDIT_REPORT.md)
- [FIX_PLAN.md](https://github.com/rhemzal/AI_governance/blob/main/usage/FIX_PLAN.md)

Adopters keep their own project audit/fix records under host-owned paths. Do not
treat upstream ledgers as part of a selected import snapshot.

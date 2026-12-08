# Deployment helpers and diagnostics

The customer entry point is the root `Healthcare_Launcher.ipynb`, not a command
to run every script in this directory.

| File/group | Supported purpose |
|---|---|
| `deployment_safety.py` | Anonymous revision-bound public assets, complete read-only inventory, fail-closed target checks and notebook read-back comparison |
| `deploy_ontology_agent.py` | Launcher ontology/child-graph/inherited-agent step; expects the inherited definition format and stops on incompatible generation or required failure |
| Other `deploy_*`, `clients/`, `fabric_auth.py`, `convert_from_source.py` | Advanced source/maintenance utilities; review each caller, dependencies, target and mutation effects before use |
| `_check_*`, `_diagnose_*`, `_fix_*`, `_export_*`, `_wire_*`, other `_*.py` and `maintenance/` | Historical operator diagnostics/maintenance, not customer setup or an automatic repair toolkit |

Some advanced utilities assume Windows Azure CLI invocation, an author's local
configuration or specific item IDs and can change/delete resources. Do not copy
those assumptions into a customer tenant or treat a file named “diagnose” as
necessarily read-only. Do not run them to bypass launcher guards.

For source defects use a sanitized issue; for identity, permissions, policy or
billing use your own administrators. Follow
[troubleshooting](../docs/reference/TROUBLESHOOTING.md) and
[approved recovery/cleanup](../lab-guide/09-cleanup.md).

## Offline development checks

Use an isolated Python environment, install `requirements-dev.txt` from the
repository root, then run:

```bash
python -m unittest discover -s tests -v
```

These are mocked/offline checks. They do not execute Fabric notebooks, contact
a tenant, deploy resources or establish customer-release readiness. See
[validation](../docs/reference/VALIDATION.md) for the operator-run gates.

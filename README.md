# Fabric Healthcare + Copilot Studio Demo

Use **Copilot Studio** as the orchestration and user-experience layer over an
existing Microsoft Fabric healthcare workspace:

**Fabric data and models > two specialist Fabric agents > Healthcare Intelligence
Agent in Copilot Studio > Teams / Microsoft 365 Copilot**

## Set up in this order

1. **[Fabric Data Agents](DATA_AGENT_GUIDE.md)**: open the existing Analytics and
   Relationship agents, confirm their sources, and copy or compare the full
   instructions in the guide.
2. **[Copilot Studio](COPILOT_STUDIO_SETUP_GUIDE.md)**: open the Healthcare
   Intelligence Agent, add the two agents through **Fabric IQ Data MCP**, paste
   the orchestrator instructions, test routing, and configure Teams/Microsoft 365
   publication when authorized.

| Specialist | Source | Use for |
|---|---|---|
| `HealthcareAnalyticsAgent` | `HealthcareDemoHLS` semantic model only | Governed KPIs, rates, financial totals, trends, rankings and comparisons |
| `HealthcareRelationshipAgent` | `Healthcare_Demo_Ontology_HLS` ontology | Relationship paths and bounded connected-record examples, not independent joins or authoritative aggregates |

Mixed requests call Analytics first, preserve its exact result, then ground the
Relationship request in that result. The response separates the aggregate
finding from the connected examples.

**Reuse the working workspace. Do not run `Healthcare_Launcher.ipynb`, regenerate
data, connect the workspace to Git, or migrate the ontology for this setup.**
The two guides use manual portal configuration; there is no service-exported
solution package or automated deployment in this increment.

The instructions and UI observations were supplied by the user on **November
17, 2026**. Routing success is user-reported; repository documentation does not
establish current saved/published parity or live validation. Use synthetic data
only. This demo does not provide clinical advice, and prompt rules are not
security or PHI controls.

## Retained foundation

Lakehouses, notebooks, pipelines, semantic model, ontology/graph, reports and
optional Real-Time Intelligence assets remain unchanged. The working workspace
may differ from these repository definitions.

- [Inherited Fabric accelerator overview](LEGACY_FABRIC_README.md)
- [Legacy HealthcareHLSAgent SQL/DAX reference](LEGACY_HLS_DATA_AGENT_GUIDE.md)
- [Power BI dashboard reference](POWERBI_DASHBOARD_GUIDE.md)
- [Optional RTI reference](RTI_STREAMING_GUIDE.md)

Foundry-specific files are retained for reference and provenance, not required
for this Studio path. Microsoft 365's built-in Fabric IQ experience is separate
from this custom Studio agent. Cowork is outside the demonstrated core setup.

Implementation is on `copilot-studio-integration`; `main` remains the supplied
baseline. Existing history, inherited content and attribution are preserved.

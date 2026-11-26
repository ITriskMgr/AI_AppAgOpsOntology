# Open decisions

1. **Ontology IRI.** `https://leger.ca/aao/` is provisional (D1). Publish a page there or choose another namespace before 1.0.0.
2. **AgentFlow+ version.** Checks ran on 2.3.0; the handoff targets 2.4.2 (not available). Re-run `python3 tests/run_tests.py --afp <repo>` on 2.4.2, including the node type `code_task`.
3. **Core IRI base.** Assumed `https://agentflowplus.local/ontology/`. Rebuild if the app's *Ontology IRI base* setting differs.
4. **Exporter imports.** The app's export adds `owl:imports` of the core and its own re-import then blocks (see DESIGN_NOTES section 6, item 3). Backlog candidate for AgentFlow+.
5. **Review rules.** Lost on OWL import (see DESIGN_NOTES). Apply `review-rules.csv` through the module JSON.
6. **French.** Labels and definitions follow the AgentFlow+ glossary (Québec French) but have had no native review.
7. **Terms on trial.** The eleven properties added beyond the seed (DESIGN_NOTES section 3) need the owner's acceptance.
8. **Full licence text.** `LICENSE` holds a notice; paste the full CC BY-NC 4.0 legal text before release.
9. **CRGO hooks.** Proposed only; not verified against CRGO (see `docs/integration-crgo.md`).

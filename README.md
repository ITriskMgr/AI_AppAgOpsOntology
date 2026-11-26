# AI Applications, Agents and Operations Ontology (AAO)

An OWL 2 vocabulary for **AI applications, agents and their operation**: how they are designed (models, routing, tools, grants, autonomy), governed (ceilings, approval policies, budgets, write risk) and what actually happened when they ran (missions, tasks, attempts, model calls, tool invocations, writes, approvals, costs, incidents, learning). English and French labels and definitions. Version 0.1.0, a first draft: every term is proposed and none has had expert review.

It merges two sources: the `AI_Ontology` v0.1.0 package (research, evaluation, models, data, harnesses) and the AgentFlow+ AgentOps vocabulary. It **extends the AgentFlow+ core by IRI**, never imports it, and keeps configuration, permission and observation as separate statements. It is standalone with respect to CRGO (see `docs/integration-crgo.md`).

## Layout
| Path | Content |
|---|---|
| `ontology/aao.ttl` | the ontology (Turtle, master) |
| `module/aao.module.json` | the same vocabulary in the AgentFlow+ module format, with review rules |
| `review-rules.csv` | one row per property: kind, domain, range, cardinality, bases, auto-accept |
| `alignments.ttl` | optional annotation links to PROV-O, DCAT, OpenTelemetry GenAI and MCP |
| `examples/` | `monthly-report.ttl` (one mission, fictional) and `example-package.ttl` (ported from the package) |
| `shapes/` | SHACL shapes for both examples |
| `queries/` | `cq01.rq` to `cq14.rq`, `cq15.txt`, and the nine package queries under `package/` |
| `sources/` | the original package ontology (input of the build) |
| `src/` | generator: term tables, `build.py`, `make_docs.py` |
| `tests/` | `run_tests.py`, `afp_check.py` |
| `docs/` | design notes, test report, term index, open decisions, CRGO hooks, website handoff |

## Reproduce
```
pip install -r requirements.txt
python3 src/build.py          # reads sources/AI_Ontology_v0.1.0/ontology.ttl for the kept English definitions
python3 src/make_docs.py
python3 tests/run_tests.py                       # 44 checks without the app
python3 tests/run_tests.py --afp <AgentFlow+ clone>   # 47 checks, runs the app's own parser, validator, importer and exporter in a scratch folder
```
`sources/AI_Ontology_v0.1.0/ontology.ttl` is the original package ontology, kept as the source of the English definitions of the kept terms (override with `AAO_ZIP_TTL`). The generated files are committed.

## Standards and limits
Alignments are annotations only (no `owl:sameAs`, no `owl:equivalentClass`, no external superclass). A property with several domains or ranges is read as "any of" (AgentFlow+ convention); a strict OWL reasoner reads them as an intersection. AgentFlow+ does not check consistency and none is claimed. Checks ran on AgentFlow+ 2.3.0; the handoff targets 2.4.2. See `docs/DESIGN_NOTES.md` and `docs/open-decisions.md`.

# -*- coding: utf-8 -*-
"""Generate docs/DESIGN_NOTES.md from the term tables and the written decisions. python3 -I src/make_docs.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build, terms_zip as TZ

classes, props, indivs, disj = build.load()
multi = sorted(k for k, p in props.items() if len(p["domain"]) > 1 or len(p["range"]) > 1)

CQ = [
 ("CQ1", "`ai_delivery:Agent` -`hasAutonomyLevel`-> `AutonomyLevel` (A4, A5); Agent -`holdsGrant`-> `ToolGrant` -`scopedToEngagement`-> `organization:Engagement`; ToolGrant -`grantsTool`-> tool -`hasEffectClass`-> `ToolEffectClass` (not read-only). The approval part is the core `requiresApproval` on the workflow steps.", "`queries/cq01.rq`"),
 ("CQ2", "`WriteOperation` -`authorizedBy`-> `DecisionRecord` -`decidedBy`-> `Stakeholder`, -`withAssurance`-> `IdentityAssurance`; `payloadHash` on the decision (approved) and on the write (dispatched); equality of the two hashes answers 'byte-identical'.", "`queries/cq02.rq`, shape `WriteOperationShape`"),
 ("CQ3", "`WriteOperation` (`operationState` uncertain) <-`recordsWrite`- `ToolInvocation` -`invocationOf`-> tool; <-`performedInvocation`- `StepExecution` <-`hasStepExecution`- `lifecycle:Run` <-`executedAsRun`- `TaskAttempt` -`attemptOf`-> `MissionTask` <-`plansTask`- `MissionPlan` <-`hasPlanVersion`- `Mission`. Who may resolve: StepExecution -`raisedRequest`-> `HumanDecisionRequest` -`decidableByRole`-> `Role`.", "`queries/cq03.rq`"),
 ("CQ4", "Mission -> plan -> task <- attempt -> run -> step execution -`observedModelCall`-> `ModelCall` with `actualCost`, `hasCostState`, `drawsOnBudget`; `BudgetReservation` -`reservedFor`-> call with `estimatedMaxCost`.", "`queries/cq04.rq`"),
 ("CQ5", "Configured: core `invokesTool` (agent to tool). Observed: core `observedToolInvocation` (run to tool), run -`performedBy`-> `AgentInstance` -`instantiates`-> Agent. The difference of the two sets is the answer.", "`queries/cq05.rq`"),
 ("CQ6", "`ModelPolicy` -`approvesProvider`-> `ModelProvider`, -`approvedForClassification`-> `information:DataClassification`; Model -`offeredBy`-> provider; `ModelBinding` -`bindsModel`-> Model; Agent -`boundToModel`-> binding. Deployments and workflows follow through the core `runs`, `freezes` and `usesAgent`.", "`queries/cq06.rq`"),
 ("CQ7", "`StepExecution` -`appliedAutonomy`-> `AutonomyLevel` and -`imposedBy`-> Agent, WorkflowStep, Workflow or `AutonomyCeiling`.", "`queries/cq07.rq`"),
 ("CQ8", "`HumanDecisionRequest` (`requestStatus` pending, `startedAt` older than N hours) -`decidableByRole`-> Role; mission through the step execution that `raisedRequest`.", "`queries/cq08.rq`"),
 ("CQ9", "`Incident` -`incidentAbout`-> run -core `observedUnder`-> `lifecycle:Deployment` -(core `deployedAs`, `releaseOf`)-> Release, Solution; Incident -`rootCause`-> cause.", "`queries/cq09.rq`"),
 ("CQ10", "Run -`uses`-> `MemoryEntry` (`expiresAt`) -core `derivedFrom`-> source; `SourceRevocation` -`revokesSource`-> source with its `startedAt`; `LearningCandidate` -`informedBy`-> evidence. Whether an item was unexpired and unrevoked at the time is a comparison of dates.", "`queries/cq10.rq`"),
 ("CQ11", "`TaskAttempt` (`taskState` failed, `errorClass`, `attemptNumber`) -`attemptOf`-> `MissionTask` (`retryClass`); count of attempts per task.", "`queries/cq11.rq`"),
 ("CQ12", "`ModelCall` -`calledModel`-> Model, -`viaTier`-> `RouterTier`, -`failoverOf`-> earlier call; run through `hasStepExecution`/`observedModelCall`.", "`queries/cq12.rq`"),
 ("CQ13", "`Trigger` -`startsWorkflow`-> `ai_delivery:Workflow`; `missedRunPolicy`, `triggerKind`.", "`queries/cq13.rq`"),
 ("CQ14", "`SourceRevocation` -`revokesSource`-> source, -`performedBy`-> person, `startedAt`, `scopedToEngagement`; runs that `uses` an item derived from the source.", "`queries/cq14.rq`"),
 ("CQ15", "Not an ontology path. It is answered by the assertion contract (basis, review state, freshness). The ontology keeps configured, permitted and observed predicates apart and gives each property a review rule.", "`queries/cq15.txt`, `review-rules.csv`"),
]

NEW_BEYOND_SEED = {
 "decidableByRole": "CQ3 and CQ8 ask who may decide; the seed had no link from a request or policy to a role.",
 "holdsCredential": "Links a person to the credential that qualifies them (seed ReviewerCredential had no link).",
 "credentialForRole": "Links a credential to the role it qualifies for.",
 "approvesProvider": "CQ6 needs the provider side of a model policy; the seed only had classifications.",
 "appliedAutonomy": "CQ7 needs the autonomy that applied to a step, kept apart from the configured level.",
 "imposedBy": "CQ7 asks what imposed the level (agent, node, workflow or global).",
 "viaTier": "CQ12 needs the router tier that served a call.",
 "failoverOf": "CQ12 needs the failover link between calls.",
 "yields": "The core `produces` has other domains and ranges (BusinessObject, Document, Schema). A run's artifact output needs its own name; the package called it `produces`.",
 "reservationState": "Handoff section 7 lists budget reservation states with no property to hold them.",
 "triggerKind": "Handoff section 7 lists trigger kinds with no property to hold them.",
}
EXTENDED = {
 "authorizedBy": "domain also `ToolInvocation`: an approval can release a read, not only a write (package query 4).",
 "outcome": "domain also `DecisionRecord`: a decision has an outcome (approved, denied).",
 "payloadHash": "domain also `DecisionRecord`: CQ2 compares the hash approved with the hash dispatched.",
 "expiresAt": "domain also `MemoryEntry`: CQ10 asks whether an item was unexpired.",
 "executorKind": "domain also `MissionTask`: the task executors of section 7 belong to the task as well as to its execution.",
 "effectKind": "domain also `MissionTask`.", "retryClass": "domain also `MissionTask`.",
 "deploys": "range also `lifecycle:Release`: the core release is not an `Artifact` of this ontology.",
 "includes": "domain also `lifecycle:Release`.",
}

o = []
w = o.append
w("# Design notes, AAO 0.1.0")
w("")
w("Generated by `src/make_docs.py` (term counts and the multi-domain table come from the term tables, so they cannot drift). The vocabulary is one module, `aao`, version 0.1.0 (draft), namespace `https://leger.ca/aao/`. It merges the `AI_Ontology` v0.1.0 package with the AgentFlow+ AgentOps design, governance and operations vocabulary of the handoff, and follows the handoff rules.")
w("")
w("**Size.** %d classes, %d properties (%d object, %d datatype), %d individuals." % (len(classes), len(props), sum(1 for p in props.values() if p["kind"] == "object"), sum(1 for p in props.values() if p["kind"] == "datatype"), len(indivs)))
w("")
w("## 1. Decisions D1 to D7, as the owner answered")
w("")
w("| # | Decision | Answer |")
w("|---|---|---|")
w("| D1 | Ontology IRI | `https://leger.ca/aao/`, provisional (owner, round 2). Core IRIs assumed under `https://agentflowplus.local/ontology/`; if the app's *Ontology IRI base* differs, rebuild with another `CORE_BASE`. |")
w("| D2 | Names | Readable local names, no opaque identifiers (owner: 'AgentFlow+ rules only'). |")
w("| D3 | Deliverable form | Turtle master (`ontology/aao.ttl`) plus the generated module JSON (`module/aao.module.json`) so the review rules survive. |")
w("| D4 | Upper-ontology alignment | Annotation level only (`skos:closeMatch`, `skos:broadMatch`, `rdfs:seeAlso`) in `alignments.ttl`. BFO, PROV-O and DCAT are not axioms. The owner's earlier answers for BFO axioms (round 4) and PROV/DCAT axioms (round 5) were replaced by 'AgentFlow+ rules only' (round 6). |")
w("| D5 | Relationship to CRGO | Standalone, with connection hooks described in `docs/integration-crgo.md`. No bridge file or module (differs from the handoff's recommendation of a later bridge module). |")
w("| D6 | Number of modules | One module for version 1. |")
w("| D7 | Version line | 0.1.0 while in draft; 1.0.0 at the first import the owner accepts. |")
w("")
w("## 2. How the package and the handoff were merged")
w("")
w("- The package `AI_Ontology` v0.1.0 (117 classes, 70 properties, SHACL shapes, a fictional example, 9 queries) was rebuilt in the AgentFlow+ shape. English definitions of the kept terms are the package's own `rdfs:comment`; French labels and definitions are new.")
w("- The AgentOps vocabulary of handoff section 6 was added. Where both had the same concept, the AgentOps term won.")
w("- The package's `Entity` root, `PROV-O` and `DCAT` superclasses were dropped; its own roots now sit under `organization:Thing` (the app drops external superclasses silently).")
w("- The package's disjointness of `Activity` and `Artifact` is kept as `Occurrence` disjoint with `Artifact`.")
w("")
w("Package terms that were not kept as AAO terms, and what replaced them:")
w("")
w("| Package term | Replaced by | Reason |")
w("|---|---|---|")
for k, (res, why) in sorted(TZ.ZIP_MERGED.items()):
    w("| `%s` | %s | %s |" % (k, res, why))
w("")
w("## 3. Changes to the seed of handoff section 6")
w("")
w("New terms the seed did not have, each added for a stated reason:")
w("")
w("| Term | Reason |"); w("|---|---|")
for k, why in NEW_BEYOND_SEED.items():
    w("| `%s` | %s |" % (k, why))
w("")
w("Seed properties whose domain or range was widened:")
w("")
w("| Term | Change |"); w("|---|---|")
for k, why in EXTENDED.items():
    w("| `%s` | %s |" % (k, why))
w("")
w("Other choices: `Budget` sits under `governance:Control`; `AuditEntry` and `DecisionRecord` and `ConnectorReceipt` sit under `discovery:EvidenceRecord`; the six autonomy levels, four effect classes, three identity assurances, four cost states and three write-risk levels are named individuals (the codes of handoff section 7 are in `skos:notation`, the autonomy labels are the full `A0 Observe` form); value sets stored as strings in the app (mission status, executors, retry and failure classes and the rest) stay literals, with the allowed values written verbatim in a `skos:scopeNote`.")
w("")
w("## 4. Competency questions and their paths")
w("")
w("| # | Path | Query |"); w("|---|---|---|")
for n, path, qf in CQ:
    w("| %s | %s | %s |" % (n, path, qf))
w("")
w("`examples/monthly-report.ttl` answers CQ1 to CQ14 (see `docs/test-report.md`); the handoff requires CQ2, CQ3, CQ4 and CQ11.")
w("")
w("## 5. Properties with more than one domain or range")
w("")
w("The AgentFlow+ convention applies: one `rdfs:domain` or `rdfs:range` triple per class, read as 'any of'. A strict OWL reasoner reads several domains as their intersection, so do not run one over this file expecting that meaning. The file's own `rdfs:comment` says so.")
w("")
w("| Property | Domains | Ranges |"); w("|---|---|---|")
for k in multi:
    p = props[k]
    w("| `%s` | %s | %s |" % (k, ", ".join(p["domain"]), ", ".join(p["range"])))
w("")
w("## 6. Gaps and discrepancies found in the sources")
w("")
w("1. **Version.** The AgentFlow+ clone available for the checks is 2.3.0; the handoff targets 2.4.2. Controlled values were checked against 2.3.0, where they match, except that the node type `code_task` is absent from `engine.NODE_TYPES`. The values are written as the handoff gives them.")
w("2. **Review rules.** The importer ignores `afp:reviewRule` and `afp:cardinality`; an imported property gets all five bases and auto-accept `configured`, with cardinality 0..n (0..1 when functional). Apply `review-rules.csv` through the module JSON after the import.")
w("3. **Exporter and `owl:imports`.** The app's exporter writes an `owl:imports` for each core module the module requires. Re-importing that file into a fresh store is flagged `unresolved-import` (blocking) because the core carries no ontology IRI. The module itself never imports the core, as rule 4.2 requires. Report to the owner as a backlog candidate.")
w("4. **Autonomy names.** The code constants (`governance.py` `LEVELS`) and the User Guide use different names for some levels; this vocabulary uses the handoff's section 7 names.")
w("5. **Turtle start.** A file beginning with `<` is read as XML and refused; `aao.ttl` starts with a `#` comment.")
w("6. **Consistency.** AgentFlow+ does not check consistency. No claim of OWL consistency is made for this profile.")
w("7. **External superclasses.** Dropped silently on import; none is used.")
w("")
w("## 7. Provenance")
w("")
w("Each term has `dcterms:source`: `AI_Ontology v0.1.0` for package terms, an `agentflowplus/<file>.py` path for AgentOps terms (the file that holds the concept, as read in the 2.3.0 clone).")
open(os.path.join(ROOT, "docs", "DESIGN_NOTES.md"), "w", encoding="utf-8").write("\n".join(o) + "\n")
print("DESIGN_NOTES written; multi=%d" % len(multi))

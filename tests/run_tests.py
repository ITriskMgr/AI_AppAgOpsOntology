# -*- coding: utf-8 -*-
"""AAO test runner. python3 tests/run_tests.py [--afp <AgentFlow+ repo>]   Writes docs/test-report.md.
AC1-AC9 follow section 10.2 of the AgentFlow+ handoff; the package checks come from AI_Ontology v0.1.0 verify.py."""
import glob, json, os, re, subprocess, sys
from decimal import Decimal
from pathlib import Path
import rdflib
from rdflib import Graph, Literal, Namespace, URIRef, RDF, RDFS, OWL
from rdflib.namespace import SH, SKOS
from pyshacl import validate

ROOT = Path(__file__).resolve().parents[1]
AAO = Namespace("https://leger.ca/aao/")
EXM = Namespace("https://leger.ca/aao/example/monthly#")
EXP = Namespace("https://leger.ca/aao/example/package#")
results = []   # (id, title, status, detail)

def rec(i, title, ok, detail=""):
    results.append((i, title, "passed" if ok else "FAILED", detail)); print(("ok   " if ok else "FAIL ") + i + " " + title + (" -- " + detail if detail and not ok else ""))

onto = Graph().parse(ROOT / "ontology" / "aao.ttl")
ttl_text = (ROOT / "ontology" / "aao.ttl").read_text("utf-8")
mod = json.loads((ROOT / "module" / "aao.module.json").read_text("utf-8"))
terms = [s for s in set(onto.subjects()) if str(s).startswith(str(AAO)) and (s, RDF.type, None) in onto and str(s) != str(AAO).rstrip("/")]
terms = [t for t in terms if t != URIRef(str(AAO).rstrip("/"))]

# AC1 syntax
rec("AC1", "Turtle starts with a comment or @prefix and parses with rdflib (%d triples)" % len(onto), ttl_text.lstrip()[0] in "#@" and len(onto) > 1000)

# AC3 name clashes
CORE_PROPS = set("instanceOf supportsObjective belongsTo containsActivity accountableRole implementsActivity representedBy consumes produces followedBy exceptionOf usesSkillVersion usesAgent usesFallbackAgent composedOf implements implementedBy assignsRole dependsOn derivedFrom mentions consumesKnowledge hasStep invokesTool exposesTool observedToolInvocation hasField classifiedAs requiresApproval governedBy deployedAs releaseOf freezes versionOf runs observedRun observedUnder validatesRequirement hasVersion hasEvidence conflictsWith answeredIn foundIn".split())
pnames = [p["term"] for p in mod["properties"]]
clash = sorted(set(pnames) & CORE_PROPS)
rec("AC3", "No property clashes with the 43 core local names (%d properties, all unique)" % len(pnames), not clash and len(pnames) == len(set(pnames)) and not any("inventoryTypes" in c for c in mod["classes"]), str(clash))
core_classes = {"Decision", "Event", "Risk"}
rec("AC3b", "No new class named Decision, Event or Risk", not ({c["term"] for c in mod["classes"]} & core_classes))

# AC5 labels and definitions
bad = []
for t in terms:
    for pred in (RDFS.label, SKOS.definition):
        langs = {l.language for l in onto.objects(t, pred) if isinstance(l, Literal)}
        if not {"en", "fr"} <= langs:
            bad.append((str(t), str(pred).split("#")[-1].split("/")[-1]))
rec("AC5", "Every term (%d) has rdfs:label and skos:definition in en and fr" % len(terms), not bad, str(bad[:5]))
dup = [t for t in terms if len(list(onto.objects(t, RDFS.label))) != 2]
rec("AC5b", "Exactly one label per language on every term", not dup, str(dup[:3]))

# AC8 controlled values verbatim (handoff section 7)
EXPECT = {
 "missionStatus": "succeeded, failed, rejected, expired, cancelled, running, waiting_approval, blocked, needs_reconciliation, paused, draft",
 "executorKind": "sql_read, agent, pdf, mail_compose, approval, mail_send", "effectKind": "none, read, external_write",
 "retryClass": "none, transient, repair", "errorClass": "invalid_output, transient, denied, missing_prerequisite, confirmed_external_failure, uncertain_external, budget, stale_approval, fatal",
 "taskState": "pending, running, waiting, blocked, succeeded, failed, expired, needs_reconciliation", "operationState": "pending, uncertain, confirmed, failed",
 "requestKind": "approval, input, question, action", "requestStatus": "pending, decided, consumed, expired, cancelled",
 "reservationState": "reserved, settled, unpriced, released", "missedRunPolicy": "skip, once, catch-up", "thinkingMode": "model decides, off",
 "triggerKind": "schedule, webhook, folder watcher"}
miss = []
for prop, vals in EXPECT.items():
    note = " ".join(str(o) for o in onto.objects(AAO[prop], SKOS.scopeNote) if o.language == "en")
    for v in vals.split(", "):
        if not re.search(r"(?:: |, )" + re.escape(v) + r"(?:,|\.)", note):
            miss.append((prop, v))
NOTATION = {"A0": "A0 Observe", "A5": "A5 Autonomous", "ReadOnly": "read-only", "ExternallyMutating": "externally-mutating", "Destructive": "destructive", "UnknownEffect": "unknown",
            "Simulated": "simulated", "LocalAttribution": "local-attribution", "Authenticated": "authenticated", "CostFree": "free", "CostEstimated": "estimated",
            "CostReserved": "reserved", "CostUnknown": "unknown", "RiskLow": "low", "RiskMedium": "medium", "RiskHigh": "high"}
for k, n in NOTATION.items():
    if (AAO[k], SKOS.notation, Literal(n)) not in onto:
        miss.append((k, n))
labs = {str(o) for o in onto.objects(None, RDFS.label) if o.language == "en"}
for lv in ["A0 Observe", "A1 Inform", "A2 Recommend", "A3 Prepare", "A4 Bounded Execute", "A5 Autonomous"]:
    if lv not in labs: miss.append(("AutonomyLevel", lv))
rec("AC8", "Controlled values of handoff section 7 appear verbatim (%d value sets, %d individuals checked)" % (len(EXPECT), len(NOTATION) + 6), not miss, str(miss[:6]))

# AC9 forbidden constructs
forb = []
for p in (OWL.sameAs, OWL.equivalentClass, OWL.imports, OWL.propertyChainAxiom, OWL.hasKey):
    for g in (onto, Graph().parse(ROOT / "alignments.ttl")):
        forb += [(str(s), str(p)) for s in g.subjects(p, None)]
forb += [(str(s), "Transitive") for s in onto.subjects(RDF.type, OWL.TransitiveProperty)]
forb += [(str(s), "AllDisjointClasses") for s in onto.subjects(RDF.type, OWL.AllDisjointClasses)]
ext_super = [(str(s), str(o)) for s, o in onto.subject_objects(RDFS.subClassOf) if isinstance(o, URIRef) and not str(o).startswith(("https://leger.ca/aao/", "https://agentflowplus.local/"))]
rec("AC9", "No sameAs, equivalentClass, imports, chains, transitivity or external superclass", not forb and not ext_super, str((forb + ext_super)[:4]))
al = Graph().parse(ROOT / "alignments.ttl")
rec("AC9b", "Alignments are annotations only (%d)" % len(al), all(p in (SKOS.closeMatch, SKOS.broadMatch, SKOS.narrowMatch, RDFS.seeAlso) for _, p, _ in al))

# multiple domains/ranges are listed
stats = json.loads((ROOT / "docs" / "build-stats.json").read_text())
design = (ROOT / "docs" / "DESIGN_NOTES.md").read_text("utf-8") if (ROOT / "docs" / "DESIGN_NOTES.md").exists() else ""
rec("DN1", "DESIGN_NOTES lists every property with several domains or ranges (%d)" % len(stats["multi_domain_or_range"]), all("`%s`" % p in design for p in stats["multi_domain_or_range"]),
    str([p for p in stats["multi_domain_or_range"] if "`%s`" % p not in design][:5]))

# CQ queries
def q(path, g):
    return g.query((ROOT / "queries" / path).read_text("utf-8"))
mg = Graph().parse(ROOT / "examples" / "monthly-report.ttl")
V = lambda x: x.toPython() if isinstance(x, Literal) else x
def rows(path, g):
    return {tuple(V(c) for c in r) for r in q(path, g)}
E = EXM
exp = {
 "cq01.rq": {(E.AgentOps, E.ToolMailSend)},
 "cq02.rq": {(E.WO1, E.Dec1, E.Dana, AAO.Authenticated, "sha256:9f2c-demo-mail-payload", "sha256:9f2c-demo-mail-payload", True)},
 "cq03.rq": {(E.WO2, E.ToolMailSend, E.Run2, E.M2, E.RoleApprover)},
 "cq04.rq": {(E.MC1, None, AAO.CostUnknown, Decimal("0.05"), E.BudgetM1), (E.MC2, Decimal("0.0123"), AAO.CostEstimated, Decimal("0.05"), E.BudgetM1)},
 "cq05.rq": {(E.AgentReport, E.ToolExtra)},
 "cq06.rq": {(E.AgentReport, E.BindReport, E.ModelSmall)},
 "cq07.rq": {(E.SE2, AAO.A3, E.AgentReport)},
 "cq08.rq": {(E.M2, E.Req2, E.RoleApprover)},
 "cq09.rq": {(E.Inc1, E.DepProd, E.WO2)},
 "cq11.rq": {(E.T2, "transient", 2, "transient")},
 "cq12.rq": {(E.Run1, E.MC2, E.TierStrong, E.MC1)},
 "cq13.rq": {(E.TrgMonthly, "once")},
}
for f, want in exp.items():
    got = rows(f, mg)
    rec("CQ" + f[2:4], (ROOT / "queries" / f).read_text("utf-8").splitlines()[0][2:100], got == want, "got %s" % got)
got10 = rows("cq10.rq", mg); got14 = rows("cq14.rq", mg)
rec("CQ10", "CQ10 learning item, expiry and revocation date returned", len(got10) == 1 and list(got10)[0][3] is not None and list(got10)[0][2] == E.Src1)
rec("CQ14", "CQ14 revoked source, who, when, and the run that used a derived item", len(got14) == 1 and list(got14)[0][1] == E.Dana and list(got14)[0][3] == E.Run1)
rec("CQ15", "CQ15 has a documented path", (ROOT / "queries" / "cq15.txt").exists())
dn_paths = all(re.search(r"\| CQ%d \|" % n, design) for n in range(1, 16))
rec("AC6", "Every CQ1-CQ15 has a path in DESIGN_NOTES and CQ2, CQ3, CQ4, CQ11 are answered by the example", dn_paths)

# SHACL
def shacl(data, shapes):
    return validate(data, shacl_graph=shapes, ont_graph=onto, inference="none", meta_shacl=True)
sa = Graph().parse(ROOT / "shapes" / "shapes-agentops.ttl")
ok, _, rep = shacl(mg, sa)
rec("SH1", "Monthly example conforms to the AgentOps shapes", ok, rep[:600] if not ok else "")
def mutate(g, fn):
    b = Graph() + g; fn(b); return b
negs = [
 ("payload hash differs from approval", lambda b: (b.remove((EXM.WO1, AAO.payloadHash, None)), b.add((EXM.WO1, AAO.payloadHash, Literal("sha256:tampered")))), EXM.WO1),
 ("confirmed write without receipt", lambda b: b.remove((EXM.WO1, AAO.settledByReceipt, None)), EXM.WO1),
 ("unknown failure class", lambda b: (b.remove((EXM.A2_1, AAO.errorClass, None)), b.add((EXM.A2_1, AAO.errorClass, Literal("oops")))), EXM.A2_1),
 ("decision without assurance", lambda b: b.remove((EXM.Dec1, AAO.withAssurance, None)), EXM.Dec1),
 ("mission without engagement", lambda b: b.remove((EXM.M1, AAO.scopedToEngagement, None)), EXM.M1),
]
for name, fn, focus in negs:
    ok, res, rep = shacl(mutate(mg, fn), sa)
    hit = any(True for r in res.subjects(SH.focusNode, focus))
    rec("SH-neg", "Negative control detected: " + name, (not ok) and hit)
pg = Graph().parse(ROOT / "examples" / "example-package.ttl")
sp = Graph().parse(ROOT / "shapes" / "shapes-package.ttl")
ok, _, rep = shacl(pg, sp)
rec("SH2", "Package example conforms to the ported package shapes", ok, rep[:600] if not ok else "")
for name, fn, focus in [("score without value", lambda b: b.remove((EXP.ScoreA, AAO.value, None)), EXP.ScoreA),
                        ("grant held by a person, not an actor of the call", lambda b: (b.remove((EXP.ReadGrant, AAO.grantee, None)), b.add((EXP.ReadGrant, AAO.grantee, EXP.Reviewer))), EXP.ReadAttempt)]:
    ok, res, rep = shacl(mutate(pg, fn), sp)
    rec("SH-neg", "Package negative control detected: " + name, (not ok) and any(True for r in res.subjects(SH.focusNode, focus)))

# package queries
pe = {
 "01": {(EXP.AnalystDesign, EXP.VerifySources, "1.2.0")},
 "02": {(EXP.VerifySources, EXP.ReadSource, EXP.ReadGrant, "succeeded")},
 "03": {(EXP.LocalModel, "demo-r1", EXP.SourceCollection)},
 "04": {(EXP.Reviewer, EXP.ReadAttempt)},
 "05": {(EXP.CitationAccuracy, Decimal("0.70"), Decimal("0.85"), Decimal("0.15"))},
 "06": {(t, 42, i) for t in [EXP.TrialA, EXP.TrialB] for i in [EXP.FrozenCode, EXP.FrozenRuntime, EXP.LocalModel, EXP.HeldOut]},
 "07": {(EXP.PilotClaim, EXP.HeldOut, EXP.SourceCollection, EXP.SmallSample)},
 "08": {(EXP.Investigation, EXP.ReleaseOne, EXP.Lab)},
 "09": {(EXP.IncorrectCitation, EXP.CitationReview, EXP.SessionRun)},
}
for f in sorted((ROOT / "queries" / "package").glob("*.rq")):
    got = {tuple(V(c) for c in r) for r in pg.query(f.read_text("utf-8"))}
    rec("PQ" + f.name[:2], f.read_text("utf-8").splitlines()[0][2:90], got == pe[f.name[:2]], "got %s" % got)

# AFP checks (optional)
afp = None
if "--afp" in sys.argv:
    afp = sys.argv[sys.argv.index("--afp") + 1]
if afp and Path(afp).is_dir():
    r = subprocess.run([sys.executable, "-I", str(ROOT / "tests" / "afp_check.py"), afp], capture_output=True, text=True)
    try:
        a = json.loads(r.stdout)
        rec("AC1b", "AgentFlow+ own reader detects Turtle and parses it", a["AC1_syntax"] == "turtle")
        rec("AC2", "Imports into AgentFlow+ with no blocking finding, no finding at all, no dropped class, property, domain, range or superclass",
            not a["AC2_blocking"] and not a["AC2_findings"] and not a["AC2_classes_missing_after_import"] and not a["AC2_props_missing_after_import"] and not a["AC2_dropped_domain_range"] and not a["AC2_superclass_changes"], str(a.get("AC2_findings"))[:300])
        rec("AC4", "Module JSON passes kg_modules.validate(core + [module]) with zero problems", not a["AC4_validate_problems"], str(a["AC4_validate_problems"][:3]))
        rec("AC7", "Export then re-import: the exporter's own round trip is equal and the structure is identical", a["AC7_roundtrip_equal"] and a["AC7_export_counts"]["classes"] == len(mod["classes"]) and a["AC7_export_counts"]["properties"] == len(mod["properties"]) and a["AC7_reimport_counts"]["unsupported"] == 0)
    except Exception as e:
        rec("AFP", "AgentFlow+ checks ran", False, (r.stdout + r.stderr)[-500:] + repr(e))
else:
    results.append(("AFP", "AgentFlow+ checks (AC1b, AC2, AC4, AC7)", "not run", "pass --afp <repo> to run them"))

# Report
failed = [r for r in results if r[2] == "FAILED"]
ver = ""
if afp and Path(afp).is_dir():
    h = subprocess.run(["git", "-C", afp, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    ver = "AgentFlow+ checks ran on the clone at commit %s (version 2.3.0, read-only; the handoff targets 2.4.2). Reasoner: not run; AgentFlow+ does not check consistency and this file makes no consistency claim." % h
out = ["# Test report", "", "Generated by `tests/run_tests.py`. " + ver, "",
       "| Check | What | Result |", "|---|---|---|"]
for i, t, s, d in results:
    out.append("| %s | %s | %s |" % (i, t.replace("|", "/"), s))
out += ["", "%d checks, %d failed, %d not run." % (len(results), len(failed), len([r for r in results if r[2] == "not run"]))]
(ROOT / "docs" / "test-report.md").write_text("\n".join(out) + "\n", "utf-8")
print("\n%d checks, %d failed" % (len(results), len(failed)))
sys.exit(1 if failed else 0)

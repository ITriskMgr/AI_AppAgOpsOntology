# -*- coding: utf-8 -*-
"""Generate the AAO release files from the term tables.
Outputs: ontology/aao.ttl, module/aao.module.json, review-rules.csv, alignments.ttl, docs/term-index.md.
Run:  python3 -I src/build.py   (from the repository root)"""
import csv, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import terms_zip as TZ
import terms_agentops as TA
import rdflib
from rdflib import RDF, RDFS, Namespace

VERSION = "0.1.0"
NS = "https://leger.ca/aao/"
CORE_BASE = "https://agentflowplus.local/ontology/"
ZIP_SRC = os.environ.get("AAO_ZIP_TTL", os.path.join(ROOT, "sources", "AI_Ontology_v0.1.0", "ontology.ttl"))
ZAI = Namespace("https://example.org/ai-ontology#")

MOD = {"o": "organization", "p": "process", "d": "ai_delivery", "g": "governance", "i": "information",
       "n": "integration", "l": "lifecycle", "v": "discovery"}
TTLPFX = {"organization": "afporg", "process": "afpproc", "ai_delivery": "afpai", "governance": "afpgov",
          "information": "afpinfo", "integration": "afpint", "lifecycle": "afplife", "discovery": "afpdisc"}

EN_FIX = {
    "ModelArchitecture": "The structural design of a model, including how its components are arranged.",
    "Occurrence": "An event with its own execution identity, observed at a specific time.",
    "hasModelArchitecture": "Records the architectural design of a model.",
    "yields": "Names an artifact that an occurrence produced.",
}

# Verbatim value sets of the AgentFlow+ code (handoff section 7). Written as scope notes on the datatype property.
VALUES = {
    "missionStatus": "succeeded, failed, rejected, expired, cancelled, running, waiting_approval, blocked, needs_reconciliation, paused, draft",
    "executorKind": "sql_read, agent, pdf, mail_compose, approval, mail_send",
    "effectKind": "none, read, external_write",
    "retryClass": "none, transient, repair",
    "errorClass": "invalid_output, transient, denied, missing_prerequisite, confirmed_external_failure, uncertain_external, budget, stale_approval, fatal",
    "taskState": "pending, running, waiting, blocked, succeeded, failed, expired, needs_reconciliation",
    "operationState": "pending, uncertain, confirmed, failed",
    "requestKind": "approval, input, question, action",
    "requestStatus": "pending, decided, consumed, expired, cancelled",
    "missedRunPolicy": "skip, once, catch-up",
    "thinkingMode": "model decides, off",
    "reservationState": "reserved, settled, unpriced, released",
    "triggerKind": "schedule, webhook, folder watcher",
}
EXTRA_DPROPS = """
reservationState|état de la réservation|The state of a budget reservation.|État d'une réservation de budget.|BudgetReservation|xsd:string|obs
triggerKind|genre de déclencheur|The kind of a trigger.|Genre d'un déclencheur.|Trigger|xsd:string|cfg
"""

RULES = {  # code -> (bases, autoAccept)
    "cfg": (["configured", "observed", "inferred"], ["configured", "observed"]),
    "obs": (["observed"], ["observed"]),
    "doc": (["reported", "documented", "inferred"], []),
    "rep": (["reported", "documented", "inferred"], []),
    "org": (["reported", "documented", "inferred"], []),
    "perm": (["configured", "documented"], []),
}
PERMITTED = {"approvedForClassification"}


def split_camel(k):
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", " ", k).lower()


def rows(text):
    return [l.split("|") for l in text.strip().splitlines() if l.strip()]


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def load():
    g = rdflib.Graph()
    g.parse(ZIP_SRC)
    def zlab(k):
        v = g.value(ZAI[k], RDFS.label)
        return str(v) if v else None
    def zcom(k):
        v = g.value(ZAI[k], RDFS.comment)
        return " ".join(str(v).split()) if v else None
    classes, props, indivs = {}, {}, {}
    for r in rows(TZ.ZIP_CLASSES):
        k, fr, dfr, sup, area = r
        classes[k] = dict(key=k, en=zlab(k) or split_camel(k).capitalize(), fr=fr, def_en=EN_FIX.get(k) or zcom(k),
                          def_fr=dfr, supers=sup.split(","), area=area, source="AI_Ontology v0.1.0", origin="package")
    for r in rows(TA.AO_CLASSES):
        k, fr, den, dfr, sup, area, src = r
        classes[k] = dict(key=k, en=split_camel(k).capitalize(), fr=fr, def_en=den, def_fr=dfr, supers=sup.split(","),
                          area=area, source=src.replace("code:", "agentflowplus/"), origin="agentops")
    for k, c in classes.items():
        if not c["def_en"]:
            raise SystemExit("no English definition for class " + k)
    for r in rows(TZ.ZIP_PROPS):
        k, fr, dfr, kind, dom, rng, rule, card = r
        props[k] = dict(key=k, en=zlab(k) or split_camel(k), fr=fr, def_en=EN_FIX.get(k) or zcom(k), def_fr=dfr,
                        kind="datatype" if kind == "D" else "object", domain=dom.split(","), range=rng.split(","),
                        rule=rule, card=card, source="AI_Ontology v0.1.0", origin="package")
    for r in rows(TA.AO_OPROPS):
        k, fr, den, dfr, dom, rng, rule, card = r
        props[k] = dict(key=k, en=split_camel(k), fr=fr, def_en=den, def_fr=dfr, kind="object", domain=dom.split(","),
                        range=rng.split(","), rule=rule, card=card, source="agentflowplus/ (handoff 6.2)", origin="agentops")
    for r in rows(TA.AO_DPROPS) + rows(EXTRA_DPROPS):
        k, fr, den, dfr, dom, rng, rule = r
        if k in props:   # AgentOps wins on overlap; keep the union of domains
            props[k]["domain"] = sorted(set(props[k]["domain"]) | set(dom.split(",")))
            continue
        props[k] = dict(key=k, en=split_camel(k), fr=fr, def_en=den, def_fr=dfr, kind="datatype", domain=dom.split(","),
                        range=[rng], rule=rule, card="0..1", source="agentflowplus/ (handoff 6.2)", origin="agentops")
    for k, p in props.items():
        if not p["def_en"]:
            raise SystemExit("no English definition for property " + k)
        if k in PERMITTED:
            p["rule"] = "perm"
    for r in rows(TA.AO_INDIVIDUALS):
        k, en, fr, den, dfr, cls, notation = r
        indivs[k] = dict(key=k, en=en, fr=fr, def_en=den, def_fr=dfr, cls=cls, notation=notation)
    # package disjointness and external alignments
    disj = [(str(a).split("#")[-1], str(b).split("#")[-1]) for a, b in g.subject_objects(rdflib.OWL.disjointWith)]
    disj = [("Occurrence" if a == "Activity" else a, b) for a, b in disj]
    return classes, props, indivs, disj


def ref(name, classes, style):
    """style: 'ttl' -> prefixed Turtle name; 'json' -> module:Term."""
    if name.startswith("xsd:"):
        return name
    if ":" in name:
        m, t = name.split(":", 1)
        mod = MOD[m]
        return ("%s:%s" % (TTLPFX[mod], t)) if style == "ttl" else ("%s:%s" % (mod, t))
    if name == "Thing":
        return "afporg:Thing" if style == "ttl" else "organization:Thing"
    if name in classes:
        return "aao:" + name
    raise SystemExit("unresolved reference: " + name)


def lit2(en, fr):
    return "%s@en, %s@fr" % (q(en), q(fr))


def write_ttl(classes, props, indivs, disj, path):
    o = []
    w = o.append
    w("# Turtle 1.1. AI Applications, Agents and Operations Ontology (AAO), version %s." % VERSION)
    w("# The file starts with a comment on purpose: AgentFlow+ detects the syntax from the first character.")
    w("@prefix aao: <%s> ." % NS)
    for mod, pfx in TTLPFX.items():
        w("@prefix %s: <%s%s/> ." % (pfx, CORE_BASE, mod))
    w("@prefix afp: <https://agentflowplus.local/ontology/afp#> .")
    w("@prefix owl: <http://www.w3.org/2002/07/owl#> .")
    w("@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .")
    w("@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .")
    w("@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .")
    w("@prefix skos: <http://www.w3.org/2004/02/skos/core#> .")
    w("@prefix dcterms: <http://purl.org/dc/terms/> .")
    w("@prefix vann: <http://purl.org/vocab/vann/> .")
    w("")
    w("<%s> a owl:Ontology ;" % NS.rstrip("/"))
    w("    owl:versionIRI <%s%s/> ;" % (NS, VERSION))
    w("    owl:versionInfo %s ;" % q(VERSION))
    w("    vann:preferredNamespacePrefix \"aao\" ;")
    w("    vann:preferredNamespaceUri %s ;" % q(NS))
    w("    dcterms:title %s ;" % lit2("AI Applications, Agents and Operations Ontology",
                                     "Ontologie des applications d'IA, des agents et de leur exploitation"))
    w("    dcterms:creator \"Marc-André Léger\" ;")
    w("    dcterms:license <https://creativecommons.org/licenses/by-nc/4.0/> ;")
    w("    rdfs:comment %s ;" % lit2(
        "Describes AI applications, agents and their operation: design, governance and what happened in a run. "
        "It extends the AgentFlow+ core vocabulary by IRI and does not import it. A property with several domains or ranges "
        "has one rdfs:domain or rdfs:range triple per class and is read as 'any of', which is the AgentFlow+ convention; "
        "a strict OWL reasoner reads several domains as their intersection. Consistency is not checked by AgentFlow+.",
        "Décrit les applications d'IA, les agents et leur exploitation : conception, gouvernance et ce qui s'est passé lors d'une exécution. "
        "Elle étend le vocabulaire de base d'AgentFlow+ par IRI sans l'importer. Une propriété à plusieurs domaines ou portées "
        "porte un triplet rdfs:domain ou rdfs:range par classe et se lit « l'un ou l'autre », selon la convention d'AgentFlow+; "
        "un raisonneur OWL strict lit plusieurs domaines comme leur intersection. AgentFlow+ ne vérifie pas la cohérence."))
    w("    .")
    w("")
    w("#" + "-" * 60)
    w("# Classes")
    w("#" + "-" * 60)
    for k in sorted(classes):
        c = classes[k]
        w("aao:%s a owl:Class ;" % k)
        w("    rdfs:label %s ;" % lit2(c["en"], c["fr"]))
        w("    skos:definition %s ;" % lit2(c["def_en"], c["def_fr"]))
        for s in c["supers"]:
            w("    rdfs:subClassOf %s ;" % ref(s, classes, "ttl"))
        for a, b in disj:
            if a == k:
                w("    owl:disjointWith aao:%s ;" % b)
        w("    dcterms:source %s ;" % q(c["source"]))
        w("    rdfs:isDefinedBy <%s> ." % NS.rstrip("/"))
        w("")
    w("#" + "-" * 60)
    w("# Properties")
    w("#" + "-" * 60)
    for k in sorted(props):
        p = props[k]
        b, a = RULES[p["rule"]]
        kinds = ["owl:ObjectProperty" if p["kind"] == "object" else "owl:DatatypeProperty"]
        if p["card"] in ("0..1", "1"):
            kinds.append("owl:FunctionalProperty")
        w("aao:%s a %s ;" % (k, ", ".join(kinds)))
        w("    rdfs:label %s ;" % lit2(p["en"], p["fr"]))
        w("    skos:definition %s ;" % lit2(p["def_en"], p["def_fr"]))
        for d in p["domain"]:
            w("    rdfs:domain %s ;" % ref(d, classes, "ttl"))
        for r in p["range"]:
            w("    rdfs:range %s ;" % ref(r, classes, "ttl"))
        if k in VALUES:
            w("    skos:scopeNote %s ;" % lit2("Values: " + VALUES[k] + ".", "Valeurs : " + VALUES[k] + "."))
        w("    afp:reviewRule %s ;" % q("bases=" + ",".join(b) + "; autoAccept=" + ",".join(a)))
        w("    afp:cardinality %s ;" % q(p["card"]))
        w("    dcterms:source %s ;" % q(p["source"]))
        w("    rdfs:isDefinedBy <%s> ." % NS.rstrip("/"))
        w("")
    w("#" + "-" * 60)
    w("# Individuals (closed value sets)")
    w("#" + "-" * 60)
    for k in indivs:
        i = indivs[k]
        w("aao:%s a owl:NamedIndividual, aao:%s ;" % (k, i["cls"]))
        w("    rdfs:label %s ;" % lit2(i["en"], i["fr"]))
        w("    skos:definition %s ;" % lit2(i["def_en"], i["def_fr"]))
        w("    skos:notation %s ;" % q(i["notation"]))
        w("    dcterms:source \"agentflowplus/ (handoff section 7)\" ;")
        w("    rdfs:isDefinedBy <%s> ." % NS.rstrip("/"))
        w("")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write("\n".join(o))


def module_json(classes, props, indivs):
    cl, pr = [], []
    for k in sorted(classes):
        c = classes[k]
        cl.append({"term": k, "label": {"en": c["en"], "fr": c["fr"]},
                   "subClassOf": [ref(s, classes, "json") for s in c["supers"]],
                   "definition": {"en": c["def_en"], "fr": c["def_fr"]}})
    for k in sorted(props):
        p = props[k]
        b, a = RULES[p["rule"]]
        e = {"term": k, "kind": p["kind"], "label": {"en": p["en"], "fr": p["fr"]},
             "domain": [ref(d, classes, "json") for d in p["domain"]],
             "range": [ref(r, classes, "json") for r in p["range"]],
             "cardinality": p["card"], "review": {"bases": b, "autoAccept": a},
             "definition": {"en": p["def_en"], "fr": p["def_fr"]}}
        pr.append(e)
    return {"id": "aao", "kind": "domain", "version": VERSION, "iri": NS,
            "order": 100,
            "label": {"en": "AI Applications, Agents and Operations", "fr": "Applications d'IA, agents et exploitation"},
            "description": {"en": "Design, governance and operation of AI applications and agents. Extends the AgentFlow+ core.",
                            "fr": "Conception, gouvernance et exploitation des applications d'IA et des agents. Étend le noyau d'AgentFlow+."},
            "compat": {"requires": {m: "1" for m in MOD.values()}, "minApp": "2.0.7"},
            "classes": cl, "properties": pr}


def write_rules(props, classes, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["term", "kind", "domain", "range", "cardinality", "bases", "autoAccept"])
        for k in sorted(props):
            p = props[k]
            b, a = RULES[p["rule"]]
            wr.writerow([k, p["kind"], " | ".join(ref(d, classes, "json") for d in p["domain"]),
                         " | ".join(ref(r, classes, "json") for r in p["range"]), p["card"], ", ".join(b), ", ".join(a)])


ALIGN = [  # (aao term, predicate, external IRI)
    ("Artifact", "skos:broadMatch", "prov:Entity"), ("Occurrence", "skos:broadMatch", "prov:Activity"),
    ("AgentInstance", "skos:closeMatch", "prov:SoftwareAgent"), ("Dataset", None, None),
    ("ModelCall", "skos:closeMatch", "otelgen:ModelInferenceSpan"), ("ToolInvocation", "skos:closeMatch", "mcp:ToolCall"),
    ("Occurrence", "rdfs:seeAlso", "otel:Span"),
    ("derivedFrom", None, None),
    ("uses", "skos:broadMatch", "prov:used"), ("startedAt", "skos:closeMatch", "prov:startedAtTime"),
    ("endedAt", "skos:closeMatch", "prov:endedAtTime"), ("performedBy", "skos:broadMatch", "prov:wasAssociatedWith"),
    ("invocationOf", "rdfs:seeAlso", "mcp:Tool"), ("DecisionRecord", "skos:broadMatch", "prov:Entity"),
    ("Trace", "skos:closeMatch", "otel:Trace"), ("splitOf", "rdfs:seeAlso", "dcat:Dataset"),
]


def write_align(classes, props, path):
    o = ["# Turtle 1.1. Alignments of AAO to external vocabularies. Annotations only: no owl:sameAs, no owl:equivalentClass,",
         "# no external superclass. AgentFlow+ drops external superclasses silently on import, so these stay as annotations.",
         "@prefix aao: <%s> ." % NS,
         "@prefix skos: <http://www.w3.org/2004/02/skos/core#> .",
         "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .",
         "@prefix prov: <http://www.w3.org/ns/prov#> .",
         "@prefix dcat: <http://www.w3.org/ns/dcat#> .",
         "@prefix otel: <https://opentelemetry.io/docs/specs/otel/trace/api/#> .",
         "@prefix otelgen: <https://opentelemetry.io/docs/specs/semconv/gen-ai/#> .",
         "@prefix mcp: <https://modelcontextprotocol.io/specification/server/tools#> .", ""]
    n = 0
    for t, pred, ext in ALIGN:
        if not pred:
            continue
        assert t in classes or t in props, t
        o.append("aao:%s %s %s ." % (t, pred, ext))
        n += 1
    open(path, "w", encoding="utf-8").write("\n".join(o) + "\n")
    return n


def write_index(classes, props, indivs, path):
    o = ["# Term index", "", "Generated by `src/build.py`. %d classes, %d properties, %d individuals." % (len(classes), len(props), len(indivs)), "",
         "## Classes", "", "| Term | Label (fr) | Super | Origin |", "|---|---|---|---|"]
    for k in sorted(classes):
        c = classes[k]
        o.append("| `aao:%s` | %s | %s | %s |" % (k, c["fr"], ", ".join(c["supers"]), c["origin"]))
    o += ["", "## Properties", "", "| Term | Kind | Domain | Range | Rule | Origin |", "|---|---|---|---|---|---|"]
    for k in sorted(props):
        p = props[k]
        o.append("| `aao:%s` | %s | %s | %s | %s | %s |" % (k, p["kind"], ", ".join(p["domain"]), ", ".join(p["range"]), p["rule"], p["origin"]))
    o += ["", "## Individuals", "", "| Term | Class | Notation |", "|---|---|---|"]
    for k, i in indivs.items():
        o.append("| `aao:%s` | %s | %s |" % (k, i["cls"], i["notation"]))
    open(path, "w", encoding="utf-8").write("\n".join(o) + "\n")


def main():
    classes, props, indivs, disj = load()
    j = lambda *a: os.path.join(ROOT, *a)
    os.makedirs(j("module"), exist_ok=True); os.makedirs(j("docs"), exist_ok=True)
    write_ttl(classes, props, indivs, disj, j("ontology", "aao.ttl"))
    json.dump(module_json(classes, props, indivs), open(j("module", "aao.module.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    write_rules(props, classes, j("review-rules.csv"))
    n = write_align(classes, props, j("alignments.ttl"))
    write_index(classes, props, indivs, j("docs", "term-index.md"))
    multi = sorted(k for k, p in props.items() if len(p["domain"]) > 1 or len(p["range"]) > 1)
    json.dump({"classes": len(classes), "properties": len(props), "individuals": len(indivs), "alignments": n,
               "multi_domain_or_range": multi}, open(j("docs", "build-stats.json"), "w"), indent=1)
    print("classes %d properties %d individuals %d alignments %d multi %d" % (len(classes), len(props), len(indivs), n, len(multi)))


if __name__ == "__main__":
    main()

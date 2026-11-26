"""Run AgentFlow+ own parser, validator, importer and exporter on the AAO files, in a scratch data folder.
Usage: python3 tests/afp_check.py <path to AgentFlow+ repo>   (read-only on that repo; writes only to a temp dir)"""
import json, os, sys, tempfile, shutil
from pathlib import Path
AFP = Path(sys.argv[1]).resolve()
ROOT = Path(__file__).resolve().parents[1]
os.environ["AGENTFLOWPLUS_NO_KEYCHAIN"] = "1"
sys.path.insert(0, str(AFP))
from agentflowplus import kg, kg_modules, kg_owl_import as oi, kg_owl_export as ox, owlio
from agentflowplus.storage import Store
from agentflowplus.server import App
res = {}
text = (ROOT / "ontology" / "aao.ttl").read_text("utf-8")
mod = json.loads((ROOT / "module" / "aao.module.json").read_text("utf-8"))
core = kg_modules.load_core()
# AC1 parse
res["AC1_syntax"] = owlio.detect_syntax(text)
# AC4 module validates with the core
res["AC4_validate_problems"] = kg_modules.validate(core + [mod])
# AC3 property name clashes with the core, redeclared inventoryTypes
coreprops = {p["term"] for m in core for p in m["properties"]}
res["AC3_property_clashes"] = sorted(p["term"] for p in mod["properties"] if p["term"] in coreprops)
inv = {t for m in core for c in m["classes"] for t in c.get("inventoryTypes", [])}
res["AC3_inventory_redeclared"] = sorted({t for c in mod["classes"] for t in c.get("inventoryTypes", []) if t in inv})
tmp = tempfile.mkdtemp()
try:
    store = Store(Path(tmp) / "data")
    store.kv_set("studio_settings", {"library": str(Path(tmp) / "lib")})
    app = App(store)
    repo = kg.repository(store); repo.ensure_scopes()
    rec = oi.stage(app, kg.WORKBENCH, text, "aao.ttl", by="check")
    res["AC2_stage"] = {k: rec.get(k) for k in ("module", "syntax", "state", "ontologyIRI", "namespace", "counts")}
    res["AC2_findings"] = [{"kind": f["kind"], "blocking": f.get("blocking"), "message": f["message"][:160]} for f in rec["findings"]]
    res["AC2_blocking"] = [f["kind"] for f in rec["findings"] if f.get("blocking")]
    res["AC2_dependencies"] = rec.get("dependencies")
    if not res["AC2_blocking"]:
        oi.decide(store, rec["id"], {})
        out = oi.publish(app, rec["id"], by="check")
        res["AC2_publish"] = {k: out.get(k) for k in ("state", "version")}
        c = kg_modules.current_content(store, rec["module"])
        res["AC2_imported_classes"] = len(c["classes"]); res["AC2_imported_properties"] = len(c["properties"])
        src = {x["term"] for x in mod["classes"]}; got = {x["term"] for x in c["classes"]}
        res["AC2_classes_missing_after_import"] = sorted(src - got)
        srcp = {x["term"]: x for x in mod["properties"]}; gotp = {x["term"]: x for x in c["properties"]}
        res["AC2_props_missing_after_import"] = sorted(set(srcp) - set(gotp))
        res["AC2_dropped_domain_range"] = sorted(t for t in srcp if t in gotp and (len(gotp[t].get("domain") or []) != len(srcp[t]["domain"]) or (srcp[t]["kind"] == "object" and len(gotp[t].get("range") or []) != len(srcp[t]["range"]))))
        res["AC2_superclass_changes"] = sorted(x["term"] for x in c["classes"] if x["term"] in src and sorted(x.get("subClassOf") or []) != sorted(next(y for y in mod["classes"] if y["term"] == x["term"])["subClassOf"]))[:20]
        res["AC2_module_requires"] = (c.get("compat") or {}).get("requires")
        # AC7 export, re-import
        r = ox.export(app, rec["module"], {"syntax": "turtle"}, by="check")
        exp = r["files"][0]["content"]
        res["AC7_complete"] = r.get("complete"); res["AC7_verification_ok"] = r["verification"]["ok"]
        res["AC7_roundtrip_equal"] = r["verification"]["roundTrip"]["equal"]
        res["AC7_manifest_consistency"] = r["manifest"].get("consistency")
        pass
        s2 = owlio.structure(owlio.parse(exp))
        res["AC7_export_counts"] = {"classes": len(s2["classes"]), "properties": len(s2["properties"]), "unsupported": len(s2["unsupported"])}
        tmp2 = tempfile.mkdtemp()
        store2 = Store(Path(tmp2) / "data"); store2.kv_set("studio_settings", {"library": str(Path(tmp2) / "lib")})
        app2 = App(store2); kg.repository(store2).ensure_scopes()
        rec2 = oi.stage(app2, kg.WORKBENCH, exp, "roundtrip.ttl", by="check")
        res["AC7_reimport_blocking"] = [f["kind"] for f in rec2["findings"] if f.get("blocking")]
        res["AC7_reimport_counts"] = {k: rec2["counts"][k] for k in ("classes", "objectProperties", "datatypeProperties", "individuals", "unsupported")}
        app2.close(1); shutil.rmtree(tmp2, ignore_errors=True)
        app.close(1)
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print(json.dumps(res, indent=1, ensure_ascii=False, default=str))
json.dump(res, open(ROOT / "docs" / "afp-check.json", "w"), indent=1, ensure_ascii=False, default=str)

#!/usr/bin/env python3
"""Local DW Labs Workbench: browser UI + CLI."""
from __future__ import annotations
import argparse, csv, html, json, os
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse
from engine import load_library, save_library, add_entry, search_entries, record_model_run, digest_text, digest_bytes, merge_records

BASE = Path(__file__).resolve().parent
DATA_DIR = Path(os.environ.get("DW_LABS_DATA_DIR", BASE / "data"))
LIBRARY = DATA_DIR / "library.json"
AUDIT = DATA_DIR / "audit.jsonl"
MAX_REQUEST_BYTES = 2 * 1024 * 1024

def audit(event: str, details: dict):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with AUDIT.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"event": event, "details": details}, ensure_ascii=False) + "\n")

def export_data(out: Path):
    data = load_library(LIBRARY)
    out.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    (out / "dw_labs_library.json").write_text(raw, encoding="utf-8")
    with (out / "research_entries.csv").open("w", newline="", encoding="utf-8") as f:
        rows = data.get("entries", [])
        fields = ["id", "created_at", "title", "kind", "text", "source", "tags", "status", "sha256", "evidence_class"]
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
        for row in rows:
            w.writerow({**row, "tags": ";".join(row.get("tags", []))})
    manifest = []
    for p in sorted(out.iterdir()):
        if p.is_file() and p.name != "SHA256SUMS.txt":
            manifest.append(f"{digest_bytes(p.read_bytes())}  {p.name}")
    (out / "SHA256SUMS.txt").write_text("\n".join(manifest) + "\n", encoding="utf-8")
    return out

HTML = """<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>DW Labs Workbench</title><style>
body{font:16px system-ui;max-width:1050px;margin:2rem auto;padding:0 1rem;color:#20252b;background:#f7f8fa}
header,section{background:white;border:1px solid #d9dee5;border-radius:12px;padding:1rem;margin:1rem 0}
h1{margin:.2rem 0} small,.muted{color:#586574} label{display:block;margin:.6rem 0 .2rem}
input,textarea,select{box-sizing:border-box;width:100%;padding:.65rem;border:1px solid #aeb8c4;border-radius:6px}
textarea{min-height:90px}button{padding:.65rem 1rem;border:0;border-radius:6px;background:#24364b;color:white;margin:.5rem .3rem .2rem 0}
.card{border-top:1px solid #e2e6eb;padding:.7rem 0;white-space:pre-wrap}.grid{display:grid;grid-template-columns:1fr 1fr;gap:1rem}
@media(max-width:700px){.grid{grid-template-columns:1fr}}
</style></head><body>
<header><h1>DW Labs Research Workbench</h1><p>Local-first prototype · ASH / DW Labs LLC</p>
<small>God Code workflow and Clarified Confidence Scale are separate models. Historical labels and mappings remain source-qualified.</small></header>
<section><h2>Research library · RNE</h2><form method="post" action="/add">
<label>Title</label><input name="title" required><label>Evidence class</label><select name="kind"><option>OBSERVATION</option><option>HYPOTHESIS</option><option>EXTERNAL_FINDING</option><option>DEMONSTRATION</option><option>OPEN_QUESTION</option><option>VERIFIED</option></select>
<label>Research note</label><textarea name="text" required></textarea><label>Tags (comma separated)</label><input name="tags"><button>Retain in library</button></form>
<form method="get" action="/"><label>Search retained information</label><input name="q" placeholder="Search title, text, tags"><button>Search</button></form><div id="entries">{{ENTRIES}}</div></section>
<section><h2>Hart Integrated Research Spine</h2><p>Source-documented in the Hart Integrated Research Study v0.1 (16 December 2026). This is a cross-domain research architecture, distinct from both the God Code workflow and the Clarified Confidence Scale.</p><ol>{{SPINE}}</ol><p class="muted">The same architecture compares systems without claiming their physical mechanisms are identical.</p></section>
<div class="grid"><section><h2>God Code / God Scale workflow</h2><p>Ten configurable stages. The original historical stage labels/order are not yet recovered; defaults are placeholders, not a claim about the original sequence.</p><ol>{{STAGES}}</ol><p class="muted">Workflow records reasoning progression. It does not assign statistical confidence.</p></section>
<section><h2>Clarified Confidence Scale</h2><p>Separate model for confidence/threshold records.</p><ul><li>15/15 → 4σ</li><li>20/20 → 4.8σ</li><li>22/22 → 5σ</li></ul><p class="muted">Historical mapping only. Calibration formula and application to each run still need source recovery. Not an automatic p-value.</p></section></div>
<section><h2>Model run ledger</h2><p>Keep ChatGPT and Muse/Moose runs separate. Use file import/export to preserve transcripts and exact inputs/outputs.</p>
<form method="post" action="/run"><label>Track</label><select name="track"><option>CHATGPT</option><option>MUSE_MOOSE</option><option>OTHER</option></select><label>Run label</label><input name="label" required><label>Exact input / prompt</label><textarea name="inputs" required></textarea><label>Exact output</label><textarea name="outputs" required></textarea><label>Notes / changes from prior run</label><textarea name="notes"></textarea><button>Save separate run record</button></form><div id="runs">{{RUNS}}</div></section>
<section><h2>Portability</h2><p>Export JSON, CSV and SHA-256 manifest. Move the export folder to another computer and import it with the CLI. This prototype does not connect provider accounts or sync data online.</p><a href="/export">Download library export</a></section>
</body></html>"""

def _h(value):
    return html.escape(str(value if value is not None else ""), quote=True)

def render(data, query=""):
    entries = search_entries(data, query)
    cards = "".join(
        f'<div class="card"><b>{_h(e.get("title", ""))}</b> · {_h(e.get("kind", ""))} · {_h(e.get("created_at", ""))}<br>{_h(e.get("text", ""))}<br><small>{_h(e.get("id", ""))} · SHA-256 {_h(e.get("sha256", ""))}</small></div>'
        for e in entries
    ) or "<p>No matching entries yet.</p>"
    stages = "".join(f"<li>{_h(s)}</li>" for s in data["god_code_model"]["stage_labels"])
    spine = "".join(f"<li>{_h(s)}</li>" for s in data.get("hart_integrated_research_spine", {}).get("stages", []))
    runs = "".join(
        f'<div class="card"><b>{_h(r.get("track", ""))}</b> · {_h(r.get("label", ""))}<br><small>{_h(r.get("run_id", ""))}</small><br>{_h(r.get("reported_result", ""))} {_h(r.get("notes", ""))}<br><small>{_h(r.get("status", ""))}</small></div>'
        for r in reversed(data.get("model_runs", []))
    ) or "<p>No model runs recorded yet.</p>"
    return HTML.replace("{{ENTRIES}}", cards).replace("{{STAGES}}", stages).replace("{{SPINE}}", spine).replace("{{RUNS}}", runs)

class Handler(BaseHTTPRequestHandler):
    def respond(self, body, status=200, ctype="text/html; charset=utf-8"):
        raw = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/export":
            out = export_data(DATA_DIR / "export")
            import io, zipfile
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
                for p in out.iterdir():
                    z.write(p, p.name)
            raw = buf.getvalue()
            self.send_response(200)
            self.send_header("Content-Type", "application/zip")
            self.send_header("Content-Disposition", 'attachment; filename="dw_labs_library_export.zip"')
            self.send_header("Content-Length", str(len(raw)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(raw)
            return
        if u.path != "/":
            self.respond("Not found", 404, "text/plain; charset=utf-8")
            return
        data = load_library(LIBRARY)
        self.respond(render(data, parse_qs(u.query).get("q", [""])[0]))

    def do_POST(self):
        if self.path not in {"/add", "/run"}:
            self.respond("Not found", 404, "text/plain; charset=utf-8")
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.respond("Invalid Content-Length", 400, "text/plain; charset=utf-8")
            return
        if length < 0 or length > MAX_REQUEST_BYTES:
            self.respond("Request too large or invalid", 413, "text/plain; charset=utf-8")
            return
        form = parse_qs(self.rfile.read(length).decode("utf-8"))
        data = load_library(LIBRARY)
        val = lambda k: form.get(k, [""])[0]
        try:
            if self.path == "/add":
                item = add_entry(data, val("title"), val("kind"), val("text"),
                                 tags=[x.strip() for x in val("tags").split(",") if x.strip()])
                save_library(LIBRARY, data)
                audit("entry_added", {"id": item["id"], "sha256": item["sha256"]})
            else:
                rec = record_model_run(data, val("track"), val("label"), val("inputs"), val("outputs"), val("notes"))
                save_library(LIBRARY, data)
                audit("model_run_recorded", {"run_id": rec["run_id"], "track": rec["track"]})
            self.send_response(303)
            self.send_header("Location", "/")
            self.end_headers()
        except Exception as e:
            self.respond("Request failed: " + str(e), 400, "text/plain; charset=utf-8")

    def log_message(self, *_):
        pass

def main():
    p = argparse.ArgumentParser(description="DW Labs local-first research workbench")
    sub = p.add_subparsers(dest="cmd")
    a = sub.add_parser("add")
    a.add_argument("--title", required=True)
    a.add_argument("--kind", default="OBSERVATION")
    a.add_argument("--text", required=True)
    a.add_argument("--source", default="user-entered")
    ex = sub.add_parser("export")
    ex.add_argument("--out", default="export")
    imp = sub.add_parser("import")
    imp.add_argument("file")
    sub.add_parser("manifest")
    args = p.parse_args()
    if args.cmd == "add":
        d = load_library(LIBRARY)
        item = add_entry(d, args.title, args.kind, args.text, args.source)
        save_library(LIBRARY, d)
        audit("entry_added", {"id": item["id"], "sha256": item["sha256"]})
        print(item["id"])
    elif args.cmd == "export":
        print(export_data(Path(args.out)))
    elif args.cmd == "import":
        incoming = json.loads(Path(args.file).read_text(encoding="utf-8"))
        if not isinstance(incoming, dict):
            raise ValueError("Import must be a JSON object.")
        d = load_library(LIBRARY)
        added_entries = merge_records(d.setdefault("entries", []), incoming.get("entries", []), "id")
        added_runs = merge_records(d.setdefault("model_runs", []), incoming.get("model_runs", []), "run_id")
        save_library(LIBRARY, d)
        audit("import", {"file": args.file, "entries_added": added_entries, "runs_added": added_runs})
        print(f"Imported {added_entries} new entries and {added_runs} new model runs; duplicates skipped.")
    elif args.cmd == "manifest":
        d = load_library(LIBRARY)
        raw = json.dumps(d, sort_keys=True, ensure_ascii=False)
        print("library_sha256", digest_text(raw))
        print("entries", len(d["entries"]), "model_runs", len(d.get("model_runs", [])))
    else:
        load_library(LIBRARY)
        print(f"DW Labs Workbench running at http://127.0.0.1:8765\nData: {DATA_DIR}")
        HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()

if __name__ == "__main__":
    main()

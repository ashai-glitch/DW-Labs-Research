"""Core DW Labs Workbench logic. Standard library only."""
from __future__ import annotations
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
from typing import Any

PROVISIONAL_GOD_CODE_STAGES = [
    "Stage 1 (label pending source recovery)",
    "Stage 2 (label pending source recovery)",
    "Stage 3 (label pending source recovery)",
    "Stage 4 (label pending source recovery)",
    "Stage 5 (label pending source recovery)",
    "Stage 6 (label pending source recovery)",
    "Stage 7 (label pending source recovery)",
    "Stage 8 (label pending source recovery)",
    "Stage 9 (label pending source recovery)",
    "Stage 10 (label pending source recovery)",
]
HISTORICAL_THRESHOLD_MAPPING = [
    {"trials": "15/15", "reported_threshold": "4σ"},
    {"trials": "20/20", "reported_threshold": "4.8σ"},
    {"trials": "22/22", "reported_threshold": "5σ"},
]

def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()

def digest_text(text: str) -> str:
    return sha256(text.encode("utf-8")).hexdigest()

def digest_bytes(content: bytes) -> str:
    """Return SHA-256 of exact file bytes without text decoding or newline conversion."""
    return sha256(content).hexdigest()

def default_library() -> dict[str, Any]:
    return {
        "schema_version": "0.1.0",
        "project": "DW Labs Research Workbench",
        "research_direction": "ASH / DW Labs LLC",
        "god_code_model": {
            "model_id": "GOD-CODE-01",
            "name": "God Code / God Scale workflow",
            "purpose": "Record the user's staged reasoning and challenge/integration process.",
            "stage_labels": PROVISIONAL_GOD_CODE_STAGES,
            "stage_labels_status": "PROVISIONAL — original historical labels/order not yet recovered",
            "independent_of_confidence_scale": True
        },
        "hart_integrated_research_spine": {
            "model_id": "HART-INTEGRATED-SPINE-001",
            "source": "Hart Integrated Research Study v0.1, 16 December 2026",
            "status": "SOURCE-DOCUMENTED RESEARCH ARCHITECTURE",
            "stages": [
                "Initial conditions",
                "Input and exchange",
                "Persistence",
                "Structural change",
                "Environmental modification",
                "Feedback and recurrence"
            ],
            "purpose": "Cross-domain research organization; mechanisms and equations remain domain-specific."
        },
        "confidence_model": {
            "model_id": "CLARIFIED-CONFIDENCE-01",
            "name": "Clarified Confidence Scale",
            "purpose": "Record confidence/threshold assessments independently of the God Code workflow.",
            "historical_threshold_mapping": HISTORICAL_THRESHOLD_MAPPING,
            "mapping_status": "Historical user-reported mapping; calibration formula and run-level application require source recovery.",
            "do_not_infer_p_value": True
        },
        "entries": [],
        "model_runs": [
            {
                "run_id": "SIGMA-REPORT-MUSE-001",
                "track": "MUSE_MOOSE",
                "label": "First separately reported three-sigma result",
                "record_type": "historical_report_summary",
                "reported_result": "3σ",
                "graphic_reported_tail_probability": "0.27%",
                "raw_inputs_outputs_transcript_available": False,
                "status": "DOCUMENTED REPORT — independent recalculation pending"
            },
            {
                "run_id": "SIGMA-REPORT-CHATGPT-001",
                "track": "CHATGPT",
                "label": "Second separately reported three-sigma result",
                "record_type": "historical_report_summary",
                "reported_result": "3σ",
                "graphic_reported_tail_probability": "0.27%",
                "raw_inputs_outputs_transcript_available": False,
                "status": "DOCUMENTED REPORT — independent recalculation pending"
            }
        ],
        "third_run": {
            "status": "ANNOUNCED AS IN PROGRESS IN HISTORICAL GRAPHIC; COMPLETION/RESULT NOT RECOVERED",
            "track": "UNCONFIRMED",
            "required_before_completion": [
                "identify which model/account performed it",
                "preserve exact prompt and input data",
                "preserve full output/transcript",
                "record what changed from earlier runs",
                "record sample size and scoring rule",
                "record reference distribution and variance",
                "recalculate separately without merging model tracks"
            ]
        },
        "open_recovery_items": [
            "Recover original God Code ten-stage names and order.",
            "Recover the complete clarified confidence scale definition and calibration formula.",
            "Recover raw inputs, outputs, transcripts, sample definitions and reference distributions for each model run.",
            "Identify and complete the announced third run without merging the Muse/Moose and ChatGPT tracks."
        ]
    }

def load_library(path: Path) -> dict[str, Any]:
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        data = default_library()
        save_library(path, data)
        return data
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or "entries" not in data:
        raise ValueError("Library file has an invalid schema.")
    return data

def save_library(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)

def add_entry(data: dict[str, Any], title: str, kind: str, text: str,
              source: str = "user-entered", tags: list[str] | None = None) -> dict[str, Any]:
    body = text.strip()
    item = {
        "id": f"RNE-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')}",
        "created_at": utc_now(), "title": title.strip(), "kind": kind.upper(),
        "text": body, "source": source, "tags": tags or [],
        "status": "UNRESOLVED", "sha256": digest_text(body),
        "evidence_class": kind.upper() if kind.upper() in {
            "OBSERVATION", "HYPOTHESIS", "EXTERNAL_FINDING", "DEMONSTRATION",
            "VERIFIED", "OPEN_QUESTION"} else "UNCLASSIFIED"
    }
    data["entries"].append(item)
    return item

def search_entries(data: dict[str, Any], query: str = "") -> list[dict[str, Any]]:
    terms = query.lower().split()
    found = []
    for item in reversed(data.get("entries", [])):
        haystack = " ".join([item.get("title", ""), item.get("text", ""),
                             " ".join(item.get("tags", [])), item.get("kind", "")]).lower()
        if all(term in haystack for term in terms):
            found.append(item)
    return found

def record_model_run(data: dict[str, Any], track: str, run_label: str,
                     inputs: str, outputs: str, notes: str = "") -> dict[str, Any]:
    if track not in {"CHATGPT", "MUSE_MOOSE", "OTHER"}:
        raise ValueError("track must be CHATGPT, MUSE_MOOSE, or OTHER")
    record = {
        "run_id": f"RUN-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')}",
        "track": track, "label": run_label, "created_at": utc_now(),
        "inputs": inputs, "outputs": outputs, "notes": notes,
        "input_sha256": digest_text(inputs), "output_sha256": digest_text(outputs),
        "independent_track": True,
        "statistical_status": "NOT_RECALCULATED — retain raw data and calculate separately"
    }
    data.setdefault("model_runs", []).append(record)
    return record

def merge_records(existing: list[dict[str, Any]], incoming: list[dict[str, Any]], key: str) -> int:
    """Append imported records once, keyed by stable record ID; reject malformed records."""
    if not isinstance(existing, list) or not isinstance(incoming, list):
        raise ValueError("Imported record collections must be JSON arrays.")
    known = set()
    for record in existing:
        if isinstance(record, dict) and record.get(key):
            known.add(str(record[key]))
    added = 0
    for record in incoming:
        if not isinstance(record, dict) or not record.get(key):
            raise ValueError(f"Every imported record must contain a non-empty {key}.")
        record_id = str(record[key])
        if record_id not in known:
            existing.append(record)
            known.add(record_id)
            added += 1
    return added

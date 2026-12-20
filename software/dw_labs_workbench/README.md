# DW Labs Workbench — portable prototype

Version: 0.1.0  
Research direction: ASH / DW Labs LLC  
Runtime: Python 3.10+; standard library only.

This is a portable, local-first research workbench. It is an executable prototype, not a validated autonomous intelligence system or a finished commercial product.

## What is implemented

- A local browser interface and command-line interface.
- A persistent JSON research library with provenance fields.
- Separate **God Code / God Scale workflow** and **Clarified Confidence Scale** records. They are not merged.
- The source-documented six-stage Hart Integrated Research Spine (16 December 2026), kept distinct from the God Code workflow and confidence scale.
- A configurable ten-stage workflow. The original historical ten stage names/order have not yet been recovered; the default labels are explicitly provisional and editable.
- A separate historical threshold mapping record: 15/15 → 4σ, 20/20 → 4.8σ, 22/22 → 5σ. This is stored as a user-supplied historical mapping, not treated as a statistical calculation or validated calibration.
- RNE-style retention of unresolved items and retrieval by tags/text.
- JSON import/export, CSV export, and SHA-256 manifests.
- A local audit log.

## Run on another computer

Install Python 3.10 or newer. No third-party packages are required.

```bash
python app.py
```

Then open http://127.0.0.1:8765 in a browser. Keep the terminal open while using it. The server binds to loopback only; it is not exposed to the internet.

Run the included tests:

```bash
python -m unittest discover -s tests
```

CLI:

```bash
python app.py --help
python app.py add --title "Example observation" --kind OBSERVATION --text "Describe the observation"
python app.py export --out export
python app.py manifest
```

## Data location

By default, the app creates `data/library.json` and `data/audit.jsonl` beside the app. Set `DW_LABS_DATA_DIR` to use another folder or a synced drive. Do not put API keys or passwords in the library.

## Connecting accounts from multiple computers

This prototype does **not** sign in to Google, ChatGPT, Muse/Moose, Perplexity, Grok, or other accounts. It supports file-based import/export so you can bring in provider exports when you can obtain them. A secure multi-device account connector requires OAuth, encrypted secret storage, provider-specific permissions, and a hosted backend; none is silently simulated here.

## Research integrity

- A stored report is not an independently reproduced result.
- The two model tracks must retain separate run IDs, inputs, outputs, and transcripts.
- The third run is not completed merely because an earlier graphic announced it.
- The original God Code sequence, full Clarified Confidence Scale calibration formula, and complete raw model-run records remain open recovery items. The two initial three-sigma reports are preloaded as report summaries only; the third run is marked announced/incomplete.
- This software does not prove P=NP, universal speedup, or commercial ROI.

## Download

From the GitHub repository choose **Code → Download ZIP**, extract the repository, then run the command above from this folder. You can also clone the repository with Git.

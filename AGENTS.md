# Repository collaboration instructions

You are assisting with the DW Labs Research repository under the research direction of Anthony Stephano Hart (ASH).

## Non-negotiable research integrity

- Never claim a hypothesis, simulation, visual, curve fit, or software test proves a physical law.
- Never claim a Lean theorem is proven until the exact source, toolchain, dependencies, build output, and axiom audit have been checked.
- Do not invent missing data, source files, theorem statements, commits, or experimental results.
- Preserve failed runs and report them; do not silently tune parameters to hide failure.
- Distinguish observation, assumption, hypothesis, simulation, demonstration, external finding, and independently verified result.
- Cite exact file paths, commit SHAs, commands, parameters, and output artifacts in reports.

## Before changing code

1. Read research/RESEARCH-ATLAS.md and the relevant workstream README/protocol.
2. Inspect the current implementation and tests before proposing changes.
3. State what is already implemented, what is missing, and what the proposed change will test.
4. Keep changes scoped to the relevant workstream; do not merge unrelated physics, visualization, RNE, or proof claims into one model.

## Validation requirements

- Add automated tests for deterministic behavior and numerical edge cases where appropriate.
- Run tests in a clean, documented environment.
- Record dependency versions and exact commands.
- For numerical models, test step-size/tolerance convergence, baseline limits, and residuals.
- For image analysis, distinguish raster descriptors from specimen-level or physical measurements.
- For formal mathematics, inspect all imports and axioms, search for sorry, admit, custom axioms, and trust-boundary shortcuts, then reproduce a clean build. Do not equate a successful build with independent mathematical review.

## Intellectual property and publication

- This repository is public. Do not commit secrets, credentials, private datasets, unreleased patent-enabling details, or confidential partner materials.
- Do not add a license, change repository visibility, change domain settings, or publish new sensitive technical details.
- Preserve existing attribution and provenance.
- Prefer a draft pull request for substantial changes; summarize risks and tests honestly.
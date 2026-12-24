# DW Labs Research Atlas — 2026-12-19

**Research direction and architecture:** Anthony Stephano Hart (ASH), DW Labs LLC
**Purpose:** Connect the current research work into one navigable, reviewable record.
**Status:** Integration index; not a claim that all listed work is validated.

## Start here

This atlas connects current research by question, artifact, and evidence status. It is intended for human collaborators and repository-aware coding assistants.

| Workstream | Current artifacts | What they currently establish | Next verification |
|---|---|---|---|
| Research architecture / RNE | [Architecture overview](architecture/README.md), [multidisciplinary architecture](architecture/DW-LABS-MULTIDISCIPLINARY-RESEARCH-ARCHITECTURE.md) | A documented research and information-flow architecture | Define operational terms, interfaces, test cases, and measurable outcomes |
| Generative research studio | [Studio v0.2](visualizations/studio-v0.2.html), [scope/spec](visualizations/STUDIO-V0.2-SPEC.md) | A seeded exploratory visualization tool with recorded parameters and raster descriptors | Automated tests, deterministic repeatability checks, and independent review of each domain model |
| Mathematics visualization | [MATH-VIS-001](visualizations/mathematics/MATH-VIS-001-protocol.md) | A proposed multi-seed / multi-parameter evaluation protocol | Run the complete matrix; retain every PNG, JSON record, and comparison metric |
| Microbiology visualization | [MICRO-VIS-001](visualizations/microbiology/MICRO-VIS-001-intake.md) | An intake and validation plan for microscopy-related tasks | Obtain permitted calibrated images, expert annotations, held-out data, and reference measurements |
| Mass–light–time–gravity toy models | [5D pilot README](physics/5d/README.md), [protocol](physics/5d/DW-5D-MLTG-001-protocol.md), [interactive explorer](physics/5d/DW-5D-MLTG-001-explorer.html), [Python pilot](physics/5d/run_pilot.py) | A/B/C numerical toy-model definitions and an exploratory browser visualization | Execute in a clean environment, add convergence/residual tests, compare to a declared 4D benchmark; do not call it a 5D relativity solver |
| Earlier trajectory / CSV analysis | [Session record](evidence/SESSION-2026-12-19.md), [trajectory interpretation note](evidence/TRAJECTORY-INTERPRETATION-2026-12-19.md) | A supplied interpretation reports planar deflection, a near-sinusoidal w coordinate, nonlinear t(S), and a possible near-origin encounter in a separate/full-range chart | Preserve raw CSV and chart run metadata; fit w(S), test dt/dS predictors, recompute r_2D, separate runs, and compare against a declared physical baseline |
| Lean / mathematical proof audit | No proof source or Lean project is currently present in this repository | Nothing in this repository currently establishes a completed formal proof or independent mathematical validity | Locate the exact Lean repository/commit, source files, imports, toolchain, theorem statement, and build log before auditing |

## 2026-12-19 session record: exploratory mathematics visualization

The supplied export described an exploratory mathematics visualization:

- Question: How does light move
- Seed: 3.144605511
- Engine: 0.2.0
- Canvas: 1200 × 700
- Complexity: 11
- Scale: 1.85
- Scientific status: exploratory visualization, not empirical evidence

| Descriptor | Reported value |
|---|---:|
| Intensity-weighted centroid x fraction | 0.4603751225 |
| Intensity-weighted centroid y fraction | 0.4390652277 |
| Horizontal mirror error | 0.2939174145 |
| Vertical mirror error | 0.2629430498 |
| Active pixel fraction | 0.0329011905 |
| Mean squared intensity energy | 230.6599182884 |

Radial intensity distribution (8 bins):

0.0834062021, 0.1364796304, 0.2164565878, 0.2441251694, 0.1243731598, 0.0987451819, 0.0717243600, 0.0246897087

**Interpretation limit:** these are measurements of a rendered raster. They do not measure photon propagation, gravity, a physical field, or a scientific object. The centroid and symmetry values describe the image only.

## Shared evidence rules

Every new result must state:
1. Research question and workstream ID.
2. Research direction / author attribution.
3. Source inputs and their provenance.
4. Exact code commit, environment, dependencies, and command.
5. Parameters, random seed (if applicable), and output artifact paths.
6. Baseline/control and comparison method.
7. Numerical or experimental uncertainty and known limitations.
8. Result category: observation, hypothesis, simulation, demonstration, external finding, or independently verified result.

A successful software run proves only that the software ran under the recorded conditions. A fitted curve demonstrates fit over the evaluated domain, not a physical law. A formal proof claim requires the complete formal source, reproducible build, dependency and axiom audit, and mathematical review.

## Proof-audit gate

The earlier conversation referred to a Lean item described as Yamabe.exotic_four_sphere_exists and a proposed theorem-level conclusion. That reference is not enough to identify or validate a proof. No matching Lean source was found in this repository during this integration check.

Do not report a proof as completed until all of the following are recorded:
- Exact repository URL and commit SHA.
- Full theorem statement and source file.
- Lean version and dependency lock/toolchain files.
- Successful clean build command and unedited build output.
- Imported axioms and any use of sorry, admit, custom axioms, or unsafe trust boundaries.
- Dependency provenance and any nonstandard assumptions.
- Independent mathematical review of whether the formal statement corresponds to the intended mathematical claim.

A successful Lean build establishes that the code type-checks relative to its imported environment and axioms. It does not, by itself, establish that the theorem states the intended real-world claim or that the underlying definitions encode the intended mathematics.

## Repository status at integration

- The default branch is main.
- This atlas is being added to research-engine-v0.2 for review.
- The existing pull request #1 remains a draft until its code and documentation are reviewed.
- The repository is public. Do not add confidential datasets, unreleased patent-enabling details, credentials, or proprietary implementation material.
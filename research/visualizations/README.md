# Generative Research & Visualization

This workspace stores specifications and artifacts for DW Labs' scientific and generative visualizations.

## Current prototype\n\n- [Open Research Visual Studio v0.2](studio-v0.2.html) — separate mathematics, biology, and microbiology visual model families, research-question capture, PNG/JSON export, and optional local image-threshold preview.\n- [Read the v0.2 scope and validation plan](STUDIO-V0.2-SPEC.md).\n- [Mathematics baseline pilot MATH-VIS-001](mathematics/MATH-VIS-001-protocol.md).\n- [Microbiology pilot intake MICRO-VIS-001](microbiology/MICRO-VIS-001-intake.md).\n\n## Artifact types

- Reference visualizations derived from identified publications or datasets
- Computational simulations with documented methods and parameters
- Seeded generative studies
- Comparative visualizations and validation plots
- Interactive visual tools

## Required artifact metadata

Record the research question, domain, author/direction, source inputs, generator or model version, seed, parameters, software dependencies, date, output files, scientific status, limitations, and validation method where applicable.

A seed by itself is not a complete reproducibility record.

## Suggested organization

```text
visualizations/
├── README.md
├── biology/
├── microbiology/
├── cosmology-astrophysics/
├── physics-dynamics/
├── mathematics-systems/
└── generative-studies/
```

Only create a scientific interpretation when the underlying model and evidence support it. Label exploratory renderings as generative exploration.

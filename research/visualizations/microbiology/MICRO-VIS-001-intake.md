# Microbiology Pilot Intake — MICRO-VIS-001

**Research direction:** DW Labs LLC · ASH  
**Status:** Planning template; requires microbiologist review before data collection or analysis.

## Purpose

Define one narrow, testable microscopy or colony-morphology task that can be evaluated against expert annotations or an established reference method.

Do not begin with a broad goal such as "model microbiology." Select one specimen type, one imaging method, and one measurable outcome.

## Expert-defined study brief

Complete with the collaborating microbiologist.

- **Research question:** [To be defined by collaborating expert]
- **Specimen / organism / material:** [Expert to specify]
- **Biosafety and handling requirements:** [Institutional / laboratory rules; no assumptions]
- **Image source and permission:** [Instrument, dataset owner, consent / license]
- **Microscope modality:** [Brightfield / phase contrast / fluorescence / other]
- **Magnification and objective:** [Record actual settings]
- **Pixel size / scale calibration:** [Record calibrated value and method]
- **Acquisition settings:** [Illumination, exposure, stain, focus, date, instrument]
- **Inclusion / exclusion criteria:** [Predefine]
- **Primary measurable outcome:** [For example, expert-defined colony area or morphology class]
- **Reference annotations:** [Who labels, how disagreements are resolved]
- **Comparison method:** [Existing accepted workflow or expert assessment]
- **Evaluation metrics:** [Choose only metrics appropriate to the task]
- **Known confounders:** [Density, overlap, debris, focus, uneven illumination, artifacts]
- **Data storage / sharing permissions:** [Confirm before upload or publication]

## Candidate first tasks

Choose one only after expert review:

1. **Colony boundary measurement:** compare a proposed segmentation with expert-drawn reference boundaries.
2. **Colony morphology description:** assess a predefined classification scheme against expert labels.
3. **Microscopy object segmentation:** compare algorithmic masks with expert annotations on a small, representative image set.

These are candidate study designs, not claims that the current v0.2 threshold preview performs these tasks. The current preview only reports the fraction of pixels below a grayscale threshold.

## Minimum validation design

- Use representative images, including difficult examples and negative cases.
- Keep a separate held-out evaluation set where feasible.
- Have expert annotations created independently of the generated visualization.
- Record inter-annotator disagreement where multiple experts participate.
- Compare the tool with a defined baseline, not merely with visual impressions.
- Report failures, exclusions, uncertainty, and limitations.
- Do not infer organism identity, viability, diagnosis, or biological mechanism unless the study is specifically designed and validated for that claim.

## Data and provenance checklist

For each image, retain a stable sample identifier, source permission, acquisition metadata, scale calibration, original unmodified file, processing history, annotation version, and link to the study record. Avoid publishing sensitive or restricted specimen data.

## Decision gate

Do not call the pilot scientifically validated until the collaborating expert has approved the question, reference method, annotation procedure, evaluation metrics, and interpretation boundaries.

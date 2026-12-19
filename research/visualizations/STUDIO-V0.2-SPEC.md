# DW Labs Research Visual Studio v0.2

**Research direction:** ASH · DW Labs LLC  
**Implementation status:** Prototype / exploratory visualization  
**Branch:** `research-engine-v0.2`

## Purpose

This prototype separates three visual model families so a domain selection changes the type of visual structure being rendered, not merely the field equation driving one shared line tracer.

## Included model families

### Mathematics & Applied Systems
- Centered geometric systems: polygonal rings, radial relationships, and geometric overlays.
- Symmetry and lattice: regular point arrays and neighbor relationships.
- Recursive radial forms: repeated spiral-like arms.

### Biology
- Cellular morphology study: procedural cell-like outlines and internal markers.
- Tissue-like organization: distributed cell-like forms.
- Branching biological networks: recursive branching geometry.

### Microbiology
- Colony morphology study: irregular colony-like boundaries.
- Cell distribution and clustering: seeded point distributions.
- Biofilm-like spatial organization: layered spatial outlines and clustered points.

These are procedural visual metaphors and geometry studies. They are not mechanistic models of cells, tissues, organisms, colonies, or biofilms.

## Research-question workflow

Each exported record captures:
- Research question or pilot prompt
- Domain and visual model
- Seed and engine version
- Complexity and scale parameters
- Canvas dimensions
- Scientific status and limitations
- Optional image-threshold preview metadata

PNG and JSON exports are generated locally in the browser.

## Optional microscopy-image input

The prototype accepts an image locally in the browser and can compute the fraction of sampled pixels below a grayscale threshold. It does not upload the image.

This operation is a simple image-processing preview. It does **not** identify cells, count colonies, segment organisms, infer viability, or produce calibrated measurements. A scientific microscopy workflow still requires acquisition metadata, scale calibration, suitable segmentation methods, expert-defined annotations, controls, and validation against reference observations.

## Next research milestones

1. **Mathematics baseline:** test centeredness, symmetry, radial distribution, geometric regularity, and sensitivity to parameter changes across multiple seeds.
2. **Biology review:** have a domain expert define the biological question, specimen context, image acquisition conditions, and meaningful measurable features.
3. **Microbiology pilot:** select a bounded colony or microscopy task with a reference annotation set and explicit evaluation metrics.
4. **Cross-domain comparison:** compare feature vectors only after each domain's features and measurement procedures are independently defined.
5. **Reproducibility:** retain source inputs where permission allows, parameter records, software version, outputs, and validation results.

## Interpretation boundary

A visual similarity is an observation to investigate, not evidence of a shared biological or physical mechanism. Any scientific claim must be supported by appropriate source data, a documented method, and independent review.

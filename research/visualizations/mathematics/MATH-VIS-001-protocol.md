# Mathematics Baseline Pilot — MATH-VIS-001

**Owner / research direction:** ASH · DW Labs LLC  
**Status:** Protocol draft; no experimental results claimed  
**Prototype:** Research Visual Studio v0.2

## Research question

How do the raster-level geometric organization descriptors of the centered mathematical renderer change when the seed and rendering parameters change, and are any observed properties stable across independent seeds?

This is a question about the generator's output, not a claim about nature or a universal mathematical law.

## Fixed baseline

- Domain: Mathematics & Applied Systems
- Visual model: Centered geometric systems
- Initial reference seed: `915762`
- Canvas: 1200 × 700 pixels
- Record engine version, model, complexity, scale, and exported JSON for every run.
- Keep browser zoom, device-pixel ratio, and export dimensions consistent where possible.

## Seed matrix

Use at least 4 seeds:
- 915762 (existing reference)
- 577200 (comparison seed)
- Two newly generated seeds, recorded before inspecting their outputs

Run each seed at three complexity settings (3, 5, 8) and two scale settings (0.8, 1.0). Change one parameter at a time in follow-up tests if interaction effects need to be isolated.

## Descriptors available in v0.2

The studio's **Measure visual features** action records:
- Intensity-weighted raster centroid
- Horizontal and vertical mirror-error estimates
- Active-pixel fraction
- Mean squared pixel-intensity energy
- Eight-bin radial intensity distribution

These are descriptive raster measurements. Borders, labels, antialiasing, color, and imported overlays can influence them. They do not directly measure the mathematical equation or prove symmetry in the abstract construction.

## Required comparisons

1. **Repeatability:** render the same seed and parameter set more than once; compare exported PNGs or descriptors.
2. **Seed sensitivity:** compare descriptors across the four seeds while holding parameters fixed.
3. **Parameter sensitivity:** compare complexity and scale settings while holding the seed fixed.
4. **Visual audit:** inspect whether apparent centering and geometric regularity agree with the numerical descriptors.
5. **Negative / null reporting:** record features that do not remain stable; do not select only attractive outputs.

## Suggested acceptance criteria (pre-register before interpreting results)

- Same-input repeatability: identical pixel dimensions and identical deterministic output in the same implementation/browser environment.
- Centroid stability: define an allowable displacement in advance (for example, 0.02 of canvas width/height) and report every run.
- Mirror error: report the actual normalized values; do not label the image symmetric without a stated threshold and inspection.
- Seed and parameter effects: report distributions and all tested runs, not only the best-looking seed.

These thresholds are operational choices for this pilot, not universal scientific standards.

## Output package

For every run retain:
- PNG render
- JSON parameter and descriptor record
- Date/time and browser/environment notes
- Any code/version changes
- A short observation log separating observation, interpretation, and open questions

## Interpretation boundary

The experiment can characterize and test properties of DW Labs' own deterministic renderer. It cannot establish biological, microbiological, cosmological, or physical correspondence. Cross-domain claims require domain-specific measurements and independently sourced reference data.

# DW Labs — Architecture Visual

This page contains the renderable system map for the multidisciplinary research program.

![DW Labs multidisciplinary research architecture](DW-LABS-RESEARCH-ARCHITECTURE.svg)

## System map

GitHub renders the Mermaid diagram below directly in supported Markdown views. The SVG above is a portable static graphic that can also be embedded in a website.

```mermaid
flowchart TB
    A["DW LABS — ASH research direction"]
    B["Shared research architecture"]
    C["Research question + retained information"]
    D["Domain selection + reference inputs"]
    E["Domain-specific methods and models"]

    A --> B --> C --> D --> E

    E --> BIO["Biology"]
    E --> MIC["Microbiology"]
    E --> COS["Cosmology & Astrophysics"]
    E --> PHY["Physics & Computational Dynamics"]
    E --> MAT["Mathematics & Applied Systems"]
    E --> GEN["Generative Intelligence & Visualization"]

    BIO --> OUT["Domain outputs"]
    MIC --> OUT
    COS --> OUT
    PHY --> OUT
    MAT --> OUT
    GEN --> OUT

    OUT --> VAL["Evidence review + validation"]
    VAL --> ART["Research artifacts + provenance"]
    ART --> LIB["Research library + collaboration"]
    LIB --> NEXT["New questions / next research direction"]
    NEXT --> C
```

## Rendering and implementation notes

- **GitHub:** Mermaid is rendered from the fenced Mermaid block. The SVG is displayed as an image.
- **Website:** Embed the SVG as an image asset or recreate the diagram as accessible HTML/CSS/SVG components.
- **Interactive version:** Each domain node should link to its domain landing page. Model runs, datasets, and research artifacts should open their own records.
- **Accessibility:** Provide descriptive text, keyboard-operable links, and a text alternative to the diagram.

## Important boundary

This diagram describes the intended architecture. It does not imply that all six scientific model engines, datasets, or validation pipelines are already implemented.

# DW-5D-MLTG-001 computational pilot

This folder contains a reproducible toy-model comparison, not a five-dimensional relativity solver and not evidence that an extra dimension exists.

## Models

- A — Decoupled reconstruction: prescribed x(s)=s-s_end/2; y responds to a softened central-looking term; w is an independent harmonic oscillator.
- B — Explicit coupling test: same setup, but w enters the effective squared radius as r_eff^2=x^2+y^2+alpha*w^2+epsilon^2. This is a phenomenological test term, not a derived law.
- C — 2D central-force control: x,y evolve dynamically under a softened Newtonian central force. w remains an independent comparison channel. Energy and angular momentum diagnostics are reported.

For A and B, x is prescribed, so usual central-force energy/angular-momentum conservation claims do not apply. For C, the implemented softened potential is V(r)=-mu/sqrt(r^2+epsilon^2), consistent with its acceleration.

## Run

Install Python 3.10+ and dependencies:

~~~
python -m pip install -r requirements.txt
python run_pilot.py --out results
~~~

Sensitivity experiment:

~~~
python run_pilot.py --epsilon 0.05 --alpha 1.0 --eps-sweep 0.01 0.02 0.05 0.1 0.2 --alpha-sweep 0 0.1 0.25 0.5 1 2 --out results
~~~

Outputs: model_A.csv, model_B.csv, model_C.csv, sensitivity.csv, comparison.png.

## Interpretation discipline

1. A tests whether an uncoupled oscillator coexists with the transverse response.
2. B tests sensitivity to one explicit w-coupling assumption.
3. C provides a dynamically evolving 2D central-force baseline.
4. Strong dependence on epsilon, step size, or solver tolerance indicates numerical fragility.
5. Agreement among these toy models is not a Schwarzschild/Kerr geodesic test.
6. Nothing here establishes P=NP, a physical fifth dimension, or a new law of gravity or light.

Record the exact command, Python/library versions, machine, parameters, outputs, and plots for every run. Compare against the original CSV only when the complete source file and generating equations are available.

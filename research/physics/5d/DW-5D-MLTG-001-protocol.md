# 5D Mass–Light–Time–Gravity Research Pilot

**Pilot ID:** DW-5D-MLTG-001  
**Research lead:** ASH · DW Labs LLC  
**Status:** Mathematical research proposal / toy-model specification — not a validated physical theory  
**Parent question:** How does light move when mass, time, and gravity are represented in an extended five-dimensional model?

## 1. The question and the boundary

Investigate whether an explicitly defined fifth coordinate can be added to a mathematically consistent model that tracks:
- mass-energy as a source term;
- light as null propagation;
- time as a spacetime coordinate and evolution parameter;
- gravity as spacetime geometry;
- an additional coordinate as a new degree of freedom.

The existence or physical meaning of the fifth coordinate is an open hypothesis. A fifth coordinate is not established merely by drawing a fifth axis or producing a visually compelling rendering.

## 2. Coordinate convention

Use coordinates:

[
X^A=(ct,x,y,z,w), qquad A=0,1,2,3,4.
]

Here (w) is the proposed extra spatial coordinate. Its units, topology, characteristic scale, and physical interpretation must be declared before a physical claim is attempted. For the first mathematical study, use a dimensionless coordinate (\chi=w/L), where (L) is an explicitly recorded scale.

The familiar four-dimensional spacetime coordinates are (x^\mu=(ct,x,y,z)).

## 3. Established framework used as a reference

A common five-dimensional geometric starting point is a Kaluza–Klein-style metric decomposition:

[
ds_5^2=g_{\mu\nu}(x,w)dx^\mu dx^\nu+
\Phi^2(x,w)\left(dw+\kappa A_\mu(x,w)dx^\mu\right)^2.
]

This is a mathematical framework, not evidence that nature contains the proposed extra dimension. (g_{\mu\nu}) is the four-dimensional metric, (\Phi) controls the extra-dimensional scale, (A_\mu) is a possible vector field, and (\kappa) is a coupling convention whose units must be specified.

A five-dimensional field-equation target can be written:

[
G_{AB}+\Lambda_5 g_{AB}=\kappa_5 T_{AB}.
]

A light ray follows a null path in the chosen metric:

[
g^{(5)}_{AB}k^A k^B=0,
]

and, for an affinely parameterized geodesic,

[
\frac{d^2X^A}{d\lambda^2}
+\Gamma^A_{BC}\frac{dX^B}{d\lambda}\frac{dX^C}{d\lambda}=0.
]

Mass-energy enters through the stress-energy tensor (T_{AB}), not as an arbitrary visual force. Time is part of the spacetime coordinates; it should not be confused with the affine parameter (\lambda).

## 4. First computational stage: controlled toy model

Do not begin by claiming to solve the full five-dimensional Einstein field equations. Begin with a declared metric ansatz and a limited, testable numerical problem.

Required inputs:
- metric components and signature;
- units and constants;
- extra-coordinate scale (L) and boundary/topology conditions;
- mass-energy distribution or source profile;
- initial light-ray position and wave-vector;
- numerical integration method, step size, and tolerances.

Required outputs:
- projected 3D ray path and coordinate-time history;
- fifth-coordinate trajectory (w(\lambda));
- null-constraint residual (g^{(5)}_{AB}k^Ak^B);
- geodesic-equation integration residual / convergence check;
- energy or symmetry invariants where the selected metric admits them;
- comparison with a four-dimensional reference case obtained by removing or suppressing dependence on (w).

The toy model must state which metric is assumed and which quantities are solved versus prescribed. A rendered path is not a solution unless the equations and numerical residuals are recorded.

## 5. Baseline and falsification tests

1. **Flat-space control:** set gravitational/source terms to zero. Recover straight null propagation under the selected signature and units.
2. **4D limit:** suppress fifth-coordinate motion and dependence. Recover the corresponding four-dimensional reference behavior.
3. **Null constraint:** monitor the null residual along every integrated ray; report drift and convergence under smaller step sizes.
4. **Coordinate sensitivity:** change coordinate scaling consistently. Physical conclusions must not depend on arbitrary units or plotting scale.
5. **Boundary sensitivity:** compare declared extra-dimension boundary choices; do not hide boundary-condition dependence.
6. **Mass-source sensitivity:** vary source parameters one at a time and compare against an established weak-field 4D benchmark.
7. **Independent reproduction:** provide equations, code, parameter files, and expected outputs so another researcher can rerun the study.

A model fails a test if it does not recover its declared control limit within pre-registered numerical tolerances. Failed runs remain in the record.

## 6. Evidence categories

Every result must be labeled:
- **Established reference:** textbook/general-relativity or experimentally established result used as a control.
- **Model assumption:** chosen metric, source, coupling, compactification, or boundary condition.
- **Numerical result:** output of the implemented solver, with convergence and residuals.
- **Hypothesis:** proposed physical interpretation not established by the computation.
- **Open question:** issue requiring theory, data, or independent review.

## 7. Visualization requirements

The visual should have linked panels:
1. 3D projection ((x,y,z)) of the light path;
2. time versus path parameter;
3. fifth coordinate (w) versus path parameter;
4. mass/source profile;
5. null-constraint and numerical residual plots.

Use color and animation only to encode recorded variables. Include a visible legend, units, coordinate convention, metric identifier, seed (if stochastic elements are used), and run ID. Avoid decorative trajectories that are not computed from the equations.

## 8. What would count as progress

A successful first milestone is not proof of a fifth physical dimension. It is a reproducible solver that:
- implements one clearly stated five-dimensional metric;
- integrates null geodesics;
- passes flat-space and 4D-limit controls;
- reports numerical error and sensitivity;
- produces a visualization tied directly to computed data.

Any claim that the fifth coordinate describes physical reality requires additional theoretical consistency, connection to observations, distinct predictions, and independent testing.

## 9. Immediate next decision

Before coding the first metric, ASH must choose whether (w) is initially treated as:
- a compact spatial coordinate (periodic boundary);
- a non-compact extra spatial coordinate;
- a bounded exploratory coordinate with explicit boundary conditions.

Do not silently choose among these: they lead to different models.


## Computational implementation

A reproducible exploratory A/B/C implementation is provided in this directory:
- `run_pilot.py` — numerical integration, CSV export, parameter sweeps, and comparison plot.
- `requirements.txt` — Python dependencies.
- `README.md` — equations, run instructions, outputs, and interpretation limits.

The implementation uses a deliberately simple softened-force toy model. Model B introduces one explicit phenomenological coupling parameter, alpha, through the effective radius. This is a testable modeling choice, not a consequence of the 5D metric written above. Model C is a separate 2D Newtonian control with dynamically evolving planar coordinates.

Default parameters are demonstration settings, not a fit to the earlier CSV. A valid comparison to that dataset still requires its complete raw file and the exact original generator. The code has been committed but has not yet been executed in a clean environment; record runtime and convergence results before treating outputs as evidence.

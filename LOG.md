## 2026-12-20 (2 hrs)
**Goal:** Finish beginning setup.

**Did:** Git and Python 3.14 already installed. Made C:\dev\chaos-lab, venv, installed packages, wrote smoke test, pushed to GitHub repo.
**Problems:** N/A.

**Decisions:** Immediately made repo public.

**Results:** Smoke test prints versions of all packages along with sine plot.

**Next:** Do the clone test and then start reading pendulum equation of motion.

## 2026-12-23 (45 min)

**Goal:** Derive simmple pendulum formulas on paper.

**Did:** Drew FBD, derived equation of motion from torque = I x angular acceleration, derived total energy.

**Results:** 
See docs/phase1_derivations.pdf
- Equation of motion: d²θ/dt² = -(g/L) sinθ
- Small-angle period: T₀ = 2π(sqrt(L/g))
- Total energy: E = (1/2)mL²ω² + mgL(1 - cosθ)


**Assumptions:** Point mass, massless rigid rod, no friction or drag, motion in one plane.

**Decisions:** Set PE = 0 at the lowest point so E = 0 when the pendulum is hanging at rest.

**Next:** Run the first solve_ivp example in the docs and then write rhs in src/chaoslab/pendulum.py.


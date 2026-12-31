# rally-jump-aero

Open-source aerodynamic analysis and pitch stability simulation toolkit for high-speed rally jumps.

## Overview
In rally racing, cars frequently leave the ground over crests at high speed. Once airborne, the vehicle loses mechanical grip and relies entirely on its aerodynamic balance and inertia to control pitch attitude. Excessive nose-up or nose-down rotation can lead to unstable landings, delayed traction recovery, or loss of control.

This project investigates how different aerodynamic configurations affect flight dynamics, pitch stability, and touchdown behavior during high-speed rally jumps.

## Research Objectives
- Model the longitudinal flight dynamics and pitching moment of a rally car during airborne phases.
- Compare the effect of key aerodynamic elements:
  - **Rear wing** (angle of attack, downforce generation, and pitch-stabilizing moment)
  - **Underbody diffuser** (ground-effect sensitivity and center-of-pressure shift during takeoff)
  - **Front splitter & aero balance** (nose pitch control at high speed)
- Identify aerodynamic configurations that minimize excessive pitch rotation and allow faster grip recovery upon landing.

## Project Roadmap
- [ ] **Phase 1: Literature Review & Baseline Model** – Define vehicle parameters, inertial properties, and simplified 2D longitudinal equations of motion.
- [ ] **Phase 2: Numerical Simulation Scripts** – Implement flight and pitch stability simulations to compare aero configurations across jump speeds and ramp angles.
- [ ] **Phase 3: Parametric Analysis** – Evaluate sensitivity to center of pressure (CoP) location, drag/downforce ratio, and takeoff pitch rate.
- [ ] **Phase 4: Documentation & Results** – Publish reproducible scripts, plots, and a technical summary report.

## Contributing
This project is open-source and licensed under the MIT License. Suggestions, issues, and pull requests from motorsport engineering enthusiasts and students are welcome.

## License
Distributed under the MIT License. See `LICENSE` for more information.


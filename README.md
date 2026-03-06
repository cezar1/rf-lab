# RF Lab: Learn RF & Electromagnetism the Hard (Real) Way

A hands-on curriculum for mastering RF technology and electromagnetism through implementation, visualization, and exploration. Each chapter teaches one concept by building it from scratch, plotting the physics, and breaking it to understand it.

**Philosophy:** Code -> Plot -> Break -> Learn. No theory without implementation.

---

## Curriculum Map

### 01. Electric Fields & Coulomb's Law
**Learn:** Coulomb's law, electric field vectors, superposition, Gauss's law
- Coulomb's law: force vs distance (1/r^2 falloff)
- Vector field plots of point charges (quiver plots)
- Dipole and quadrupole field geometry (streamplots + equipotentials)
- Numerical verification of Gauss's law (flux through surfaces)
- Ablation: what if force was 1/r or 1/r^3 instead of 1/r^2?

**Key Insights:**
- Electric field is a vector field: direction AND magnitude everywhere in space
- Superposition: fields from multiple charges simply add up
- 1/r^2 is special -- Gauss's law only works because of this power law in 3D
- Field geometry reveals the physics (dipole vs quadrupole patterns)

---

### 02. Magnetic Fields & Ampere's Law
**Learn:** Biot-Savart law, Ampere's law, solenoids, Helmholtz coils
- B-field of a long wire: B = mu_0 * I / (2*pi*r)
- Numerical verification of Ampere's law (line integral = mu_0 * I)
- Current loop field: on-axis formula + 2D streamplot
- Solenoid: field builds up from stacking loops (uniform inside!)
- Helmholtz coils: geometry for maximum field uniformity
- Thick wire: B grows linearly inside, falls as 1/r outside

**Key Insights:**
- Magnetic fields curl around currents (right-hand rule)
- Ampere's law: circulation of B = mu_0 * enclosed current
- Solenoid creates uniform field -- foundation of inductors and electromagnets
- Helmholtz separation (d = R) gives the flattest field region
- Geometry determines field uniformity

---

### 03. Faraday's Law & Electromagnetic Induction
**Learn:** Magnetic flux, Faraday's law, Lenz's law, inductance, energy storage
- Flux = B * A * cos(theta) -- visualized in 3D
- EMF = -d(flux)/dt with 90-degree phase shift visualization
- AC generator: rotating loop produces sinusoidal EMF
- Lenz's law: nature opposes change (induced current direction)
- Mutual inductance: coupled coils with variable coupling
- Self-inductance: L vs N (quadratic), RL circuit transients
- Energy stored in magnetic fields: U = (1/2) * L * I^2

**Key Insights:**
- Changing magnetic flux induces electric field (EMF)
- The 90-degree phase shift between flux and EMF is fundamental
- AC generators are literally Faraday's law in action
- Inductance is the magnetic analog of capacitance
- Lenz's law is conservation of energy in disguise

---

### 04. Maxwell's Equations -- The Complete Picture
**Learn:** All four Maxwell's equations, displacement current, wave equation, FDTD simulation
- Gauss's law (E): divergence visualization with point charge
- Gauss's law (B): no magnetic monopoles (div B = 0 everywhere)
- Faraday's law: curl of E from time-varying B
- Ampere-Maxwell: displacement current in charging capacitor
- 1D FDTD wave simulation: watch an EM pulse propagate at speed c
- Symmetry: E and B feed each other

**Key Insights:**
- Maxwell's displacement current unified electromagnetism
- EM waves emerge naturally from the four equations
- Speed of light = 1/sqrt(mu_0 * epsilon_0) -- emerges from electric and magnetic constants
- These 4 equations describe ALL of classical electromagnetism
- FDTD is how we simulate RF systems computationally

---

### 05. Electromagnetic Waves
**Learn:** Wave anatomy, EM spectrum, polarization, superposition, energy flow, skin depth
- 3D visualization of perpendicular E and B fields
- Full EM spectrum with labeled RF bands (AM, FM, WiFi, 5G)
- Polarization: linear, circular, elliptical (E-field tip trajectories)
- Interference: constructive, destructive, standing waves
- Poynting vector and inverse square law
- Skin depth: why submarines use VLF radio

**Key Insights:**
- E and B are perpendicular to each other and to propagation direction
- Higher frequency = shorter wavelength = different propagation behavior
- Polarization matters for antenna alignment and signal reception
- Standing waves form from counter-propagating waves (nodes + antinodes)
- Skin depth decreases with frequency -- EM waves don't penetrate conductors at high freq

---

### 06. Wave Propagation & Transmission Lines
**Learn:** Characteristic impedance, reflections, SWR, Smith chart, impedance matching
- Transmission line Z0 = sqrt(L/C), coaxial cable design
- FDTD pulse propagation on a transmission line
- Reflection coefficient: Gamma = (Z_L - Z0) / (Z_L + Z0)
- Standing wave patterns for matched, open, short, partial mismatch
- Smith Chart drawn from scratch (constant-r circles + constant-x arcs)
- Quarter-wave transformer impedance matching
- Cable loss vs frequency and distance

**Key Insights:**
- Impedance mismatch causes reflections -- wasted power and potential damage
- SWR < 2 is the practical target for RF systems
- The Smith Chart is the most powerful tool in RF engineering
- Quarter-wave matching is elegant but narrowband
- Cable loss increases with sqrt(frequency) -- limits high-frequency cable runs

---

### 07. Antenna Fundamentals
**Learn:** Radiation patterns, dipole antennas, phased arrays, dish geometry, link budgets
- Half-wave dipole radiation pattern (polar plots, dB scale)
- Antenna parameters: directivity, gain, beamwidth
- Array factor: beam narrows with more elements
- Phased array beam steering via progressive phase shift
- Parabolic dish geometry with ray tracing
- Friis transmission equation and WiFi link budget
- Ablation: antenna efficiency vs size/wavelength ratio

**Key Insights:**
- Antennas are impedance transformers: guided waves to free-space waves
- More elements = narrower beam = higher gain
- Phased arrays steer beams electronically (no moving parts)
- Dish gain scales as (D/lambda)^2 -- bigger dish or higher frequency = more gain
- Friis equation: received power drops as 1/R^2 (free-space path loss)
- Antenna size must be comparable to wavelength for efficiency

---

## Quick Start

### Install Dependencies
```bash
pip install numpy matplotlib scipy ipykernel
```

### Run Any Chapter
```bash
cd chapters/01_electric_fields
jupyter notebook demo.ipynb

cd ../04_maxwells_equations
jupyter notebook demo.ipynb
```

### Project Structure
Each chapter has:
- `demo.ipynb`: Complete notebook with theory, code, visualizations, and ablations

---

## Learning Path

**Foundations (Start Here)**
1. 01_electric_fields -- Coulomb's law, field geometry, Gauss's law
2. 02_magnetic_fields_ampere -- Ampere's law, solenoids, Helmholtz coils
3. 03_faraday_induction -- Changing fields create EMF, inductance

**The Unification**
4. 04_maxwells_equations -- All four equations, displacement current, wave equation

**Waves & Propagation**
5. 05_electromagnetic_waves -- Wave properties, spectrum, polarization, skin depth
6. 06_wave_propagation -- Transmission lines, reflections, Smith chart, matching

**RF Systems**
7. 07_antenna_fundamentals -- Radiation patterns, arrays, link budgets

---

## Philosophy

> "Don't get stuck in theory. Code the equations, plot the fields, break the assumptions. Your future self will thank you."

Each chapter:
1. **Code**: Implement the physics from scratch (numpy + matplotlib)
2. **Plot**: Visualize fields, waves, and patterns
3. **Break**: Change assumptions and see what happens
4. **Learn**: Extract the key insight

---

## Key Insights by Domain

### Electrostatics
- Electric field is a vector field with geometry that reveals physics
- 1/r^2 is the natural law in 3D (tied to surface area of sphere)
- Superposition makes complex charge distributions tractable
- Gauss's law connects field geometry to enclosed charge

### Magnetostatics
- Magnetic fields curl (never diverge) -- no magnetic monopoles
- Ampere's law: magnetic circulation = enclosed current
- Geometry (solenoid, Helmholtz) controls field uniformity
- Inductance stores energy in magnetic fields

### Electrodynamics
- Changing B creates E (Faraday), changing E creates B (Maxwell)
- This mutual coupling IS electromagnetic waves
- Speed of light falls out of the constants: c = 1/sqrt(mu_0 * epsilon_0)
- FDTD simulation brings Maxwell's equations to life

### RF Engineering
- Impedance matching prevents reflections (SWR = 1 is perfect)
- Smith Chart maps complex impedance to reflection coefficient
- Antenna gain comes from focusing, not creating energy
- Link budget: know your path loss, antenna gains, and receiver sensitivity

---

## References

- Griffiths, *Introduction to Electrodynamics* (4th ed.)
- Pozar, *Microwave Engineering* (4th ed.)
- Balanis, *Antenna Theory* (4th ed.)
- Hayt & Buck, *Engineering Electromagnetics* (9th ed.)
- Sadiku, *Elements of Electromagnetics* (7th ed.)
- Ulaby, *Fundamentals of Applied Electromagnetics* (8th ed.)

---

## License

MIT

---

**Remember:** The best way to understand RF is to simulate it. Start coding.

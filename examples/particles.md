# Particle & Procedural Animation

[Study index](README.md) · [Skill](../SKILL.md) · [Particle & Procedural Animation](../references/techniques/particles.md)

Each row pairs 2 seconds of motion with four samples. Open the strip to inspect the timestamps.

## Particle Systems

Map normalized particle age to radius. Spread births over a cycle so the population stays constant.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **311** · Peak radius 3 | [![Particle Systems motion, Peak radius 3](../assets/studies/311-particle-systems-1.gif)](../assets/studies/311-particle-systems-1.gif) | [![Particle Systems at four sample times, Peak radius 3](../assets/studies/311-particle-systems-1.png)](../assets/studies/311-particle-systems-1.png) |
| **312** · Peak radius 4 | [![Particle Systems motion, Peak radius 4](../assets/studies/312-particle-systems-2.gif)](../assets/studies/312-particle-systems-2.gif) | [![Particle Systems at four sample times, Peak radius 4](../assets/studies/312-particle-systems-2.png)](../assets/studies/312-particle-systems-2.png) |
| **313** · Peak radius 5 | [![Particle Systems motion, Peak radius 5](../assets/studies/313-particle-systems-3.gif)](../assets/studies/313-particle-systems-3.gif) | [![Particle Systems at four sample times, Peak radius 5](../assets/studies/313-particle-systems-3.png)](../assets/studies/313-particle-systems-3.png) |
| **314** · Peak radius 6 | [![Particle Systems motion, Peak radius 6](../assets/studies/314-particle-systems-4.gif)](../assets/studies/314-particle-systems-4.gif) | [![Particle Systems at four sample times, Peak radius 6](../assets/studies/314-particle-systems-4.png)](../assets/studies/314-particle-systems-4.png) |
| **315** · Peak radius 7 | [![Particle Systems motion, Peak radius 7](../assets/studies/315-particle-systems-5.gif)](../assets/studies/315-particle-systems-5.gif) | [![Particle Systems at four sample times, Peak radius 7](../assets/studies/315-particle-systems-5.png)](../assets/studies/315-particle-systems-5.png) |

## Particle Emitters

Sample directions inside a cone. Keep speed and lifetime fixed to isolate the emission angle.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **316** · Cone 0.71 rad | [![Particle Emitters motion, Cone 0.71 rad](../assets/studies/316-particle-emitters-1.gif)](../assets/studies/316-particle-emitters-1.gif) | [![Particle Emitters at four sample times, Cone 0.71 rad](../assets/studies/316-particle-emitters-1.png)](../assets/studies/316-particle-emitters-1.png) |
| **317** · Cone 1.10 rad | [![Particle Emitters motion, Cone 1.10 rad](../assets/studies/317-particle-emitters-2.gif)](../assets/studies/317-particle-emitters-2.gif) | [![Particle Emitters at four sample times, Cone 1.10 rad](../assets/studies/317-particle-emitters-2.png)](../assets/studies/317-particle-emitters-2.png) |
| **318** · Cone 1.49 rad | [![Particle Emitters motion, Cone 1.49 rad](../assets/studies/318-particle-emitters-3.gif)](../assets/studies/318-particle-emitters-3.gif) | [![Particle Emitters at four sample times, Cone 1.49 rad](../assets/studies/318-particle-emitters-3.png)](../assets/studies/318-particle-emitters-3.png) |
| **319** · Cone 1.88 rad | [![Particle Emitters motion, Cone 1.88 rad](../assets/studies/319-particle-emitters-4.gif)](../assets/studies/319-particle-emitters-4.gif) | [![Particle Emitters at four sample times, Cone 1.88 rad](../assets/studies/319-particle-emitters-4.png)](../assets/studies/319-particle-emitters-4.png) |
| **320** · Cone 2.27 rad | [![Particle Emitters motion, Cone 2.27 rad](../assets/studies/320-particle-emitters-5.gif)](../assets/studies/320-particle-emitters-5.gif) | [![Particle Emitters at four sample times, Cone 2.27 rad](../assets/studies/320-particle-emitters-5.png)](../assets/studies/320-particle-emitters-5.png) |

## Particle Trails

Sample earlier positions of each emitter. Reduce trail radius with age and keep the current position bright.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **321** · 1 vertical cycles | [![Particle Trails motion, 1 vertical cycles](../assets/studies/321-particle-trails-1.gif)](../assets/studies/321-particle-trails-1.gif) | [![Particle Trails at four sample times, 1 vertical cycles](../assets/studies/321-particle-trails-1.png)](../assets/studies/321-particle-trails-1.png) |
| **322** · 2 vertical cycles | [![Particle Trails motion, 2 vertical cycles](../assets/studies/322-particle-trails-2.gif)](../assets/studies/322-particle-trails-2.gif) | [![Particle Trails at four sample times, 2 vertical cycles](../assets/studies/322-particle-trails-2.png)](../assets/studies/322-particle-trails-2.png) |
| **323** · 3 vertical cycles | [![Particle Trails motion, 3 vertical cycles](../assets/studies/323-particle-trails-3.gif)](../assets/studies/323-particle-trails-3.gif) | [![Particle Trails at four sample times, 3 vertical cycles](../assets/studies/323-particle-trails-3.png)](../assets/studies/323-particle-trails-3.png) |
| **324** · 4 vertical cycles | [![Particle Trails motion, 4 vertical cycles](../assets/studies/324-particle-trails-4.gif)](../assets/studies/324-particle-trails-4.gif) | [![Particle Trails at four sample times, 4 vertical cycles](../assets/studies/324-particle-trails-4.png)](../assets/studies/324-particle-trails-4.png) |
| **325** · 5 vertical cycles | [![Particle Trails motion, 5 vertical cycles](../assets/studies/325-particle-trails-5.gif)](../assets/studies/325-particle-trails-5.gif) | [![Particle Trails at four sample times, 5 vertical cycles](../assets/studies/325-particle-trails-5.png)](../assets/studies/325-particle-trails-5.png) |

## Physics-Based Animation

Integrate constant gravity between contacts. Each rebound reaches the previous height times restitution squared.

Between impacts evaluate h(t) = h₀ + v₀t − gt²/2. At contact, reverse the normal velocity and multiply its magnitude by the coefficient of restitution.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **326** · Restitution 0.35 | [![Physics-Based Animation motion, Restitution 0.35](../assets/studies/326-physics-based-animation-1.gif)](../assets/studies/326-physics-based-animation-1.gif) | [![Physics-Based Animation at four sample times, Restitution 0.35](../assets/studies/326-physics-based-animation-1.png)](../assets/studies/326-physics-based-animation-1.png) |
| **327** · Restitution 0.46 | [![Physics-Based Animation motion, Restitution 0.46](../assets/studies/327-physics-based-animation-2.gif)](../assets/studies/327-physics-based-animation-2.gif) | [![Physics-Based Animation at four sample times, Restitution 0.46](../assets/studies/327-physics-based-animation-2.png)](../assets/studies/327-physics-based-animation-2.png) |
| **328** · Restitution 0.57 | [![Physics-Based Animation motion, Restitution 0.57](../assets/studies/328-physics-based-animation-3.gif)](../assets/studies/328-physics-based-animation-3.gif) | [![Physics-Based Animation at four sample times, Restitution 0.57](../assets/studies/328-physics-based-animation-3.png)](../assets/studies/328-physics-based-animation-3.png) |
| **329** · Restitution 0.68 | [![Physics-Based Animation motion, Restitution 0.68](../assets/studies/329-physics-based-animation-4.gif)](../assets/studies/329-physics-based-animation-4.gif) | [![Physics-Based Animation at four sample times, Restitution 0.68](../assets/studies/329-physics-based-animation-4.png)](../assets/studies/329-physics-based-animation-4.png) |
| **330** · Restitution 0.79 | [![Physics-Based Animation motion, Restitution 0.79](../assets/studies/330-physics-based-animation-5.gif)](../assets/studies/330-physics-based-animation-5.gif) | [![Physics-Based Animation at four sample times, Restitution 0.79](../assets/studies/330-physics-based-animation-5.png)](../assets/studies/330-physics-based-animation-5.png) |

## Procedural Motion

Evaluate displacement from position and absolute phase. Check that the right edge continues the same wave.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **331** · 1 cycles across | [![Procedural Motion motion, 1 cycles across](../assets/studies/331-procedural-motion-1.gif)](../assets/studies/331-procedural-motion-1.gif) | [![Procedural Motion at four sample times, 1 cycles across](../assets/studies/331-procedural-motion-1.png)](../assets/studies/331-procedural-motion-1.png) |
| **332** · 2 cycles across | [![Procedural Motion motion, 2 cycles across](../assets/studies/332-procedural-motion-2.gif)](../assets/studies/332-procedural-motion-2.gif) | [![Procedural Motion at four sample times, 2 cycles across](../assets/studies/332-procedural-motion-2.png)](../assets/studies/332-procedural-motion-2.png) |
| **333** · 3 cycles across | [![Procedural Motion motion, 3 cycles across](../assets/studies/333-procedural-motion-3.gif)](../assets/studies/333-procedural-motion-3.gif) | [![Procedural Motion at four sample times, 3 cycles across](../assets/studies/333-procedural-motion-3.png)](../assets/studies/333-procedural-motion-3.png) |
| **334** · 4 cycles across | [![Procedural Motion motion, 4 cycles across](../assets/studies/334-procedural-motion-4.gif)](../assets/studies/334-procedural-motion-4.gif) | [![Procedural Motion at four sample times, 4 cycles across](../assets/studies/334-procedural-motion-4.png)](../assets/studies/334-procedural-motion-4.png) |
| **335** · 5 cycles across | [![Procedural Motion motion, 5 cycles across](../assets/studies/335-procedural-motion-5.gif)](../assets/studies/335-procedural-motion-5.gif) | [![Procedural Motion at four sample times, 5 cycles across](../assets/studies/335-procedural-motion-5.png)](../assets/studies/335-procedural-motion-5.png) |

## Randomized Motion

Reuse the same random sample per particle. Vary the delay range while keeping the final positions fixed.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **336** · Delay cap 10% | [![Randomized Motion motion, Delay cap 10%](../assets/studies/336-randomized-motion-1.gif)](../assets/studies/336-randomized-motion-1.gif) | [![Randomized Motion at four sample times, Delay cap 10%](../assets/studies/336-randomized-motion-1.png)](../assets/studies/336-randomized-motion-1.png) |
| **337** · Delay cap 24% | [![Randomized Motion motion, Delay cap 24%](../assets/studies/337-randomized-motion-2.gif)](../assets/studies/337-randomized-motion-2.gif) | [![Randomized Motion at four sample times, Delay cap 24%](../assets/studies/337-randomized-motion-2.png)](../assets/studies/337-randomized-motion-2.png) |
| **338** · Delay cap 38% | [![Randomized Motion motion, Delay cap 38%](../assets/studies/338-randomized-motion-3.gif)](../assets/studies/338-randomized-motion-3.gif) | [![Randomized Motion at four sample times, Delay cap 38%](../assets/studies/338-randomized-motion-3.png)](../assets/studies/338-randomized-motion-3.png) |
| **339** · Delay cap 52% | [![Randomized Motion motion, Delay cap 52%](../assets/studies/339-randomized-motion-4.gif)](../assets/studies/339-randomized-motion-4.gif) | [![Randomized Motion at four sample times, Delay cap 52%](../assets/studies/339-randomized-motion-4.png)](../assets/studies/339-randomized-motion-4.png) |
| **340** · Delay cap 66% | [![Randomized Motion motion, Delay cap 66%](../assets/studies/340-randomized-motion-5.gif)](../assets/studies/340-randomized-motion-5.gif) | [![Randomized Motion at four sample times, Delay cap 66%](../assets/studies/340-randomized-motion-5.png)](../assets/studies/340-randomized-motion-5.png) |

## Noise-Based Animation

Combine phase-shifted harmonics at decreasing amplitudes. Inspect small ripples without changing the fundamental.

The preview uses a periodic Fourier sum. A seeded gradient-noise field is an alternative when strict periodicity is unnecessary.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **341** · 3 harmonics | [![Noise-Based Animation motion, 3 harmonics](../assets/studies/341-noise-based-animation-1.gif)](../assets/studies/341-noise-based-animation-1.gif) | [![Noise-Based Animation at four sample times, 3 harmonics](../assets/studies/341-noise-based-animation-1.png)](../assets/studies/341-noise-based-animation-1.png) |
| **342** · 4 harmonics | [![Noise-Based Animation motion, 4 harmonics](../assets/studies/342-noise-based-animation-2.gif)](../assets/studies/342-noise-based-animation-2.gif) | [![Noise-Based Animation at four sample times, 4 harmonics](../assets/studies/342-noise-based-animation-2.png)](../assets/studies/342-noise-based-animation-2.png) |
| **343** · 5 harmonics | [![Noise-Based Animation motion, 5 harmonics](../assets/studies/343-noise-based-animation-3.gif)](../assets/studies/343-noise-based-animation-3.gif) | [![Noise-Based Animation at four sample times, 5 harmonics](../assets/studies/343-noise-based-animation-3.png)](../assets/studies/343-noise-based-animation-3.png) |
| **344** · 6 harmonics | [![Noise-Based Animation motion, 6 harmonics](../assets/studies/344-noise-based-animation-4.gif)](../assets/studies/344-noise-based-animation-4.gif) | [![Noise-Based Animation at four sample times, 6 harmonics](../assets/studies/344-noise-based-animation-4.png)](../assets/studies/344-noise-based-animation-4.png) |
| **345** · 7 harmonics | [![Noise-Based Animation motion, 7 harmonics](../assets/studies/345-noise-based-animation-5.gif)](../assets/studies/345-noise-based-animation-5.gif) | [![Noise-Based Animation at four sample times, 7 harmonics](../assets/studies/345-noise-based-animation-5.png)](../assets/studies/345-noise-based-animation-5.png) |

## Fluid Simulation

Advect tracers in a prescribed horizontal shear field. Compare the bent guide lines with the particles at each height.

The example solves tracer transport in a prescribed shear field. A full fluid solver must also update velocity, apply boundaries and handle pressure.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **346** · 1 shear bands | [![Fluid Simulation motion, 1 shear bands](../assets/studies/346-fluid-simulation-1.gif)](../assets/studies/346-fluid-simulation-1.gif) | [![Fluid Simulation at four sample times, 1 shear bands](../assets/studies/346-fluid-simulation-1.png)](../assets/studies/346-fluid-simulation-1.png) |
| **347** · 2 shear bands | [![Fluid Simulation motion, 2 shear bands](../assets/studies/347-fluid-simulation-2.gif)](../assets/studies/347-fluid-simulation-2.gif) | [![Fluid Simulation at four sample times, 2 shear bands](../assets/studies/347-fluid-simulation-2.png)](../assets/studies/347-fluid-simulation-2.png) |
| **348** · 3 shear bands | [![Fluid Simulation motion, 3 shear bands](../assets/studies/348-fluid-simulation-3.gif)](../assets/studies/348-fluid-simulation-3.gif) | [![Fluid Simulation at four sample times, 3 shear bands](../assets/studies/348-fluid-simulation-3.png)](../assets/studies/348-fluid-simulation-3.png) |
| **349** · 4 shear bands | [![Fluid Simulation motion, 4 shear bands](../assets/studies/349-fluid-simulation-4.gif)](../assets/studies/349-fluid-simulation-4.gif) | [![Fluid Simulation at four sample times, 4 shear bands](../assets/studies/349-fluid-simulation-4.png)](../assets/studies/349-fluid-simulation-4.png) |
| **350** · 5 shear bands | [![Fluid Simulation motion, 5 shear bands](../assets/studies/350-fluid-simulation-5.gif)](../assets/studies/350-fluid-simulation-5.gif) | [![Fluid Simulation at four sample times, 5 shear bands](../assets/studies/350-fluid-simulation-5.png)](../assets/studies/350-fluid-simulation-5.png) |

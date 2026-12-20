# 4.7 Particle & Procedural Animation

[Common Motion Animations](../../SKILL.md) · [Visual studies](../../examples/particles.md)

Design emitters, trails, secondary particles or procedural variation.

**Check the result** · Replay the same frame with the same seed. Check birth rate, lifetime and the number of live particles at peak density.

- [4.7.1 Particle Systems](#471-particle-systems)
- [4.7.2 Particle Emitters](#472-particle-emitters)
- [4.7.3 Particle Trails](#473-particle-trails)
- [4.7.4 Physics-Based Animation](#474-physics-based-animation)
- [4.7.5 Procedural Motion](#475-procedural-motion)
- [4.7.6 Randomized Motion](#476-randomized-motion)
- [4.7.7 Noise-Based Animation](#477-noise-based-animation)
- [4.7.8 Fluid Simulation](#478-fluid-simulation)

<details>
<summary>Original references · Particle & Procedural Animation</summary>

![Original Particle & Procedural Animation · PPA1.gif](../../assets/movement-techniques/PPA1.gif)

</details>

Replaces manual frame-by-frame animation with systems based on mathematical rules, algorithms, and physical simulations to generate complex and organic phenomena.

## 4.7.1 Particle Systems

A system that manages many individual elements, such as sprites, points, or meshes, through a lifecycle that can include emission, motion, appearance changes, collisions, and death. Particle count depends on the design and performance budget; a system need not contain thousands.

**Study check** · Map normalized particle age to radius. Spread births over a cycle so the population stays constant.

[Motion preview](../../assets/studies/311-particle-systems-1.gif) · [Annotated frames](../../assets/studies/311-particle-systems-1.png) · [Five studies](../../examples/particles.md#particle-systems)

## 4.7.2 Particle Emitters

Geometric sources, such as points, boxes, spheres, or custom layers, responsible for generating and projecting particles into space through defined parameters, including birth rate, initial velocity, and emission angle.

**Study check** · Sample directions inside a cone. Keep speed and lifetime fixed to isolate the emission angle.

[Motion preview](../../assets/studies/316-particle-emitters-1.gif) · [Annotated frames](../../assets/studies/316-particle-emitters-1.png) · [Five studies](../../examples/particles.md#particle-emitters)

## 4.7.3 Particle Trails

Continuously generates linear or volumetric trails left by the movement of primary emitting particles, creating light ribbons, dense smoke, or aerodynamic trajectories.

**Study check** · Sample earlier positions of each emitter. Reduce trail radius with age and keep the current position bright.

[Motion preview](../../assets/studies/321-particle-trails-1.gif) · [Annotated frames](../../assets/studies/321-particle-trails-1.png) · [Five studies](../../examples/particles.md#particle-trails)

## 4.7.4 Physics-Based Animation

A dynamic simulation governed by the laws of classical mechanics, including gravity, rigid-body collisions, friction, mass, and elasticity. Movement results from the interaction of forces rather than manually defined keyframes.

**Study check** · Integrate constant gravity between contacts. Each rebound reaches the previous height times restitution squared.

[Motion preview](../../assets/studies/326-physics-based-animation-1.gif) · [Annotated frames](../../assets/studies/326-physics-based-animation-1.png) · [Five studies](../../examples/particles.md#physics-based-animation)

## 4.7.5 Procedural Motion

Animation governed entirely by mathematical expressions, algorithms, or logical nodes, such as sine waves or proportional constraints, allowing global adjustments without individually reanimating keyframes.

**Study check** · Evaluate displacement from position and absolute phase. Check that the right edge continues the same wave.

[Motion preview](../../assets/studies/331-procedural-motion-1.gif) · [Annotated frames](../../assets/studies/331-procedural-motion-1.png) · [Five studies](../../examples/particles.md#procedural-motion)

## 4.7.6 Randomized Motion

Introduces controlled pseudorandom variables (*seed*) into parameters such as scale, position, or start time, allowing groups of identical elements to exhibit natural rather than mechanical behavior.

**Study check** · Reuse the same random sample per particle. Vary the delay range while keeping the final positions fixed.

[Motion preview](../../assets/studies/336-randomized-motion-1.gif) · [Annotated frames](../../assets/studies/336-randomized-motion-1.png) · [Five studies](../../examples/particles.md#randomized-motion)

## 4.7.7 Noise-Based Animation

Uses coherent noise algorithms, such as Perlin Noise or Simplex Noise, to generate smooth, continuous, and organic variations in movement, atmospheric turbulence, or surface deformation.

**Study check** · Combine phase-shifted harmonics at decreasing amplitudes. Inspect small ripples without changing the fundamental.

[Motion preview](../../assets/studies/341-noise-based-animation-1.gif) · [Annotated frames](../../assets/studies/341-noise-based-animation-1.png) · [Five studies](../../examples/particles.md#noise-based-animation)

## 4.7.8 Fluid Simulation

Uses advanced computational fluid dynamics (CFD) calculations to simulate the realistic physical behavior of liquids, smoke, fire, and gases interacting with obstacles and force fields.

**Study check** · Advect tracers in a prescribed horizontal shear field. Compare the bent guide lines with the particles at each height.

[Motion preview](../../assets/studies/346-fluid-simulation-1.gif) · [Annotated frames](../../assets/studies/346-fluid-simulation-1.png) · [Five studies](../../examples/particles.md#fluid-simulation)

---

**Related modules** · [Frame Timing & Periodic Sampling](../implementation/timebase.md) · [Looping & Repeating Techniques](looping.md)

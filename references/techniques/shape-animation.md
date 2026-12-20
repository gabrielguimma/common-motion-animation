# 4.3 Shape & Graphic Animation

[Common Motion Animations](../../SKILL.md) · [Visual studies](../../examples/shapes.md)

Morph a contour, trace a path or build a repeated vector pattern.

**Check the result** · Inspect the halfway contour for inverted winding, crossing segments or collapsed counters. Compare the pen speed on straight and curved sections.

- [4.3.1 Shape Morphing](#431-shape-morphing)
- [4.3.2 Path Morphing](#432-path-morphing)
- [4.3.3 Stroke Animation](#433-stroke-animation)
- [4.3.4 Trim Paths](#434-trim-paths)
- [4.3.5 Shape Deformation](#435-shape-deformation)
- [4.3.6 Liquid Motion](#436-liquid-motion)
- [4.3.7 Line Drawing Animation](#437-line-drawing-animation)
- [4.3.8 Repeater Animation](#438-repeater-animation)

<details>
<summary>Original references · Shape & Graphic Animation</summary>

![Original Shape & Graphic Animation · SGA1.gif](../../assets/movement-techniques/SGA1.gif)

</details>

Encompasses the mathematical and vector-based manipulation of geometric primitives and illustrations, forming a core part of motion design for video, title sequences, explainers, and branded graphics.

## 4.3.1 Shape Morphing

A continuous transition between two distinct geometric shapes, such as transforming a circle into a square, calculated through the interpolation of their parametric properties or vector control points.

**Study check** · Interpolate radii at matching angles. Keep winding consistent and inspect the final corners for unwanted rounding.

[Motion preview](../../assets/studies/136-shape-morphing-1.gif) · [Annotated frames](../../assets/studies/136-shape-morphing-1.png) · [Five studies](../../examples/shapes.md#shape-morphing)

## 4.3.2 Path Morphing

Directly modifies the vertex coordinates and tangents of Bézier curves within an open or closed path over time, allowing complex organic and asymmetrical transformations.

**Study check** · Interpolate corresponding samples along an open path. The orange dots track positions along the changing contour.

[Motion preview](../../assets/studies/141-path-morphing-1.gif) · [Annotated frames](../../assets/studies/141-path-morphing-1.png) · [Five studies](../../examples/shapes.md#path-morphing)

## 4.3.3 Stroke Animation

Animates the visual properties of a vector outline, including stroke width, line cap style, dashes, and offset, without modifying the underlying path geometry.

**Study check** · Rotate the dash phase while increasing width inward. Check the inner radius at the thickest frame.

[Motion preview](../../assets/studies/146-stroke-animation-1.gif) · [Annotated frames](../../assets/studies/146-stroke-animation-1.png) · [Five studies](../../examples/shapes.md#stroke-animation)

## 4.3.4 Trim Paths

Parametrically controls the starting (*Start*) and ending (*End*) points of a vector path's rendered stroke, allowing lines to grow, retract, or trace complex circuits with mathematical precision.

**Study check** · Advance the visible endpoint along the sampled path. Reparameterize by arc length when the drawing speed must be uniform.

[Motion preview](../../assets/studies/151-trim-paths-1.gif) · [Annotated frames](../../assets/studies/151-trim-paths-1.png) · [Five studies](../../examples/shapes.md#trim-paths)

## 4.3.5 Shape Deformation

Applies mathematical modifiers — such as twisting (*twist*), waving (*wave*), zigzag patterns, or mesh distortion — to vector layers to simulate elasticity, impact, or non-rigid physical behavior.

**Study check** · Apply the same vertical offset to both edges of the band. Measure amplitude against the upper and lower crop margins.

[Motion preview](../../assets/studies/156-shape-deformation-1.gif) · [Annotated frames](../../assets/studies/156-shape-deformation-1.png) · [Five studies](../../examples/shapes.md#shape-deformation)

## 4.3.6 Liquid Motion

An animation style, created through frame-by-frame or vector-based techniques, characterized by fluid shapes, merging and separating droplets (the *metaball* effect), and exaggerated arcs, simulating the surface tension and viscosity of liquids.

**Study check** · Threshold the sum of radial fields. The outline joins before the centers coincide and separates on the return pass.

[Motion preview](../../assets/studies/161-liquid-motion-1.gif) · [Annotated frames](../../assets/studies/161-liquid-motion-1.png) · [Five studies](../../examples/shapes.md#liquid-motion)

## 4.3.7 Line Drawing Animation

A technique that emulates the manual act of drawing or handwriting in real time, combining sequential Trim Paths with smooth acceleration curves to reveal complex line-based illustrations.

**Study check** · Reveal samples in stroke order. At each reversal the orange pen must stay on the visible endpoint.

[Motion preview](../../assets/studies/166-line-drawing-animation-1.gif) · [Annotated frames](../../assets/studies/166-line-drawing-animation-1.png) · [Five studies](../../examples/shapes.md#line-drawing-animation)

## 4.3.8 Repeater Animation

Procedurally generates multiple copies of the same vector shape from a single node, allowing synchronized radial displacement, cascading scaling, and kaleidoscopic rotations.

**Study check** · Divide a turn by the copy count. Apply a shared phase after the per-copy angular offset.

[Motion preview](../../assets/studies/171-repeater-animation-1.gif) · [Annotated frames](../../assets/studies/171-repeater-animation-1.png) · [Five studies](../../examples/shapes.md#repeater-animation)

---

**Related modules** · [Curve Evaluation & Interpolation](../implementation/interpolation.md) · [Looping & Repeating Techniques](looping.md)

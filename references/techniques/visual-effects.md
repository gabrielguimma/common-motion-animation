# 4.9 Visual Effects & Compositing

[Common Motion Animations](../../SKILL.md) · [Visual studies](../../examples/effects.md)

Add optical treatments, keying or displacement to a finished motion pass.

**Check the result** · Compare the untreated and processed frames at full size. Inspect high-contrast edges and the darkest transparent pixels.

- [4.9.1 Glitch Effects](#491-glitch-effects)
- [4.9.2 Chromatic Aberration](#492-chromatic-aberration)
- [4.9.3 Glow & Bloom](#493-glow--bloom)
- [4.9.4 Light Leaks](#494-light-leaks)
- [4.9.5 Distortion Effects](#495-distortion-effects)
- [4.9.6 Displacement Mapping](#496-displacement-mapping)
- [4.9.7 Green Screen & Chroma Key](#497-green-screen--chroma-key)
- [4.9.8 Layer Compositing](#498-layer-compositing)

<details>
<summary>Original references · Visual Effects & Compositing</summary>

![Original Visual Effects & Compositing · VEC1.GIF](../../assets/movement-techniques/VEC1.GIF)

</details>

The final process of integration, optical treatment, and aesthetic refinement that unifies different rendered layers into a cohesive, cinematic image.

## 4.9.1 Glitch Effects

Stylized simulation of electronic failures, data corruption, pixel block displacement, and electromagnetic interference to add visual tension and a contemporary digital aesthetic.

**Study check** · Envelope horizontal offsets over time. Compare the displaced letter edges with the intact first frame.

[Motion preview](../../assets/studies/391-glitch-effects-1.gif) · [Annotated frames](../../assets/studies/391-glitch-effects-1.png) · [Five studies](../../examples/effects.md#glitch-effects)

## 4.9.2 Chromatic Aberration

Intentional separation of the red, green, and blue color channels (RGB) along high-contrast image edges, emulating the imperfect refraction of real optical lenses.

**Study check** · Shift red and blue in opposite directions while green stays registered. Inspect the brightest vertical edges.

[Motion preview](../../assets/studies/396-chromatic-aberration-1.gif) · [Annotated frames](../../assets/studies/396-chromatic-aberration-1.png) · [Five studies](../../examples/effects.md#chromatic-aberration)

## 4.9.3 Glow & Bloom

A soft luminous expansion around the brightest areas of a composition, simulating light scattering through a camera lens and adding atmosphere, energy, and depth to emissive elements.

**Study check** · Blur a copy of the type mask and screen the tinted result over the sharp original. Protect the counters.

[Motion preview](../../assets/studies/401-glow-bloom-1.gif) · [Annotated frames](../../assets/studies/401-glow-bloom-1.png) · [Five studies](../../examples/effects.md#glow--bloom)

## 4.9.4 Light Leaks

Composite a moving light pattern over a plate. For opaque normalized channels, Screen gives 1 − (1 − A)(1 − B), while Add gives A + B before clipping or tone mapping. Record the working color space and inspect bright edges.

**Study check** · Sweep a warm light profile over the title. Check that the underlying letter edges remain readable.

[Motion preview](../../assets/studies/406-light-leaks-1.gif) · [Annotated frames](../../assets/studies/406-light-leaks-1.png) · [Five studies](../../examples/effects.md#light-leaks)

## 4.9.5 Distortion Effects

Spatially alters image pixels through virtual lenses, thermal ripples, turbulence, or spherical aberrations to simulate energetic impacts or atmospheric refraction.

**Study check** · Offset the vertical sample coordinate with a traveling sine wave. Check the cap height and baseline together.

[Motion preview](../../assets/studies/411-distortion-effects-1.gif) · [Annotated frames](../../assets/studies/411-distortion-effects-1.png) · [Five studies](../../examples/effects.md#distortion-effects)

## 4.9.6 Displacement Mapping

Sample the input at an offset from each output pixel. For a two-channel map use `offset = (2 × RG − 1) × amplitude_px` with neutral gray at 0.5. Declare border sampling and interpolation. A scalar map needs a direction or separate gains for X and Y.

**Study check** · Use a two-dimensional map to offset horizontal sample coordinates. A zero displacement leaves the source registered.

[Motion preview](../../assets/studies/416-displacement-mapping-1.gif) · [Annotated frames](../../assets/studies/416-displacement-mapping-1.png) · [Five studies](../../examples/effects.md#displacement-mapping)

## 4.9.7 Green Screen & Chroma Key

Isolates and selectively removes a specific color range, generally green or blue, through keying algorithms, allowing live-action footage to be integrated into graphic scenes and virtual environments.

**Study check** · Compare the green backing with the composite after frame 20. This ideal silhouette isolates edge coverage from spill.

[Motion preview](../../assets/studies/421-green-screen-chroma-key-1.gif) · [Annotated frames](../../assets/studies/421-green-screen-chroma-key-1.png) · [Five studies](../../examples/effects.md#green-screen--chroma-key)

## 4.9.8 Layer Compositing

Structurally and mathematically organizes multiple visual layers using blending modes (*Blend Modes*), color correction, film grain, and tonal adjustments to ensure visual unity.

**Study check** · Screen each layer over the previous result. Observe the overlap brighten as the blend amount increases.

[Motion preview](../../assets/studies/426-layer-compositing-1.gif) · [Annotated frames](../../assets/studies/426-layer-compositing-1.png) · [Five studies](../../examples/effects.md#layer-compositing)

---

**Related modules** · [Rendering & Compositing](../implementation/rendering.md) · [Motion Blur](../shared-principles/motion-blur.md)

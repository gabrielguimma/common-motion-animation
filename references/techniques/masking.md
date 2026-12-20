# 4.4 Reveal & Masking Techniques

[Common Motion Animations](../../SKILL.md) · [Visual studies](../../examples/masks.md)

Control coverage with geometry, alpha or luminance.

**Check the result** · Preview the matte by itself, then over black and white. Check the farthest corner and the partially transparent edge at the reveal boundary.

- [4.4.1 Mask Reveal](#441-mask-reveal)
- [4.4.2 Clipping Mask](#442-clipping-mask)
- [4.4.3 Wipe Transition](#443-wipe-transition)
- [4.4.4 Track Matte](#444-track-matte)
- [4.4.5 Alpha Matte](#445-alpha-matte)
- [4.4.6 Luma Matte](#446-luma-matte)
- [4.4.7 Radial Reveal](#447-radial-reveal)
- [4.4.8 Split Reveal](#448-split-reveal)

<details>
<summary>Original references · Reveal & Masking Techniques</summary>

![Original Reveal & Masking Techniques · RMT1.jpg](../../assets/movement-techniques/RMT1.jpg)

</details>

These techniques rely on selectively controlling pixel visibility through alpha channels, luminance, or boundary geometries. They are essential for clean compositions and non-destructive visual reveals.

## 4.4.1 Mask Reveal

Uses a closed vector path applied directly to a layer to define its visible area. The content is gradually revealed by animating the layer's position or the mask's vertices.

**Study check** · Expand the mask from the center while the two plates animate independently. Test corner coverage at full scale.

[Motion preview](../../assets/studies/176-mask-reveal-1.gif) · [Annotated frames](../../assets/studies/176-mask-reveal-1.png) · [Five studies](../../examples/masks.md#mask-reveal)

## 4.4.2 Clipping Mask

Establishes a hierarchical relationship in which a lower layer acts as a physical boundary for one or more upper layers, restricting their rendering to the opaque pixel boundaries of the base layer.

**Study check** · Translate the image inside a fixed silhouette. Check that moving pixels never cross the clip boundary.

[Motion preview](../../assets/studies/181-clipping-mask-1.gif) · [Annotated frames](../../assets/studies/181-clipping-mask-1.png) · [Five studies](../../examples/masks.md#clipping-mask)

## 4.4.3 Wipe Transition

A linear, angular, or radial sweep that replaces one image with another through the movement of a sharp or softened dividing edge (*feather*) across the frame.

**Study check** · Project each pixel onto a unit sweep vector. Normalize using the extreme projected corners to cover the whole frame.

[Motion preview](../../assets/studies/186-wipe-transition-1.gif) · [Annotated frames](../../assets/studies/186-wipe-transition-1.png) · [Five studies](../../examples/masks.md#wipe-transition)

## 4.4.4 Track Matte

Use a separate source layer to drive target coverage. Select the source explicitly when the renderer supports it, or follow its stack-order rule. This allows the masking element to have its own transformations and complex animations without affecting the geometry of the revealed content.

**Study check** · Translate and rotate the matte in composition space. The motion of the revealed layer remains independent.

[Motion preview](../../assets/studies/191-track-matte-1.gif) · [Annotated frames](../../assets/studies/191-track-matte-1.png) · [Five studies](../../examples/masks.md#track-matte)

## 4.4.5 Alpha Matte

A variation of Track Matte that exclusively uses the transparency information (Alpha channel) of the controlling layer to determine which areas of the underlying layer are displayed or hidden.

**Study check** · Multiply source alpha by matte coverage. Compare the center at frame 18 with the dark background outside the matte.

[Motion preview](../../assets/studies/196-alpha-matte-1.gif) · [Annotated frames](../../assets/studies/196-alpha-matte-1.png) · [Five studies](../../examples/masks.md#alpha-matte)

## 4.4.6 Luma Matte

A variation of Track Matte that converts the luminance values (brightness) of the controlling layer into opacity levels. Absolute white reveals 100% of the image, black completely hides it, and gray values produce varying degrees of transparency.

**Study check** · Map a moving gray ramp to coverage. Higher gain narrows the region of partial transparency.

[Motion preview](../../assets/studies/201-luma-matte-1.gif) · [Annotated frames](../../assets/studies/201-luma-matte-1.png) · [Five studies](../../examples/masks.md#luma-matte)

## 4.4.7 Radial Reveal

A reveal that expands from a central point in a circular or angular fan-shaped pattern, similar to a clock hand. It is useful for video graphics such as radar displays, dashboards, and circular infographics.

**Study check** · Grow the radius until the farthest corner is inside the circle. An off-center origin requires more travel.

[Motion preview](../../assets/studies/206-radial-reveal-1.gif) · [Annotated frames](../../assets/studies/206-radial-reveal-1.png) · [Five studies](../../examples/masks.md#radial-reveal)

## 4.4.8 Split Reveal

Symmetrically or asymmetrically divides the visual plane, with two or more masks moving in opposite directions from a central axis to reveal the main element.

**Study check** · Use absolute distance from the dividing line. Both edges must travel outward at the same rate.

[Motion preview](../../assets/studies/211-split-reveal-1.gif) · [Annotated frames](../../assets/studies/211-split-reveal-1.png) · [Five studies](../../examples/masks.md#split-reveal)

---

**Related modules** · [Rendering & Compositing](../implementation/rendering.md) · [Kinetic Typography](kinetic-typography.md)

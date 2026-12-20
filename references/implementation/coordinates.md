# Coordinates & Renderer Adaptation

[Common Motion Animations](../../SKILL.md)

Translate a specification between tools with different axes, units or transform conventions.

**Check the result** · Map the origin and a one-unit step on each axis. Test an off-center pivot under a parent transform to expose order and scale errors.

- [11.3 Property Units and Coordinate Contracts](#113-property-units-and-coordinate-contracts)
- [11.12 Cross-Platform Adapter Contract](#1112-cross-platform-adapter-contract)

## 11.3 Property Units and Coordinate Contracts

Declare units per property: position in points or pixels, scale as a multiplier, rotation in radians or degrees, opacity in [0,1], path progress in [0,1], and time in seconds or frames. Never mix points and pixels without an explicit scale factor. Document origin, axis direction, anchor/pivot, parent transform, and whether coordinates are local, layer, composition, or screen space.

For 2D transforms, document matrix convention and transform order. Parent transforms compose with child transforms; do not copy screen-space values into local-space keyframes without conversion. For 3D, define handedness, camera forward axis, world units, and rotation representation.

## 11.12 Cross-Platform Adapter Contract

A host adapter maps abstract properties to native APIs while preserving timing origin, units, easing, coordinate space, anchor, alpha, color, and frame sampling semantics. Keep the motion specification independent from API-specific code where practical. Put execution details in a small adapter layer. A Core Animation snippet is not automatically executable in After Effects, a browser renderer, or a 3D package; translate and verify per host.

---

**Related modules** · [Movement & Transform Techniques](../techniques/movement.md) · [Camera & Cinematic Techniques](../techniques/camera.md)

# 4.6 Camera & Cinematic Techniques

[Common Motion Animations](../../SKILL.md) · [Visual studies](../../examples/camera.md)

Choose camera rotation, translation, focal length or focus changes.

**Check the result** · Compare near and far markers. Translation changes their relative positions. A focal-length change alone preserves the viewpoint.

- [4.6.1 Camera Pan](#461-camera-pan)
- [4.6.2 Camera Tilt](#462-camera-tilt)
- [4.6.3 Camera Zoom](#463-camera-zoom)
- [4.6.4 Dolly Movement](#464-dolly-movement)
- [4.6.5 Tracking Shot](#465-tracking-shot)
- [4.6.6 Orbit Camera](#466-orbit-camera)
- [4.6.7 Parallax Effect](#467-parallax-effect)
- [4.6.8 Depth of Field](#468-depth-of-field)
- [4.6.9 Camera Shake](#469-camera-shake)

<details>
<summary>Original references · Camera & Cinematic Techniques</summary>

![Original Camera & Cinematic Techniques · CCT1.gif](../../assets/movement-techniques/CCT1.gif)

</details>

Simulate the optical and mechanical properties of real cinematic cameras within digital two-dimensional, 2.5D, or three-dimensional environments.

## 4.6.1 Camera Pan

A horizontal rotation of the virtual camera around its vertical axis without translating its position. In a 3D coordinate system, state which axis is vertical rather than assuming Y-up.

**Study check** · Rotate the viewing direction about a fixed center. Observe the change in horizontal spacing near the edges.

[Motion preview](../../assets/studies/266-camera-pan-1.gif) · [Annotated frames](../../assets/studies/266-camera-pan-1.png) · [Five studies](../../examples/camera.md#camera-pan)

## 4.6.2 Camera Tilt

A vertical rotation of the virtual camera around its horizontal axis without translating its position. State the renderer coordinate convention because X-up, Y-up, and Z-up systems differ.

**Study check** · Rotate around the horizontal camera axis. Track the horizon as the viewing direction shifts.

[Motion preview](../../assets/studies/271-camera-tilt-1.gif) · [Annotated frames](../../assets/studies/271-camera-tilt-1.png) · [Five studies](../../examples/camera.md#camera-tilt)

## 4.6.3 Camera Zoom

An animated change in lens focal length or field of view while the camera position stays fixed. This changes framing and magnification; unlike a dolly, it does not create camera translation parallax.

**Study check** · Increase focal length at a fixed viewpoint. All projected offsets from the optical center scale by the same ratio.

[Motion preview](../../assets/studies/276-camera-zoom-1.gif) · [Annotated frames](../../assets/studies/276-camera-zoom-1.png) · [Five studies](../../examples/camera.md#camera-zoom)

## 4.6.4 Dolly Movement

A physical displacement of the virtual camera along the Z axis, moving toward or away from the subject and altering three-dimensional perspective and spatial relationships between scene elements.

**Study check** · Move forward in scene units. Compare the near cyan shapes with the far blue shapes as their apparent sizes diverge.

[Motion preview](../../assets/studies/281-dolly-movement-1.gif) · [Annotated frames](../../assets/studies/281-dolly-movement-1.png) · [Five studies](../../examples/camera.md#dolly-movement)

## 4.6.5 Tracking Shot

A camera translation that follows a moving subject to maintain a chosen framing. The camera may match the subject velocity, lag, lead, or reframe intentionally; specify the desired screen-space relationship.

**Study check** · Translate the camera and the orange subject together. Use the fixed center as a registration check.

[Motion preview](../../assets/studies/286-tracking-shot-1.gif) · [Annotated frames](../../assets/studies/286-tracking-shot-1.png) · [Five studies](../../examples/camera.md#tracking-shot)

## 4.6.6 Orbit Camera

A circular or elliptical camera trajectory around a central point of interest (*Point of Interest*), revealing the three-dimensional volume and multiple angles of the observed object.

**Study check** · Rotate about the orange target. Check near objects for temporary occlusion as the viewing angle changes.

[Motion preview](../../assets/studies/291-orbit-camera-1.gif) · [Annotated frames](../../assets/studies/291-orbit-camera-1.png) · [Five studies](../../examples/camera.md#orbit-camera)

## 4.6.7 Parallax Effect

An optical illusion of depth achieved by distributing 2D layers at different distances along the Z axis. As the camera moves, closer planes shift faster than more distant ones.

**Study check** · For a lateral camera move, apparent travel scales with inverse depth. Compare layers at distances 5, 8 and 11.

[Motion preview](../../assets/studies/296-parallax-effect-1.gif) · [Annotated frames](../../assets/studies/296-parallax-effect-1.png) · [Five studies](../../examples/camera.md#parallax-effect)

## 4.6.8 Depth of Field

Simulates limited depth of field using focus distance, aperture, focal length, sensor or render format, and circle of confusion. Objects outside the focus range blur progressively; do not describe this as a single binary sharp/blur plane.

**Study check** · Rack focus from back to front. These layer blurs approximate defocus and expose the order of the focus planes.

[Motion preview](../../assets/studies/301-depth-of-field-1.gif) · [Annotated frames](../../assets/studies/301-depth-of-field-1.png) · [Five studies](../../examples/camera.md#depth-of-field)

## 4.6.9 Camera Shake

Applies irregular micro-oscillations to the camera's position and rotation, using mathematical expressions or procedural noise to simulate handheld operation, physical impacts, or seismic tremors.

**Study check** · Window two angular oscillations so they settle at both ends. Check peak excursion against available overscan.

[Motion preview](../../assets/studies/306-camera-shake-1.gif) · [Annotated frames](../../assets/studies/306-camera-shake-1.png) · [Five studies](../../examples/camera.md#camera-shake)

---

**Related modules** · [Coordinates & Renderer Adaptation](../implementation/coordinates.md) · [3D Motion Techniques](3d-motion.md)

# 4.1 Movement & Transform Techniques

[Common Motion Animations](../../SKILL.md) · [Visual studies](../../examples/movement.md)

Set a pivot, motion path or chain of related movements.

**Check the result** · Track one point through the entire transform. At contact, check the pivot against the surface. After the stop, inspect any trailing layers.

- [4.1.1 Position Animation](#411-position-animation)
- [4.1.2 Scale Animation](#412-scale-animation)
- [4.1.3 Rotation Animation](#413-rotation-animation)
- [4.1.4 Path Animation](#414-path-animation)
- [4.1.5 Follow-Through](#415-follow-through)
- [4.1.6 Overlapping Action](#416-overlapping-action)
- [4.1.7 Squash & Stretch](#417-squash--stretch)
- [4.1.8 Secondary Motion](#418-secondary-motion)

## 4.1.1 Position Animation

<details>
<summary>Original references · Position Animation</summary>

![Original Position Animation · position1.gif](../../assets/movement-techniques/position/position1.gif)

![Original Position Animation · Position_Animation1.png](../../assets/movement-techniques/position/Position_Animation1.png)

</details>

Position Animation consists of translating an element through the Cartesian space of a composition (X and Y axes and, in three-dimensional environments, the Z axis) over time. Beyond simply changing its starting and ending coordinates, precise position control requires defining the spatial trajectory (motion path) and modulating velocity between keyframes. When applied independently, pure translation communicates direct displacement, scene entrances and exits, or structural alignment, serving as a foundation upon which other transformations can be layered to avoid mechanical or rigid movement.

**Study check** · Dots mark equal time intervals. Read wider gaps as faster travel and measure distances in composition pixels.

[Motion preview](../../assets/studies/056-position-animation-1.gif) · [Annotated frames](../../assets/studies/056-position-animation-1.png) · [Five studies](../../examples/movement.md#position-animation)

## 4.1.2 Scale Animation

<details>
<summary>Original references · Scale Animation</summary>

![Original Scale Animation · scale-original.gif](../../assets/movement-techniques/scale/scale-original.gif)

![Original Scale Animation · scale-adjust-anchor-point.gif](../../assets/movement-techniques/scale/scale-adjust-anchor-point.gif)

</details>

Scale Animation changes the proportional or asymmetric dimensions of an object relative to its anchor point. Uniform scaling preserves the element's original aspect ratio and is widely used to simulate approach, recession, appearance (pop-in), or visual emphasis. Conversely, independently manipulating the width and height axes allows directional distortions that suggest elasticity, impact, or state transitions. These behaviors depend directly on the strategic positioning of the pivot point, which determines the direction from which the object expands or contracts.

**Study check** · The orange anchor stays fixed. Scale each point relative to that anchor before restoring its world position.

[Motion preview](../../assets/studies/061-scale-animation-1.gif) · [Annotated frames](../../assets/studies/061-scale-animation-1.png) · [Five studies](../../examples/movement.md#scale-animation)

## 4.1.3 Rotation Animation

<details>
<summary>Original references · Rotation Animation</summary>

![Original Rotation Animation · rotation-foto.png](../../assets/movement-techniques/rotation/rotation-foto.png)

![Original Rotation Animation · rotation-animation.gif](../../assets/movement-techniques/rotation/rotation-animation.gif)

</details>

Rotation Animation controls the angular variation of an element around its anchor point, occurring either in a two-dimensional plane (Z axis) or across three-dimensional depth planes (X and Y axes). The precise choice of pivot determines the rotational behavior: a centered pivot suggests balance, gears, or rolling motion, while an offset pivot at one extremity creates pendulum-like movements, hinges, and organic articulation. In addition to adding dynamism to linear translations, rotation is essential for orienting elements along curves and simulating reactions to gravity or torque.

**Study check** · Track the white point around the orange pivot. Its travel distance is the radius multiplied by the swept angle in radians.

[Motion preview](../../assets/studies/066-rotation-animation-1.gif) · [Annotated frames](../../assets/studies/066-rotation-animation-1.png) · [Five studies](../../examples/movement.md#rotation-animation)

## 4.1.4 Path Animation

<details>
<summary>Original references · Path Animation</summary>

![Original Path Animation · Path.png](../../assets/movement-techniques/path/Path.png)

![Original Path Animation · path-example.gif](../../assets/movement-techniques/path/path-example.gif)

</details>

Path Animation links an element's displacement to a predefined vector curve, frequently constructed using spatial Bézier curves. Unlike simple linear interpolation between two points, path-based movement allows elements to follow smooth arcs, orbits, waves, and complex trajectories with geometric precision. In this technique, velocity along the path can be controlled independently of the curve's shape. It is also possible to enable automatic orientation (auto-orient), allowing the object's forward axis to follow the tangent direction of its trajectory at each moment.

**Study check** · Orient the triangle using atan2 of the path derivative. Uniform horizontal speed gives variable speed along this curve.

[Motion preview](../../assets/studies/071-path-animation-1.gif) · [Annotated frames](../../assets/studies/071-path-animation-1.png) · [Five studies](../../examples/movement.md#path-animation)

## 4.1.5 Follow-Through

<details>
<summary>Original references · Follow-Through</summary>

![Original Follow-Through · follow.gif](../../assets/movement-techniques/follow-through/follow.gif)

![Original Follow-Through · follow2.gif](../../assets/movement-techniques/follow-through/follow2.gif)

</details>

Follow-Through refers to the tendency of flexible, loose, or articulated parts of a body to continue moving even after the object's main body has stopped. Grounded in physical inertia, this principle prevents animation from appearing to stop abruptly against an invisible barrier. When a character or animated element suddenly stops, appendages such as hair, clothing, tails, or secondary layers continue moving beyond the stopping point before returning to their resting positions, conveying weight, flexibility, and material credibility.

**Study check** · The upper joint stops first. Measure decay on the last joint from the stop frame and allow time for the chain to settle.

[Motion preview](../../assets/studies/076-follow-through-1.gif) · [Annotated frames](../../assets/studies/076-follow-through-1.png) · [Five studies](../../examples/movement.md#follow-through)

## 4.1.6 Overlapping Action

<details>
<summary>Original references · Overlapping Action</summary>

![Original Overlapping Action · overlapping.png](../../assets/movement-techniques/overlapping-action/overlapping.png)

![Original Overlapping Action · overlapping2.gif](../../assets/movement-techniques/overlapping-action/overlapping2.gif)

</details>

Overlapping Action establishes that different parts of the same object or group of elements do not begin, develop, or complete their movements on exactly the same frame. Rather than moving as a single, monolithic block, the elements exhibit intentional temporal offsets between the leading component and the responses of subordinate parts. This delay creates organic fluidity and causal hierarchy, clearly communicating which force drives the overall movement and how energy propagates through subsequent joints or layers over time.

**Study check** · Delay adjacent joints by a fraction of the active interval. Keep the final joint inside the available shot duration.

[Motion preview](../../assets/studies/081-overlapping-action-1.gif) · [Annotated frames](../../assets/studies/081-overlapping-action-1.png) · [Five studies](../../examples/movement.md#overlapping-action)

## 4.1.7 Squash & Stretch

<details>
<summary>Original references · Squash & Stretch</summary>

![Original Squash & Stretch · squash-stretch1.gif](../../assets/movement-techniques/squash-stretch/squash-stretch1.gif)

![Original Squash & Stretch · squash-stretch2.jpg](../../assets/movement-techniques/squash-stretch/squash-stretch2.jpg)

</details>

Squash & Stretch involves the controlled deformation of an object to communicate its mass, rigidity, speed, and response to external forces while approximately preserving its apparent volume. Stylized flight may stretch a shape along its path. At impact, compress along the surface normal and expand tangentially. A vertical scale of 0.8 calls for a horizontal scale of 1.25 to conserve 2D area. For symmetric lateral expansion in 3D, multiply each lateral axis by 1/√0.8. Place the contact pivot on the surface to avoid sliding or penetration. The intensity of this deformation defines the perceived nature of the material: pronounced deformations suggest soft, rubber-like, or cartoonish objects, while subtle variations preserve the solidity of rigid materials.

**Study check** · Lock the contact point at frame 20. For a flat ellipse, scale width by the reciprocal of its height multiplier to preserve area.

[Motion preview](../../assets/studies/086-squash-stretch-1.gif) · [Annotated frames](../../assets/studies/086-squash-stretch-1.png) · [Five studies](../../examples/movement.md#squash--stretch)

## 4.1.8 Secondary Motion

<details>
<summary>Original references · Secondary Motion</summary>

![Original Secondary Motion · secondary1.gif](../../assets/movement-techniques/secondary-motion/secondary1.gif)

![Original Secondary Motion · secondmotiongif.gif](../../assets/movement-techniques/secondary-motion/secondmotiongif.gif)

</details>

Secondary Motion encompasses complementary and subordinate actions that occur alongside the main action to enrich visual storytelling, reinforce movement intent, or add detail to an element's physical behavior. Unlike Overlapping Action — which concerns the temporal offset of connected parts within the same movement — Secondary Motion introduces an additional layer of action that supports the central focus without competing with it. Examples include arm swinging during a walk, particles released during a jump, or subtle oscillations accompanying a primary transition.

**Study check** · Time the burst to the central pass. Keep the particles smaller than the moving hexagon throughout their lifetime.

[Motion preview](../../assets/studies/091-secondary-motion-1.gif) · [Annotated frames](../../assets/studies/091-secondary-motion-1.png) · [Five studies](../../examples/movement.md#secondary-motion)

---

**Related modules** · [Coordinates & Renderer Adaptation](../implementation/coordinates.md) · [Timing & Spacing](../shared-principles/timing-spacing.md)

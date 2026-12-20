# 3.4 Overshoot

[Common Motion Animations](../../SKILL.md) · [Visual studies](../../examples/principles.md)

Control travel past a target and the return to rest.

**Check the result** · Record the largest excursion in pixels or degrees. Check both the residual error and the speed during the final hold.

- [3.4.1 Concept](#341-concept)
- [3.4.2 Movement Beyond the Target](#342-movement-beyond-the-target)
- [3.4.3 Recovery & Settling](#343-recovery--settling)
- [3.4.4 Applications](#344-applications)

<details>
<summary>Original references · Overshoot</summary>

![Original Overshoot · overshoot1.jpeg](../../assets/%20overshoot/overshoot1.jpeg)

![Original Overshoot · overshoot_animation.gif](../../assets/%20overshoot/overshoot_animation.gif)

</details>

**Study check** · Compare the first crossing of the orange target with the residual error. A higher frequency moves the first peak earlier.

[Motion preview](../../assets/studies/041-overshoot-1.gif) · [Annotated frames](../../assets/studies/041-overshoot-1.png) · [Five studies](../../examples/principles.md#overshoot)

## 3.4.1 Concept

**Overshoot** is an animation principle in which an element temporarily moves beyond its intended final position, scale, or rotation before returning to its target state. This behavior creates a sense of momentum and elasticity, preventing movements from ending with abrupt or mechanically rigid stops.

Inspired by the behavior of physical systems, such as inertia and damped oscillation, overshoot reproduces the visual impression of an object retaining momentum as it approaches its destination. In digital animation, this effect can be created through keyframes, Bézier interpolation curves, or mathematical expressions that simulate oscillatory motion.

## 3.4.2 Movement Beyond the Target

**Movement Beyond the Target** occurs when an animated element crosses its intended destination before reaching its maximum displacement. This additional movement creates a temporary deviation from the final position, emphasizing the momentum of the action.

The amplitude of the overshoot should be proportional to the visual intensity of the movement. Faster or more expressive transitions can benefit from more noticeable overshoot, while subtle movements generally require smaller deviations to preserve visual balance.

The maximum displacement marks the point where the element changes direction and begins its recovery. Controlling this point is essential to ensure that the movement feels intentional rather than uncontrolled.

## 3.4.3 Recovery & Settling

After reaching its maximum displacement, the element moves back toward its intended final state. This phase, known as **Recovery & Settling**, establishes the transition from excess movement to visual stability.

Depending on the desired behavior, recovery can occur through a single return movement or through multiple progressively smaller oscillations.

- **Single Overshoot:** The element passes its target once and returns directly to its final position, creating a controlled and relatively restrained effect.
- **Elastic Settling:** The element oscillates around its target through progressively smaller movements until it reaches a stable state, producing a more flexible and expressive effect.

The duration and intensity of recovery should be carefully balanced with the overall timing of the animation. Excessive oscillation can distract from the main action, while an abrupt return may weaken the intended sense of elasticity.

## 3.4.4 Applications

Overshoot can be applied across different animation techniques and visual compositions:

- **2D and 3D Animation:** Used in character movements, facial expressions, sudden stops, and landings. It can be combined with *Follow-Through and Overlapping Action* to reinforce weight, flexibility, and continuity.
- **Motion Graphics & Kinetic Typography:** Applied to the position, scale, and rotation of titles, logos, icons, and graphic elements, creating more expressive entrances, transitions, and visual impacts.
- **Transitions & Visual Effects:** Used in graphic expansions, object reveals, scene transitions, and animated elements that benefit from a more dynamic arrival and controlled settling behavior.

---

**Related modules** · [Curve Evaluation & Interpolation](../implementation/interpolation.md) · [Movement & Transform Techniques](../techniques/movement.md)

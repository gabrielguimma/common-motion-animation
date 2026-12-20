# 3.5 Motion Blur

[Common Motion Animations](../../SKILL.md) · [Visual studies](../../examples/principles.md)

Estimate streak length or diagnose smeared edges during a fast move.

**Check the result** · Compare the sharp frame with the exposure window. Inspect a high-contrast edge at peak velocity before increasing samples.

- [3.5.1 Concept](#351-concept)
- [3.5.2 Direction & Intensity](#352-direction--intensity)
- [3.5.3 Speed & Perceived Motion](#353-speed--perceived-motion)
- [3.5.4 Applications](#354-applications)

<details>
<summary>Original references · Motion Blur</summary>

![Original Motion Blur · motionblur1.jpeg](../../assets/%20motion-blur/motionblur1.jpeg)

![Original Motion Blur · motion_blur_animation.gif](../../assets/%20motion-blur/motion_blur_animation.gif)

</details>

**Study check** · Compare the sharp marker with twelve exposure samples. Longer windows spread the same energy over more pixels.

[Motion preview](../../assets/studies/046-motion-blur-1.gif) · [Annotated frames](../../assets/studies/046-motion-blur-1.png) · [Five studies](../../examples/principles.md#motion-blur)

## 3.5.1 Concept

**Motion Blur** is a visual effect that simulates the blur produced when an object moves during the exposure interval of a camera. Instead of recording a perfectly sharp position, the image captures a trace of the object's displacement, creating a directional blur along its trajectory.

In cinematography and photography, this phenomenon occurs naturally due to the finite exposure time of each frame, controlled by the camera's shutter speed or shutter angle. In computer-generated animation and motion design, motion blur is simulated during rendering or compositing to reproduce this visual behavior.

Without motion blur, fast-moving elements can appear rigid, disconnected, or visually stroboscopic, particularly when covering large distances between consecutive frames. Applying motion blur helps create smoother visual transitions and a more coherent perception of movement.

## 3.5.2 Direction & Intensity

The visual behavior of **Motion Blur** is primarily determined by its direction and intensity.

**Direction** follows the movement trajectory of the animated element. Linear movements generally produce directional blur, while rotations, scaling, and curved trajectories can generate more complex patterns depending on the motion.

**Intensity** refers to the amount of blur applied to the moving element. It is influenced by movement speed, exposure duration, and the rendering settings used to calculate the effect.

Estimate exposure as `shutter_degrees / (360 × fps)`. At 24 fps with a 180° shutter, exposure is 1/48 s. A constant velocity of 960 px/s yields a 20 px streak. For rotation or acceleration, integrate positions across the exposure window. Double the temporal samples and compare edge stability. Keep sharp titles separate when blur compromises reading.

The intensity should be carefully controlled to maintain visual clarity. Excessive blur can compromise the readability of text, shapes, and other important visual elements.

## 3.5.3 Speed & Perceived Motion

**Motion Blur** reinforces the perception of speed, direction, and continuity by visually connecting the positions occupied by an element during its movement.

When an object travels a considerable distance between consecutive frames, the transition may appear abrupt or fragmented. Motion blur helps soften these spatial discontinuities, making fast movements feel more fluid and visually coherent.

This effect is particularly useful in animations with rapid transitions, sudden camera movements, and pronounced changes in position. It can also emphasize impacts and acceleration, increasing the perceived energy of an action.

## 3.5.4 Applications

Motion Blur can be applied across different animation techniques and audiovisual compositions:

- **Motion Graphics & Kinetic Typography:** Used in fast text entrances and exits, graphic transitions, rapid object displacement, and camera movements such as *Whip Pans*, creating smoother and more dynamic visual results.
- **3D Animation & Visual Effects (VFX):** Applied during rendering to simulate camera exposure and improve the visual integration of fast-moving objects, particles, vehicles, and characters.
- **2D Animation & Stylized Motion:** Reinterpreted through techniques such as *Smear Frames*, where elongated or distorted drawings represent rapid movement without relying exclusively on conventional blur effects.

---

**Related modules** · [Rendering & Compositing](../implementation/rendering.md) · [Transition Techniques](../techniques/transitions.md)

---
name: cmotion
description: Cross-platform motion design guidance for video graphics. Helps compatible AI agents plan, specify, implement, and review kinetic typography, transitions, and animated scenes using reusable principles, YAML examples, and Swift/Core Animation examples. Adapt instructions to the host environment and available tools.
---

# Common Motion Animations

## 1. Identity

### Activation

Use the identifier `cmotion`. Where the host supports explicit selection, invoke `/cmotion` in Claude Code or `$cmotion` in Codex. For other hosts, enable the package through their skill picker and confirm that it is available before promising invocation.

Use this skill for video motion graphics, title design, explanatory animation, transitions and compositing. Interface components and application microinteractions fall outside its scope.

## 2. Objective

Turn a brief into a reproducible shot plan, implementation or rendered sequence, depending on the requested deliverable. For every shot, name the focal element, the viewer's intended takeaway and the time at which it should be readable.

| Task | Start here | Evidence to return |
| --- | --- | --- |
| Explain or select a technique | §§3–4 and the [visual index](examples/README.md) | Name one relevant example and the observable difference |
| Plan an edit | §6 | Frame ranges, cues, transitions and reading holds |
| Implement a shot | §§7 and 11 | Units, coordinate convention, code or render and assumptions |
| Diagnose an export | §§8–9 | Reproducible frame, expected state, observed state and correction |
| Package the skill | §12 | Relative links and asset availability |

Read only the references relevant to the current shot. Start with the PNG for still inspection. Open the GIF to assess cadence. Use the linked study page for the four alternate settings.

## 3. Shared Principles

The numerical values in study checks describe examples. Recalculate them for the target shot and delivery rate.

This section brings together the technical and visual foundations that should guide the creation and implementation of all animations in the library. Agents should understand these principles and apply them according to each project's requirements, avoiding generic or visually purposeless movements.

### 3.1 Easing Curves

#### 3.1.1 Easing Curves Concept

Easing curves control how an animation's velocity changes over time, determining how an element starts, accelerates, decelerates, and completes its movement.

#### 3.1.2 Bézier Control Points

A cubic timing curve has fixed endpoints (0, 0) and (1, 1). Two handles supply four coordinates `(x1, y1, x2, y2)`. The horizontal coordinate is elapsed time divided by duration. The vertical coordinate is progress, which can go below zero or above one.

For an interior sample, solve `x(s) = u` before reading `p = y(s)`. The signed slope is `dy/dx = y′(s)/x′(s)` where the denominator is nonzero. A negative slope reverses progress. Near a stationary parameter, use a limit or neighboring samples. For a conventional timing function keep each X handle in [0, 1].

For a displacement vector Δ over D seconds, velocity is `Δ · p′(u) / D` and acceleration is `Δ · p″(u) / D²`. A 240 px horizontal translation lasting 0.6 s has a 400 px/s mean signed velocity. At slope 1.5 it reaches 600 px/s. For curved motion, include the spatial path derivative as well.

#### 3.1.3 Main Easing Presets

These preset names are descriptive labels, not a universal standard. A renderer may implement the same curve under a different name, so control points are the portable source of truth. The points below are ordered x1, y1, x2, y2.

| Preset | Control points | Use |
| --- | --- | --- |
| Out | [0.00, 0.00, 0.58, 1.00] | Quick departure followed by a smooth settle. |
| In | [0.42, 0.00, 1.00, 1.00] | Gradual start followed by acceleration. |
| In Out Quart-like | [0.77, 0.00, 0.175, 1.00] | Controlled acceleration and deceleration. |
| Out Quart | [0.165, 0.84, 0.44, 1.00] | Strong initial movement with a long settle. |
| Overshoot Out | [0.175, 0.885, 0.32, 1.275] | Progress briefly exceeds the destination before settling. |
| Snappy Out | [0.19, 1.00, 0.22, 1.00] | Fast, concise graphic entrance. |
| Anticipate | [0.36, -0.18, 0.66, 1.00] | Brief reverse progress before the main movement. |

~~~yaml
easing_presets:
  out:
    type: cubic_bezier
    control_points: [0.00, 0.00, 0.58, 1.00]
  in:
    type: cubic_bezier
    control_points: [0.42, 0.00, 1.00, 1.00]
  in_out_quart_like:
    type: cubic_bezier
    control_points: [0.77, 0.00, 0.175, 1.00]
  out_quart:
    type: cubic_bezier
    control_points: [0.165, 0.84, 0.44, 1.00]
  overshoot_out:
    type: cubic_bezier
    control_points: [0.175, 0.885, 0.32, 1.275]
  snappy_out:
    type: cubic_bezier
    control_points: [0.19, 1.00, 0.22, 1.00]
  anticipate:
    type: cubic_bezier
    control_points: [0.36, -0.18, 0.66, 1.00]
~~~

Both quart presets are cubic approximations. The “In Out Quart-like” label is intentionally qualified: control points approximate the feel of a quartic ease but do not make the cubic Bézier mathematically identical to a quartic polynomial. Use a real quartic function when that exact curve is required. Anticipation is often clearer as an explicit three-stage keyframe sequence (small reverse move, forward travel, settle) than as negative Bézier progress.

#### 3.1.4 Swift Implementation

This complete helper uses Core Animation for a position transition. It accepts explicit endpoints and duration; the caller sets the model layer to its final position before adding the presentation animation.

~~~swift
import QuartzCore
import CoreGraphics

func makePositionAnimation(
    from start: CGPoint,
    to end: CGPoint,
    duration: CFTimeInterval,
    controlPoints: (Float, Float, Float, Float)
) -> CABasicAnimation {
    precondition(duration > 0)

    let animation = CABasicAnimation(keyPath: "position")
    animation.fromValue = start
    animation.toValue = end
    animation.duration = duration
    animation.timingFunction = CAMediaTimingFunction(
        controlPoints: controlPoints.0,
        controlPoints.1,
        controlPoints.2,
        controlPoints.3
    )
    return animation
}

// The host owns layer and its coordinate space.
let destination = CGPoint(x: 420, y: 540)
layer.position = destination
let titleMove = makePositionAnimation(
    from: CGPoint(x: 420, y: 588),
    to: destination,
    duration: 0.65,
    controlPoints: (0.19, 1.0, 0.22, 1.0)
)
layer.add(titleMove, forKey: "title.position")
~~~

Control-point Y values outside [0,1] can produce progress outside the nominal range. This may be useful for position or scale but is usually inappropriate for opacity. If a property must remain bounded, clamp it in the interpolation or use a keyframe sequence designed for that property.

#### 3.1.5 Applications

Choose easing by communicative purpose, distance, scale, and available time. A distant element usually needs more travel time than a nearby accent even when both use the same curve.

- **Out:** Effective for entrances and short graphic moves that should arrive quickly and settle clearly.
- **In:** Useful for exits, departures, and movements that build energy toward a cut.
- **In Out:** Useful when a continuous move should feel deliberate at both ends.
- **Overshoot:** Reserve for elastic or emphatic motion. Keep overshoot amplitude and settling time controlled so the viewer can read the element.
- **Snappy Out:** Useful for compact graphic accents and crisp title entrances; avoid applying it to every layer.
- **Anticipation:** Use a small opposing move only when it prepares the viewer for a meaningful action. Keep it subtle enough that it does not look like a mistake.
- **Combined curves:** Use different curves for primary and secondary motion only when they clarify hierarchy or create intentional follow-through.

#### 3.1.6 Duration, Distance, and Velocity

Duration is not a style token. Choose it from travel distance, hierarchy, reading needs, and the sequence rhythm. For a linear move, average speed is distance divided by duration. For eased movement, instantaneous speed varies; the curve's derivative controls velocity and its second derivative controls acceleration.

Use shorter durations for small, low-mass accents and longer durations for larger, heavier, or more distant movement, but preserve enough time for comprehension. Avoid assigning every entrance a fixed duration without considering the screen-space distance. Text animation includes both motion time and a readable hold.

For overlapping elements, stagger by a meaningful interval and maintain a clear lead element. If the stagger exceeds the phrase's useful reading window, reveal words or lines in larger groups. Synchronize to speech at a phrase or stressed-word level when available; do not force every character to a waveform transient.

#### 3.1.7 Visual References

Each preset uses the four coordinates in §3.1.3. The moving white marker shows the timing function. Compare the same property across curves before changing the displacement or duration.

**Out** · [GIF](assets/studies/001-out-1.gif) · [PNG](assets/studies/001-out-1.png) · [Five studies](examples/principles.md#out) · Original [GIF](assets/easing-curves/out.gif) / [PNG](assets/easing-curves/out.png)

**In** · [GIF](assets/studies/006-in-1.gif) · [PNG](assets/studies/006-in-1.png) · [Five studies](examples/principles.md#in) · Original [GIF](assets/easing-curves/in.gif) / [PNG](assets/easing-curves/in.png)

**In Out Quart-like** · [GIF](assets/studies/011-in-out-quart-like-1.gif) · [PNG](assets/studies/011-in-out-quart-like-1.png) · [Five studies](examples/principles.md#in-out-quart-like) · Original [GIF](assets/easing-curves/in_out_quart.gif) / [PNG](assets/easing-curves/in_out_quart.png)

**Out Quart** · [GIF](assets/studies/016-out-quart-1.gif) · [PNG](assets/studies/016-out-quart-1.png) · [Five studies](examples/principles.md#out-quart) · Original [GIF](assets/easing-curves/out_quart.gif) / [PNG](assets/easing-curves/out_quart.png)

**Overshoot Out** · [GIF](assets/studies/021-overshoot-out-1.gif) · [PNG](assets/studies/021-overshoot-out-1.png) · [Five studies](examples/principles.md#overshoot-out) · Original [GIF](assets/easing-curves/overshoot_out.gif) / [PNG](assets/easing-curves/overshoot_out.png)

**Snappy Out** · [GIF](assets/studies/026-snappy-out-1.gif) · [PNG](assets/studies/026-snappy-out-1.png) · [Five studies](examples/principles.md#snappy-out) · Original [GIF](assets/easing-curves/snappy_out.gif) / [PNG](assets/easing-curves/snappy_out.png)

**Anticipate** · [GIF](assets/studies/031-anticipate-1.gif) · [PNG](assets/studies/031-anticipate-1.png) · [Five studies](examples/principles.md#anticipate) · Original [GIF](assets/easing-curves/anticipate.gif) / [PNG](assets/easing-curves/anticipate.png)

### 3.2 Timing & Spacing

Compare [equal-time spacing](examples/movement.md#position-animation) with [staggered starts](examples/movement.md#overlapping-action). For n elements with a common action duration D and stagger S, budget `D + (n − 1)S` before the last hold.

#### 3.2.1 YAML Configuration

YAML is a human-readable serialization format for describing structured settings. It does not execute or render animation. These examples use seconds for duration and half-open frame ranges where frame indices are shown.

~~~yaml
animation:
  id: title_move
  fps:
    numerator: 30
    denominator: 1
  start_frame: 0
  end_frame_exclusive: 30
  duration_seconds: 1.0
  properties:
    position:
      units: pixels
      keyframes:
        - frame: 0
          value: [0, 540]
        - frame: 15
          value: [300, 540]
        - frame: 29
          value: [500, 540]
      interpolation: linear
~~~

Frame 30 is the one-second edit boundary, not one of the 30 sampled frames in [0,30). If the destination must be visibly reached before the cut, key it on the last sampled frame (end_frame_exclusive - 1) and hold it through the boundary. If the renderer samples both endpoints, document that convention and avoid duplicating the boundary during concatenation.

~~~yaml
animations:
  - id: fast_move
    start_frame: 0
    end_frame_exclusive: 15
    displacement_pixels: 500
  - id: slow_move
    start_frame: 0
    end_frame_exclusive: 30
    displacement_pixels: 500
~~~

#### 3.2.2 Swift Implementation

These Core Animation examples assume layer is an existing CALayer in the intended coordinate space. Set its model value to the final state before adding an explicit animation.

~~~swift
import QuartzCore
import CoreGraphics

let finalPosition = CGPoint(x: 500, y: layer.position.y)
let move = CABasicAnimation(keyPath: "position")
move.fromValue = CGPoint(x: 0, y: finalPosition.y)
move.toValue = finalPosition
move.duration = 1.0
move.timingFunction = CAMediaTimingFunction(name: .easeOut)

layer.position = finalPosition
layer.add(move, forKey: "motion.position")
~~~

For authored spacing, provide matching keyframe values and key times:

~~~swift
let finalPosition = CGPoint(x: 500, y: layer.position.y)
let travel = CAKeyframeAnimation(keyPath: "position")
travel.values = [
    CGPoint(x: 0, y: finalPosition.y),
    CGPoint(x: 300, y: finalPosition.y),
    finalPosition
]
travel.keyTimes = [0, NSNumber(value: 15.0 / 29.0), 1]
travel.calculationMode = .linear
travel.duration = 29.0 / 30.0  // Land on frame 29 and hold through the edit.

layer.position = finalPosition
layer.add(travel, forKey: "motion.spacing")
~~~

The second fragment reproduces the YAML sample positions at frames 0, 15 and 29. The first fragment illustrates a different ease-out move. The paced calculation mode generates even spatial speed and ignores keyTimes and timing functions. Use linear or cubic mode to retain authored key-time spacing. YAML remains descriptive data and requires a parser or adapter to drive a renderer.

#### 3.2.3 Technical Notes

YAML: Defines animation parameters and configurations. It does not execute animations independently.

Swift: Implements animations through Core Animation APIs. The examples assume that layer is an existing CALayer instance.

Keyframes: Define animation states at specific points in time.

FPS: Determines the number of frames displayed per second. At 30 FPS, a one-second animation contains 30 frame intervals.

Spacing: Determines the spatial distribution of values between keyframes, while interpolation controls how the transition occurs between them.

YAML configurations can be interpreted by an animation pipeline or an AI agent and translated into executable code for the selected rendering environment.

#### 3.2.4 Concept

In animation and motion design, **Timing** defines the duration and temporal rhythm of an action, while **Spacing** determines how movement is distributed across individual frames or moments in time. Together, these principles control the perceived speed, acceleration, deceleration, weight, and fluidity of an animated element.

- **Timing (Duration & Rhythm):** Determines when an animation occurs and how long it takes to complete. It directly influences the perceived pace and intensity of an action. Shorter durations generally produce faster, sharper movements, while longer durations create slower, more deliberate motion.

- **Spacing (Movement Distribution):** Defines the positional intervals between consecutive frames or animation samples. It determines how an element travels between its initial and final positions, shaping the perception of acceleration, deceleration, and movement consistency. Smaller intervals indicate slower movement, while larger intervals indicate faster movement.

**Relationship Between Timing & Spacing:** Timing and Spacing are complementary principles. The same animation duration can produce significantly different visual results depending on how positions are distributed throughout the movement. Uniform spacing creates constant velocity, while progressively increasing or decreasing intervals produce acceleration and deceleration. Their relationship is essential for establishing convincing motion, visual weight, and natural movement behavior.

#### 3.2.5 Timing

**Timing** defines the temporal structure of an animation, determining when an action begins, how long it lasts, and when it ends. It is measured in seconds or frames, according to the project's frame rate (FPS), and directly influences the perceived speed, weight, rhythm, and clarity of movement.

Animation duration should be adapted to its communicational purpose. Shorter durations can suit compact graphic accents and fast transitions, while longer durations allow complex movements and narrative information to be perceived more clearly.

The execution speed depends on the distance traveled and the time allocated to the movement. For the same displacement, fewer frames produce faster movements, while more frames result in slower transitions.

Timing must also account for movement complexity and audiovisual synchronization. Actions involving multiple stages, overlapping movements, or follow-through may require additional time. In video content, transitions may align with speech, music, or sound effects when the edit and message benefit from that relationship. Preserve readable holds and narrative continuity when a musical transient conflicts with comprehension.

#### 3.2.6 Spacing

**Spacing** defines how an element's position changes throughout an animation. While Timing determines the duration of an action, Spacing determines the spatial intervals between consecutive frames or animation samples, shaping the perceived speed and fluidity of movement.

The distribution of these intervals controls acceleration and deceleration without necessarily changing the total animation duration. Smaller intervals indicate slower movement, while larger intervals indicate faster movement.

- **Linear Spacing:** Maintains equal distances between consecutive positions, producing constant velocity and a mechanical, uniform movement.
- **Ease-In:** Gradually increases the distance between positions, creating acceleration.
- **Ease-Out:** Gradually decreases the distance between positions, creating deceleration.
- **Ease-In-Out:** Combines gradual acceleration and deceleration within the same movement.

#### 3.2.7 Rhythm & Consistency

**Rhythm** defines the temporal organization of visual events throughout an animation sequence. It is established through the variation between fast movements, smooth transitions, and strategic pauses (*holds*), creating a balanced visual cadence that guides the viewer's attention and improves information processing.

In motion design, rhythm also determines how elements enter, move, and exit the composition. Staggered animations (*staggering*) can establish visual hierarchy, while excessive simultaneous movements or repetitive transitions may compromise clarity and create visual monotony.

**Consistency** ensures that animations maintain coherent movement behaviors, timing patterns, and visual properties throughout a project. It involves using compatible easing curves, proportional durations, and consistent relationships between movement, acceleration, and perceived weight.

Elements belonging to the same visual system should follow recognizable motion patterns unless an intentional variation is used to emphasize a particular action or create visual contrast.

Together, Rhythm and Consistency establish the overall motion language of a composition. Rhythm provides dynamism and guides visual attention, while Consistency preserves visual unity, predictability, and coherence throughout the animation.

### 3.3 Anticipation

<details>
<summary>Original references · Anticipation</summary>

![Original Anticipation · Anticipation1.jpg](assets/anticipation/Anticipation1.jpg)

![Original Anticipation · anticipation_animation.gif](assets/anticipation/anticipation_animation.gif)

</details>

**Study check** · Reserve the first 26% of active time for the reverse move. Check the leftmost extent before committing to the crop.

[Motion preview](assets/studies/036-anticipation-1.gif) · [Annotated frames](assets/studies/036-anticipation-1.png) · [Five studies](examples/principles.md#anticipation)

#### 3.3.1 Concept

**Anticipation** is a fundamental principle of animation and motion design that introduces a preparatory action before the main movement. It signals an upcoming event, helping the viewer understand and anticipate the next transformation, impact, or displacement.

This preparation often involves a brief movement in the opposite direction of the main action, although it can also be expressed through compression, rotation, scaling, or a momentary pause. By introducing this intermediate stage, animation avoids abrupt transitions and creates more natural, readable, and visually engaging movements.

#### 3.3.2 Movement Preparation

**Movement Preparation** establishes the relationship between the preparatory action and the main movement. It creates a visual transition that makes the subsequent action feel more deliberate and physically convincing.

For example, before moving forward, a character may bend their knees or shift their body backward. Similarly, in motion graphics, a text element may briefly move backward, decrease in scale, or compress before expanding or moving across the screen.

The intensity and duration of anticipation should be proportional to the main action. Larger, faster, or more impactful movements generally benefit from more noticeable preparation, while subtle transitions require shorter and less pronounced anticipation.

#### 3.3.3 Visual Expectation

**Visual Expectation** describes how anticipation prepares the viewer to recognize and follow an upcoming action. By introducing a preliminary movement, the animation directs attention toward the element or area where the main event will occur.

This improves visual clarity, particularly in compositions containing multiple elements or rapid transitions. Anticipation can also create dramatic tension, reinforcing the viewer's expectations before confirming or deliberately subverting them to produce surprise.

#### 3.3.4 Applications

Anticipation can be applied across different motion design techniques and visual compositions:

- **2D and 3D Animation:** Uses preparatory movements before jumps, throws, impacts, and sudden changes in direction. It can be combined with *Squash and Stretch* to emphasize weight, flexibility, and physical behavior.
- **Motion Graphics & Kinetic Typography:** Applies subtle movements, scaling, compression, or reverse rotations before text elements, shapes, and graphic components enter, exit, or transform.
- **Transitions & Visual Effects:** Introduces brief preparatory movements before scene transitions, graphic expansions, object reveals, and visual impacts, making changes more readable and expressive.

### 3.4 Overshoot

<details>
<summary>Original references · Overshoot</summary>

![Original Overshoot · overshoot1.jpeg](assets/%20overshoot/overshoot1.jpeg)

![Original Overshoot · overshoot_animation.gif](assets/%20overshoot/overshoot_animation.gif)

</details>

**Study check** · Compare the first crossing of the orange target with the residual error. A higher frequency moves the first peak earlier.

[Motion preview](assets/studies/041-overshoot-1.gif) · [Annotated frames](assets/studies/041-overshoot-1.png) · [Five studies](examples/principles.md#overshoot)

#### 3.4.1 Concept

**Overshoot** is an animation principle in which an element temporarily moves beyond its intended final position, scale, or rotation before returning to its target state. This behavior creates a sense of momentum and elasticity, preventing movements from ending with abrupt or mechanically rigid stops.

Inspired by the behavior of physical systems, such as inertia and damped oscillation, overshoot reproduces the visual impression of an object retaining momentum as it approaches its destination. In digital animation, this effect can be created through keyframes, Bézier interpolation curves, or mathematical expressions that simulate oscillatory motion.

#### 3.4.2 Movement Beyond the Target

**Movement Beyond the Target** occurs when an animated element crosses its intended destination before reaching its maximum displacement. This additional movement creates a temporary deviation from the final position, emphasizing the momentum of the action.

The amplitude of the overshoot should be proportional to the visual intensity of the movement. Faster or more expressive transitions can benefit from more noticeable overshoot, while subtle movements generally require smaller deviations to preserve visual balance.

The maximum displacement marks the point where the element changes direction and begins its recovery. Controlling this point is essential to ensure that the movement feels intentional rather than uncontrolled.

#### 3.4.3 Recovery & Settling

After reaching its maximum displacement, the element moves back toward its intended final state. This phase, known as **Recovery & Settling**, establishes the transition from excess movement to visual stability.

Depending on the desired behavior, recovery can occur through a single return movement or through multiple progressively smaller oscillations.

- **Single Overshoot:** The element passes its target once and returns directly to its final position, creating a controlled and relatively restrained effect.
- **Elastic Settling:** The element oscillates around its target through progressively smaller movements until it reaches a stable state, producing a more flexible and expressive effect.

The duration and intensity of recovery should be carefully balanced with the overall timing of the animation. Excessive oscillation can distract from the main action, while an abrupt return may weaken the intended sense of elasticity.

#### 3.4.4 Applications

Overshoot can be applied across different animation techniques and visual compositions:

- **2D and 3D Animation:** Used in character movements, facial expressions, sudden stops, and landings. It can be combined with *Follow-Through and Overlapping Action* to reinforce weight, flexibility, and continuity.
- **Motion Graphics & Kinetic Typography:** Applied to the position, scale, and rotation of titles, logos, icons, and graphic elements, creating more expressive entrances, transitions, and visual impacts.
- **Transitions & Visual Effects:** Used in graphic expansions, object reveals, scene transitions, and animated elements that benefit from a more dynamic arrival and controlled settling behavior.

### 3.5 Motion Blur

<details>
<summary>Original references · Motion Blur</summary>

![Original Motion Blur · motionblur1.jpeg](assets/%20motion-blur/motionblur1.jpeg)

![Original Motion Blur · motion_blur_animation.gif](assets/%20motion-blur/motion_blur_animation.gif)

</details>

**Study check** · Compare the sharp marker with twelve exposure samples. Longer windows spread the same energy over more pixels.

[Motion preview](assets/studies/046-motion-blur-1.gif) · [Annotated frames](assets/studies/046-motion-blur-1.png) · [Five studies](examples/principles.md#motion-blur)

#### 3.5.1 Concept

**Motion Blur** is a visual effect that simulates the blur produced when an object moves during the exposure interval of a camera. Instead of recording a perfectly sharp position, the image captures a trace of the object's displacement, creating a directional blur along its trajectory.

In cinematography and photography, this phenomenon occurs naturally due to the finite exposure time of each frame, controlled by the camera's shutter speed or shutter angle. In computer-generated animation and motion design, motion blur is simulated during rendering or compositing to reproduce this visual behavior.

Without motion blur, fast-moving elements can appear rigid, disconnected, or visually stroboscopic, particularly when covering large distances between consecutive frames. Applying motion blur helps create smoother visual transitions and a more coherent perception of movement.

#### 3.5.2 Direction & Intensity

The visual behavior of **Motion Blur** is primarily determined by its direction and intensity.

**Direction** follows the movement trajectory of the animated element. Linear movements generally produce directional blur, while rotations, scaling, and curved trajectories can generate more complex patterns depending on the motion.

**Intensity** refers to the amount of blur applied to the moving element. It is influenced by movement speed, exposure duration, and the rendering settings used to calculate the effect.

Estimate exposure as `shutter_degrees / (360 × fps)`. At 24 fps with a 180° shutter, exposure is 1/48 s. A constant velocity of 960 px/s yields a 20 px streak. For rotation or acceleration, integrate positions across the exposure window. Double the temporal samples and compare edge stability. Keep sharp titles separate when blur compromises reading.

The intensity should be carefully controlled to maintain visual clarity. Excessive blur can compromise the readability of text, shapes, and other important visual elements.

#### 3.5.3 Speed & Perceived Motion

**Motion Blur** reinforces the perception of speed, direction, and continuity by visually connecting the positions occupied by an element during its movement.

When an object travels a considerable distance between consecutive frames, the transition may appear abrupt or fragmented. Motion blur helps soften these spatial discontinuities, making fast movements feel more fluid and visually coherent.

This effect is particularly useful in animations with rapid transitions, sudden camera movements, and pronounced changes in position. It can also emphasize impacts and acceleration, increasing the perceived energy of an action.

#### 3.5.4 Applications

Motion Blur can be applied across different animation techniques and audiovisual compositions:

- **Motion Graphics & Kinetic Typography:** Used in fast text entrances and exits, graphic transitions, rapid object displacement, and camera movements such as *Whip Pans*, creating smoother and more dynamic visual results.
- **3D Animation & Visual Effects (VFX):** Applied during rendering to simulate camera exposure and improve the visual integration of fast-moving objects, particles, vehicles, and characters.
- **2D Animation & Stylized Motion:** Reinterpreted through techniques such as *Smear Frames*, where elongated or distorted drawings represent rapid movement without relying exclusively on conventional blur effects.

### 3.6 Composition & Visual Hierarchy

<details>
<summary>Original references · Composition & Visual Hierarchy</summary>

![Original Composition & Visual Hierarchy · composition1.jpeg](assets/composition/composition1.jpeg)

![Original Composition & Visual Hierarchy · composition_animation.gif](assets/composition/composition_animation.gif)

</details>

**Study check** · Increase size and contrast on one node. Keep its neighbors stationary to separate emphasis from translation.

[Motion preview](assets/studies/051-composition-visual-hierarchy-1.gif) · [Annotated frames](assets/studies/051-composition-visual-hierarchy-1.png) · [Five studies](examples/principles.md#composition--visual-hierarchy)

#### 3.6.1 Concept

**Composition** refers to the deliberate arrangement of visual elements within a frame, including shapes, typography, images, colors, and negative space. It establishes the spatial structure of a scene, determining how elements relate to one another and how visual information is presented.

Unlike static graphic design, composition in motion design also involves temporal organization. Elements can enter, exit, change position, and transform throughout the sequence, requiring visual coherence and readability across different moments.

**Visual Hierarchy** establishes the relative importance of these elements, guiding the viewer's attention toward the most relevant information. Through the controlled use of visual and motion properties, it determines what should be perceived first, what provides secondary information, and what serves as supporting content.

#### 3.6.2 Visual Hierarchy

Visual hierarchy is established through a combination of graphic and temporal properties.

In the visual dimension, prominence can be controlled through **color contrast**, **size**, **typographic weight**, **position**, and **depth**. Larger elements, stronger contrasts, and distinctive visual characteristics can attract more attention than smaller or less prominent components.

In the temporal dimension, **movement becomes an additional hierarchy mechanism**. An animated element can naturally attract attention against a static background, while differences in speed, duration, and timing help distinguish primary actions from secondary movements.

## 4. Motion Design Techniques

The checks below refer to specific study settings. Choose production parameters from the brief. Each demo isolates one motion problem and uses synthetic content. Read the matching gallery note for assumptions and simplifications.

### 4.1 Movement & Transform Techniques

#### 4.1.1 Position Animation

<details>
<summary>Original references · Position Animation</summary>

![Original Position Animation · position1.gif](assets/movement-techniques/position/position1.gif)

![Original Position Animation · Position_Animation1.png](assets/movement-techniques/position/Position_Animation1.png)

</details>

Position Animation consists of translating an element through the Cartesian space of a composition (X and Y axes and, in three-dimensional environments, the Z axis) over time. Beyond simply changing its starting and ending coordinates, precise position control requires defining the spatial trajectory (motion path) and modulating velocity between keyframes. When applied independently, pure translation communicates direct displacement, scene entrances and exits, or structural alignment, serving as a foundation upon which other transformations can be layered to avoid mechanical or rigid movement.

**Study check** · Dots mark equal time intervals. Read wider gaps as faster travel and measure distances in composition pixels.

[Motion preview](assets/studies/056-position-animation-1.gif) · [Annotated frames](assets/studies/056-position-animation-1.png) · [Five studies](examples/movement.md#position-animation)

#### 4.1.2 Scale Animation

<details>
<summary>Original references · Scale Animation</summary>

![Original Scale Animation · scale-original.gif](assets/movement-techniques/scale/scale-original.gif)

![Original Scale Animation · scale-adjust-anchor-point.gif](assets/movement-techniques/scale/scale-adjust-anchor-point.gif)

</details>

Scale Animation changes the proportional or asymmetric dimensions of an object relative to its anchor point. Uniform scaling preserves the element's original aspect ratio and is widely used to simulate approach, recession, appearance (pop-in), or visual emphasis. Conversely, independently manipulating the width and height axes allows directional distortions that suggest elasticity, impact, or state transitions. These behaviors depend directly on the strategic positioning of the pivot point, which determines the direction from which the object expands or contracts.

**Study check** · The orange anchor stays fixed. Scale each point relative to that anchor before restoring its world position.

[Motion preview](assets/studies/061-scale-animation-1.gif) · [Annotated frames](assets/studies/061-scale-animation-1.png) · [Five studies](examples/movement.md#scale-animation)

#### 4.1.3 Rotation Animation

<details>
<summary>Original references · Rotation Animation</summary>

![Original Rotation Animation · rotation-foto.png](assets/movement-techniques/rotation/rotation-foto.png)

![Original Rotation Animation · rotation-animation.gif](assets/movement-techniques/rotation/rotation-animation.gif)

</details>

Rotation Animation controls the angular variation of an element around its anchor point, occurring either in a two-dimensional plane (Z axis) or across three-dimensional depth planes (X and Y axes). The precise choice of pivot determines the rotational behavior: a centered pivot suggests balance, gears, or rolling motion, while an offset pivot at one extremity creates pendulum-like movements, hinges, and organic articulation. In addition to adding dynamism to linear translations, rotation is essential for orienting elements along curves and simulating reactions to gravity or torque.

**Study check** · Track the white point around the orange pivot. Its travel distance is the radius multiplied by the swept angle in radians.

[Motion preview](assets/studies/066-rotation-animation-1.gif) · [Annotated frames](assets/studies/066-rotation-animation-1.png) · [Five studies](examples/movement.md#rotation-animation)

#### 4.1.4 Path Animation

<details>
<summary>Original references · Path Animation</summary>

![Original Path Animation · Path.png](assets/movement-techniques/path/Path.png)

![Original Path Animation · path-example.gif](assets/movement-techniques/path/path-example.gif)

</details>

Path Animation links an element's displacement to a predefined vector curve, frequently constructed using spatial Bézier curves. Unlike simple linear interpolation between two points, path-based movement allows elements to follow smooth arcs, orbits, waves, and complex trajectories with geometric precision. In this technique, velocity along the path can be controlled independently of the curve's shape. It is also possible to enable automatic orientation (auto-orient), allowing the object's forward axis to follow the tangent direction of its trajectory at each moment.

**Study check** · Orient the triangle using atan2 of the path derivative. Uniform horizontal speed gives variable speed along this curve.

[Motion preview](assets/studies/071-path-animation-1.gif) · [Annotated frames](assets/studies/071-path-animation-1.png) · [Five studies](examples/movement.md#path-animation)

#### 4.1.5 Follow-Through

<details>
<summary>Original references · Follow-Through</summary>

![Original Follow-Through · follow.gif](assets/movement-techniques/follow-through/follow.gif)

![Original Follow-Through · follow2.gif](assets/movement-techniques/follow-through/follow2.gif)

</details>

Follow-Through refers to the tendency of flexible, loose, or articulated parts of a body to continue moving even after the object's main body has stopped. Grounded in physical inertia, this principle prevents animation from appearing to stop abruptly against an invisible barrier. When a character or animated element suddenly stops, appendages such as hair, clothing, tails, or secondary layers continue moving beyond the stopping point before returning to their resting positions, conveying weight, flexibility, and material credibility.

**Study check** · The upper joint stops first. Measure decay on the last joint from the stop frame and allow time for the chain to settle.

[Motion preview](assets/studies/076-follow-through-1.gif) · [Annotated frames](assets/studies/076-follow-through-1.png) · [Five studies](examples/movement.md#follow-through)

#### 4.1.6 Overlapping Action

<details>
<summary>Original references · Overlapping Action</summary>

![Original Overlapping Action · overlapping.png](assets/movement-techniques/overlapping-action/overlapping.png)

![Original Overlapping Action · overlapping2.gif](assets/movement-techniques/overlapping-action/overlapping2.gif)

</details>

Overlapping Action establishes that different parts of the same object or group of elements do not begin, develop, or complete their movements on exactly the same frame. Rather than moving as a single, monolithic block, the elements exhibit intentional temporal offsets between the leading component and the responses of subordinate parts. This delay creates organic fluidity and causal hierarchy, clearly communicating which force drives the overall movement and how energy propagates through subsequent joints or layers over time.

**Study check** · Delay adjacent joints by a fraction of the active interval. Keep the final joint inside the available shot duration.

[Motion preview](assets/studies/081-overlapping-action-1.gif) · [Annotated frames](assets/studies/081-overlapping-action-1.png) · [Five studies](examples/movement.md#overlapping-action)

#### 4.1.7 Squash & Stretch

<details>
<summary>Original references · Squash & Stretch</summary>

![Original Squash & Stretch · squash-stretch1.gif](assets/movement-techniques/squash-stretch/squash-stretch1.gif)

![Original Squash & Stretch · squash-stretch2.jpg](assets/movement-techniques/squash-stretch/squash-stretch2.jpg)

</details>

Squash & Stretch involves the controlled deformation of an object to communicate its mass, rigidity, speed, and response to external forces while approximately preserving its apparent volume. Stylized flight may stretch a shape along its path. At impact, compress along the surface normal and expand tangentially. A vertical scale of 0.8 calls for a horizontal scale of 1.25 to conserve 2D area. For symmetric lateral expansion in 3D, multiply each lateral axis by 1/√0.8. Place the contact pivot on the surface to avoid sliding or penetration. The intensity of this deformation defines the perceived nature of the material: pronounced deformations suggest soft, rubber-like, or cartoonish objects, while subtle variations preserve the solidity of rigid materials.

**Study check** · Lock the contact point at frame 20. For a flat ellipse, scale width by the reciprocal of its height multiplier to preserve area.

[Motion preview](assets/studies/086-squash-stretch-1.gif) · [Annotated frames](assets/studies/086-squash-stretch-1.png) · [Five studies](examples/movement.md#squash--stretch)

#### 4.1.8 Secondary Motion

<details>
<summary>Original references · Secondary Motion</summary>

![Original Secondary Motion · secondary1.gif](assets/movement-techniques/secondary-motion/secondary1.gif)

![Original Secondary Motion · secondmotiongif.gif](assets/movement-techniques/secondary-motion/secondmotiongif.gif)

</details>

Secondary Motion encompasses complementary and subordinate actions that occur alongside the main action to enrich visual storytelling, reinforce movement intent, or add detail to an element's physical behavior. Unlike Overlapping Action — which concerns the temporal offset of connected parts within the same movement — Secondary Motion introduces an additional layer of action that supports the central focus without competing with it. Examples include arm swinging during a walk, particles released during a jump, or subtle oscillations accompanying a primary transition.

**Study check** · Time the burst to the central pass. Keep the particles smaller than the moving hexagon throughout their lifetime.

[Motion preview](assets/studies/091-secondary-motion-1.gif) · [Annotated frames](assets/studies/091-secondary-motion-1.png) · [Five studies](examples/movement.md#secondary-motion)

### 4.2 Kinetic Typography

<details>
<summary>Original references · Kinetic Typography</summary>

![Original Kinetic Typography · KT1.gif](assets/movement-techniques/KT1.gif)

</details>

Kinetic typography transforms text from a static reading element into an expressive visual component, in which motion behavior reinforces the semantic meaning, intonation, and rhythm of the message.

#### 4.2.1 Text Reveal

**Text Reveal** consists of gradually or suddenly revealing blocks of text, generally controlled by invisible spatial boundaries (masks). This allows words to appear on screen as if emerging from behind physical planes within a two-dimensional space.

**Study check** · Keep the type baseline fixed. Animate the coverage boundary and include the full glyph bounds at the last frame.

[Motion preview](assets/studies/096-text-reveal-1.gif) · [Annotated frames](assets/studies/096-text-reveal-1.png) · [Five studies](examples/type.md#text-reveal)

#### 4.2.2 Character-by-Character Animation

A technique based on segmenting the shaped text into animatable clusters, applying transformations such as position, scale, rotation, or opacity with a sequential temporal offset between each character.

**Study check** · Offset each glyph from a common cue. Preserve shaping clusters in scripts where characters share strokes.

[Motion preview](assets/studies/101-character-by-character-animation-1.gif) · [Annotated frames](assets/studies/101-character-by-character-animation-1.png) · [Five studies](examples/type.md#character-by-character-animation)

#### 4.2.3 Word-by-Word Animation

Groups characters into complete lexical units, prioritizing rapid readability and the semantic impact of key terms. It is widely used to accompany dynamic narration without fragmenting visual comprehension.

**Study check** · Reveal complete words. Budget a reading hold after the final word arrives and verify that no word changes line.

[Motion preview](assets/studies/106-word-by-word-animation-1.gif) · [Annotated frames](assets/studies/106-word-by-word-animation-1.png) · [Five studies](examples/type.md#word-by-word-animation)

#### 4.2.4 Line-by-Line Animation

Structures the entrance and exit of paragraphs or titles into distinct horizontal blocks, establishing reading hierarchy and a clean visual cadence. It is particularly suitable for editorial layouts and corporate presentations.

**Study check** · Resolve line breaks first. Stagger baselines in reading order and measure the final line against the bottom safe area.

[Motion preview](assets/studies/111-line-by-line-animation-1.gif) · [Annotated frames](assets/studies/111-line-by-line-animation-1.png) · [Five studies](examples/type.md#line-by-line-animation)

#### 4.2.5 Text Morphing

A process of vector interpolation or fluid distortion that transforms the geometry of one character or word directly into another glyph. It requires vertex compatibility or mesh manipulation (*mesh warp*) to prevent visual discontinuities.

**Study check** · Map five corresponding stroke vertices in order. Inspect the halfway silhouette for collapsed segments.

[Motion preview](assets/studies/116-text-morphing-1.gif) · [Annotated frames](assets/studies/116-text-morphing-1.png) · [Five studies](examples/type.md#text-morphing)

#### 4.2.6 Text Tracking Animation

Dynamically manipulates the uniform horizontal spacing (*tracking*) between the characters of a word, creating sensations of atmospheric expansion, dramatic tension, or kinetic compression before a transition.

**Study check** · Animate the advance between letters about the middle glyph. Check both outer edges at maximum tracking.

[Motion preview](assets/studies/121-text-tracking-animation-1.gif) · [Annotated frames](assets/studies/121-text-tracking-animation-1.png) · [Five studies](examples/type.md#text-tracking-animation)

#### 4.2.7 Typographic Masking

Uses the solid geometry of letters themselves as a clipping window (*matte*) to display videos, textures, or other moving graphic layers within their interior, integrating text and imagery into a single visual plane.

**Study check** · Keep the glyph alpha fixed while the stripe texture moves underneath. Inspect the counters at maximum contrast.

[Motion preview](assets/studies/126-typographic-masking-1.gif) · [Annotated frames](assets/studies/126-typographic-masking-1.png) · [Five studies](examples/type.md#typographic-masking)

#### 4.2.8 Kinetic Typography Synchronization

Aligns selected typographic events with meaningful audio cues such as phrase onsets, stressed syllables, musical accents, or transients. Choose a cue that supports the message; not every character or keyframe should snap to a waveform peak.

**Study check** · The orange playhead crosses synthetic cue markers. Snap emphasis peaks to the nearest delivery frame and report drift.

[Motion preview](assets/studies/131-kinetic-typography-synchronization-1.gif) · [Annotated frames](assets/studies/131-kinetic-typography-synchronization-1.png) · [Five studies](examples/type.md#kinetic-typography-synchronization)

### 4.3 Shape & Graphic Animation

<details>
<summary>Original references · Shape & Graphic Animation</summary>

![Original Shape & Graphic Animation · SGA1.gif](assets/movement-techniques/SGA1.gif)

</details>

Encompasses the mathematical and vector-based manipulation of geometric primitives and illustrations, forming a core part of motion design for video, title sequences, explainers, and branded graphics.

#### 4.3.1 Shape Morphing

A continuous transition between two distinct geometric shapes, such as transforming a circle into a square, calculated through the interpolation of their parametric properties or vector control points.

**Study check** · Interpolate radii at matching angles. Keep winding consistent and inspect the final corners for unwanted rounding.

[Motion preview](assets/studies/136-shape-morphing-1.gif) · [Annotated frames](assets/studies/136-shape-morphing-1.png) · [Five studies](examples/shapes.md#shape-morphing)

#### 4.3.2 Path Morphing

Directly modifies the vertex coordinates and tangents of Bézier curves within an open or closed path over time, allowing complex organic and asymmetrical transformations.

**Study check** · Interpolate corresponding samples along an open path. The orange dots track positions along the changing contour.

[Motion preview](assets/studies/141-path-morphing-1.gif) · [Annotated frames](assets/studies/141-path-morphing-1.png) · [Five studies](examples/shapes.md#path-morphing)

#### 4.3.3 Stroke Animation

Animates the visual properties of a vector outline, including stroke width, line cap style, dashes, and offset, without modifying the underlying path geometry.

**Study check** · Rotate the dash phase while increasing width inward. Check the inner radius at the thickest frame.

[Motion preview](assets/studies/146-stroke-animation-1.gif) · [Annotated frames](assets/studies/146-stroke-animation-1.png) · [Five studies](examples/shapes.md#stroke-animation)

#### 4.3.4 Trim Paths

Parametrically controls the starting (*Start*) and ending (*End*) points of a vector path's rendered stroke, allowing lines to grow, retract, or trace complex circuits with mathematical precision.

**Study check** · Advance the visible endpoint along the sampled path. Reparameterize by arc length when the drawing speed must be uniform.

[Motion preview](assets/studies/151-trim-paths-1.gif) · [Annotated frames](assets/studies/151-trim-paths-1.png) · [Five studies](examples/shapes.md#trim-paths)

#### 4.3.5 Shape Deformation

Applies mathematical modifiers — such as twisting (*twist*), waving (*wave*), zigzag patterns, or mesh distortion — to vector layers to simulate elasticity, impact, or non-rigid physical behavior.

**Study check** · Apply the same vertical offset to both edges of the band. Measure amplitude against the upper and lower crop margins.

[Motion preview](assets/studies/156-shape-deformation-1.gif) · [Annotated frames](assets/studies/156-shape-deformation-1.png) · [Five studies](examples/shapes.md#shape-deformation)

#### 4.3.6 Liquid Motion

An animation style, created through frame-by-frame or vector-based techniques, characterized by fluid shapes, merging and separating droplets (the *metaball* effect), and exaggerated arcs, simulating the surface tension and viscosity of liquids.

**Study check** · Threshold the sum of radial fields. The outline joins before the centers coincide and separates on the return pass.

[Motion preview](assets/studies/161-liquid-motion-1.gif) · [Annotated frames](assets/studies/161-liquid-motion-1.png) · [Five studies](examples/shapes.md#liquid-motion)

#### 4.3.7 Line Drawing Animation

A technique that emulates the manual act of drawing or handwriting in real time, combining sequential Trim Paths with smooth acceleration curves to reveal complex line-based illustrations.

**Study check** · Reveal samples in stroke order. At each reversal the orange pen must stay on the visible endpoint.

[Motion preview](assets/studies/166-line-drawing-animation-1.gif) · [Annotated frames](assets/studies/166-line-drawing-animation-1.png) · [Five studies](examples/shapes.md#line-drawing-animation)

#### 4.3.8 Repeater Animation

Procedurally generates multiple copies of the same vector shape from a single node, allowing synchronized radial displacement, cascading scaling, and kaleidoscopic rotations.

**Study check** · Divide a turn by the copy count. Apply a shared phase after the per-copy angular offset.

[Motion preview](assets/studies/171-repeater-animation-1.gif) · [Annotated frames](assets/studies/171-repeater-animation-1.png) · [Five studies](examples/shapes.md#repeater-animation)

### 4.4 Reveal & Masking Techniques

<details>
<summary>Original references · Reveal & Masking Techniques</summary>

![Original Reveal & Masking Techniques · RMT1.jpg](assets/movement-techniques/RMT1.jpg)

</details>

These techniques rely on selectively controlling pixel visibility through alpha channels, luminance, or boundary geometries. They are essential for clean compositions and non-destructive visual reveals.

#### 4.4.1 Mask Reveal

Uses a closed vector path applied directly to a layer to define its visible area. The content is gradually revealed by animating the layer's position or the mask's vertices.

**Study check** · Expand the mask from the center while the two plates animate independently. Test corner coverage at full scale.

[Motion preview](assets/studies/176-mask-reveal-1.gif) · [Annotated frames](assets/studies/176-mask-reveal-1.png) · [Five studies](examples/masks.md#mask-reveal)

#### 4.4.2 Clipping Mask

Establishes a hierarchical relationship in which a lower layer acts as a physical boundary for one or more upper layers, restricting their rendering to the opaque pixel boundaries of the base layer.

**Study check** · Translate the image inside a fixed silhouette. Check that moving pixels never cross the clip boundary.

[Motion preview](assets/studies/181-clipping-mask-1.gif) · [Annotated frames](assets/studies/181-clipping-mask-1.png) · [Five studies](examples/masks.md#clipping-mask)

#### 4.4.3 Wipe Transition

A linear, angular, or radial sweep that replaces one image with another through the movement of a sharp or softened dividing edge (*feather*) across the frame.

**Study check** · Project each pixel onto a unit sweep vector. Normalize using the extreme projected corners to cover the whole frame.

[Motion preview](assets/studies/186-wipe-transition-1.gif) · [Annotated frames](assets/studies/186-wipe-transition-1.png) · [Five studies](examples/masks.md#wipe-transition)

#### 4.4.4 Track Matte

Use a separate source layer to drive target coverage. Select the source explicitly when the renderer supports it, or follow its stack-order rule. This allows the masking element to have its own transformations and complex animations without affecting the geometry of the revealed content.

**Study check** · Translate and rotate the matte in composition space. The motion of the revealed layer remains independent.

[Motion preview](assets/studies/191-track-matte-1.gif) · [Annotated frames](assets/studies/191-track-matte-1.png) · [Five studies](examples/masks.md#track-matte)

#### 4.4.5 Alpha Matte

A variation of Track Matte that exclusively uses the transparency information (Alpha channel) of the controlling layer to determine which areas of the underlying layer are displayed or hidden.

**Study check** · Multiply source alpha by matte coverage. Compare the center at frame 18 with the dark background outside the matte.

[Motion preview](assets/studies/196-alpha-matte-1.gif) · [Annotated frames](assets/studies/196-alpha-matte-1.png) · [Five studies](examples/masks.md#alpha-matte)

#### 4.4.6 Luma Matte

A variation of Track Matte that converts the luminance values (brightness) of the controlling layer into opacity levels. Absolute white reveals 100% of the image, black completely hides it, and gray values produce varying degrees of transparency.

**Study check** · Map a moving gray ramp to coverage. Higher gain narrows the region of partial transparency.

[Motion preview](assets/studies/201-luma-matte-1.gif) · [Annotated frames](assets/studies/201-luma-matte-1.png) · [Five studies](examples/masks.md#luma-matte)

#### 4.4.7 Radial Reveal

A reveal that expands from a central point in a circular or angular fan-shaped pattern, similar to a clock hand. It is useful for video graphics such as radar displays, dashboards, and circular infographics.

**Study check** · Grow the radius until the farthest corner is inside the circle. An off-center origin requires more travel.

[Motion preview](assets/studies/206-radial-reveal-1.gif) · [Annotated frames](assets/studies/206-radial-reveal-1.png) · [Five studies](examples/masks.md#radial-reveal)

#### 4.4.8 Split Reveal

Symmetrically or asymmetrically divides the visual plane, with two or more masks moving in opposite directions from a central axis to reveal the main element.

**Study check** · Use absolute distance from the dividing line. Both edges must travel outward at the same rate.

[Motion preview](assets/studies/211-split-reveal-1.gif) · [Annotated frames](assets/studies/211-split-reveal-1.png) · [Five studies](examples/masks.md#split-reveal)

### 4.5 Transition Techniques

<details>
<summary>Original references · Transition Techniques</summary>

![Original Transition Techniques · TT1.gif](assets/movement-techniques/TT1.gif)

</details>

Visual and narrative mechanisms responsible for connecting distinct shots, maintaining spatial, rhythmic, or conceptual continuity between scenes.

#### 4.5.1 Cut Transition

An instantaneous change from one shot to another without intermediate frames. Its effectiveness in motion design depends on cutting during movement (*cut on action*) or synchronizing the cut with the audio rhythm.

**Study check** · Switch the active plate on the specified frame. Step across the cut to confirm there is no blended frame.

[Motion preview](assets/studies/216-cut-transition-1.gif) · [Annotated frames](assets/studies/216-cut-transition-1.png) · [Five studies](examples/transitions.md#cut-transition)

#### 4.5.2 Whip Pan

A simulated, extremely fast horizontal or vertical camera movement between two scenes, accompanied by intense directional motion blur (*directional blur*) to conceal the exact cut point.

**Study check** · Follow one screen direction across both plates. Sample along the travel vector around the fastest part of the pan.

[Motion preview](assets/studies/221-whip-pan-1.gif) · [Annotated frames](assets/studies/221-whip-pan-1.png) · [Five studies](examples/transitions.md#whip-pan)

#### 4.5.3 Zoom Transition

A continuous, accelerated approach or recession between scenes, in which the final focal point of shot A geometrically aligns with the starting point of shot B, creating a sensation of spatial immersion.

**Study check** · Keep the focal point centered during magnification. Switch plates at maximum crop and inspect resolution at the peak.

[Motion preview](assets/studies/226-zoom-transition-1.gif) · [Annotated frames](assets/studies/226-zoom-transition-1.png) · [Five studies](examples/transitions.md#zoom-transition)

#### 4.5.4 Spin Transition

An accelerated rotation around the Z axis (or three-dimensional axes), combined with radial blur and optical distortion along the edges, connecting two compositions through a shared angular momentum.

**Study check** · Maintain angular direction through the edit. Check uncovered corners and add overscan when edge fill is unacceptable.

[Motion preview](assets/studies/231-spin-transition-1.gif) · [Annotated frames](assets/studies/231-spin-transition-1.png) · [Five studies](examples/transitions.md#spin-transition)

#### 4.5.5 Match Cut

A conceptual and visual transition that connects two distinct shots through an exact correspondence of shape, color, screen position, or motion vector between an object in the current scene and another in the following scene.

**Study check** · Hold the circular silhouette and screen position across the edit. Change the interior detail on the cut frame.

[Motion preview](assets/studies/236-match-cut-1.gif) · [Annotated frames](assets/studies/236-match-cut-1.png) · [Five studies](examples/transitions.md#match-cut)

#### 4.5.6 Morph Transition

A fluid transformation in which the graphic elements of the outgoing scene deform, stretch, and reorganize directly into the structural elements of the incoming scene, eliminating the perception of a conventional shot change.

**Study check** · Separate a coincident cluster into a ring. Animate radius and spacing together to control the negative space.

[Motion preview](assets/studies/241-morph-transition-1.gif) · [Annotated frames](assets/studies/241-morph-transition-1.png) · [Five studies](examples/transitions.md#morph-transition)

#### 4.5.7 Glitch Transition

An aesthetic interruption that simulates digital signal failures, RGB channel displacement, compression artifacts, and horizontal distortions (*scanlines*) to conceal scene changes with an aggressive or technological visual style.

**Study check** · Displace horizontal slices around the cut. Restore the original alignment before the next reading hold.

[Motion preview](assets/studies/246-glitch-transition-1.gif) · [Annotated frames](assets/studies/246-glitch-transition-1.png) · [Five studies](examples/transitions.md#glitch-transition)

#### 4.5.8 Liquid Transition

Uses graphic layers with fluid and organic behavior that invade the screen from its edges or center, filling the entire frame before dissipating and revealing the next scene.

**Study check** · Sweep a sinusoidal boundary past both edges. Allocate extra travel equal to the amplitude on each side.

[Motion preview](assets/studies/251-liquid-transition-1.gif) · [Annotated frames](assets/studies/251-liquid-transition-1.png) · [Five studies](examples/transitions.md#liquid-transition)

#### 4.5.9 Seamless Transition

Constructs a continuous environment, generally within a 2.5D or 3D space, where the camera moves uninterruptedly from one setting to another without perceptible cuts, unifying the narrative into a virtual continuous shot.

**Study check** · Move adjacent plates as a single strip. Check that one trailing edge meets the next leading edge on every frame.

[Motion preview](assets/studies/256-seamless-transition-1.gif) · [Annotated frames](assets/studies/256-seamless-transition-1.png) · [Five studies](examples/transitions.md#seamless-transition)

#### 4.5.10 Shape-Based Transition

Uses geometric primitives, such as circles, bands, and polygons, that scale, rotate, or cross the screen in succession to temporarily cover the frame and replace the underlying content.

**Study check** · Repeat the sweep in local stripe coordinates. Inspect the narrowest gaps for flicker at delivery resolution.

[Motion preview](assets/studies/261-shape-based-transition-1.gif) · [Annotated frames](assets/studies/261-shape-based-transition-1.png) · [Five studies](examples/transitions.md#shape-based-transition)

### 4.6 Camera & Cinematic Techniques

<details>
<summary>Original references · Camera & Cinematic Techniques</summary>

![Original Camera & Cinematic Techniques · CCT1.gif](assets/movement-techniques/CCT1.gif)

</details>

Simulate the optical and mechanical properties of real cinematic cameras within digital two-dimensional, 2.5D, or three-dimensional environments.

#### 4.6.1 Camera Pan

A horizontal rotation of the virtual camera around its vertical axis without translating its position. In a 3D coordinate system, state which axis is vertical rather than assuming Y-up.

**Study check** · Rotate the viewing direction about a fixed center. Observe the change in horizontal spacing near the edges.

[Motion preview](assets/studies/266-camera-pan-1.gif) · [Annotated frames](assets/studies/266-camera-pan-1.png) · [Five studies](examples/camera.md#camera-pan)

#### 4.6.2 Camera Tilt

A vertical rotation of the virtual camera around its horizontal axis without translating its position. State the renderer coordinate convention because X-up, Y-up, and Z-up systems differ.

**Study check** · Rotate around the horizontal camera axis. Track the horizon as the viewing direction shifts.

[Motion preview](assets/studies/271-camera-tilt-1.gif) · [Annotated frames](assets/studies/271-camera-tilt-1.png) · [Five studies](examples/camera.md#camera-tilt)

#### 4.6.3 Camera Zoom

An animated change in lens focal length or field of view while the camera position stays fixed. This changes framing and magnification; unlike a dolly, it does not create camera translation parallax.

**Study check** · Increase focal length at a fixed viewpoint. All projected offsets from the optical center scale by the same ratio.

[Motion preview](assets/studies/276-camera-zoom-1.gif) · [Annotated frames](assets/studies/276-camera-zoom-1.png) · [Five studies](examples/camera.md#camera-zoom)

#### 4.6.4 Dolly Movement

A physical displacement of the virtual camera along the Z axis, moving toward or away from the subject and altering three-dimensional perspective and spatial relationships between scene elements.

**Study check** · Move forward in scene units. Compare the near cyan shapes with the far blue shapes as their apparent sizes diverge.

[Motion preview](assets/studies/281-dolly-movement-1.gif) · [Annotated frames](assets/studies/281-dolly-movement-1.png) · [Five studies](examples/camera.md#dolly-movement)

#### 4.6.5 Tracking Shot

A camera translation that follows a moving subject to maintain a chosen framing. The camera may match the subject velocity, lag, lead, or reframe intentionally; specify the desired screen-space relationship.

**Study check** · Translate the camera and the orange subject together. Use the fixed center as a registration check.

[Motion preview](assets/studies/286-tracking-shot-1.gif) · [Annotated frames](assets/studies/286-tracking-shot-1.png) · [Five studies](examples/camera.md#tracking-shot)

#### 4.6.6 Orbit Camera

A circular or elliptical camera trajectory around a central point of interest (*Point of Interest*), revealing the three-dimensional volume and multiple angles of the observed object.

**Study check** · Rotate about the orange target. Check near objects for temporary occlusion as the viewing angle changes.

[Motion preview](assets/studies/291-orbit-camera-1.gif) · [Annotated frames](assets/studies/291-orbit-camera-1.png) · [Five studies](examples/camera.md#orbit-camera)

#### 4.6.7 Parallax Effect

An optical illusion of depth achieved by distributing 2D layers at different distances along the Z axis. As the camera moves, closer planes shift faster than more distant ones.

**Study check** · For a lateral camera move, apparent travel scales with inverse depth. Compare layers at distances 5, 8 and 11.

[Motion preview](assets/studies/296-parallax-effect-1.gif) · [Annotated frames](assets/studies/296-parallax-effect-1.png) · [Five studies](examples/camera.md#parallax-effect)

#### 4.6.8 Depth of Field

Simulates limited depth of field using focus distance, aperture, focal length, sensor or render format, and circle of confusion. Objects outside the focus range blur progressively; do not describe this as a single binary sharp/blur plane.

**Study check** · Rack focus from back to front. These layer blurs approximate defocus and expose the order of the focus planes.

[Motion preview](assets/studies/301-depth-of-field-1.gif) · [Annotated frames](assets/studies/301-depth-of-field-1.png) · [Five studies](examples/camera.md#depth-of-field)

#### 4.6.9 Camera Shake

Applies irregular micro-oscillations to the camera's position and rotation, using mathematical expressions or procedural noise to simulate handheld operation, physical impacts, or seismic tremors.

**Study check** · Window two angular oscillations so they settle at both ends. Check peak excursion against available overscan.

[Motion preview](assets/studies/306-camera-shake-1.gif) · [Annotated frames](assets/studies/306-camera-shake-1.png) · [Five studies](examples/camera.md#camera-shake)

### 4.7 Particle & Procedural Animation

<details>
<summary>Original references · Particle & Procedural Animation</summary>

![Original Particle & Procedural Animation · PPA1.gif](assets/movement-techniques/PPA1.gif)

</details>

Replaces manual frame-by-frame animation with systems based on mathematical rules, algorithms, and physical simulations to generate complex and organic phenomena.

#### 4.7.1 Particle Systems

A system that manages many individual elements, such as sprites, points, or meshes, through a lifecycle that can include emission, motion, appearance changes, collisions, and death. Particle count depends on the design and performance budget; a system need not contain thousands.

**Study check** · Map normalized particle age to radius. Spread births over a cycle so the population stays constant.

[Motion preview](assets/studies/311-particle-systems-1.gif) · [Annotated frames](assets/studies/311-particle-systems-1.png) · [Five studies](examples/particles.md#particle-systems)

#### 4.7.2 Particle Emitters

Geometric sources, such as points, boxes, spheres, or custom layers, responsible for generating and projecting particles into space through defined parameters, including birth rate, initial velocity, and emission angle.

**Study check** · Sample directions inside a cone. Keep speed and lifetime fixed to isolate the emission angle.

[Motion preview](assets/studies/316-particle-emitters-1.gif) · [Annotated frames](assets/studies/316-particle-emitters-1.png) · [Five studies](examples/particles.md#particle-emitters)

#### 4.7.3 Particle Trails

Continuously generates linear or volumetric trails left by the movement of primary emitting particles, creating light ribbons, dense smoke, or aerodynamic trajectories.

**Study check** · Sample earlier positions of each emitter. Reduce trail radius with age and keep the current position bright.

[Motion preview](assets/studies/321-particle-trails-1.gif) · [Annotated frames](assets/studies/321-particle-trails-1.png) · [Five studies](examples/particles.md#particle-trails)

#### 4.7.4 Physics-Based Animation

A dynamic simulation governed by the laws of classical mechanics, including gravity, rigid-body collisions, friction, mass, and elasticity. Movement results from the interaction of forces rather than manually defined keyframes.

**Study check** · Integrate constant gravity between contacts. Each rebound reaches the previous height times restitution squared.

[Motion preview](assets/studies/326-physics-based-animation-1.gif) · [Annotated frames](assets/studies/326-physics-based-animation-1.png) · [Five studies](examples/particles.md#physics-based-animation)

#### 4.7.5 Procedural Motion

Animation governed entirely by mathematical expressions, algorithms, or logical nodes, such as sine waves or proportional constraints, allowing global adjustments without individually reanimating keyframes.

**Study check** · Evaluate displacement from position and absolute phase. Check that the right edge continues the same wave.

[Motion preview](assets/studies/331-procedural-motion-1.gif) · [Annotated frames](assets/studies/331-procedural-motion-1.png) · [Five studies](examples/particles.md#procedural-motion)

#### 4.7.6 Randomized Motion

Introduces controlled pseudorandom variables (*seed*) into parameters such as scale, position, or start time, allowing groups of identical elements to exhibit natural rather than mechanical behavior.

**Study check** · Reuse the same random sample per particle. Vary the delay range while keeping the final positions fixed.

[Motion preview](assets/studies/336-randomized-motion-1.gif) · [Annotated frames](assets/studies/336-randomized-motion-1.png) · [Five studies](examples/particles.md#randomized-motion)

#### 4.7.7 Noise-Based Animation

Uses coherent noise algorithms, such as Perlin Noise or Simplex Noise, to generate smooth, continuous, and organic variations in movement, atmospheric turbulence, or surface deformation.

**Study check** · Combine phase-shifted harmonics at decreasing amplitudes. Inspect small ripples without changing the fundamental.

[Motion preview](assets/studies/341-noise-based-animation-1.gif) · [Annotated frames](assets/studies/341-noise-based-animation-1.png) · [Five studies](examples/particles.md#noise-based-animation)

#### 4.7.8 Fluid Simulation

Uses advanced computational fluid dynamics (CFD) calculations to simulate the realistic physical behavior of liquids, smoke, fire, and gases interacting with obstacles and force fields.

**Study check** · Advect tracers in a prescribed horizontal shear field. Compare the bent guide lines with the particles at each height.

[Motion preview](assets/studies/346-fluid-simulation-1.gif) · [Annotated frames](assets/studies/346-fluid-simulation-1.png) · [Five studies](examples/particles.md#fluid-simulation)

### 4.8 3D Motion Techniques

<details>
<summary>Original references · 3D Motion Techniques</summary>

![Original 3D Motion Techniques · 3DMT2.gif](assets/movement-techniques/3DMT2.gif)

![Original 3D Motion Techniques · 3DMT1.gif](assets/movement-techniques/3DMT1.gif)

</details>

Explore the complete Euclidean space (X, Y, and Z axes), adding volume, physically based shading, realistic perspective, and complex spatial interactions to motion design.

#### 4.8.1 3D Object Animation

Manipulates the spatial transformations and deformations of three-dimensional polygonal meshes, accounting for center of gravity, pivot points, and occlusion interactions with other objects.

**Study check** · Rotate a solid about its center. Project after orientation and resolve visible faces by depth.

[Motion preview](assets/studies/351-3d-object-animation-1.gif) · [Annotated frames](assets/studies/351-3d-object-animation-1.png) · [Five studies](examples/spatial.md#3d-object-animation)

#### 4.8.2 3D Camera Movement

Enables unrestricted navigation of virtual cameras within complete three-dimensional environments, using smooth motion curves (*splines*) to explore depth, monumental scale, and cinematic framing.

**Study check** · Combine lateral travel with changing orientation. Watch the orange target drift as the two motions interact.

[Motion preview](assets/studies/356-3d-camera-movement-1.gif) · [Annotated frames](assets/studies/356-3d-camera-movement-1.png) · [Five studies](examples/spatial.md#3d-camera-movement)

#### 4.8.3 Extrusion Animation

Dynamically converts two-dimensional vector shapes into three-dimensional volumes through depth projection (*extrusion*) and beveling, animating the growth of thickness over time.

**Study check** · Increase the local half-depth before rotation. The projected side face should widen while the front stays planar.

[Motion preview](assets/studies/361-extrusion-animation-1.gif) · [Annotated frames](assets/studies/361-extrusion-animation-1.png) · [Five studies](examples/spatial.md#extrusion-animation)

#### 4.8.4 3D Typography

Applies volume, bevels, physical textures, and realistic lighting to typographic characters, allowing letters to interact physically with one another, cast shadows, and rotate in three-dimensional space.

**Study check** · Offset a stack of glyph silhouettes around the face. Inspect the counters where the apparent side wall is thickest.

[Motion preview](assets/studies/366-3d-typography-1.gif) · [Annotated frames](assets/studies/366-3d-typography-1.png) · [Five studies](examples/spatial.md#3d-typography)

#### 4.8.5 Lighting Animation

Dynamically moves and modifies the intensity, color temperature, and angle of virtual light sources, including point, directional, and area lights, to sculpt volumes, reveal silhouettes, and guide dramatic focus.

**Study check** · Move a directional light across a sphere. Follow the diffuse terminator and the smaller specular highlight.

[Motion preview](assets/studies/371-lighting-animation-1.gif) · [Annotated frames](assets/studies/371-lighting-animation-1.png) · [Five studies](examples/spatial.md#lighting-animation)

#### 4.8.6 Material Animation

Animates the physical surface properties of materials (*PBR shaders*), including roughness, metallic reflectivity, transparency, light emission, and texture displacement over time.

**Study check** · Compare Blinn highlights under a moving light. A higher exponent concentrates the highlight in a smaller region.

[Motion preview](assets/studies/376-material-animation-1.gif) · [Annotated frames](assets/studies/376-material-animation-1.png) · [Five studies](examples/spatial.md#material-animation)

#### 4.8.7 Rigging & Character Animation

Creates hierarchical skeletons (*bones/joints*) and forward and inverse kinematics controllers (FK/IK) within characters or articulated objects, enabling fluid anatomical or mechanical movements.

**Study check** · Propagate joint offsets from root to tip. Keep each segment at 75 pixels and check the endpoint at full extension.

[Motion preview](assets/studies/381-rigging-character-animation-1.gif) · [Annotated frames](assets/studies/381-rigging-character-animation-1.png) · [Five studies](examples/spatial.md#rigging--character-animation)

#### 4.8.8 3D Scene Transitions

Spatial transitions that use the rotation of three-dimensional environments, movement through geometric portals, or modular rearrangement of 3D blocks to switch between distinct scenes.

**Study check** · Attach scene markers to neighboring faces. A quarter turn exchanges their visibility through geometric occlusion.

[Motion preview](assets/studies/386-3d-scene-transitions-1.gif) · [Annotated frames](assets/studies/386-3d-scene-transitions-1.png) · [Five studies](examples/spatial.md#3d-scene-transitions)

### 4.9 Visual Effects & Compositing

<details>
<summary>Original references · Visual Effects & Compositing</summary>

![Original Visual Effects & Compositing · VEC1.GIF](assets/movement-techniques/VEC1.GIF)

</details>

The final process of integration, optical treatment, and aesthetic refinement that unifies different rendered layers into a cohesive, cinematic image.

#### 4.9.1 Glitch Effects

Stylized simulation of electronic failures, data corruption, pixel block displacement, and electromagnetic interference to add visual tension and a contemporary digital aesthetic.

**Study check** · Envelope horizontal offsets over time. Compare the displaced letter edges with the intact first frame.

[Motion preview](assets/studies/391-glitch-effects-1.gif) · [Annotated frames](assets/studies/391-glitch-effects-1.png) · [Five studies](examples/effects.md#glitch-effects)

#### 4.9.2 Chromatic Aberration

Intentional separation of the red, green, and blue color channels (RGB) along high-contrast image edges, emulating the imperfect refraction of real optical lenses.

**Study check** · Shift red and blue in opposite directions while green stays registered. Inspect the brightest vertical edges.

[Motion preview](assets/studies/396-chromatic-aberration-1.gif) · [Annotated frames](assets/studies/396-chromatic-aberration-1.png) · [Five studies](examples/effects.md#chromatic-aberration)

#### 4.9.3 Glow & Bloom

A soft luminous expansion around the brightest areas of a composition, simulating light scattering through a camera lens and adding atmosphere, energy, and depth to emissive elements.

**Study check** · Blur a copy of the type mask and screen the tinted result over the sharp original. Protect the counters.

[Motion preview](assets/studies/401-glow-bloom-1.gif) · [Annotated frames](assets/studies/401-glow-bloom-1.png) · [Five studies](examples/effects.md#glow--bloom)

#### 4.9.4 Light Leaks

Composite a moving light pattern over a plate. For opaque normalized channels, Screen gives 1 − (1 − A)(1 − B), while Add gives A + B before clipping or tone mapping. Record the working color space and inspect bright edges.

**Study check** · Sweep a warm light profile over the title. Check that the underlying letter edges remain readable.

[Motion preview](assets/studies/406-light-leaks-1.gif) · [Annotated frames](assets/studies/406-light-leaks-1.png) · [Five studies](examples/effects.md#light-leaks)

#### 4.9.5 Distortion Effects

Spatially alters image pixels through virtual lenses, thermal ripples, turbulence, or spherical aberrations to simulate energetic impacts or atmospheric refraction.

**Study check** · Offset the vertical sample coordinate with a traveling sine wave. Check the cap height and baseline together.

[Motion preview](assets/studies/411-distortion-effects-1.gif) · [Annotated frames](assets/studies/411-distortion-effects-1.png) · [Five studies](examples/effects.md#distortion-effects)

#### 4.9.6 Displacement Mapping

Sample the input at an offset from each output pixel. For a two-channel map use `offset = (2 × RG − 1) × amplitude_px` with neutral gray at 0.5. Declare border sampling and interpolation. A scalar map needs a direction or separate gains for X and Y.

**Study check** · Use a two-dimensional map to offset horizontal sample coordinates. A zero displacement leaves the source registered.

[Motion preview](assets/studies/416-displacement-mapping-1.gif) · [Annotated frames](assets/studies/416-displacement-mapping-1.png) · [Five studies](examples/effects.md#displacement-mapping)

#### 4.9.7 Green Screen & Chroma Key

Isolates and selectively removes a specific color range, generally green or blue, through keying algorithms, allowing live-action footage to be integrated into graphic scenes and virtual environments.

**Study check** · Compare the green backing with the composite after frame 20. This ideal silhouette isolates edge coverage from spill.

[Motion preview](assets/studies/421-green-screen-chroma-key-1.gif) · [Annotated frames](assets/studies/421-green-screen-chroma-key-1.png) · [Five studies](examples/effects.md#green-screen--chroma-key)

#### 4.9.8 Layer Compositing

Structurally and mathematically organizes multiple visual layers using blending modes (*Blend Modes*), color correction, film grain, and tonal adjustments to ensure visual unity.

**Study check** · Screen each layer over the previous result. Observe the overlap brighten as the blend amount increases.

[Motion preview](assets/studies/426-layer-compositing-1.gif) · [Annotated frames](assets/studies/426-layer-compositing-1.png) · [Five studies](examples/effects.md#layer-compositing)

### 4.10 Data Visualization Animation

<details>
<summary>Original references · Data Visualization Animation</summary>

![Original Data Visualization Animation · DVA1.gif](assets/movement-techniques/DVA1.gif)

</details>

Transforms statistical datasets and abstract metrics into clear, precise, and immediately understandable visual narratives.

#### 4.10.1 Animated Charts

Temporally structures statistical charts so that axes, legends, and data series appear according to a visual hierarchy, guiding the viewer's attention from the underlying structure to the results.

**Study check** · Stage the axes before revealing bars from left to right. Compare heights only after all bars have settled.

[Motion preview](assets/studies/431-animated-charts-1.gif) · [Annotated frames](assets/studies/431-animated-charts-1.png) · [Five studies](examples/data.md#animated-charts)

#### 4.10.2 Bar Chart Animation

Progressively grows vertical or horizontal bars from the zero baseline to their final values, using smooth deceleration curves (*Ease Out*) to emphasize magnitude comparisons.

**Study check** · Grow all five bars from the same zero baseline. Each unit occupies 14 scene pixels on the fixed scale.

[Motion preview](assets/studies/436-bar-chart-animation-1.gif) · [Annotated frames](assets/studies/436-bar-chart-animation-1.png) · [Five studies](examples/data.md#bar-chart-animation)

#### 4.10.3 Line Chart Animation

Continuously draws trend lines along the time axis using techniques such as Trim Paths, frequently accompanied by highlighted data points and filled areas that reveal historical variations and peaks.

**Study check** · Connect samples in category order. Reveal along the horizontal axis so each interval receives equal time.

[Motion preview](assets/studies/441-line-chart-animation-1.gif) · [Annotated frames](assets/studies/441-line-chart-animation-1.png) · [Five studies](examples/data.md#line-chart-animation)

#### 4.10.4 Pie & Donut Chart Animation

Sequentially or simultaneously fills angular sectors in proportion to their represented percentages, using emphasis animations such as radial offsets to isolate specific segments.

**Study check** · Scale all sweep angles together. The center shows the final total and the legend lists component values.

[Motion preview](assets/studies/446-pie-donut-chart-animation-1.gif) · [Annotated frames](assets/studies/446-pie-donut-chart-animation-1.png) · [Five studies](examples/data.md#pie--donut-chart-animation)

#### 4.10.5 Number Counter Animation

Dynamically increments numerical values through mathematical expressions or slider controls, synchronized with the visual growth of charts to reinforce quantitative precision.

**Study check** · Compute the displayed integer and the indicator from the same progress. Round only at the formatting step.

[Motion preview](assets/studies/451-number-counter-animation-1.gif) · [Annotated frames](assets/studies/451-number-counter-animation-1.png) · [Five studies](examples/data.md#number-counter-animation)

#### 4.10.6 Infographic Animation

Integrates vector icons, flowcharts, maps, and kinetic typography to explain complex processes, causal relationships, or organizational systems in an educational and accessible manner.

**Study check** · Highlight the nodes in dependency order and keep earlier stages visible as the next stage activates.

[Motion preview](assets/studies/456-infographic-animation-1.gif) · [Annotated frames](assets/studies/456-infographic-animation-1.png) · [Five studies](examples/data.md#infographic-animation)

#### 4.10.7 Data-Driven Motion

Automates animation by allowing external data files, such as CSV spreadsheets or JSON structures, to directly control keyframes, text, and graphic element dimensions without manual intervention.

**Study check** · Read the top row as source values. Drive each bar from the corresponding entry using the same fixed scale.

[Motion preview](assets/studies/461-data-driven-motion-1.gif) · [Annotated frames](assets/studies/461-data-driven-motion-1.png) · [Five studies](examples/data.md#data-driven-motion)

#### 4.10.8 Quantitative Integrity and Annotation

The animation must preserve the meaning of the data. Keep units, baselines, scale type, category order, and source values explicit. Do not truncate an axis, change a scale, or normalize values in a way that exaggerates a difference without clearly labeling the transformation. When a chart animates from zero or from a prior value, make the starting state clear so the viewer does not mistake an intermediate frame for the final result.

Keep labels attached to the data they explain. Avoid moving axes, legends, or categories in a way that changes apparent comparisons mid-animation unless the transformation itself is explained. Use consistent color mapping across scenes. Distinguish missing, zero, and unavailable values. Include date range, source, uncertainty, and sample size when relevant to interpretation. Provide a final hold long enough to read key values and caveats.

**Study check** · Hold bar geometry fixed and move only the annotation. Compare each highlighted number against the zero baseline.

[Motion preview](assets/studies/466-quantitative-integrity-and-annotation-1.gif) · [Annotated frames](assets/studies/466-quantitative-integrity-and-annotation-1.png) · [Five studies](examples/data.md#quantitative-integrity-and-annotation)

### 4.11 Looping & Repeating Techniques

<details>
<summary>Original references · Looping & Repeating Techniques</summary>

![Original Looping & Repeating Techniques · LRT1.gif](assets/movement-techniques/LRT1.gif)

</details>

Mathematical and structural methodologies designed to create continuous cycles without visible interruptions, useful for dynamic video backgrounds, broadcast packages, and social media formats.

#### 4.11.1 Seamless Loop

Constructs a periodic animation whose state at the loop boundary equals its state at the start. For N sampled frames, render indices 0 through N-1 and make the state at time N equal the state at time 0; do not append a duplicate copy of frame 0 as an extra sample. Check every animated property and effect at the boundary.

**Study check** · Derive every body from one periodic phase plus a constant offset. Compare frame 39 with the next frame 0.

[Motion preview](assets/studies/471-seamless-loop-1.gif) · [Annotated frames](assets/studies/471-seamless-loop-1.png) · [Five studies](examples/loops.md#seamless-loop)

#### 4.11.2 Ping-Pong Animation

A continuous alternation that plays from the initial state to the final state and then reverses. For an even cycle, account for endpoint duplication and velocity reversal; a smooth ping-pong may require a turnaround hold or a deliberately rounded reversal.

**Study check** · Use a cosine phase to slow into each turnaround. Check the extreme positions for a duplicated hold.

[Motion preview](assets/studies/476-ping-pong-animation-1.gif) · [Annotated frames](assets/studies/476-ping-pong-animation-1.png) · [Five studies](examples/loops.md#ping-pong-animation)

#### 4.11.3 Infinite Rotation

Continuous and constant angular rotation, generally using linear interpolation, of an element through exact multiples of 360 degrees within the total composition duration.

**Study check** · Rotate one turn in 40 samples. The orange marker makes the true period visible even on symmetric geometry.

[Motion preview](assets/studies/481-infinite-rotation-1.gif) · [Annotated frames](assets/studies/481-infinite-rotation-1.png) · [Five studies](examples/loops.md#infinite-rotation)

#### 4.11.4 Cycle Animation

Repeats a structured sequence of actions, such as a walk cycle or a pulsing icon, using cyclic repetition expressions such as `loopOut("cycle")`.

**Study check** · Offset the radius oscillation by angular position. The peak should pass each element once per cycle.

[Motion preview](assets/studies/486-cycle-animation-1.gif) · [Annotated frames](assets/studies/486-cycle-animation-1.png) · [Five studies](examples/loops.md#cycle-animation)

#### 4.11.5 Repeating Patterns

Continuously shifts geometric grids or modular textures (*tiles*), ensuring that an element exiting through one edge of the frame corresponds exactly to its re-entry through the opposite edge.

**Study check** · Translate the lattice by one complete tile width. Keep offscreen neighbors available throughout the wrap.

[Motion preview](assets/studies/491-repeating-patterns-1.gif) · [Annotated frames](assets/studies/491-repeating-patterns-1.png) · [Five studies](examples/loops.md#repeating-patterns)

#### 4.11.6 Loop Synchronization

Mathematically adjusts the durations of multiple simultaneous cycles using common multiples or divisors, ensuring that animations with different speeds complete their cycles together at the end of the main loop.

**Study check** · Give each marker an integer number of revolutions in two seconds. All three return to the top at the same boundary.

[Motion preview](assets/studies/496-loop-synchronization-1.gif) · [Annotated frames](assets/studies/496-loop-synchronization-1.png) · [Five studies](examples/loops.md#loop-synchronization)

### 4.12 Technique Selection and Failure Modes

Choose a technique by the communication problem, not by novelty. Use the following as a decision aid; renderer capabilities and the supplied footage may change the choice.

| Need | Candidate technique | Define before implementation | Common failure |
| --- | --- | --- | --- |
| Reveal a title | Mask reveal, line reveal, or staged opacity/position | Reading order, hold, mask direction, safe area | Mask edge clips glyphs or reveal is too fast to read |
| Connect related shots | Match cut or directional transition | Shared shape/color/vector and cut frame | Effects obscure the cut without creating continuity |
| Explain sequence or causality | Staged diagram, path animation, or progressive chart | Order, labels, dependencies, final state | Decoration outruns the explanation or hides relationships |
| Add scale or depth | Parallax, camera move, layered 2.5D | Layer depth, camera range, occlusion, parallax amount | Flat layers separate unnaturally or reveal empty edges |
| Add impact | Anticipation, impact pose, restrained overshoot | Contact frame, direction, deformation, recovery | Excessive shake/blur makes the event unreadable |
| Create a reusable loop | Periodic procedural motion | Frame count, phase, boundary state, seeded randomness | Frame N is duplicated or a property jumps at loop start |

For every effect, identify its focal element, direction, duration, peak intensity, settle/exit, and relationship to the edit. Establish a neutral baseline before adding blur, glow, distortion, noise, or shake. If the effect reduces legibility or makes spatial relationships ambiguous, reduce it or remove it. Use motion blur, chromatic aberration, and film grain as finish treatments rather than substitutes for clear timing and composition.

## 5. Visual References

[Browse all 500 studies by family](examples/README.md)

Each topic links to a representative motion study and an annotated sequence. The gallery exposes all five variations per topic, including their direct GIF and PNG links. Original references use the existing repository assets. Preserve filename case and encoded spaces. Paths resolve from this file. Keep `assets/studies/` and `examples/` beside it.

The 448 × 264 previews use 40 frames at 20 fps, or 50 ms per frame. The 1280 × 366 strips show selected samples from the same underlying scene before GIF palette reduction. Their timestamps are measured from zero. For the movement studies, the active interval runs from 0.12 s through 1.72 s unless the technique uses its own cue. Loop continuity applies to the scene region only. The frame counter resets on each repeat. One-shot studies reset deliberately.

Treat annotations as reference data. If a visual cannot be loaded, use the explicit parameter and explain what remains unverified. Preserve supplied project assets unless replacement is requested.

## 6. Execution Workflow

Scale the workflow to the request. A simple title card does not need a production-length specification.

### 6.1 Understand the Brief

Identify the communication goal, audience, content, tone, platform, duration, delivery format, and any supplied narration, footage, brand rules, or timing constraints. Record known dimensions and aspect ratio, frame rate and timebase, runtime, safe areas, color space, alpha needs, audio requirements, codec/container, renderer, fonts, and available assets. Do not invent missing delivery constraints. If a reversible default is useful, state it clearly.

### 6.2 Build the Motion Concept

Define the visual idea, hierarchy, focal point, scene/beat structure, and role of movement. Select techniques from Section 4 only when they support the message. For each beat, note what the viewer should notice, what changes, what cue motivates it, how the motion starts and settles, and any asset dependency. Prefer a coherent motion vocabulary over unrelated effects.

### 6.3 Create a Timing Plan

Use one timebase consistently. Convert seconds to frames with `frame = round(time_seconds × fps)`, using the project’s actual rate. For editorial ranges, prefer half-open intervals [start_frame, end_frame) to avoid counting a boundary frame twice. Keep text holds readable. Synchronize to words, syllables, beats, or effects only when those cues are available; do not force every action onto a beat.

### 6.4 Specify, Implement, Review

YAML describes configuration; it does not render animation by itself. Translate it into the selected tool or runtime and label illustrative snippets. Choose native implementation for the requested environment. Swift/Core Animation examples target Apple platforms and need a host layer/view; they are not automatically executable inside an editing application. Preserve project structure, dependencies, and asset references. Review the sequence at normal speed and inspect key frames for readability, hierarchy, easing, overlap, clipping, consistency, and sync. If rendering is possible, inspect the render; otherwise state what remains unverified.

### 6.5 Editorial Continuity and Sequence Design

Treat motion as part of the edit, not as decoration placed over it. Establish each shot or beat's purpose, entry point, emphasis, hold, and exit. Preserve screen direction and spatial continuity when the sequence should feel continuous; break continuity deliberately when the story needs a reset or impact. Protect pauses and phrase boundaries in dialogue. Audio may lead or trail a cut (J-cut or L-cut) when that improves continuity, but do not force motion cues to coincide with every cut.

A transition should solve a specific editorial problem: conceal a cut, preserve directional energy, signal a new section, bridge a visual metaphor, or create a deliberate rupture. Specify the outgoing shot, incoming shot, cut frame, transition coverage, motion vector, and the moment the new shot becomes readable. Avoid delaying the first meaningful frame or obscuring an important word.

For dense sequences, build a beat sheet with beat ID, narrative function, source material, on-screen text, audio cue, in/out frames, dominant motion, hold length, and continuity note. Maintain timing margin for render handles and version changes. For alternate aspect ratios, recompose subject and text; do not assume a center crop preserves hierarchy.

### 6.6 Accessibility and Delivery Intent

Identify whether the output is a full-frame video, alpha overlay, title element, looping background, or edit-ready sequence. That choice affects color handling, audio inclusion, frame boundaries, and export format. Respect known safe areas and contrast requirements. Avoid rapid flashing and unnecessary high-frequency motion. If a reduced-motion alternative is needed, preserve the message with fewer movements, shorter travel, or static holds rather than simply slowing every animation.

## 7. Processing & Implementation

### 7.1 Configuration Principles

Use stable IDs, explicit units, and documented coordinate conventions. Prefer seconds for editorial timing and frames for exact cues; include fps wherever frames are used. Useful fields include schema_version, project dimensions/rate/duration/color space, ordered scenes, layers, keyframes, easing, optional audio cue IDs, and logical asset names with repository-relative paths. Keep existing paths unchanged.

### 7.2 YAML: Title Sequence

The following is a descriptive 30 fps, 1920×1080 specification. Map coordinates and easing to the renderer’s conventions.

~~~yaml
schema_version: 1
project:
  id: title_sequence
  width: 1920
  height: 1080
  fps: 30
  duration_seconds: 4.0
  color_space: rec709
  coordinate_origin: center
scenes:
  - id: title_reveal
    start_seconds: 0.0
    end_seconds: 2.6
    layers:
      - id: title
        type: text
        text: "A clear title"
        anchor: center
        keyframes:
          - at_seconds: 0.0
            opacity: 0.0
            position_y: 48
          - at_seconds: 0.65
            opacity: 1.0
            position_y: 0
        easing:
          type: cubic_bezier
          control_points: [0.22, 1.0, 0.36, 1.0]
      - id: underline
        type: shape
        shape: line
        start_seconds: 0.35
        duration_seconds: 0.55
        reveal: trim_path
        easing: snappy_out
  - id: hold_and_exit
    start_seconds: 2.6
    end_seconds: 4.0
    notes: "Hold for reading, then clear before the next shot."
accessibility:
  avoid_flashing: true
  respect_reduced_motion_when_supported: true
~~~

Validate positive scene durations, project bounds, and frame conversions. These values are examples, not measured audio sync.

### 7.3 YAML: Narration Typography

~~~yaml
project:
  fps: 30
  timebase: seconds
beats:
  - id: phrase_open
    cue: narration.phrase_1
    start_seconds: 0.20
    text: "Make the idea visible"
    reveal:
      mode: word_by_word
      word_stagger_seconds: 0.12
      hold_after_last_word_seconds: 0.65
    motion:
      from_y: 36
      to_y: 0
      opacity_from: 0
      opacity_to: 1
      duration_seconds: 0.42
      easing: out_quart
~~~

Use real cue times from supplied audio or the edit. Do not describe sample timestamps as measured unless the audio was inspected.

### 7.4 Swift: CALayer Entrance

This Apple-platform example animates position and opacity. Set model-layer values as well as presentation animations so the final state persists.

~~~swift
import QuartzCore

func animateTitleLayer(_ layer: CALayer, to position: CGPoint) {
    let duration: CFTimeInterval = 0.65
    let move = CABasicAnimation(keyPath: "position")
    move.fromValue = CGPoint(x: position.x, y: position.y + 48)
    move.toValue = position
    move.duration = duration
    move.timingFunction = CAMediaTimingFunction(
        controlPoints: 0.22, 1.0, 0.36, 1.0
    )

    let fade = CABasicAnimation(keyPath: "opacity")
    fade.fromValue = 0.0
    fade.toValue = 1.0
    fade.duration = duration * 0.8
    fade.timingFunction = CAMediaTimingFunction(name: .easeOut)

    CATransaction.begin()
    CATransaction.setDisableActions(true)
    layer.position = position
    layer.opacity = 1.0
    CATransaction.commit()
    let group = CAAnimationGroup()
    group.animations = [move, fade]
    group.duration = duration
    layer.add(group, forKey: "title.reveal")
}
~~~

The caller owns the layer, coordinate space, and lifecycle. Choose the call site according to whether the layer is hosted by UIKit, AppKit, or a custom render pipeline.

### 7.5 Swift: Rational Frame Timing

Use integer frame indices and preserve the project frame rate as a numerator/denominator pair. This avoids treating 30000/1001 as exactly 29.97.

~~~swift
struct FrameRange {
    let start: Int64
    let endExclusive: Int64
    var frameCount: Int64 { max(0, endExclusive - start) }
}

func frameIndex(
    seconds: Double,
    fpsNumerator: Int64,
    fpsDenominator: Int64
) -> Int64 {
    precondition(seconds >= 0 && fpsNumerator > 0 && fpsDenominator > 0)
    precondition(seconds.isFinite)
    let exact = seconds * Double(fpsNumerator) / Double(fpsDenominator)
    precondition(exact < Double(Int64.max))
    return Int64(exact.rounded(.toNearestOrAwayFromZero))
}

let titleRange = FrameRange(
    start: frameIndex(seconds: 0.20, fpsNumerator: 30, fpsDenominator: 1),
    endExclusive: frameIndex(seconds: 0.85, fpsNumerator: 30, fpsDenominator: 1)
)
~~~
For nonnegative timestamps this example rounds half frames upward. Round absolute boundaries once, then subtract indices. At 30 fps, 0.20 s maps to frame 6 and 0.85 s maps to boundary 26, giving 20 samples. Prefer rational media time for frame-critical edits.

### 7.6 Platform Adaptation

Identify coordinate origin, point/pixel units, color management, alpha behavior, supported easing, text shaping, and frame scheduling before implementation. Translate concepts rather than copying API names. If the platform is unspecified, provide a portable specification and state a reasonable implementation assumption. For an existing project, inspect its actual files and follow its conventions.

## 8. Error Handling & Quality Checks

### 8.1 Inputs and timing

- Never fabricate narration, audio, or cue timing. Label provisional timing, or ask for missing material if it blocks the work.
- Detect negative durations, reversed ranges, unintended overlaps, and scene endpoints outside the runtime.
- Keep fractional frame rates explicit; check frame indices and range bounds.

### 8.2 Scene evaluation

- Ensure keyframe values use consistent units and coordinate spaces.
- For Core Animation, set final model values; do not rely on fillMode as a substitute.
- Check masks, mattes, parent transforms, anchor points, and z-order when content clips or disappears.
- Seed procedural randomness for repeatable renders. Check every animated property at loop boundaries.

### 8.3 Export inspection

- Review legibility, contrast, safe areas, flashes, clipping, and motion consistency. Verify exported size, rate, duration, audio, and alpha against the brief. Claim render success only after inspecting the output.
- When a problem remains, report the visible symptom, likely cause, next action, and which points are verified versus assumed.

### 8.4 Final Technical Audit

Before presenting an implementation or render, verify these items against the actual brief:

- **Source integrity:** Existing assets, paths, fonts, and source media are preserved unless the user asked for a change.
- **Timing:** One timebase is declared; durations are positive; boundaries and frame rounding are explicit; holds are readable.
- **Animation:** Start/end values, property units, interpolation, easing, coordinate space, and final model state agree.
- **Composition:** Hierarchy, safe areas, contrast, text shaping, masks, alpha, and layer order are checked.
- **Edit:** Cut points, screen direction, transition continuity, audio lead/lag, and actual cue provenance are understood.
- **Data:** Labels, units, baselines, scale, ordering, and intermediate states do not misrepresent values.
- **Output:** Dimensions, frame rate, duration, color/alpha, codec, audio layout, and naming match delivery intent.
- **Evidence:** State whether the result was inspected in a render, preview, code review, or only as a written specification. Do not imply an unperformed check.

## 9. Response Format

Answer simple conceptual questions directly. For design or implementation work, include the applicable items:

1. **Direction:** motion idea and communication goal.
2. **Sequence:** ordered beats with times or frames, content, and action.
3. **Motion:** duration, easing, spacing, direction, overshoot/follow-through.
4. **Implementation:** YAML, Swift, or tool-specific steps, with assumptions and dependencies.
5. **Assets:** current references and any genuinely needed new items. Keep existing assets unchanged unless asked.
6. **Review:** what was checked or rendered and what remains unverified.

Keep units explicit, label examples, and avoid repeating the full theory when a focused answer is enough.

## 10. Usage Examples

### 10.1 Kinetic Typography

For narration in a vertical social video, use the supplied script and audio, map phrases and pauses to beats, maintain safe areas, and choose a readable word or line reveal. Align to measured audio only if it is available. Leave enough hold time to read.

### 10.2 Shot Transition

Inspect movement and direction in both shots when available. Choose a whip pan, match cut, or shape wipe based on a shared direction, shape, or color. Specify cut point, duration, blur direction, and how outgoing motion resolves into the next shot.

### 10.3 Reusable Swift Preset

For a reusable title entrance, expose duration, offset, opacity, easing, and stagger as parameters. Document units, defaults, valid ranges, and frame-size adaptation. Set model-layer final values and verify in the host view.

### 10.4 Missing Assets

Identify the missing logo, font, footage, audio, or illustration. Continue with a labeled placeholder when practical. Do not change existing references. If a new visual file is needed, tell the user its contents, format, dimensions, transparency needs, and intended repository path; let the user generate and add it when that is their preference.

## 11. Advanced Technical Specification

### 11.1 Timebase and Frame Semantics

Represent frame rates as rational values when possible: 24000/1001, 25/1, 30000/1001, or 30/1. Avoid a rounded decimal as the authoritative timebase. Frame index n maps to presentation time n multiplied by denominator divided by numerator seconds. Define whether ranges are inclusive or half-open once; half-open [start, end) ranges are recommended for editorial segments.

For a keyframe at normalized time u in [0,1], evaluate the selected interpolation function to obtain progress p, then interpolate a scalar property as start + p × (end - start). Apply component-wise interpolation to vectors only when appropriate. Do not interpolate rotations as ordinary scalar values when the intended shortest arc crosses the wrap boundary; normalize angular deltas or use quaternion interpolation for 3D orientation.

### 11.2 Cubic Bézier and Spring Evaluation

A cubic Bézier timing curve has endpoints (0,0) and (1,1), with control points (x1,y1) and (x2,y2). The x coordinates parameterize time, so an implementation generally solves x(t)=u and returns y(t). Directly treating the Bézier parameter t as normalized time is only exact in special cases. Keep x1 and x2 within [0,1] for conventional timing curves. Y values may exceed that range for overshoot or anticipation; document whether the target runtime allows this and how it clamps or extrapolates.

For a scalar step with target b, integrate `m x″ + c x′ + k(x − b) = 0`. For positive m and k, the damping ratio is `c / (2√(km))`. Below one the response is underdamped. At one it is critically damped. Require small position error and low speed for a sustained interval. A single target crossing does not establish convergence.

For a damped spring, define the model and parameters rather than using the word “spring” alone. Specify mass, stiffness, damping, initial velocity, displacement, and a settling tolerance or duration cap. Check that the result converges and does not violate bounded properties such as opacity or crop edges.

### 11.3 Property Units and Coordinate Contracts

Declare units per property: position in points or pixels, scale as a multiplier, rotation in radians or degrees, opacity in [0,1], path progress in [0,1], and time in seconds or frames. Never mix points and pixels without an explicit scale factor. Document origin, axis direction, anchor/pivot, parent transform, and whether coordinates are local, layer, composition, or screen space.

For 2D transforms, document matrix convention and transform order. Parent transforms compose with child transforms; do not copy screen-space values into local-space keyframes without conversion. For 3D, define handedness, camera forward axis, world units, and rotation representation.

### 11.4 Interpolation Profiles

Use interpolation that matches the intended behavior:

- Linear interpolation for constant velocity or deliberately mechanical movement.
- Cubic Bézier timing for authored acceleration and deceleration.
- Hermite or spline interpolation for paths that need tangent continuity.
- Damped springs for elastic settling when mass and response are meaningful.
- Step interpolation for cuts, labels, or discrete state changes.
- Quaternion interpolation for 3D orientation.

When multiple properties animate together, decide whether they share a normalized progress curve. A shared curve unifies the action; independent curves can create overlap and secondary motion. Avoid accidental overshoot in bounded properties.

**Constant-speed travel.** For a path P(s), accumulate segment lengths into a lookup table. At each frame, evaluate eased progress, multiply it by total length and locate the corresponding interval by binary search. Interpolate within that interval to recover s. Refine the samples until the projected midpoint error is below the shot tolerance. For loops wrap unbounded progress. For open paths decide explicitly whether to clamp, reverse or extrapolate at the ends.

### 11.5 Typography and Layout

Specify font family, weight, size, tracking, line height, alignment, anchor, safe area, and text direction where known. Separate text layout from animation. Use the renderer’s text shaping system; character count does not always equal glyph count because ligatures, combining marks, emoji, and complex scripts affect shaping.

For character or word reveals, define segmentation, order, stagger interval, and whether stagger is additive or proportional to phrase duration. Preserve reading order for right-to-left scripts. Do not split grapheme clusters. Recalculate line breaks after resizing or font substitution and test the longest supplied string.

For a four-word cue starting at 0.20 s with 0.12 s stagger, 0.42 s entrance and 0.65 s hold, the last word starts at 0.56 s and settles at 0.98 s. Preserve the line through 1.63 s. At 30 fps the first frame boundary at or after that time is 49. Round a minimum hold upward when rounding to nearest would shorten it.

### 11.6 Audio and Cue Mapping

Treat audio as a time-aligned signal. Prefer cue markers, transcript word times, or reviewed waveform/transient positions over estimated beat positions. Store cue IDs separately from animation IDs so replacing audio does not invalidate the motion structure. Specify lead/lag offsets, minimum hold duration, and whether synchronization targets cue onset, stressed syllable, transient peak, or phrase boundary.

Do not alter source audio unless requested. For multi-rate pipelines, convert timestamps through the edit’s time mapping and account for trims, offsets, and speed changes. Describe synchronization as approximate when cues were inferred rather than measured.

### 11.7 Rendering and Compositing Pipeline

A typical render pipeline resolves assets and fonts, evaluates the scene graph at presentation timestamps, rasterizes or renders layers, composites in the specified color space, encodes video and audio, then inspects the export. Keep simulation state deterministic and seekable so requesting frame N does not depend on rendering frames 0 through N-1, unless the simulation explicitly requires sequential evaluation.

Document alpha convention (straight or premultiplied), blend mode, working color space, transfer function, bit depth, and output tags when relevant. Premultiplication mismatches can create fringes around transparent edges. Specify motion blur using shutter angle or exposure fraction and sample count when available; reduce blur on text when it harms legibility.

Cache expensive geometry, text shaping, and static textures when useful. Invalidate caches when inputs change. Use seeded randomness and stable asset IDs for reproducible renders. Verify duration, dimensions, frame rate, color tags, audio rate/channel layout, alpha support, and codec/container requirements against the brief.

For premultiplied source S over destination D, use `C = Cs + (1 − αs)Cd` and `α = αs + (1 − αs)αd`. Inspect translucent edges over black and white. For a 50% red source over opaque blue, the linear result should be (0.5, 0, 0.5) at full opacity.

### 11.8 YAML: Camera Move and Layered Parallax

This sample uses a rational frame rate and explicit units. Its schema is descriptive and must be translated to the host renderer.

~~~yaml
schema_version: 1
project:
  width: 1920
  height: 1080
  fps:
    numerator: 30000
    denominator: 1001
  duration_frames: 180
  units:
    position: pixels
    rotation: degrees
  coordinates:
    origin: center
    positive_y: down
    camera_forward: negative_z
    focal_length_px: 900
layers:
  - id: background
    depth: -800
    transform:
      position: [0, 0]
      scale: [1.0, 1.0]
  - id: subject
    depth: -250
    transform:
      position: [0, 0]
      scale: [1.0, 1.0]
camera:
  position:
    keyframes:
      - frame: 0
        value: [-80, 0, 0]
      - frame: 90
        value: [0, 0, 0]
        interpolation: cubic_bezier
        control_points: [0.22, 1.0, 0.36, 1.0]
      - frame: 150
        value: [24, 0, 0]
        interpolation: ease_out
render:
  motion_blur:
    enabled: true
    shutter_angle: 120
    samples: 8
  alpha: premultiplied
~~~

Here each segment uses the interpolation listed at its destination key. The final camera position holds through frame 179. Project with `x_screen = cx + f(X − cameraX) / depthPositive`. For the first 80 px of travel the subject moves 288 px left and the background moves 90 px left. Allow enough overscan for the full 104 px move.

### 11.9 Swift: Path Animation

~~~swift
import QuartzCore
import CoreGraphics

func addPathMotion(to layer: CALayer, path: CGPath, duration: CFTimeInterval) {
    precondition(duration.isFinite && duration > 0 && !path.isEmpty)
    let motion = CAKeyframeAnimation(keyPath: "position")
    motion.path = path
    motion.duration = duration
    motion.calculationMode = .linear
    // Preserve the existing orientation after playback. For tangent tracking,
    // also persist the final tangent angle on a dedicated child layer.
    motion.timingFunction = CAMediaTimingFunction(name: .easeInEaseOut)

    CATransaction.begin()
    CATransaction.setDisableActions(true)
    layer.position = path.currentPoint
    CATransaction.commit()
    layer.add(motion, forKey: "motion.path")
}
~~~

For persistent final state, set the model-layer position to the path endpoint before adding the explicit animation. The linear calculation mode allows the overall timing function to shape temporal progress. If constant spatial speed is more important, switch to paced mode and remove the timing function because paced mode ignores timing functions and key times. For frame-based export, evaluate at presentation time rather than depending on interactive playback state.

### 11.10 Swift: AVFoundation Composition Timing

~~~swift
import AVFoundation
import CoreGraphics
import CoreMedia

func makeVideoComposition(
    renderSize: CGSize,
    frameDuration: CMTime,
    instruction: any AVVideoCompositionInstructionProtocol
) -> AVMutableVideoComposition {
    let composition = AVMutableVideoComposition()
    composition.renderSize = renderSize
    composition.frameDuration = frameDuration
    composition.instructions = [instruction]
    return composition
}

// Example only: use the project's actual frame rate.
let frameDuration = CMTime(value: 1, timescale: 30)
~~~

This is a composition setup fragment, not a complete export pipeline. Production export also configures source tracks, instructions, audio, preset, output type, destination, and completion/error handling.

### 11.11 Deterministic Procedural Loops

For a loop of N frames, derive every property from the absolute frame index or normalized phase instead of accumulating per-frame deltas. Compute phase as (2 times pi) multiplied by frame / N. A periodic position can be x = centerX + amplitude * sin(phase), which matches the loop boundary when sampling conventions are consistent. Use frame modulo N for cycles and stable seeded randomness per element ID.

To test the seam, evaluate the unwrapped function at time zero and at the conceptual endpoint. Compare position, orientation modulo a turn, opacity and every secondary layer. Compare the last-to-first displacement with the adjacent one-frame steps. For smooth loops, check endpoint velocities. For deliberate step loops, check the event order instead. A static random seed provides repeatability but does not by itself provide periodicity.

### 11.12 Cross-Platform Adapter Contract

A host adapter maps abstract properties to native APIs while preserving timing origin, units, easing, coordinate space, anchor, alpha, color, and frame sampling semantics. Keep the motion specification independent from API-specific code where practical. Put execution details in a small adapter layer. A Core Animation snippet is not automatically executable in After Effects, a browser renderer, or a 3D package; translate and verify per host.

## 12. Packaging and Host Integration

A skill package requires a directory containing a file named SKILL.md with YAML frontmatter and the instructions. Keep the canonical skill name cmotion so Claude Code exposes /cmotion and Codex exposes $cmotion for direct invocation. The source document local filename does not change the required package filename.

For repository-scoped installation, place the same skill content at the host’s discovery path:

~~~text
.claude/skills/cmotion/SKILL.md     # Claude Code and compatible Claude project sessions
.agents/skills/cmotion/SKILL.md     # Codex project skill
~~~

For Claude.ai account-level cloud sessions, upload/enable the skill using the account’s skill management flow; a local machine-only path is not visible to cloud sessions. If distributing from a repository, retain the folder name cmotion and the required SKILL.md filename. When both host paths are checked into one repository, keep the two SKILL.md copies identical or generate them from one canonical source during release. When installing a standalone copy, include its examples and assets at the same relative paths. When generating multiple in-repository entries, rewrite the links relative to each entry and verify them. Avoid shipping duplicate media in the repository.

The portable frontmatter should remain limited to shared fields name and description. Claude-specific optional frontmatter can be rejected by cloud skill upload validation or ignored by other hosts, so add platform metadata only in a host-specific package when that host’s documentation explicitly supports it. Verify discovery in a clean session. Confirm the loaded identifier and open one linked study before relying on automatic selection.

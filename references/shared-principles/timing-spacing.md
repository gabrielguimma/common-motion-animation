# 3.2 Timing & Spacing

[Common Motion Animations](../../SKILL.md) · [Visual studies](../../examples/principles.md)

Fit a move or stagger to a fixed number of frames.

**Check the result** · For a 30-frame shot, compare the position at frames 0, 15 and 29. Confirm the last readable pose appears before the edit.

- [3.2.1 YAML Configuration](#321-yaml-configuration)
- [3.2.2 Swift Implementation](#322-swift-implementation)
- [3.2.3 Technical Notes](#323-technical-notes)
- [3.2.4 Concept](#324-concept)
- [3.2.5 Timing](#325-timing)
- [3.2.6 Spacing](#326-spacing)
- [3.2.7 Rhythm & Consistency](#327-rhythm--consistency)

Compare [equal-time spacing](../../examples/movement.md#position-animation) with [staggered starts](../../examples/movement.md#overlapping-action). For n elements with a common action duration D and stagger S, budget `D + (n − 1)S` before the last hold.

## 3.2.1 YAML Configuration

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

## 3.2.2 Swift Implementation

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

## 3.2.3 Technical Notes

YAML: Defines animation parameters and configurations. It does not execute animations independently.

Swift: Implements animations through Core Animation APIs. The examples assume that layer is an existing CALayer instance.

Keyframes: Define animation states at specific points in time.

FPS: Determines the number of frames displayed per second. At 30 FPS, a one-second animation contains 30 frame intervals.

Spacing: Determines the spatial distribution of values between keyframes, while interpolation controls how the transition occurs between them.

YAML configurations can be interpreted by an animation pipeline or an AI agent and translated into executable code for the selected rendering environment.

## 3.2.4 Concept

In animation and motion design, **Timing** defines the duration and temporal rhythm of an action, while **Spacing** determines how movement is distributed across individual frames or moments in time. Together, these principles control the perceived speed, acceleration, deceleration, weight, and fluidity of an animated element.

- **Timing (Duration & Rhythm):** Determines when an animation occurs and how long it takes to complete. It directly influences the perceived pace and intensity of an action. Shorter durations generally produce faster, sharper movements, while longer durations create slower, more deliberate motion.

- **Spacing (Movement Distribution):** Defines the positional intervals between consecutive frames or animation samples. It determines how an element travels between its initial and final positions, shaping the perception of acceleration, deceleration, and movement consistency. Smaller intervals indicate slower movement, while larger intervals indicate faster movement.

**Relationship Between Timing & Spacing:** Timing and Spacing are complementary principles. The same animation duration can produce significantly different visual results depending on how positions are distributed throughout the movement. Uniform spacing creates constant velocity, while progressively increasing or decreasing intervals produce acceleration and deceleration. Their relationship is essential for establishing convincing motion, visual weight, and natural movement behavior.

## 3.2.5 Timing

**Timing** defines the temporal structure of an animation, determining when an action begins, how long it lasts, and when it ends. It is measured in seconds or frames, according to the project's frame rate (FPS), and directly influences the perceived speed, weight, rhythm, and clarity of movement.

Animation duration should be adapted to its communicational purpose. Shorter durations can suit compact graphic accents and fast transitions, while longer durations allow complex movements and narrative information to be perceived more clearly.

The execution speed depends on the distance traveled and the time allocated to the movement. For the same displacement, fewer frames produce faster movements, while more frames result in slower transitions.

Timing must also account for movement complexity and audiovisual synchronization. Actions involving multiple stages, overlapping movements, or follow-through may require additional time. In video content, transitions may align with speech, music, or sound effects when the edit and message benefit from that relationship. Preserve readable holds and narrative continuity when a musical transient conflicts with comprehension.

## 3.2.6 Spacing

**Spacing** defines how an element's position changes throughout an animation. While Timing determines the duration of an action, Spacing determines the spatial intervals between consecutive frames or animation samples, shaping the perceived speed and fluidity of movement.

The distribution of these intervals controls acceleration and deceleration without necessarily changing the total animation duration. Smaller intervals indicate slower movement, while larger intervals indicate faster movement.

- **Linear Spacing:** Maintains equal distances between consecutive positions, producing constant velocity and a mechanical, uniform movement.
- **Ease-In:** Gradually increases the distance between positions, creating acceleration.
- **Ease-Out:** Gradually decreases the distance between positions, creating deceleration.
- **Ease-In-Out:** Combines gradual acceleration and deceleration within the same movement.

## 3.2.7 Rhythm & Consistency

**Rhythm** defines the temporal organization of visual events throughout an animation sequence. It is established through the variation between fast movements, smooth transitions, and strategic pauses (*holds*), creating a balanced visual cadence that guides the viewer's attention and improves information processing.

In motion design, rhythm also determines how elements enter, move, and exit the composition. Staggered animations (*staggering*) can establish visual hierarchy, while excessive simultaneous movements or repetitive transitions may compromise clarity and create visual monotony.

**Consistency** ensures that animations maintain coherent movement behaviors, timing patterns, and visual properties throughout a project. It involves using compatible easing curves, proportional durations, and consistent relationships between movement, acceleration, and perceived weight.

Elements belonging to the same visual system should follow recognizable motion patterns unless an intentional variation is used to emphasize a particular action or create visual contrast.

Together, Rhythm and Consistency establish the overall motion language of a composition. Rhythm provides dynamism and guides visual attention, while Consistency preserves visual unity, predictability, and coherence throughout the animation.

---

**Related modules** · [Frame Timing & Periodic Sampling](../implementation/timebase.md) · [Easing Curves](easing-curves.md)

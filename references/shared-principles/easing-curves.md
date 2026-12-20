# 3.1 Easing Curves

[Common Motion Animations](../../SKILL.md) · [Visual studies](../../examples/principles.md)

Choose the rate of change for an entrance, exit or continuous move.

**Check the result** · Compare two curves at the same duration and distance. Check for negative progress or overshoot before applying either to opacity.

- [3.1.1 Easing Curves Concept](#311-easing-curves-concept)
- [3.1.2 Bézier Control Points](#312-bézier-control-points)
- [3.1.3 Main Easing Presets](#313-main-easing-presets)
- [3.1.4 Swift Implementation](#314-swift-implementation)
- [3.1.5 Applications](#315-applications)
- [3.1.6 Duration, Distance, and Velocity](#316-duration-distance-and-velocity)
- [3.1.7 Visual References](#317-visual-references)

## 3.1.1 Easing Curves Concept

Easing curves control how an animation's velocity changes over time, determining how an element starts, accelerates, decelerates, and completes its movement.

## 3.1.2 Bézier Control Points

A cubic timing curve has fixed endpoints (0, 0) and (1, 1). Two handles supply four coordinates `(x1, y1, x2, y2)`. The horizontal coordinate is elapsed time divided by duration. The vertical coordinate is progress, which can go below zero or above one.

For an interior sample, solve `x(s) = u` before reading `p = y(s)`. The signed slope is `dy/dx = y′(s)/x′(s)` where the denominator is nonzero. A negative slope reverses progress. Near a stationary parameter, use a limit or neighboring samples. For a conventional timing function keep each X handle in [0, 1].

For a displacement vector Δ over D seconds, velocity is `Δ · p′(u) / D` and acceleration is `Δ · p″(u) / D²`. A 240 px horizontal translation lasting 0.6 s has a 400 px/s mean signed velocity. At slope 1.5 it reaches 600 px/s. For curved motion, include the spatial path derivative as well.

## 3.1.3 Main Easing Presets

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

## 3.1.4 Swift Implementation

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

## 3.1.5 Applications

Choose easing by communicative purpose, distance, scale, and available time. A distant element usually needs more travel time than a nearby accent even when both use the same curve.

- **Out:** Effective for entrances and short graphic moves that should arrive quickly and settle clearly.
- **In:** Useful for exits, departures, and movements that build energy toward a cut.
- **In Out:** Useful when a continuous move should feel deliberate at both ends.
- **Overshoot:** Reserve for elastic or emphatic motion. Keep overshoot amplitude and settling time controlled so the viewer can read the element.
- **Snappy Out:** Useful for compact graphic accents and crisp title entrances; avoid applying it to every layer.
- **Anticipation:** Use a small opposing move only when it prepares the viewer for a meaningful action. Keep it subtle enough that it does not look like a mistake.
- **Combined curves:** Use different curves for primary and secondary motion only when they clarify hierarchy or create intentional follow-through.

## 3.1.6 Duration, Distance, and Velocity

Duration is not a style token. Choose it from travel distance, hierarchy, reading needs, and the sequence rhythm. For a linear move, average speed is distance divided by duration. For eased movement, instantaneous speed varies; the curve's derivative controls velocity and its second derivative controls acceleration.

Use shorter durations for small, low-mass accents and longer durations for larger, heavier, or more distant movement, but preserve enough time for comprehension. Avoid assigning every entrance a fixed duration without considering the screen-space distance. Text animation includes both motion time and a readable hold.

For overlapping elements, stagger by a meaningful interval and maintain a clear lead element. If the stagger exceeds the phrase's useful reading window, reveal words or lines in larger groups. Synchronize to speech at a phrase or stressed-word level when available; do not force every character to a waveform transient.

## 3.1.7 Visual References

Each preset uses the four coordinates in §3.1.3. The moving white marker shows the timing function. Compare the same property across curves before changing the displacement or duration.

**Out** · [GIF](../../assets/studies/001-out-1.gif) · [PNG](../../assets/studies/001-out-1.png) · [Five studies](../../examples/principles.md#out) · Original [GIF](../../assets/easing-curves/out.gif) / [PNG](../../assets/easing-curves/out.png)

**In** · [GIF](../../assets/studies/006-in-1.gif) · [PNG](../../assets/studies/006-in-1.png) · [Five studies](../../examples/principles.md#in) · Original [GIF](../../assets/easing-curves/in.gif) / [PNG](../../assets/easing-curves/in.png)

**In Out Quart-like** · [GIF](../../assets/studies/011-in-out-quart-like-1.gif) · [PNG](../../assets/studies/011-in-out-quart-like-1.png) · [Five studies](../../examples/principles.md#in-out-quart-like) · Original [GIF](../../assets/easing-curves/in_out_quart.gif) / [PNG](../../assets/easing-curves/in_out_quart.png)

**Out Quart** · [GIF](../../assets/studies/016-out-quart-1.gif) · [PNG](../../assets/studies/016-out-quart-1.png) · [Five studies](../../examples/principles.md#out-quart) · Original [GIF](../../assets/easing-curves/out_quart.gif) / [PNG](../../assets/easing-curves/out_quart.png)

**Overshoot Out** · [GIF](../../assets/studies/021-overshoot-out-1.gif) · [PNG](../../assets/studies/021-overshoot-out-1.png) · [Five studies](../../examples/principles.md#overshoot-out) · Original [GIF](../../assets/easing-curves/overshoot_out.gif) / [PNG](../../assets/easing-curves/overshoot_out.png)

**Snappy Out** · [GIF](../../assets/studies/026-snappy-out-1.gif) · [PNG](../../assets/studies/026-snappy-out-1.png) · [Five studies](../../examples/principles.md#snappy-out) · Original [GIF](../../assets/easing-curves/snappy_out.gif) / [PNG](../../assets/easing-curves/snappy_out.png)

**Anticipate** · [GIF](../../assets/studies/031-anticipate-1.gif) · [PNG](../../assets/studies/031-anticipate-1.png) · [Five studies](../../examples/principles.md#anticipate) · Original [GIF](../../assets/easing-curves/anticipate.gif) / [PNG](../../assets/easing-curves/anticipate.png)

---

**Related modules** · [Curve Evaluation & Interpolation](../implementation/interpolation.md) · [Timing & Spacing](timing-spacing.md)

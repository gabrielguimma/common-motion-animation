# Curve Evaluation & Interpolation

[Common Motion Animations](../../SKILL.md)

Evaluate Bézier timing, damped springs, rotations or constant-speed paths.

**Check the result** · Test the start, midpoint, end and any interior extrema. Distinguish a path parameter from elapsed time or cumulative distance.

- [11.2 Cubic Bézier and Spring Evaluation](#112-cubic-bézier-and-spring-evaluation)
- [11.4 Interpolation Profiles](#114-interpolation-profiles)

## 11.2 Cubic Bézier and Spring Evaluation

A cubic Bézier timing curve has endpoints (0,0) and (1,1), with control points (x1,y1) and (x2,y2). The x coordinates parameterize time, so an implementation generally solves x(t)=u and returns y(t). Directly treating the Bézier parameter t as normalized time is only exact in special cases. Keep x1 and x2 within [0,1] for conventional timing curves. Y values may exceed that range for overshoot or anticipation; document whether the target runtime allows this and how it clamps or extrapolates.

For a scalar step with target b, integrate `m x″ + c x′ + k(x − b) = 0`. For positive m and k, the damping ratio is `c / (2√(km))`. Below one the response is underdamped. At one it is critically damped. Require small position error and low speed for a sustained interval. A single target crossing does not establish convergence.

For a damped spring, define the model and parameters rather than using the word “spring” alone. Specify mass, stiffness, damping, initial velocity, displacement, and a settling tolerance or duration cap. Check that the result converges and does not violate bounded properties such as opacity or crop edges.

## 11.4 Interpolation Profiles

Use interpolation that matches the intended behavior:

- Linear interpolation for constant velocity or deliberately mechanical movement.
- Cubic Bézier timing for authored acceleration and deceleration.
- Hermite or spline interpolation for paths that need tangent continuity.
- Damped springs for elastic settling when mass and response are meaningful.
- Step interpolation for cuts, labels, or discrete state changes.
- Quaternion interpolation for 3D orientation.

When multiple properties animate together, decide whether they share a normalized progress curve. A shared curve unifies the action; independent curves can create overlap and secondary motion. Avoid accidental overshoot in bounded properties.

**Constant-speed travel.** For a path P(s), accumulate segment lengths into a lookup table. At each frame, evaluate eased progress, multiply it by total length and locate the corresponding interval by binary search. Interpolate within that interval to recover s. Refine the samples until the projected midpoint error is below the shot tolerance. For loops wrap unbounded progress. For open paths decide explicitly whether to clamp, reverse or extrapolate at the ends.

---

**Related modules** · [Easing Curves](../shared-principles/easing-curves.md) · [Overshoot](../shared-principles/overshoot.md)

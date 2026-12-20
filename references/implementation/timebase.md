# Frame Timing & Periodic Sampling

[Common Motion Animations](../../SKILL.md)

Map editorial boundaries to samples or diagnose a loop seam.

**Check the result** · For a 40-frame cycle, export 0 through 39. Evaluate frame 40 only to compare against frame 0. Check the one-frame step across the seam.

- [11.1 Timebase and Frame Semantics](#111-timebase-and-frame-semantics)
- [11.11 Deterministic Procedural Loops](#1111-deterministic-procedural-loops)

## 11.1 Timebase and Frame Semantics

Represent frame rates as rational values when possible: 24000/1001, 25/1, 30000/1001, or 30/1. Avoid a rounded decimal as the authoritative timebase. Frame index n maps to presentation time n multiplied by denominator divided by numerator seconds. Define whether ranges are inclusive or half-open once; half-open [start, end) ranges are recommended for editorial segments.

For a keyframe at normalized time u in [0,1], evaluate the selected interpolation function to obtain progress p, then interpolate a scalar property as start + p × (end - start). Apply component-wise interpolation to vectors only when appropriate. Do not interpolate rotations as ordinary scalar values when the intended shortest arc crosses the wrap boundary; normalize angular deltas or use quaternion interpolation for 3D orientation.

## 11.11 Deterministic Procedural Loops

For a loop of N frames, derive every property from the absolute frame index or normalized phase instead of accumulating per-frame deltas. Compute phase as (2 times pi) multiplied by frame / N. A periodic position can be x = centerX + amplitude * sin(phase), which matches the loop boundary when sampling conventions are consistent. Use frame modulo N for cycles and stable seeded randomness per element ID.

To test the seam, evaluate the unwrapped function at time zero and at the conceptual endpoint. Compare position, orientation modulo a turn, opacity and every secondary layer. Compare the last-to-first displacement with the adjacent one-frame steps. For smooth loops, check endpoint velocities. For deliberate step loops, check the event order instead. A static random seed provides repeatability but does not by itself provide periodicity.

---

**Related modules** · [Timing & Spacing](../shared-principles/timing-spacing.md) · [Looping & Repeating Techniques](../techniques/looping.md)

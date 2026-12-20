# 4.11 Looping & Repeating Techniques

[Common Motion Animations](../../SKILL.md) · [Visual studies](../../examples/loops.md)

Make a seamless repeat or synchronize multiple periods.

**Check the result** · Compare the last-to-first step with its neighbors. Test the conceptual endpoint separately and export each sample only once.

- [4.11.1 Seamless Loop](#4111-seamless-loop)
- [4.11.2 Ping-Pong Animation](#4112-ping-pong-animation)
- [4.11.3 Infinite Rotation](#4113-infinite-rotation)
- [4.11.4 Cycle Animation](#4114-cycle-animation)
- [4.11.5 Repeating Patterns](#4115-repeating-patterns)
- [4.11.6 Loop Synchronization](#4116-loop-synchronization)

<details>
<summary>Original references · Looping & Repeating Techniques</summary>

![Original Looping & Repeating Techniques · LRT1.gif](../../assets/movement-techniques/LRT1.gif)

</details>

Mathematical and structural methodologies designed to create continuous cycles without visible interruptions, useful for dynamic video backgrounds, broadcast packages, and social media formats.

## 4.11.1 Seamless Loop

Constructs a periodic animation whose state at the loop boundary equals its state at the start. For N sampled frames, render indices 0 through N-1 and make the state at time N equal the state at time 0; do not append a duplicate copy of frame 0 as an extra sample. Check every animated property and effect at the boundary.

**Study check** · Derive every body from one periodic phase plus a constant offset. Compare frame 39 with the next frame 0.

[Motion preview](../../assets/studies/471-seamless-loop-1.gif) · [Annotated frames](../../assets/studies/471-seamless-loop-1.png) · [Five studies](../../examples/loops.md#seamless-loop)

## 4.11.2 Ping-Pong Animation

A continuous alternation that plays from the initial state to the final state and then reverses. For an even cycle, account for endpoint duplication and velocity reversal; a smooth ping-pong may require a turnaround hold or a deliberately rounded reversal.

**Study check** · Use a cosine phase to slow into each turnaround. Check the extreme positions for a duplicated hold.

[Motion preview](../../assets/studies/476-ping-pong-animation-1.gif) · [Annotated frames](../../assets/studies/476-ping-pong-animation-1.png) · [Five studies](../../examples/loops.md#ping-pong-animation)

## 4.11.3 Infinite Rotation

Continuous and constant angular rotation, generally using linear interpolation, of an element through exact multiples of 360 degrees within the total composition duration.

**Study check** · Rotate one turn in 40 samples. The orange marker makes the true period visible even on symmetric geometry.

[Motion preview](../../assets/studies/481-infinite-rotation-1.gif) · [Annotated frames](../../assets/studies/481-infinite-rotation-1.png) · [Five studies](../../examples/loops.md#infinite-rotation)

## 4.11.4 Cycle Animation

Repeats a structured sequence of actions, such as a walk cycle or a pulsing icon, using cyclic repetition expressions such as `loopOut("cycle")`.

**Study check** · Offset the radius oscillation by angular position. The peak should pass each element once per cycle.

[Motion preview](../../assets/studies/486-cycle-animation-1.gif) · [Annotated frames](../../assets/studies/486-cycle-animation-1.png) · [Five studies](../../examples/loops.md#cycle-animation)

## 4.11.5 Repeating Patterns

Continuously shifts geometric grids or modular textures (*tiles*), ensuring that an element exiting through one edge of the frame corresponds exactly to its re-entry through the opposite edge.

**Study check** · Translate the lattice by one complete tile width. Keep offscreen neighbors available throughout the wrap.

[Motion preview](../../assets/studies/491-repeating-patterns-1.gif) · [Annotated frames](../../assets/studies/491-repeating-patterns-1.png) · [Five studies](../../examples/loops.md#repeating-patterns)

## 4.11.6 Loop Synchronization

Mathematically adjusts the durations of multiple simultaneous cycles using common multiples or divisors, ensuring that animations with different speeds complete their cycles together at the end of the main loop.

**Study check** · Give each marker an integer number of revolutions in two seconds. All three return to the top at the same boundary.

[Motion preview](../../assets/studies/496-loop-synchronization-1.gif) · [Annotated frames](../../assets/studies/496-loop-synchronization-1.png) · [Five studies](../../examples/loops.md#loop-synchronization)

---

**Related modules** · [Frame Timing & Periodic Sampling](../implementation/timebase.md) · [Particle & Procedural Animation](particles.md)

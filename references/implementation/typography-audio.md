# Text Layout & Audio Cues

[Common Motion Animations](../../SKILL.md)

Turn narration or beat markers into readable text timing.

**Check the result** · Preserve shaping clusters. Compare measured cue time with the snapped onset and ensure the last word gets its full hold.

- [11.5 Typography and Layout](#115-typography-and-layout)
- [11.6 Audio and Cue Mapping](#116-audio-and-cue-mapping)

## 11.5 Typography and Layout

Specify font family, weight, size, tracking, line height, alignment, anchor, safe area, and text direction where known. Separate text layout from animation. Use the renderer’s text shaping system; character count does not always equal glyph count because ligatures, combining marks, emoji, and complex scripts affect shaping.

For character or word reveals, define segmentation, order, stagger interval, and whether stagger is additive or proportional to phrase duration. Preserve reading order for right-to-left scripts. Do not split grapheme clusters. Recalculate line breaks after resizing or font substitution and test the longest supplied string.

For a four-word cue starting at 0.20 s with 0.12 s stagger, 0.42 s entrance and 0.65 s hold, the last word starts at 0.56 s and settles at 0.98 s. Preserve the line through 1.63 s. At 30 fps the first frame boundary at or after that time is 49. Round a minimum hold upward when rounding to nearest would shorten it.

## 11.6 Audio and Cue Mapping

Treat audio as a time-aligned signal. Prefer cue markers, transcript word times, or reviewed waveform/transient positions over estimated beat positions. Store cue IDs separately from animation IDs so replacing audio does not invalidate the motion structure. Specify lead/lag offsets, minimum hold duration, and whether synchronization targets cue onset, stressed syllable, transient peak, or phrase boundary.

Do not alter source audio unless requested. For multi-rate pipelines, convert timestamps through the edit’s time mapping and account for trims, offsets, and speed changes. Describe synchronization as approximate when cues were inferred rather than measured.

---

**Related modules** · [Kinetic Typography](../techniques/kinetic-typography.md) · [Frame Timing & Periodic Sampling](timebase.md)

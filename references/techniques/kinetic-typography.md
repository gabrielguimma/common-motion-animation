# 4.2 Kinetic Typography

[Common Motion Animations](../../SKILL.md) · [Visual studies](../../examples/type.md)

Reveal, transform or synchronize letters, words and lines.

**Check the result** · Lay out the longest supplied text before animating it. Measure the hold from the arrival of the final word and check the actual audio cue.

- [4.2.1 Text Reveal](#421-text-reveal)
- [4.2.2 Character-by-Character Animation](#422-character-by-character-animation)
- [4.2.3 Word-by-Word Animation](#423-word-by-word-animation)
- [4.2.4 Line-by-Line Animation](#424-line-by-line-animation)
- [4.2.5 Text Morphing](#425-text-morphing)
- [4.2.6 Text Tracking Animation](#426-text-tracking-animation)
- [4.2.7 Typographic Masking](#427-typographic-masking)
- [4.2.8 Kinetic Typography Synchronization](#428-kinetic-typography-synchronization)

<details>
<summary>Original references · Kinetic Typography</summary>

![Original Kinetic Typography · KT1.gif](../../assets/movement-techniques/KT1.gif)

</details>

Kinetic typography transforms text from a static reading element into an expressive visual component, in which motion behavior reinforces the semantic meaning, intonation, and rhythm of the message.

## 4.2.1 Text Reveal

**Text Reveal** consists of gradually or suddenly revealing blocks of text, generally controlled by invisible spatial boundaries (masks). This allows words to appear on screen as if emerging from behind physical planes within a two-dimensional space.

**Study check** · Keep the type baseline fixed. Animate the coverage boundary and include the full glyph bounds at the last frame.

[Motion preview](../../assets/studies/096-text-reveal-1.gif) · [Annotated frames](../../assets/studies/096-text-reveal-1.png) · [Five studies](../../examples/type.md#text-reveal)

## 4.2.2 Character-by-Character Animation

A technique based on segmenting the shaped text into animatable clusters, applying transformations such as position, scale, rotation, or opacity with a sequential temporal offset between each character.

**Study check** · Offset each glyph from a common cue. Preserve shaping clusters in scripts where characters share strokes.

[Motion preview](../../assets/studies/101-character-by-character-animation-1.gif) · [Annotated frames](../../assets/studies/101-character-by-character-animation-1.png) · [Five studies](../../examples/type.md#character-by-character-animation)

## 4.2.3 Word-by-Word Animation

Groups characters into complete lexical units, prioritizing rapid readability and the semantic impact of key terms. It is widely used to accompany dynamic narration without fragmenting visual comprehension.

**Study check** · Reveal complete words. Budget a reading hold after the final word arrives and verify that no word changes line.

[Motion preview](../../assets/studies/106-word-by-word-animation-1.gif) · [Annotated frames](../../assets/studies/106-word-by-word-animation-1.png) · [Five studies](../../examples/type.md#word-by-word-animation)

## 4.2.4 Line-by-Line Animation

Structures the entrance and exit of paragraphs or titles into distinct horizontal blocks, establishing reading hierarchy and a clean visual cadence. It is particularly suitable for editorial layouts and corporate presentations.

**Study check** · Resolve line breaks first. Stagger baselines in reading order and measure the final line against the bottom safe area.

[Motion preview](../../assets/studies/111-line-by-line-animation-1.gif) · [Annotated frames](../../assets/studies/111-line-by-line-animation-1.png) · [Five studies](../../examples/type.md#line-by-line-animation)

## 4.2.5 Text Morphing

A process of vector interpolation or fluid distortion that transforms the geometry of one character or word directly into another glyph. It requires vertex compatibility or mesh manipulation (*mesh warp*) to prevent visual discontinuities.

**Study check** · Map five corresponding stroke vertices in order. Inspect the halfway silhouette for collapsed segments.

[Motion preview](../../assets/studies/116-text-morphing-1.gif) · [Annotated frames](../../assets/studies/116-text-morphing-1.png) · [Five studies](../../examples/type.md#text-morphing)

## 4.2.6 Text Tracking Animation

Dynamically manipulates the uniform horizontal spacing (*tracking*) between the characters of a word, creating sensations of atmospheric expansion, dramatic tension, or kinetic compression before a transition.

**Study check** · Animate the advance between letters about the middle glyph. Check both outer edges at maximum tracking.

[Motion preview](../../assets/studies/121-text-tracking-animation-1.gif) · [Annotated frames](../../assets/studies/121-text-tracking-animation-1.png) · [Five studies](../../examples/type.md#text-tracking-animation)

## 4.2.7 Typographic Masking

Uses the solid geometry of letters themselves as a clipping window (*matte*) to display videos, textures, or other moving graphic layers within their interior, integrating text and imagery into a single visual plane.

**Study check** · Keep the glyph alpha fixed while the stripe texture moves underneath. Inspect the counters at maximum contrast.

[Motion preview](../../assets/studies/126-typographic-masking-1.gif) · [Annotated frames](../../assets/studies/126-typographic-masking-1.png) · [Five studies](../../examples/type.md#typographic-masking)

## 4.2.8 Kinetic Typography Synchronization

Aligns selected typographic events with meaningful audio cues such as phrase onsets, stressed syllables, musical accents, or transients. Choose a cue that supports the message; not every character or keyframe should snap to a waveform peak.

**Study check** · The orange playhead crosses synthetic cue markers. Snap emphasis peaks to the nearest delivery frame and report drift.

[Motion preview](../../assets/studies/131-kinetic-typography-synchronization-1.gif) · [Annotated frames](../../assets/studies/131-kinetic-typography-synchronization-1.png) · [Five studies](../../examples/type.md#kinetic-typography-synchronization)

---

**Related modules** · [Text Layout & Audio Cues](../implementation/typography-audio.md) · [Reveal & Masking Techniques](masking.md)

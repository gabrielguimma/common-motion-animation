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

### How to use the modules

1. Identify the shot's main problem. For a simple question, answer from the relevant section. For a production request, follow §6.
2. Choose one technique from §4. If the choice is unclear, use §4.12. Consult a principle in §3 when the movement needs a timing or composition decision.
3. For implementation, open only the applicable examples in §7 or the technical reference in §11. Treat numerical study settings as examples.
4. Resolve each link from the Markdown file that contains it. Read the relevant subsection first. Follow a related module only when the current decision requires it.
5. Check the result against the brief using §8. Report what you actually inspected using §9.

For example, a narrated title needs [kinetic typography](references/techniques/kinetic-typography.md) and [cue mapping](references/implementation/typography-audio.md). A logo that bounces too long needs [overshoot](references/shared-principles/overshoot.md) and [spring evaluation](references/implementation/interpolation.md).

## 3. Shared Principles

The numerical values in study checks describe examples. Recalculate them for the target shot and delivery rate.

This section brings together the technical and visual foundations that should guide the creation and implementation of all animations in the library. Agents should understand these principles and apply them according to each project's requirements, avoiding generic or visually purposeless movements.

| Section | Module | When to open it |
| --- | --- | --- |
| 3.1 | [Easing Curves](references/shared-principles/easing-curves.md) | Choose the rate of change for an entrance, exit or continuous move. |
| 3.2 | [Timing & Spacing](references/shared-principles/timing-spacing.md) | Fit a move or stagger to a fixed number of frames. |
| 3.3 | [Anticipation](references/shared-principles/anticipation.md) | Prepare the viewer for a change of direction or a large impact. |
| 3.4 | [Overshoot](references/shared-principles/overshoot.md) | Control travel past a target and the return to rest. |
| 3.5 | [Motion Blur](references/shared-principles/motion-blur.md) | Estimate streak length or diagnose smeared edges during a fast move. |
| 3.6 | [Composition & Visual Hierarchy](references/shared-principles/composition.md) | Decide which graphic should draw attention during each beat. |

## 4. Motion Design Techniques

The checks below refer to specific study settings. Choose production parameters from the brief. Each demo isolates one motion problem and uses synthetic content. Read the matching gallery note for assumptions and simplifications.

| Section | Module | When to open it |
| --- | --- | --- |
| 4.1 | [Movement & Transform Techniques](references/techniques/movement.md) | Set a pivot, motion path or chain of related movements. |
| 4.2 | [Kinetic Typography](references/techniques/kinetic-typography.md) | Reveal, transform or synchronize letters, words and lines. |
| 4.3 | [Shape & Graphic Animation](references/techniques/shape-animation.md) | Morph a contour, trace a path or build a repeated vector pattern. |
| 4.4 | [Reveal & Masking Techniques](references/techniques/masking.md) | Control coverage with geometry, alpha or luminance. |
| 4.5 | [Transition Techniques](references/techniques/transitions.md) | Join two shots using a cut, a shared shape, a camera move or a graphic wipe. |
| 4.6 | [Camera & Cinematic Techniques](references/techniques/camera.md) | Choose camera rotation, translation, focal length or focus changes. |
| 4.7 | [Particle & Procedural Animation](references/techniques/particles.md) | Design emitters, trails, secondary particles or procedural variation. |
| 4.8 | [3D Motion Techniques](references/techniques/3d-motion.md) | Plan an object turn, extrusion, light pass or articulated shot. |
| 4.9 | [Visual Effects & Compositing](references/techniques/visual-effects.md) | Add optical treatments, keying or displacement to a finished motion pass. |
| 4.10 | [Data Visualization Animation](references/techniques/data-visualization.md) | Animate quantities, trend lines, comparisons or source-driven labels. |
| 4.11 | [Looping & Repeating Techniques](references/techniques/looping.md) | Make a seamless repeat or synchronize multiple periods. |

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

Each topic links to a representative motion study and an annotated sequence. The gallery exposes all five variations per topic, including their direct GIF and PNG links. Original references use the existing repository assets. Preserve filename case and encoded spaces. Paths resolve relative to each module. Keep `references/`, `assets/` and `examples/` beside the root `SKILL.md`.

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

| Section | Module | When to open it |
| --- | --- | --- |
| 7.2, 7.3, 11.8 | [YAML Motion Specifications](references/implementation/yaml.md) | Describe a title, narration cue or layered camera move in portable data. |
| 7.4, 7.5, 11.9, 11.10 | [Swift & Core Animation](references/implementation/swift.md) | Implement a layer entrance, path or composition on an Apple platform. |

For curve presets and keyframe spacing in either language, see [§3.1](references/shared-principles/easing-curves.md) and [§3.2](references/shared-principles/timing-spacing.md).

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

[Kinetic Typography](references/techniques/kinetic-typography.md) → [Text Layout & Audio Cues](references/implementation/typography-audio.md) → [YAML Motion Specifications](references/implementation/yaml.md)

### 10.2 Shot Transition

Inspect movement and direction in both shots when available. Choose a whip pan, match cut, or shape wipe based on a shared direction, shape, or color. Specify cut point, duration, blur direction, and how outgoing motion resolves into the next shot.

[Transition Techniques](references/techniques/transitions.md) → [Camera & Cinematic Techniques](references/techniques/camera.md)

### 10.3 Reusable Swift Preset

For a reusable title entrance, expose duration, offset, opacity, easing, and stagger as parameters. Document units, defaults, valid ranges, and frame-size adaptation. Set model-layer final values and verify in the host view.

[Swift & Core Animation](references/implementation/swift.md) → [Timing & Spacing](references/shared-principles/timing-spacing.md)

### 10.4 Missing Assets

Identify the missing logo, font, footage, audio, or illustration. Continue with a labeled placeholder when practical. Do not change existing references. If a new visual file is needed, tell the user its contents, format, dimensions, transparency needs, and intended repository path; let the user generate and add it when that is their preference.

## 11. Advanced Technical Specification

| Section | Module | When to open it |
| --- | --- | --- |
| 11.1, 11.11 | [Frame Timing & Periodic Sampling](references/implementation/timebase.md) | Map editorial boundaries to samples or diagnose a loop seam. |
| 11.2, 11.4 | [Curve Evaluation & Interpolation](references/implementation/interpolation.md) | Evaluate Bézier timing, damped springs, rotations or constant-speed paths. |
| 11.3, 11.12 | [Coordinates & Renderer Adaptation](references/implementation/coordinates.md) | Translate a specification between tools with different axes, units or transform conventions. |
| 11.5, 11.6 | [Text Layout & Audio Cues](references/implementation/typography-audio.md) | Turn narration or beat markers into readable text timing. |
| 11.7 | [Rendering & Compositing](references/implementation/rendering.md) | Choose sampling, color and alpha conventions or inspect an export. |

The advanced code examples retain their chapter numbers. Open [§11.8 for layered parallax](references/implementation/yaml.md#118-yaml-camera-move-and-layered-parallax), [§11.9 for path animation](references/implementation/swift.md#119-swift-path-animation) or [§11.10 for composition timing](references/implementation/swift.md#1110-swift-avfoundation-composition-timing).

## 12. Packaging and Host Integration

Keep one entry point per installation. The 24 reference modules are supporting documents. They share the same asset and example directories and do not need separate commands or skill manifests.

A skill package requires a directory containing a file named SKILL.md with YAML frontmatter and the instructions. Keep the canonical skill name cmotion so Claude Code exposes /cmotion and Codex exposes $cmotion for direct invocation. The source document local filename does not change the required package filename.

For repository-scoped installation, place the same skill content at the host’s discovery path:

~~~text
.claude/skills/cmotion/SKILL.md     # Claude Code and compatible Claude project sessions
.agents/skills/cmotion/SKILL.md     # Codex project skill
~~~

For Claude.ai account-level cloud sessions, upload/enable the skill using the account’s skill management flow; a local machine-only path is not visible to cloud sessions. If distributing from a repository, retain the folder name cmotion and the required SKILL.md filename. When both host paths are checked into one repository, generate any host-specific entry points from this canonical source during release. For a standalone installation, copy `SKILL.md`, `references/`, `examples/` and `assets/` together into the host’s `cmotion/` directory. When generating multiple in-repository entries, rewrite the links relative to each entry and verify them. Avoid shipping duplicate media in the repository.

The portable frontmatter should remain limited to shared fields name and description. Claude-specific optional frontmatter can be rejected by cloud skill upload validation or ignored by other hosts, so add platform metadata only in a host-specific package when that host’s documentation explicitly supports it. Verify discovery in a clean session. Confirm the loaded identifier and open one linked study before relying on automatic selection.

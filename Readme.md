<h1 align="center">
  <img
    src="assets/logo/Common-Motion-Animations-Intro.gif"
    alt="Common Motion Animations"
    width="900"
  />
</h1>

## 01. Overview

<p align="center">
  <img
    src="assets/logo/Common-Motion-Animations-Depth.gif"
    alt="A blue and violet 3D knot speeds up and slows down as a dot traces an easing curve."
    width="900"
  />
</p>

**Common Motion Animations** is an open-source skill that helps Claude Code and OpenAI Codex create motion graphics for video. It pairs code with **over 1,000 visual references** to show how to time a title to speech, control acceleration, and connect shots.

## 02. Using the library

<p align="center">
  <img src="assets/panels/library.gif" alt="The library groups 24 modules into six principles, eleven technique families and seven implementation guides." width="900" />
</p>

Start with [SKILL.md](SKILL.md) and choose the question you want to answer. For a title like **PULSE** in [How it works](#06-how-it-works), you can follow one idea through three parts of the library.

| Question | Where to look | What to try |
| --- | --- | --- |
| How should the letters move? | [Principles](SKILL.md#3-shared-principles) | Compare [easing curves](#04-easing-curves) over the same distance. Pick one that lets the letters settle before the reading hold. |
| How should the word appear? | [Techniques](SKILL.md#4-motion-design-techniques) | Compare [five character-by-character reveals](examples/type.md#character-by-character-animation). Watch how the delay between letters changes the rhythm. |
| How do I build it? | [Implementation](references/implementation) | Use the [frame timing guide](references/implementation/timebase.md) to turn the chosen delay into keyframes at your delivery rate. |

Browse the [12 galleries](examples/README.md) for all 500 studies. Play a GIF to judge the rhythm, then open its paired PNG to compare four frames.

## 03. Animation techniques

<p align="center">
  <img src="assets/panels/techniques.gif" alt="Animated overview of all 11 technique families, from movement and typography to data graphics and looping." width="900" />
</p>

An animation technique defines what changes in a shot. A mask reveals part of a title, a camera move changes the viewpoint, and a transition connects two shots. Use the [technique selector](SKILL.md#412-technique-selection-and-failure-modes) to choose an approach for your scene.

**Explore all 89 techniques.** Open a family to compare its studies side by side. Select a technique name for its individual GIF, or follow the guide for instructions.

<details>
<summary><strong>01 · Movement &amp; transforms</strong> · 8 techniques</summary>

Watch the orange pivot stay still as the shape scales. In the follow-through study, the last joint keeps moving after the first one stops.

[Technical guide](references/techniques/movement.md) · [All 40 studies and frame breakdowns](examples/movement.md)

<p align="center">
  <img src="assets/panels/movement.gif" alt="Movement and transforms studies in section 4.1, in the order listed below." width="900" />
</p>

[Position Animation](assets/studies/056-position-animation-1.gif) · [Scale Animation](assets/studies/062-scale-animation-2.gif) · [Rotation Animation](assets/studies/068-rotation-animation-3.gif) · [Path Animation](assets/studies/072-path-animation-2.gif) · [Follow-Through](assets/studies/078-follow-through-3.gif) · [Overlapping Action](assets/studies/084-overlapping-action-4.gif) · [Squash & Stretch](assets/studies/089-squash-stretch-4.gif) · [Secondary Motion](assets/studies/093-secondary-motion-3.gif)

</details>

<details>
<summary><strong>02 · Kinetic typography</strong> · 8 techniques</summary>

Compare revealing a line by character, word, or phrase. Check how much time remains to read it after the last word appears.

[Technical guide](references/techniques/kinetic-typography.md) · [All 40 studies and frame breakdowns](examples/type.md)

<p align="center">
  <img src="assets/panels/kinetic-typography.gif" alt="Kinetic typography studies in section 4.2, in the order listed below." width="900" />
</p>

[Text Reveal](assets/studies/096-text-reveal-1.gif) · [Character-by-Character Animation](assets/studies/103-character-by-character-animation-3.gif) · [Word-by-Word Animation](assets/studies/108-word-by-word-animation-3.gif) · [Line-by-Line Animation](assets/studies/112-line-by-line-animation-2.gif) · [Text Morphing](assets/studies/118-text-morphing-3.gif) · [Text Tracking Animation](assets/studies/123-text-tracking-animation-3.gif) · [Typographic Masking](assets/studies/128-typographic-masking-3.gif) · [Kinetic Typography Synchronization](assets/studies/132-kinetic-typography-synchronization-2.gif)

</details>

<details>
<summary><strong>03 · Shapes &amp; paths</strong> · 8 techniques</summary>

Trace the leading edge of a stroke, then compare it with a shape whose entire outline changes.

[Technical guide](references/techniques/shape-animation.md) · [All 40 studies and frame breakdowns](examples/shapes.md)

<p align="center">
  <img src="assets/panels/shape-animation.gif" alt="Shapes and paths studies in section 4.3, in the order listed below." width="900" />
</p>

[Shape Morphing](assets/studies/138-shape-morphing-3.gif) · [Path Morphing](assets/studies/143-path-morphing-3.gif) · [Stroke Animation](assets/studies/146-stroke-animation-1.gif) · [Trim Paths](assets/studies/153-trim-paths-3.gif) · [Shape Deformation](assets/studies/158-shape-deformation-3.gif) · [Liquid Motion](assets/studies/163-liquid-motion-3.gif) · [Line Drawing Animation](assets/studies/168-line-drawing-animation-3.gif) · [Repeater Animation](assets/studies/173-repeater-animation-3.gif)

</details>

<details>
<summary><strong>04 · Masks &amp; reveals</strong> · 8 techniques</summary>

Watch which parts of the second image become visible as the mask moves. Compare a hard wipe with a gradual change in transparency.

[Technical guide](references/techniques/masking.md) · [All 40 studies and frame breakdowns](examples/masks.md)

<p align="center">
  <img src="assets/panels/masking.gif" alt="Masks and reveals studies in section 4.4, in the order listed below." width="900" />
</p>

[Mask Reveal](assets/studies/178-mask-reveal-3.gif) · [Clipping Mask](assets/studies/183-clipping-mask-3.gif) · [Wipe Transition](assets/studies/187-wipe-transition-2.gif) · [Track Matte](assets/studies/193-track-matte-3.gif) · [Alpha Matte](assets/studies/198-alpha-matte-3.gif) · [Luma Matte](assets/studies/203-luma-matte-3.gif) · [Radial Reveal](assets/studies/206-radial-reveal-1.gif) · [Split Reveal](assets/studies/213-split-reveal-3.gif)

</details>

<details>
<summary><strong>05 · Transitions</strong> · 10 techniques</summary>

Follow the subject across the cut. A match cut keeps its position, while a whip pan uses rapid sideways movement to connect the shots.

[Technical guide](references/techniques/transitions.md) · [All 50 studies and frame breakdowns](examples/transitions.md)

<p align="center">
  <img src="assets/panels/transitions.gif" alt="Transitions studies in section 4.5, in the order listed below." width="900" />
</p>

[Cut Transition](assets/studies/218-cut-transition-3.gif) · [Whip Pan](assets/studies/223-whip-pan-3.gif) · [Zoom Transition](assets/studies/228-zoom-transition-3.gif) · [Spin Transition](assets/studies/233-spin-transition-3.gif) · [Match Cut](assets/studies/238-match-cut-3.gif) · [Morph Transition](assets/studies/243-morph-transition-3.gif) · [Glitch Transition](assets/studies/248-glitch-transition-3.gif) · [Liquid Transition](assets/studies/252-liquid-transition-2.gif) · [Seamless Transition](assets/studies/258-seamless-transition-3.gif) · [Shape-Based Transition](assets/studies/263-shape-based-transition-3.gif)

</details>

<details>
<summary><strong>06 · Camera &amp; depth</strong> · 9 techniques</summary>

Compare a zoom with a dolly move. Watch how the distance between foreground and background shapes appears to change.

[Technical guide](references/techniques/camera.md) · [All 45 studies and frame breakdowns](examples/camera.md)

<p align="center">
  <img src="assets/panels/camera.gif" alt="Camera and depth studies in section 4.6, in the order listed below." width="900" />
</p>

[Camera Pan](assets/studies/268-camera-pan-3.gif) · [Camera Tilt](assets/studies/273-camera-tilt-3.gif) · [Camera Zoom](assets/studies/278-camera-zoom-3.gif) · [Dolly Movement](assets/studies/283-dolly-movement-3.gif) · [Tracking Shot](assets/studies/288-tracking-shot-3.gif) · [Orbit Camera](assets/studies/292-orbit-camera-2.gif) · [Parallax Effect](assets/studies/298-parallax-effect-3.gif) · [Depth of Field](assets/studies/303-depth-of-field-3.gif) · [Camera Shake](assets/studies/307-camera-shake-2.gif)

</details>

<details>
<summary><strong>07 · Particles &amp; procedural motion</strong> · 8 techniques</summary>

Follow a single particle from emission to the end of its trail. Compare that path with the repeated motion of a procedural wave.

[Technical guide](references/techniques/particles.md) · [All 40 studies and frame breakdowns](examples/particles.md)

<p align="center">
  <img src="assets/panels/particles.gif" alt="Particles and procedural motion studies in section 4.7, in the order listed below." width="900" />
</p>

[Particle Systems](assets/studies/313-particle-systems-3.gif) · [Particle Emitters](assets/studies/318-particle-emitters-3.gif) · [Particle Trails](assets/studies/321-particle-trails-1.gif) · [Physics-Based Animation](assets/studies/328-physics-based-animation-3.gif) · [Procedural Motion](assets/studies/333-procedural-motion-3.gif) · [Randomized Motion](assets/studies/338-randomized-motion-3.gif) · [Noise-Based Animation](assets/studies/343-noise-based-animation-3.gif) · [Fluid Simulation](assets/studies/348-fluid-simulation-3.gif)

</details>

<details>
<summary><strong>08 · 3D motion</strong> · 8 techniques</summary>

Compare rotating an object with moving the camera around it. Then watch how a moving highlight changes the apparent surface of a sphere.

[Technical guide](references/techniques/3d-motion.md) · [All 40 studies and frame breakdowns](examples/spatial.md)

<p align="center">
  <img src="assets/panels/3d-motion.gif" alt="3D motion studies in section 4.8, in the order listed below." width="900" />
</p>

[3D Object Animation](assets/studies/353-3d-object-animation-3.gif) · [3D Camera Movement](assets/studies/358-3d-camera-movement-3.gif) · [Extrusion Animation](assets/studies/363-extrusion-animation-3.gif) · [3D Typography](assets/studies/366-3d-typography-1.gif) · [Lighting Animation](assets/studies/373-lighting-animation-3.gif) · [Material Animation](assets/studies/377-material-animation-2.gif) · [Rigging & Character Animation](assets/studies/383-rigging-character-animation-3.gif) · [3D Scene Transitions](assets/studies/388-3d-scene-transitions-3.gif)

</details>

<details>
<summary><strong>09 · Effects &amp; compositing</strong> · 8 techniques</summary>

Look at the edges of the letters. Chromatic aberration separates the color channels, while bloom spreads light around bright areas.

[Technical guide](references/techniques/visual-effects.md) · [All 40 studies and frame breakdowns](examples/effects.md)

<p align="center">
  <img src="assets/panels/visual-effects.gif" alt="Effects and compositing studies in section 4.9, in the order listed below." width="900" />
</p>

[Glitch Effects](assets/studies/393-glitch-effects-3.gif) · [Chromatic Aberration](assets/studies/398-chromatic-aberration-3.gif) · [Glow & Bloom](assets/studies/403-glow-bloom-3.gif) · [Light Leaks](assets/studies/408-light-leaks-3.gif) · [Distortion Effects](assets/studies/413-distortion-effects-3.gif) · [Displacement Mapping](assets/studies/418-displacement-mapping-3.gif) · [Green Screen & Chroma Key](assets/studies/423-green-screen-chroma-key-3.gif) · [Layer Compositing](assets/studies/428-layer-compositing-3.gif)

</details>

<details>
<summary><strong>10 · Data visualization</strong> · 8 techniques</summary>

Check the baseline, labels, and final values as the chart builds. Compare a simultaneous reveal with a staggered one.

[Technical guide](references/techniques/data-visualization.md) · [All 40 studies and frame breakdowns](examples/data.md)

<p align="center">
  <img src="assets/panels/data-visualization.gif" alt="Data visualization studies in section 4.10, in the order listed below." width="900" />
</p>

[Animated Charts](assets/studies/433-animated-charts-3.gif) · [Bar Chart Animation](assets/studies/438-bar-chart-animation-3.gif) · [Line Chart Animation](assets/studies/443-line-chart-animation-3.gif) · [Pie & Donut Chart Animation](assets/studies/446-pie-donut-chart-animation-1.gif) · [Number Counter Animation](assets/studies/454-number-counter-animation-4.gif) · [Infographic Animation](assets/studies/458-infographic-animation-3.gif) · [Data-Driven Motion](assets/studies/463-data-driven-motion-3.gif) · [Quantitative Integrity and Annotation](assets/studies/468-quantitative-integrity-and-annotation-3.gif)

</details>

<details>
<summary><strong>11 · Loops &amp; repetition</strong> · 6 techniques</summary>

Track one point across the loop boundary. Compare continuous rotation with a ping-pong move that reverses direction.

[Technical guide](references/techniques/looping.md) · [All 30 studies and frame breakdowns](examples/loops.md)

<p align="center">
  <img src="assets/panels/looping.gif" alt="Loops and repetition studies in section 4.11, in the order listed below." width="900" />
</p>

[Seamless Loop](assets/studies/473-seamless-loop-3.gif) · [Ping-Pong Animation](assets/studies/476-ping-pong-animation-1.gif) · [Infinite Rotation](assets/studies/483-infinite-rotation-3.gif) · [Cycle Animation](assets/studies/488-cycle-animation-3.gif) · [Repeating Patterns](assets/studies/493-repeating-patterns-3.gif) · [Loop Synchronization](assets/studies/496-loop-synchronization-1.gif)

</details>

## 04. Easing curves

<p align="center">
  <img src="assets/panels/easing.gif" alt="Seven cubic Bézier presets compared with linear motion over two seconds. Overshoot Out passes the target, while Anticipate starts by moving backward." width="900" />
</p>

Easing controls **how fast a movement unfolds**. Read each graph from left to right for time and from bottom to top for progress. A steeper curve means faster movement. The white dot follows the curve, and the sphere below shows the resulting position.

Every sphere has the same start and end points and **two seconds** to move. **Linear** is the constant-speed reference. Watch **Anticipate** move backward at the start and **Overshoot Out** pass the finish before settling.

| Preset GIF | What to watch | Variations |
| --- | --- | --- |
| [Out](assets/studies/001-out-1.gif) | Quick departure followed by a smooth settle. | [5 studies](examples/principles.md#out) |
| [In](assets/studies/006-in-1.gif) | Gradual start followed by acceleration. | [5 studies](examples/principles.md#in) |
| [In Out Quart-like](assets/studies/011-in-out-quart-like-1.gif) | Controlled acceleration and deceleration. | [5 studies](examples/principles.md#in-out-quart-like) |
| [Out Quart](assets/studies/016-out-quart-1.gif) | Strong initial movement with a long settle. | [5 studies](examples/principles.md#out-quart) |
| [Overshoot Out](assets/studies/021-overshoot-out-1.gif) | Progress briefly exceeds the destination before settling. | [5 studies](examples/principles.md#overshoot-out) |
| [Snappy Out](assets/studies/026-snappy-out-1.gif) | Fast, concise graphic entrance. | [5 studies](examples/principles.md#snappy-out) |
| [Anticipate](assets/studies/031-anticipate-1.gif) | Brief reverse progress before the main movement. | [5 studies](examples/principles.md#anticipate) |

Find the [Bézier control points and YAML presets](references/shared-principles/easing-curves.md#313-main-easing-presets), the [Swift implementation](references/shared-principles/easing-curves.md#314-swift-implementation), and the [curve evaluation method](references/implementation/interpolation.md).

## 05. Visual demonstrations


## 06. How it works

<p align="center">
  <img src="assets/panels/workflow.gif" alt="PULSE rises into view one letter at a time, holds, then exits upward. A playhead tracks all 100 frames." width="900" />
</p>

The [workflow](SKILL.md#6-execution-workflow) turns a brief into a shot plan, then guides the agent through implementation and review. Try this brief with the skill enabled.

> Animate the word PULSE in four seconds at 25 fps. Bring the letters up from below, two frames apart. Keep the full word still for 2.4 seconds, then move the letters off the top in the same order.

| Phase | Frames at 25 fps | What to check |
| --- | --- | --- |
| Enter | 00–19 | Start a new letter every two frames. Give each letter 12 frames to arrive. |
| Hold | 20–79 | Keep all five letters on the same baseline for 60 frames. |
| Exit | 80–99 | Repeat the two-frame stagger and clear the title before the loop restarts. |

Play the shot at normal speed, then inspect frames **20**, **79**, and **99** for readability and clipping. Use the [final technical audit](SKILL.md#84-final-technical-audit) before export.

## 07. Installation

<p align="center">
  <img src="assets/panels/installation.gif" alt="SKILL.md and the references, examples and assets folders go together inside cmotion/." width="900" />
</p>

[Download the repository ZIP](https://github.com/gabrielguimma/common-motion-animation-/archive/refs/heads/main.zip) and extract it. For a project installation, create the folder for your coding agent at the root of the project where you want to use the skill.

| Agent | Destination folder | Invoke with |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/cmotion/` | `/cmotion` |
| [OpenAI Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/cmotion/` | `$cmotion` |

Copy **`SKILL.md`**, **`references/`**, **`examples/`**, and **`assets/`** directly into that folder. Keep them together so the relative links work. The entry point should be `cmotion/SKILL.md`, with no extra ZIP folder in between.

Open a fresh session in your project. Type the invocation above followed by this request.

> Find the character-by-character animation guide and open one matching GIF. Tell me which files you used.

The response should identify the [kinetic typography module](references/techniques/kinetic-typography.md) and a GIF in [assets/studies](assets/studies). If the agent cannot find them, check the [project setup guide](SKILL.md#12-packaging-and-host-integration).

## 08. Project structure

<p align="center">
  <img
    src="assets/logo/Common-Motion-Animations-Project-Structure.gif"
    alt="A light follows a Bézier curve and travels down three glass layers."
    width="900"
  />
</p>

Start with [SKILL.md](SKILL.md) and follow the links for the shot you want to make. For a title that appears from behind a mask, read [Text Reveal](references/techniques/kinetic-typography.md#421-text-reveal), then compare the [five variations](examples/type.md#text-reveal). Play the GIFs to judge the pace and open the PNGs to check when each letter becomes visible.

| Location | What you'll find |
| --- | --- |
| [SKILL.md](SKILL.md) | The workflow for interpreting a brief, choosing modules, and reviewing a render. |
| [references/shared-principles](references/shared-principles) | Six guides on easing, timing and spacing, anticipation, overshoot, motion blur, and composition. |
| [references/techniques](references/techniques) | 89 techniques grouped into 11 families, each with practical checks for the shot. |
| [references/implementation](references/implementation) | YAML and Swift examples plus five guides covering frame rates, interpolation, coordinates, audio synchronization, and rendering. |
| [examples](examples/README.md) | 12 galleries for comparing different treatments of the same motion. |
| [assets](assets) | The [GIF and PNG pairs](assets/studies), original visual references, and [project artwork](assets/logo). |

## 09. Roadmap

<p align="center">
  <img
    src="assets/logo/Common-Motion-Animations-Roadmap.gif"
    alt="A light travels along a curved path, illuminating three glass keyframes in sequence."
    width="900"
  />
</p>

The library currently isolates one motion decision at a time. The proposed next steps focus on combining those decisions in complete shots and making the results easier to reproduce.

1. **Build a complete shot.** Walk through a five-second title sequence from the initial brief to the final render. Show where the voice cue lands, how long the title stays readable, and when the transition begins.
2. **Compare frame rates.** Render the same sequence at 24, 30, and 60 fps. Include a timing sheet so readers can match each cue to a frame at their delivery rate.
3. **Automate library checks.** Check relative links, flag missing GIF or PNG partners, and verify that each gallery lists every study before publishing updates.

## 10. Use of AI

<p align="center">
  <img src="assets/panels/use-of-ai.gif" alt="A metallic four-point star rotates as three lights orbit it." width="900" />
</p>

**During development**, ChatGPT helped organize the skill by splitting the original document into 24 reference modules and editing the documentation. It also helped write the animation code for the motion studies and create the artwork and animated banners in this README.

**When you use the skill**, Claude Code or OpenAI Codex can turn a brief into a shot plan and write animation code for your chosen tools. For a narrated title, ask the agent to mark the first spoken word, the frame where the full title becomes readable, and the start of the exit. Play the rendered shot with sound to check those decisions before export.

## 11. License

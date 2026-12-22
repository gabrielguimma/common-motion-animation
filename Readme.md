<h1 align="center">
  <img
    src="assets/logo/Common-Motion-Animations-Intro.gif"
    alt="Common Motion Animations"
    width="900"
  />
</h1>

<p align="center"><a href="https://gabrielguimma.github.io/common-motion-animation/">Explore the interactive website</a> · <a href="#07-installation">Download the skill</a></p>

## 01. Overview

<p align="center">
  <img
    src="assets/logo/Common-Motion-Animations-Depth.gif"
    alt="A blue and violet 3D knot speeds up and slows down as a dot traces an easing curve."
    width="900"
  />
</p>

**Common Motion Animations** is an open-source skill for creating motion graphics with Claude Code and OpenAI Codex. Use it to turn a brief into a timed sequence, write animation code, and review the result. The library includes **over 1,000 visual references** for typography, transitions, camera moves, and more.

I wrote the original documentation and handpicked the initial visual references. See [Use of AI](#10-use-of-ai) for how ChatGPT and Codex helped me organize the guides, generate GIFs, and test the rendering tools.

[Install the skill](#07-installation) or [browse the studies](examples/README.md) directly on GitHub.

## 02. Using the library

<p align="center">
  <img src="assets/panels/library.gif" alt="The library groups 24 modules into six principles, eleven technique families and seven implementation guides." width="900" />
</p>

Start with the effect you want the viewer to notice. If a title feels rushed, for example, the letters might be moving too quickly, or the last letter might arrive too late. The library lets you test those possibilities separately.

| Question | Where to look | What to compare |
| --- | --- | --- |
| How should each letter move? | [Shared principles](SKILL.md#3-shared-principles) | In the [easing panel](#04-easing-curves), compare **Out** and **In**. Both take two seconds, but they reach the halfway point at different times. |
| When should each letter start? | [Animation techniques](SKILL.md#4-motion-design-techniques) | Open the [five character reveals](examples/type.md#character-by-character-animation). Compare the delay between letters and watch when the full word becomes readable. |
| How much time is left to read? | [Frame timing](references/implementation/timebase.md) | Count from the last letter’s arrival to the start of the exit. The [PULSE example](#06-how-it-works) gives the viewer 60 frames at 25 fps. |

**Try a comparison.** Play [study 101](assets/studies/101-character-by-character-animation-1.gif) and [study 105](assets/studies/105-character-by-character-animation-5.gif), then compare their [annotated frames](examples/type.md#character-by-character-animation). Both clips last two seconds. Which one gives you more time to read the whole word?

The [12 galleries](examples/README.md) cover 100 topics with five variations each. To work with an agent, give it the study number, the change you want, and your target frame rate. For example, ask it to adapt study 101 to a five-letter title at 25 fps while keeping the full word visible for 2.4 seconds.

## 03. Animation techniques

<p align="center">
  <img src="assets/panels/techniques.gif" alt="Animated overview of all 11 technique families, from movement and typography to data graphics and looping." width="900" />
</p>

Choose a technique based on what the shot needs to communicate. A mask can reveal a title, a camera move can shift attention to a detail, and a match cut can connect two scenes through a shared shape.

Explore **89 techniques across 11 families**. Open a family to compare examples side by side, then select a technique name to play its GIF. If several approaches could work, the [technique selector](SKILL.md#412-technique-selection-and-failure-modes) explains what to check before choosing one.

<details>
<summary><strong>01 · Movement &amp; transforms</strong> · 8 techniques</summary>

Watch the shape grow around the fixed orange pivot. In the follow-through study, notice how the last joint keeps moving after the first stops.

[Technical guide](references/techniques/movement.md) · [All 40 studies and frame breakdowns](examples/movement.md)

<p align="center">
  <img src="assets/panels/movement.gif" alt="Movement and transforms studies in section 4.1, in the order listed below." width="900" />
</p>

[Position Animation](assets/studies/056-position-animation-1.gif) · [Scale Animation](assets/studies/062-scale-animation-2.gif) · [Rotation Animation](assets/studies/068-rotation-animation-3.gif) · [Path Animation](assets/studies/072-path-animation-2.gif) · [Follow-Through](assets/studies/078-follow-through-3.gif) · [Overlapping Action](assets/studies/084-overlapping-action-4.gif) · [Squash & Stretch](assets/studies/089-squash-stretch-4.gif) · [Secondary Motion](assets/studies/093-secondary-motion-3.gif)

</details>

<details>
<summary><strong>02 · Kinetic typography</strong> · 8 techniques</summary>

Compare reveals by character, word, and line. Notice how each choice affects the time left to read the complete title.

[Technical guide](references/techniques/kinetic-typography.md) · [All 40 studies and frame breakdowns](examples/type.md)

<p align="center">
  <img src="assets/panels/kinetic-typography.gif" alt="Kinetic typography studies in section 4.2, in the order listed below." width="900" />
</p>

[Text Reveal](assets/studies/096-text-reveal-1.gif) · [Character-by-Character Animation](assets/studies/103-character-by-character-animation-3.gif) · [Word-by-Word Animation](assets/studies/108-word-by-word-animation-3.gif) · [Line-by-Line Animation](assets/studies/112-line-by-line-animation-2.gif) · [Text Morphing](assets/studies/118-text-morphing-3.gif) · [Text Tracking Animation](assets/studies/123-text-tracking-animation-3.gif) · [Typographic Masking](assets/studies/128-typographic-masking-3.gif) · [Kinetic Typography Synchronization](assets/studies/132-kinetic-typography-synchronization-2.gif)

</details>

<details>
<summary><strong>03 · Shapes &amp; paths</strong> · 8 techniques</summary>

Watch a stroke travel along a fixed path. Then compare it with a morph, where the path itself changes shape.

[Technical guide](references/techniques/shape-animation.md) · [All 40 studies and frame breakdowns](examples/shapes.md)

<p align="center">
  <img src="assets/panels/shape-animation.gif" alt="Shapes and paths studies in section 4.3, in the order listed below." width="900" />
</p>

[Shape Morphing](assets/studies/138-shape-morphing-3.gif) · [Path Morphing](assets/studies/143-path-morphing-3.gif) · [Stroke Animation](assets/studies/146-stroke-animation-1.gif) · [Trim Paths](assets/studies/153-trim-paths-3.gif) · [Shape Deformation](assets/studies/158-shape-deformation-3.gif) · [Liquid Motion](assets/studies/163-liquid-motion-3.gif) · [Line Drawing Animation](assets/studies/168-line-drawing-animation-3.gif) · [Repeater Animation](assets/studies/173-repeater-animation-3.gif)

</details>

<details>
<summary><strong>04 · Masks &amp; reveals</strong> · 8 techniques</summary>

Compare the sharp boundary of a wipe with a soft matte that reveals the next image gradually.

[Technical guide](references/techniques/masking.md) · [All 40 studies and frame breakdowns](examples/masks.md)

<p align="center">
  <img src="assets/panels/masking.gif" alt="Masks and reveals studies in section 4.4, in the order listed below." width="900" />
</p>

[Mask Reveal](assets/studies/178-mask-reveal-3.gif) · [Clipping Mask](assets/studies/183-clipping-mask-3.gif) · [Wipe Transition](assets/studies/187-wipe-transition-2.gif) · [Track Matte](assets/studies/193-track-matte-3.gif) · [Alpha Matte](assets/studies/198-alpha-matte-3.gif) · [Luma Matte](assets/studies/203-luma-matte-3.gif) · [Radial Reveal](assets/studies/206-radial-reveal-1.gif) · [Split Reveal](assets/studies/213-split-reveal-3.gif)

</details>

<details>
<summary><strong>05 · Transitions</strong> · 10 techniques</summary>

Follow the circle across the match cut. In the whip pan, watch how a rapid sideways move carries your eye into the next shot.

[Technical guide](references/techniques/transitions.md) · [All 50 studies and frame breakdowns](examples/transitions.md)

<p align="center">
  <img src="assets/panels/transitions.gif" alt="Transitions studies in section 4.5, in the order listed below." width="900" />
</p>

[Cut Transition](assets/studies/218-cut-transition-3.gif) · [Whip Pan](assets/studies/223-whip-pan-3.gif) · [Zoom Transition](assets/studies/228-zoom-transition-3.gif) · [Spin Transition](assets/studies/233-spin-transition-3.gif) · [Match Cut](assets/studies/238-match-cut-3.gif) · [Morph Transition](assets/studies/243-morph-transition-3.gif) · [Glitch Transition](assets/studies/248-glitch-transition-3.gif) · [Liquid Transition](assets/studies/252-liquid-transition-2.gif) · [Seamless Transition](assets/studies/258-seamless-transition-3.gif) · [Shape-Based Transition](assets/studies/263-shape-based-transition-3.gif)

</details>

<details>
<summary><strong>06 · Camera &amp; depth</strong> · 9 techniques</summary>

Compare the size of a foreground shape with one in the distance. A zoom magnifies both by the same factor. A dolly changes their relative size as the camera moves.

[Technical guide](references/techniques/camera.md) · [All 45 studies and frame breakdowns](examples/camera.md)

<p align="center">
  <img src="assets/panels/camera.gif" alt="Camera and depth studies in section 4.6, in the order listed below." width="900" />
</p>

[Camera Pan](assets/studies/268-camera-pan-3.gif) · [Camera Tilt](assets/studies/273-camera-tilt-3.gif) · [Camera Zoom](assets/studies/278-camera-zoom-3.gif) · [Dolly Movement](assets/studies/283-dolly-movement-3.gif) · [Tracking Shot](assets/studies/288-tracking-shot-3.gif) · [Orbit Camera](assets/studies/292-orbit-camera-2.gif) · [Parallax Effect](assets/studies/298-parallax-effect-3.gif) · [Depth of Field](assets/studies/303-depth-of-field-3.gif) · [Camera Shake](assets/studies/307-camera-shake-2.gif)

</details>

<details>
<summary><strong>07 · Particles &amp; procedural motion</strong> · 8 techniques</summary>

Track one particle as it leaves the emitter. Then watch how a trail records earlier positions and how a repeating wave coordinates many points.

[Technical guide](references/techniques/particles.md) · [All 40 studies and frame breakdowns](examples/particles.md)

<p align="center">
  <img src="assets/panels/particles.gif" alt="Particles and procedural motion studies in section 4.7, in the order listed below." width="900" />
</p>

[Particle Systems](assets/studies/313-particle-systems-3.gif) · [Particle Emitters](assets/studies/318-particle-emitters-3.gif) · [Particle Trails](assets/studies/321-particle-trails-1.gif) · [Physics-Based Animation](assets/studies/328-physics-based-animation-3.gif) · [Procedural Motion](assets/studies/333-procedural-motion-3.gif) · [Randomized Motion](assets/studies/338-randomized-motion-3.gif) · [Noise-Based Animation](assets/studies/343-noise-based-animation-3.gif) · [Fluid Simulation](assets/studies/348-fluid-simulation-3.gif)

</details>

<details>
<summary><strong>08 · 3D motion</strong> · 8 techniques</summary>

Compare a rotating cube with an orbiting camera. In the lighting study, follow the highlight across the sphere to see how it conveys depth.

[Technical guide](references/techniques/3d-motion.md) · [All 40 studies and frame breakdowns](examples/spatial.md)

<p align="center">
  <img src="assets/panels/3d-motion.gif" alt="3D motion studies in section 4.8, in the order listed below." width="900" />
</p>

[3D Object Animation](assets/studies/353-3d-object-animation-3.gif) · [3D Camera Movement](assets/studies/358-3d-camera-movement-3.gif) · [Extrusion Animation](assets/studies/363-extrusion-animation-3.gif) · [3D Typography](assets/studies/366-3d-typography-1.gif) · [Lighting Animation](assets/studies/373-lighting-animation-3.gif) · [Material Animation](assets/studies/377-material-animation-2.gif) · [Rigging & Character Animation](assets/studies/383-rigging-character-animation-3.gif) · [3D Scene Transitions](assets/studies/388-3d-scene-transitions-3.gif)

</details>

<details>
<summary><strong>09 · Effects &amp; compositing</strong> · 8 techniques</summary>

Look closely at the letter edges. Chromatic aberration separates the color channels there, while bloom spreads light beyond each bright stroke.

[Technical guide](references/techniques/visual-effects.md) · [All 40 studies and frame breakdowns](examples/effects.md)

<p align="center">
  <img src="assets/panels/visual-effects.gif" alt="Effects and compositing studies in section 4.9, in the order listed below." width="900" />
</p>

[Glitch Effects](assets/studies/393-glitch-effects-3.gif) · [Chromatic Aberration](assets/studies/398-chromatic-aberration-3.gif) · [Glow & Bloom](assets/studies/403-glow-bloom-3.gif) · [Light Leaks](assets/studies/408-light-leaks-3.gif) · [Distortion Effects](assets/studies/413-distortion-effects-3.gif) · [Displacement Mapping](assets/studies/418-displacement-mapping-3.gif) · [Green Screen & Chroma Key](assets/studies/423-green-screen-chroma-key-3.gif) · [Layer Compositing](assets/studies/428-layer-compositing-3.gif)

</details>

<details>
<summary><strong>10 · Data visualization</strong> · 8 techniques</summary>

Compare bars that rise together with bars that appear in sequence. Check the baseline and the final values before drawing conclusions from their heights.

[Technical guide](references/techniques/data-visualization.md) · [All 40 studies and frame breakdowns](examples/data.md)

<p align="center">
  <img src="assets/panels/data-visualization.gif" alt="Data visualization studies in section 4.10, in the order listed below." width="900" />
</p>

[Animated Charts](assets/studies/433-animated-charts-3.gif) · [Bar Chart Animation](assets/studies/438-bar-chart-animation-3.gif) · [Line Chart Animation](assets/studies/443-line-chart-animation-3.gif) · [Pie & Donut Chart Animation](assets/studies/446-pie-donut-chart-animation-1.gif) · [Number Counter Animation](assets/studies/454-number-counter-animation-4.gif) · [Infographic Animation](assets/studies/458-infographic-animation-3.gif) · [Data-Driven Motion](assets/studies/463-data-driven-motion-3.gif) · [Quantitative Integrity and Annotation](assets/studies/468-quantitative-integrity-and-annotation-3.gif)

</details>

<details>
<summary><strong>11 · Loops &amp; repetition</strong> · 6 techniques</summary>

Follow one point from the last frame into the first. Compare a continuous rotation with a ping-pong loop that reverses direction at each end.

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

An easing curve maps elapsed time to **progress**. Read time from left to right and progress from bottom to top. The white dot traces the curve. The sphere below shows what that timing looks like in motion.

Every sphere has **two seconds** to cover the same distance. Use **Linear** as the constant-speed reference. A steeper slope means faster movement, a flat section means little or no movement, and a downward slope means the sphere moves backward.

| Preset GIF | What to watch | Variations |
| --- | --- | --- |
| [Out](assets/studies/001-out-1.gif) | Starts quickly and slows as it approaches the target. | [5 studies](examples/principles.md#out) |
| [In](assets/studies/006-in-1.gif) | Starts slowly and accelerates toward the finish. | [5 studies](examples/principles.md#in) |
| [In Out Quart-like](assets/studies/011-in-out-quart-like-1.gif) | Moves gently at both ends and quickly through the middle. | [5 studies](examples/principles.md#in-out-quart-like) |
| [Out Quart](assets/studies/016-out-quart-1.gif) | Covers most of the distance early, then eases into place. | [5 studies](examples/principles.md#out-quart) |
| [Overshoot Out](assets/studies/021-overshoot-out-1.gif) | Passes the target by about 8.7% before settling. | [5 studies](examples/principles.md#overshoot-out) |
| [Snappy Out](assets/studies/026-snappy-out-1.gif) | Reaches the target area quickly, leaving only a small adjustment. | [5 studies](examples/principles.md#snappy-out) |
| [Anticipate](assets/studies/031-anticipate-1.gif) | Moves back about 1.9% of the travel distance before advancing. | [5 studies](examples/principles.md#anticipate) |

To reproduce a curve, use its [Bézier control points and YAML settings](references/shared-principles/easing-curves.md#313-main-easing-presets). See the [Swift implementation](references/shared-principles/easing-curves.md#314-swift-implementation) and the [curve evaluation method](references/implementation/interpolation.md).

## 05. Visual demonstrations

<p align="center">
  <a href="assets/panels/codex-24-modules.gif">
    <img src="assets/panels/codex-24-modules.gif" alt="24 synchronized Codex animations in a four-column grid. The first six show motion principles, the next eleven show techniques, and the last seven show implementation details." width="900" />
  </a>
</p>

**OpenAI Codex generated these 24 three-second animations**, one for each reference module in Common Motion Animations. All 24 start together. Follow a single panel through one loop, then compare it with its neighbor.

[Open the full-size GIF](assets/panels/codex-24-modules.gif) · [Download the 60 fps MP4](https://github.com/gabrielguimma/common-motion-animation/raw/refs/heads/main/assets/panels/codex-24-modules.mp4)

Read the panels from left to right, starting at the top.

| Panels | Module group | What to watch |
| --- | --- | --- |
| 01–06 | [Shared principles](SKILL.md#3-shared-principles) | Compare **03** and **04**. Anticipation moves away from the target before the main action. Overshoot crosses the target before settling. |
| 07–17 | [Animation techniques](SKILL.md#4-motion-design-techniques) | In **08**, the letters of MOTION arrive separately. In **10**, a moving mask uncovers REVEAL. |
| 18–24 | [Implementation](references/implementation) | In **20**, the marker advances in discrete steps. In **21**, the dot follows a continuous interpolation curve. |

**Try it in Codex.** After [installing the skill](#07-installation), use `$cmotion` to explore one of the comparisons. For example, try this prompt.

> $cmotion Create two three-second animations of the same marker moving toward a target. Use anticipation in the first and overshoot in the second. Keep the start position, target, and duration identical. Export both as looping GIFs and list the reference modules you used.

## 06. How it works

<p align="center">
  <img src="assets/panels/workflow.gif" alt="PULSE rises into view one letter at a time, holds, then exits upward. A playhead tracks all 100 frames." width="900" />
</p>

The [workflow](SKILL.md#6-execution-workflow) starts with a brief. The agent identifies what needs to move, maps each action to frames, and writes code for the chosen renderer. Here’s the brief behind **PULSE**.

> Animate PULSE over four seconds at 25 fps. Raise each letter into place over 12 frames, starting the next letter two frames later. Keep the full word still for 2.4 seconds. Then move the letters up and out in the same order.

This four-second shot contains **100 frames** at 25 fps, numbered 0 through 99. The five letters start at frames 0, 2, 4, 6, and 8. The last letter takes 12 frames to arrive, so the full word is in place at frame 20.

| Phase | Frames, inclusive | What to check |
| --- | --- | --- |
| Enter | 00–19 | Each letter starts two frames after the previous one. |
| Hold | 20–79 | All five letters stay on the baseline for 60 frames. |
| Exit | 80–99 | The letters leave in the same order, and the last one clears the frame before the loop restarts. |

Watch the render at normal speed first. Then inspect frames **20** and **79** to check the reading time, and frame **99** to check the exit. Use the [technical checklist](SKILL.md#84-final-technical-audit) before exporting.

## 07. Installation

<p align="center">
  <img src="assets/panels/installation.gif" alt="SKILL.md and the references, examples and assets folders go together inside cmotion/." width="900" />
</p>

### Choose your package

| Platform | Download | Installation |
| --- | --- | --- |
| Claude.ai | [cmotion-lite.zip](https://github.com/gabrielguimma/common-motion-animation/releases/download/v1.0.1/cmotion-lite.zip) | Upload this ZIP directly as a custom skill. Keep it compressed. |
| Claude Code | [cmotion-claude-plugin.zip](https://github.com/gabrielguimma/common-motion-animation/releases/download/v1.0.1/cmotion-claude-plugin.zip) | Extract into `common-motion/`, run `claude --plugin-dir ./common-motion` and invoke `/common-motion:cmotion`. |
| Codex | [cmotion-codex.zip](https://github.com/gabrielguimma/common-motion-animation/releases/download/v1.0.1/cmotion-codex.zip) | Extract into your project's `.agents/skills/`. Start a new session and invoke `$cmotion`. |

All three packages contain 24 modules and 500 study descriptions. Lite includes 14 GIF and PNG pairs locally, including study 101. Links to the other visuals require internet access. Both full packages include all 500 pairs and the original references.

**For Claude.ai, choose Lite.** GitHub's **Code → Download ZIP** includes the website and media library and exceeds the 30 MB upload limit.

### Get a local copy

If you already have the source files, skip to [project setup](#set-up-your-project). Otherwise, [download and extract the ZIP](https://github.com/gabrielguimma/common-motion-animation/archive/refs/heads/main.zip) or run **one** of these commands from a folder outside your video project. Each command creates a local folder named `cmotion-source`.

| Method | Command |
| --- | --- |
| Local Git repository | `git clone "/path/to/local/repository" cmotion-source` |
| HTTPS | `git clone https://github.com/gabrielguimma/common-motion-animation.git cmotion-source` |
| SSH with a GitHub key | `git clone git@github.com:gabrielguimma/common-motion-animation.git cmotion-source` |
| [GitHub CLI](https://cli.github.com/manual/gh_repo_clone) | `gh repo clone gabrielguimma/common-motion-animation cmotion-source` |

For a local clone, replace `/path/to/local/repository` with the path to an existing Git checkout. A clone includes committed changes only. To use uncommitted edits, copy the working files directly.

For SSH, [set up your GitHub key](https://docs.github.com/en/authentication/connecting-to-github-with-ssh) first.

### Set up your project

Create the folder for your agent at the root of the project where you’ll make the video. Copy `SKILL.md`, `references/`, `examples/`, and `assets/` directly into it. Keep the three folders alongside `SKILL.md` so links to guides and examples work locally.

| Agent | Entry point in your project | Invoke with |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/cmotion/SKILL.md` | `/cmotion` |
| [OpenAI Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/cmotion/SKILL.md` | `$cmotion` |

You can also ask your coding agent to install the skill. Give it access to both folders and adjust the source path and agent name below. To have it fetch the files first, include one of the clone commands above.

> Install Common Motion Animations from `/path/to/cmotion-source` in this project for Codex. Copy the entry point and its three supporting folders into the project’s skill directory. Preserve any existing edits and report the path to the installed SKILL.md.

### Verify the installation

Open a fresh session in the video project. Start your prompt with `/cmotion` in Claude Code or `$cmotion` in Codex, then ask the agent to locate the character-by-character guide and study 101.

Check that it finds the [kinetic typography guide](references/techniques/kinetic-typography.md#422-character-by-character-animation) and [study 101](assets/studies/101-character-by-character-animation-1.gif) inside the installed folder. If either is missing, check for an extra folder between `cmotion/` and `SKILL.md`. See [packaging and host integration](SKILL.md#12-packaging-and-host-integration) for more details.

To update a cloned copy, run `git pull --ff-only` inside `cmotion-source`. For a ZIP installation, download a fresh archive. Review any local edits before copying the updated files into your project.

## 08. Project structure

<p align="center">
  <img
    src="assets/logo/Common-Motion-Animations-Project-Structure.gif"
    alt="A light follows a Bézier curve and travels down three glass layers."
    width="900"
  />
</p>

[SKILL.md](SKILL.md) is the entry point for the whole library. It links to **24 reference modules** across three folders. The modules explain how to make a shot, the galleries compare variations, and the assets contain the media you see on screen.

| Location | Contents | Typical task |
| --- | --- | --- |
| [SKILL.md](SKILL.md) | Workflow and review checklist | Turn a brief into a shot plan or inspect a render. |
| [references/shared-principles/](references/shared-principles) | 6 principles | Adjust timing, easing, anticipation, overshoot, motion blur, or composition. |
| [references/techniques/](references/techniques) | 11 families covering 89 techniques | Choose how to animate a title, move a camera, or connect shots. |
| [references/implementation/](references/implementation) | 7 guides, including YAML and Swift examples | Translate a design into frames, coordinates, audio cues, and code. |
| [examples/](examples/README.md) | 12 galleries with 500 studies | Compare five variations of the same technique or principle. |
| [assets/studies/](assets/studies) | 500 GIF and PNG pairs | Play a study or inspect four annotated frames. |
| [assets/](assets) | Original references, [animated panels](assets/panels), and [brand artwork](assets/logo) | Locate the media used in the guides and this README. |
| [tools/](tools/README.md) | Optional Python and C++ renderers | Rebuild the study GIFs, annotated PNGs, and easing panel. |

**Follow a study through the repository.** For a title that appears from behind a mask, start with [Text Reveal](references/techniques/kinetic-typography.md#421-text-reveal), then compare the [five variations](examples/type.md#text-reveal). Study 096 pairs a [left-to-right reveal](assets/studies/096-text-reveal-1.gif) with a [four-frame breakdown](assets/studies/096-text-reveal-1.png). The shared number makes the two files easy to find locally.

## 09. Roadmap

<p align="center">
  <img
    src="assets/logo/Common-Motion-Animations-Roadmap.gif"
    alt="A light travels along a curved path, illuminating three glass keyframes in sequence."
    width="900"
  />
</p>

### 2027 priorities

In 2027, we plan to extend Common Motion Animations from a reference library into a toolkit for building, rendering, and reviewing motion graphics.

1. **Rendering engine.** Build a dedicated renderer or standardize on an existing one so the same scene can be rendered consistently across projects.
2. **Reusable animation components.** Turn techniques such as title reveals, transitions, and camera moves into runnable components with adjustable timing, easing, and layout.
3. **Art direction presets.** Create ready-to-use combinations of typography, color, lighting, and motion that give a sequence a coherent visual style.
4. **Automated visual checks.** Compare rendered frames with approved references and flag issues such as clipped text, missing layers, and unexpected shifts in position.
5. **Persistent brand profiles.** Save each brand’s colors, fonts, logo rules, and motion preferences so new projects can reuse the same visual identity.

## 10. Use of AI

<p align="center">
  <img src="assets/panels/use-of-ai.gif" alt="A metallic four-point star rotates as three lights orbit it." width="900" />
</p>

I wrote the original README and all the documentation in the skill directory, handpicked the visual references, and collected the animation code examples. ChatGPT and [OpenAI Codex](https://github.com/codex) helped me refine the README layout and design its animated banners and artwork. I also used both tools to split my 1,853-line `SKILL.md` into 24 modules, generate 500 additional GIFs, and embed them in the documentation. They helped me adapt the code examples and develop and test the [Python study generator](tools/studies.py) and [C++ easing panel](tools/easing.cpp).

## 11. License

Copyright © 2026 Gabriel Santos (@gabrielguimma).

The [MIT License](LICENSE) covers the source code and documentation, including code examples in the guides. You may use, modify, and distribute them commercially. Keep the copyright and permission notices with copies or substantial portions of the licensed material.

**Media are excluded from the MIT license.** This includes GIFs, PNGs, videos, logos, and other artwork in `assets/` or embedded in the documentation. For reuse beyond what applicable law or a separate license allows, obtain permission from the relevant rights holder.

## 12. Citation

[![DOI 10.5281/zenodo.25469429](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25469429-5746FF)](https://doi.org/10.5281/zenodo.25469429)

If Common Motion Animations informs your research, teaching, or creative work, please cite the version you used. For a specific technique or classroom exercise, include the module name or study number so readers can find the exact example.

### Suggested citation for v1.0.0

> Gabriel Guimarães Lopes Cerqueira Santos (2026). *Common Motion Animations: An Open-Source AI Agent Skill and Technical Guide to Motion Graphics* (Version 1.0.0) [Computer software]. Zenodo. [https://doi.org/10.5281/zenodo.25469429](https://doi.org/10.5281/zenodo.25469429)

For example, a methods section could identify the reference and explain how it was used:

> We used [study 101](examples/type.md#character-by-character-animation) from Common Motion Animations v1.0.0 to compare the timing of individual letter reveals while keeping the total shot duration fixed.

Select **Cite this repository** on GitHub to copy an APA or BibTeX citation, or use the [CITATION.cff](CITATION.cff) file with a reference manager. The DOI above identifies [release v1.0.0](https://github.com/gabrielguimma/common-motion-animation/releases/tag/v1.0.0). For a reference to the project across all versions, use the [project DOI](https://doi.org/10.5281/zenodo.25469428).

For reuse of GIFs, images, or videos, see the [media terms](#11-license).

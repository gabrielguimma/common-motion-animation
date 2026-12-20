<h1 align="center">
  <img
    src="assets/logo/Common-Motion-Animations-Intro.gif"
    alt="Common Motion Animations"
    width="900"
  />
</h1>

## 01. Overview

**Common Motion Animations** is an open-source skill that helps Claude Code and OpenAI Codex create motion graphics for video. It pairs code with **over 1,000 visual references** to show how to time a title to speech, control acceleration, and connect shots.

<p align="center">
  <img
    src="assets/logo/Common-Motion-Animations-Depth.gif"
    alt="A blue and violet 3D knot speeds up and slows down as a dot traces an easing curve."
    width="900"
  />
</p>

## 02. Using the library

Start with [SKILL.md](SKILL.md). The **cmotion** skill has one entry point and 24 reference modules. Use the section numbers to move between a production decision and its technical details.

| Goal | Read first | Follow up |
| --- | --- | --- |
| Shape the movement | [6 shared principles](SKILL.md#3-shared-principles) | [Easing presets](references/shared-principles/easing-curves.md#313-main-easing-presets) |
| Design a shot | [11 technique families](SKILL.md#4-motion-design-techniques) | [Selection and failure modes](SKILL.md#412-technique-selection-and-failure-modes) |
| Implement or debug | [2 code modules](SKILL.md#7-processing--implementation) | [5 technical modules](SKILL.md#11-advanced-technical-specification) |

For a title synchronized to speech, begin with [kinetic typography](references/techniques/kinetic-typography.md), map the [audio cues](references/implementation/typography-audio.md) and inspect the [five synchronization studies](examples/type.md#kinetic-typography-synchronization).

## 03. Animation techniques

Start with the [technique selector](SKILL.md#412-technique-selection-and-failure-modes). For a logo reveal, use [movement](references/techniques/movement.md) to set the pivot and [masking](references/techniques/masking.md) to test coverage.

## 04. Easing curves

[Compare the seven presets](references/shared-principles/easing-curves.md#317-visual-references) on the same property. Check the [evaluation method](references/implementation/interpolation.md) when translating control points into another renderer.

## 05. Visual demonstrations

[Browse 12 galleries](examples/README.md) covering 100 topics. Five variations per topic make up **500 motion studies**. Each study pairs a GIF with a PNG showing four annotated frames. Together with 49 original references, that brings the library to **1,049 visual references**.

## 06. How it works

The [execution workflow](SKILL.md#6-execution-workflow) turns a brief into timed shots. The [technical audit](SKILL.md#84-final-technical-audit) checks the result against the requested output.

## 07. Installation

Copy the entry point and the three folders below into the same `cmotion/` directory. Follow [host setup](SKILL.md#12-packaging-and-host-integration) for the destination. In a clean session, ask the agent to name the module and study it would use for a five-second title reveal.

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

**During development**, ChatGPT helped organize the skill by splitting the original document into 24 reference modules and editing the documentation. It also helped write the animation code for the motion studies and create the artwork and animated banners in this README.

**When you use the skill**, Claude Code or OpenAI Codex can turn a brief into a shot plan and write animation code for your chosen tools. For a narrated title, ask the agent to mark the first spoken word, the frame where the full title becomes readable, and the start of the exit. Play the rendered shot with sound to check those decisions before export.

## 11. License

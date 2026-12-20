<h1 align="center">
  <img
    src="assets/logo/Common-Motion-Animations-Intro.gif"
    alt="Common Motion Animations"
    width="900"
  />
</h1>

## 01. Overview

**Common Motion Animations** is an open-source skill that helps Claude Code and OpenAI Codex create motion graphics for video. Visual examples and code show agents how to sync text with speech, control how objects accelerate, and transition between shots.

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

[Browse 12 galleries](examples/README.md) covering 100 topics. Each topic has five variations. Open the GIF for cadence and the PNG to compare four annotated frames.

## 06. How it works

The [execution workflow](SKILL.md#6-execution-workflow) turns a brief into timed shots. The [technical audit](SKILL.md#84-final-technical-audit) checks the result against the requested output.

## 07. Installation

Copy the entry point and the three folders below into the same `cmotion/` directory. Follow [host setup](SKILL.md#12-packaging-and-host-integration) for the destination. In a clean session, ask the agent to name the module and study it would use for a five-second title reveal.

## 08. Project structure

| Location | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Workflow, module selection, quality checks and response format |
| [references/shared-principles](references/shared-principles) | Timing, spacing, anticipation, overshoot, motion blur and composition |
| [references/techniques](references/techniques) | 89 techniques and study checks grouped by visual task |
| [references/implementation](references/implementation) | YAML, Swift, sampling, curves, coordinates, typography, audio and rendering |
| [examples](examples/README.md) | 12 galleries with five variations per topic |
| [assets](assets) | Original references and 500 new GIF/PNG pairs |

09. Roadmap

10. License

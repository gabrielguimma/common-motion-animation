<p align="center">
  <img
    src="assets/logo/Common-Motion-Animations-Card.gif"
    alt="Common Motion Animations"
    width="700"
  />
</p>

<h1 align="center">Common Motion Animations</h1>

<p align="center">
  An open-source motion graphics skill for AI coding agents.
</p>

<p align="center">
  <em>Bringing motion design principles and animation techniques into AI-assisted video creation.</em>
</p>

# 01. Overview

Common Motion Animations is an open-source skill designed to help AI coding agents plan, structure, and implement motion graphics for video production. The project provides a centralized knowledge base of animation principles, motion design techniques, implementation guidelines, and structured examples. Its purpose is to make animation workflows more consistent, technically grounded, and easier to reproduce across different projects. Designed for Claude Code and OpenAI Codex, the skill provides agents with specialized guidance for creating and coordinating animated elements, transitions, visual effects, kinetic typography, camera movements, and other motion graphics techniques. Rather than functioning as a rendering engine, Common Motion Animations acts as a technical reference and instruction layer that guides agents through animation planning and implementation using appropriate tools, programming languages, and rendering workflows. The project aims to establish a reusable foundation for AI-assisted motion design, combining animation theory with practical implementation.

<p align="center">
  <img
    src="assets/logo/Common-Motion-Animations-banner-EN.png"
    alt="Common Motion Animations"
    width="800"
  />
</p>

[Open the skill and module index](SKILL.md) · [Explore the motion studies](examples/README.md)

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

# YAML Motion Specifications

[Common Motion Animations](../../SKILL.md)

Describe a title, narration cue or layered camera move in portable data.

**Check the result** · Parse the selected block, resolve its units and validate the last key against the shot duration. Translate the data into the chosen renderer.

- [7.2 YAML: Title Sequence](#72-yaml-title-sequence)
- [7.3 YAML: Narration Typography](#73-yaml-narration-typography)
- [11.8 YAML: Camera Move and Layered Parallax](#118-yaml-camera-move-and-layered-parallax)

## 7.2 YAML: Title Sequence

The following is a descriptive 30 fps, 1920×1080 specification. Map coordinates and easing to the renderer’s conventions.

~~~yaml
schema_version: 1
project:
  id: title_sequence
  width: 1920
  height: 1080
  fps: 30
  duration_seconds: 4.0
  color_space: rec709
  coordinate_origin: center
scenes:
  - id: title_reveal
    start_seconds: 0.0
    end_seconds: 2.6
    layers:
      - id: title
        type: text
        text: "A clear title"
        anchor: center
        keyframes:
          - at_seconds: 0.0
            opacity: 0.0
            position_y: 48
          - at_seconds: 0.65
            opacity: 1.0
            position_y: 0
        easing:
          type: cubic_bezier
          control_points: [0.22, 1.0, 0.36, 1.0]
      - id: underline
        type: shape
        shape: line
        start_seconds: 0.35
        duration_seconds: 0.55
        reveal: trim_path
        easing: snappy_out
  - id: hold_and_exit
    start_seconds: 2.6
    end_seconds: 4.0
    notes: "Hold for reading, then clear before the next shot."
accessibility:
  avoid_flashing: true
  respect_reduced_motion_when_supported: true
~~~

Validate positive scene durations, project bounds, and frame conversions. These values are examples, not measured audio sync.

## 7.3 YAML: Narration Typography

~~~yaml
project:
  fps: 30
  timebase: seconds
beats:
  - id: phrase_open
    cue: narration.phrase_1
    start_seconds: 0.20
    text: "Make the idea visible"
    reveal:
      mode: word_by_word
      word_stagger_seconds: 0.12
      hold_after_last_word_seconds: 0.65
    motion:
      from_y: 36
      to_y: 0
      opacity_from: 0
      opacity_to: 1
      duration_seconds: 0.42
      easing: out_quart
~~~

Use real cue times from supplied audio or the edit. Do not describe sample timestamps as measured unless the audio was inspected.

## 11.8 YAML: Camera Move and Layered Parallax

This sample uses a rational frame rate and explicit units. Its schema is descriptive and must be translated to the host renderer.

~~~yaml
schema_version: 1
project:
  width: 1920
  height: 1080
  fps:
    numerator: 30000
    denominator: 1001
  duration_frames: 180
  units:
    position: pixels
    rotation: degrees
  coordinates:
    origin: center
    positive_y: down
    camera_forward: negative_z
    focal_length_px: 900
layers:
  - id: background
    depth: -800
    transform:
      position: [0, 0]
      scale: [1.0, 1.0]
  - id: subject
    depth: -250
    transform:
      position: [0, 0]
      scale: [1.0, 1.0]
camera:
  position:
    keyframes:
      - frame: 0
        value: [-80, 0, 0]
      - frame: 90
        value: [0, 0, 0]
        interpolation: cubic_bezier
        control_points: [0.22, 1.0, 0.36, 1.0]
      - frame: 150
        value: [24, 0, 0]
        interpolation: ease_out
render:
  motion_blur:
    enabled: true
    shutter_angle: 120
    samples: 8
  alpha: premultiplied
~~~

Here each segment uses the interpolation listed at its destination key. The final camera position holds through frame 179. Project with `x_screen = cx + f(X − cameraX) / depthPositive`. For the first 80 px of travel the subject moves 288 px left and the background moves 90 px left. Allow enough overscan for the full 104 px move.

---

**Related modules** · [Coordinates & Renderer Adaptation](coordinates.md) · [Frame Timing & Periodic Sampling](timebase.md)

# Rendering the motion studies

These optional tools rebuild the study pairs and the easing panel from a checkout of Common Motion Animations. Run the commands from the repository root. Both tools write to `build/` in the examples below, leaving the published files in `assets/` untouched.

## Python · Rebuild the studies

Use Python 3.10 or newer. On macOS or Linux, create an isolated environment and render two studies.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tools/requirements.txt
.venv/bin/python tools/studies.py --ids 101 105
```

On Windows, use PowerShell.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r tools/requirements.txt
.\.venv\Scripts\python.exe tools\studies.py --ids 101 105
```

Open the GIFs in `build/studies/` to compare letter timing. Each GIF contains 40 frames at 20 fps. Its matching PNG shows four selected frames with timestamps. Compare your results with the [kinetic typography gallery](../examples/type.md#character-by-character-animation).

| Option | Effect |
| --- | --- |
| `--ids 1 56 101` | Render selected study numbers from 1 through 500. |
| `--all` | Rebuild all 500 pairs. Use this instead of `--ids`. |
| `--jobs 4` | Use four worker processes. The default is one. |
| `--output build/review` | Change the destination. Existing output files with matching names will be replaced. |

To regenerate the entire collection on Linux or macOS, run `.venv/bin/python tools/studies.py --all --jobs 4`.

The [renderer](studies.py) uses the IDs, titles, and notes in the [galleries](../examples/README.md) and the YAML presets in the [easing guide](../references/shared-principles/easing-curves.md#313-main-easing-presets). Keep those folders in place. Each group of five consecutive IDs selects five variations of one topic.

The published studies use Inter Bold and DejaVu Sans Mono. Set `CMOTION_FONT` and `CMOTION_MONO` to the paths of your local font files for a closer match. The renderer falls back to available fonts, so text metrics and line breaks can vary. The reference build used Pillow 13.0.0, NumPy 2.3.5, and PyYAML 6.0.3.

## C++ · Rebuild the easing panel

The [panel renderer](easing.cpp) draws the seven cubic Bézier presets and a linear reference. It writes 70 raw RGB frames at 960 × 1040 to standard output. FFmpeg encodes them as a 2.8-second GIF at 25 fps, including a two-second move.

Use a Linux shell or WSL with a C++17 compiler, Cairo, and FFmpeg. On Debian or Ubuntu, the relevant packages are `g++`, `libcairo2-dev`, and `ffmpeg`. Install DM Sans Bold and DM Mono Regular to match the labels in the [published panel](../assets/panels/easing.gif).

```sh
mkdir -p build
g++ -std=c++17 -O3 tools/easing.cpp -lcairo -o build/easing
```

On a Linux worker with only the Cairo runtime, use this build command instead.

```sh
mkdir -p build
g++ -std=c++17 -O3 tools/easing.cpp -l:libcairo.so.2 -o build/easing
```

Encode the output with FFmpeg. Use a different filename for each version you want to keep.

```sh
./build/easing | ffmpeg -filter_complex_threads 1 \
  -f rawvideo -pix_fmt rgb24 -s 960x1040 -framerate 25 -i - \
  -filter_complex 'split[a][b];[a]palettegen[pal];[b][pal]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle' \
  -loop 0 build/easing.gif
```

Check that **Overshoot Out** crosses the target and **Anticipate** moves backward before advancing. If you edit the control points in the guide, update the `curves` array in the C++ source as well.

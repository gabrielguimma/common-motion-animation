# Reveal & Masking Techniques

[Study index](README.md) · [Skill](../SKILL.md) · [Reveal & Masking Techniques](../references/techniques/masking.md)

Each row pairs 2 seconds of motion with four samples. Open the strip to inspect the timestamps.

## Mask Reveal

Expand the mask from the center while the two plates animate independently. Test corner coverage at full scale.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **176** · Triangle | [![Mask Reveal motion, Triangle](../assets/studies/176-mask-reveal-1.gif)](../assets/studies/176-mask-reveal-1.gif) | [![Mask Reveal at four sample times, Triangle](../assets/studies/176-mask-reveal-1.png)](../assets/studies/176-mask-reveal-1.png) |
| **177** · Quadrilateral | [![Mask Reveal motion, Quadrilateral](../assets/studies/177-mask-reveal-2.gif)](../assets/studies/177-mask-reveal-2.gif) | [![Mask Reveal at four sample times, Quadrilateral](../assets/studies/177-mask-reveal-2.png)](../assets/studies/177-mask-reveal-2.png) |
| **178** · Pentagon | [![Mask Reveal motion, Pentagon](../assets/studies/178-mask-reveal-3.gif)](../assets/studies/178-mask-reveal-3.gif) | [![Mask Reveal at four sample times, Pentagon](../assets/studies/178-mask-reveal-3.png)](../assets/studies/178-mask-reveal-3.png) |
| **179** · Hexagon | [![Mask Reveal motion, Hexagon](../assets/studies/179-mask-reveal-4.gif)](../assets/studies/179-mask-reveal-4.gif) | [![Mask Reveal at four sample times, Hexagon](../assets/studies/179-mask-reveal-4.png)](../assets/studies/179-mask-reveal-4.png) |
| **180** · Heptagon | [![Mask Reveal motion, Heptagon](../assets/studies/180-mask-reveal-5.gif)](../assets/studies/180-mask-reveal-5.gif) | [![Mask Reveal at four sample times, Heptagon](../assets/studies/180-mask-reveal-5.png)](../assets/studies/180-mask-reveal-5.png) |

## Clipping Mask

Translate the image inside a fixed silhouette. Check that moving pixels never cross the clip boundary.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **181** · Triangle clip | [![Clipping Mask motion, Triangle clip](../assets/studies/181-clipping-mask-1.gif)](../assets/studies/181-clipping-mask-1.gif) | [![Clipping Mask at four sample times, Triangle clip](../assets/studies/181-clipping-mask-1.png)](../assets/studies/181-clipping-mask-1.png) |
| **182** · Square clip | [![Clipping Mask motion, Square clip](../assets/studies/182-clipping-mask-2.gif)](../assets/studies/182-clipping-mask-2.gif) | [![Clipping Mask at four sample times, Square clip](../assets/studies/182-clipping-mask-2.png)](../assets/studies/182-clipping-mask-2.png) |
| **183** · Pentagon clip | [![Clipping Mask motion, Pentagon clip](../assets/studies/183-clipping-mask-3.gif)](../assets/studies/183-clipping-mask-3.gif) | [![Clipping Mask at four sample times, Pentagon clip](../assets/studies/183-clipping-mask-3.png)](../assets/studies/183-clipping-mask-3.png) |
| **184** · Hexagon clip | [![Clipping Mask motion, Hexagon clip](../assets/studies/184-clipping-mask-4.gif)](../assets/studies/184-clipping-mask-4.gif) | [![Clipping Mask at four sample times, Hexagon clip](../assets/studies/184-clipping-mask-4.png)](../assets/studies/184-clipping-mask-4.png) |
| **185** · Heptagon clip | [![Clipping Mask motion, Heptagon clip](../assets/studies/185-clipping-mask-5.gif)](../assets/studies/185-clipping-mask-5.gif) | [![Clipping Mask at four sample times, Heptagon clip](../assets/studies/185-clipping-mask-5.png)](../assets/studies/185-clipping-mask-5.png) |

## Wipe Transition

Project each pixel onto a unit sweep vector. Normalize using the extreme projected corners to cover the whole frame.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **186** · 0 deg | [![Wipe Transition motion, 0 deg](../assets/studies/186-wipe-transition-1.gif)](../assets/studies/186-wipe-transition-1.gif) | [![Wipe Transition at four sample times, 0 deg](../assets/studies/186-wipe-transition-1.png)](../assets/studies/186-wipe-transition-1.png) |
| **187** · 36 deg | [![Wipe Transition motion, 36 deg](../assets/studies/187-wipe-transition-2.gif)](../assets/studies/187-wipe-transition-2.gif) | [![Wipe Transition at four sample times, 36 deg](../assets/studies/187-wipe-transition-2.png)](../assets/studies/187-wipe-transition-2.png) |
| **188** · 72 deg | [![Wipe Transition motion, 72 deg](../assets/studies/188-wipe-transition-3.gif)](../assets/studies/188-wipe-transition-3.gif) | [![Wipe Transition at four sample times, 72 deg](../assets/studies/188-wipe-transition-3.png)](../assets/studies/188-wipe-transition-3.png) |
| **189** · 108 deg | [![Wipe Transition motion, 108 deg](../assets/studies/189-wipe-transition-4.gif)](../assets/studies/189-wipe-transition-4.gif) | [![Wipe Transition at four sample times, 108 deg](../assets/studies/189-wipe-transition-4.png)](../assets/studies/189-wipe-transition-4.png) |
| **190** · 144 deg | [![Wipe Transition motion, 144 deg](../assets/studies/190-wipe-transition-5.gif)](../assets/studies/190-wipe-transition-5.gif) | [![Wipe Transition at four sample times, 144 deg](../assets/studies/190-wipe-transition-5.png)](../assets/studies/190-wipe-transition-5.png) |

## Track Matte

Translate and rotate the matte in composition space. The motion of the revealed layer remains independent.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **191** · Three sides | [![Track Matte motion, Three sides](../assets/studies/191-track-matte-1.gif)](../assets/studies/191-track-matte-1.gif) | [![Track Matte at four sample times, Three sides](../assets/studies/191-track-matte-1.png)](../assets/studies/191-track-matte-1.png) |
| **192** · Four sides | [![Track Matte motion, Four sides](../assets/studies/192-track-matte-2.gif)](../assets/studies/192-track-matte-2.gif) | [![Track Matte at four sample times, Four sides](../assets/studies/192-track-matte-2.png)](../assets/studies/192-track-matte-2.png) |
| **193** · Five sides | [![Track Matte motion, Five sides](../assets/studies/193-track-matte-3.gif)](../assets/studies/193-track-matte-3.gif) | [![Track Matte at four sample times, Five sides](../assets/studies/193-track-matte-3.png)](../assets/studies/193-track-matte-3.png) |
| **194** · Six sides | [![Track Matte motion, Six sides](../assets/studies/194-track-matte-4.gif)](../assets/studies/194-track-matte-4.gif) | [![Track Matte at four sample times, Six sides](../assets/studies/194-track-matte-4.png)](../assets/studies/194-track-matte-4.png) |
| **195** · Seven sides | [![Track Matte motion, Seven sides](../assets/studies/195-track-matte-5.gif)](../assets/studies/195-track-matte-5.gif) | [![Track Matte at four sample times, Seven sides](../assets/studies/195-track-matte-5.png)](../assets/studies/195-track-matte-5.png) |

## Alpha Matte

Multiply source alpha by matte coverage. Compare the center at frame 18 with the dark background outside the matte.

Values are rounded from 8-bit coverage. A matte value of 155 corresponds to approximately 0.608.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **196** · Alpha 0.22 | [![Alpha Matte motion, Alpha 0.22](../assets/studies/196-alpha-matte-1.gif)](../assets/studies/196-alpha-matte-1.gif) | [![Alpha Matte at four sample times, Alpha 0.22](../assets/studies/196-alpha-matte-1.png)](../assets/studies/196-alpha-matte-1.png) |
| **197** · Alpha 0.41 | [![Alpha Matte motion, Alpha 0.41](../assets/studies/197-alpha-matte-2.gif)](../assets/studies/197-alpha-matte-2.gif) | [![Alpha Matte at four sample times, Alpha 0.41](../assets/studies/197-alpha-matte-2.png)](../assets/studies/197-alpha-matte-2.png) |
| **198** · Alpha 0.61 | [![Alpha Matte motion, Alpha 0.61](../assets/studies/198-alpha-matte-3.gif)](../assets/studies/198-alpha-matte-3.gif) | [![Alpha Matte at four sample times, Alpha 0.61](../assets/studies/198-alpha-matte-3.png)](../assets/studies/198-alpha-matte-3.png) |
| **199** · Alpha 0.80 | [![Alpha Matte motion, Alpha 0.80](../assets/studies/199-alpha-matte-4.gif)](../assets/studies/199-alpha-matte-4.gif) | [![Alpha Matte at four sample times, Alpha 0.80](../assets/studies/199-alpha-matte-4.png)](../assets/studies/199-alpha-matte-4.png) |
| **200** · Alpha 1.00 | [![Alpha Matte motion, Alpha 1.00](../assets/studies/200-alpha-matte-5.gif)](../assets/studies/200-alpha-matte-5.gif) | [![Alpha Matte at four sample times, Alpha 1.00](../assets/studies/200-alpha-matte-5.png)](../assets/studies/200-alpha-matte-5.png) |

## Luma Matte

Map a moving gray ramp to coverage. Higher gain narrows the region of partial transparency.

Treat the grayscale ramp as a scalar field. Decide how RGB is converted to luminance before calculating production coverage.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **201** · Gain 5 | [![Luma Matte motion, Gain 5](../assets/studies/201-luma-matte-1.gif)](../assets/studies/201-luma-matte-1.gif) | [![Luma Matte at four sample times, Gain 5](../assets/studies/201-luma-matte-1.png)](../assets/studies/201-luma-matte-1.png) |
| **202** · Gain 8 | [![Luma Matte motion, Gain 8](../assets/studies/202-luma-matte-2.gif)](../assets/studies/202-luma-matte-2.gif) | [![Luma Matte at four sample times, Gain 8](../assets/studies/202-luma-matte-2.png)](../assets/studies/202-luma-matte-2.png) |
| **203** · Gain 11 | [![Luma Matte motion, Gain 11](../assets/studies/203-luma-matte-3.gif)](../assets/studies/203-luma-matte-3.gif) | [![Luma Matte at four sample times, Gain 11](../assets/studies/203-luma-matte-3.png)](../assets/studies/203-luma-matte-3.png) |
| **204** · Gain 14 | [![Luma Matte motion, Gain 14](../assets/studies/204-luma-matte-4.gif)](../assets/studies/204-luma-matte-4.gif) | [![Luma Matte at four sample times, Gain 14](../assets/studies/204-luma-matte-4.png)](../assets/studies/204-luma-matte-4.png) |
| **205** · Gain 17 | [![Luma Matte motion, Gain 17](../assets/studies/205-luma-matte-5.gif)](../assets/studies/205-luma-matte-5.gif) | [![Luma Matte at four sample times, Gain 17](../assets/studies/205-luma-matte-5.png)](../assets/studies/205-luma-matte-5.png) |

## Radial Reveal

Grow the radius until the farthest corner is inside the circle. An off-center origin requires more travel.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **206** · Center | [![Radial Reveal motion, Center](../assets/studies/206-radial-reveal-1.gif)](../assets/studies/206-radial-reveal-1.gif) | [![Radial Reveal at four sample times, Center](../assets/studies/206-radial-reveal-1.png)](../assets/studies/206-radial-reveal-1.png) |
| **207** · Upper left | [![Radial Reveal motion, Upper left](../assets/studies/207-radial-reveal-2.gif)](../assets/studies/207-radial-reveal-2.gif) | [![Radial Reveal at four sample times, Upper left](../assets/studies/207-radial-reveal-2.png)](../assets/studies/207-radial-reveal-2.png) |
| **208** · Upper right | [![Radial Reveal motion, Upper right](../assets/studies/208-radial-reveal-3.gif)](../assets/studies/208-radial-reveal-3.gif) | [![Radial Reveal at four sample times, Upper right](../assets/studies/208-radial-reveal-3.png)](../assets/studies/208-radial-reveal-3.png) |
| **209** · Lower left | [![Radial Reveal motion, Lower left](../assets/studies/209-radial-reveal-4.gif)](../assets/studies/209-radial-reveal-4.gif) | [![Radial Reveal at four sample times, Lower left](../assets/studies/209-radial-reveal-4.png)](../assets/studies/209-radial-reveal-4.png) |
| **210** · Lower right | [![Radial Reveal motion, Lower right](../assets/studies/210-radial-reveal-5.gif)](../assets/studies/210-radial-reveal-5.gif) | [![Radial Reveal at four sample times, Lower right](../assets/studies/210-radial-reveal-5.png)](../assets/studies/210-radial-reveal-5.png) |

## Split Reveal

Use absolute distance from the dividing line. Both edges must travel outward at the same rate.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **211** · 0 deg split | [![Split Reveal motion, 0 deg split](../assets/studies/211-split-reveal-1.gif)](../assets/studies/211-split-reveal-1.gif) | [![Split Reveal at four sample times, 0 deg split](../assets/studies/211-split-reveal-1.png)](../assets/studies/211-split-reveal-1.png) |
| **212** · 36 deg split | [![Split Reveal motion, 36 deg split](../assets/studies/212-split-reveal-2.gif)](../assets/studies/212-split-reveal-2.gif) | [![Split Reveal at four sample times, 36 deg split](../assets/studies/212-split-reveal-2.png)](../assets/studies/212-split-reveal-2.png) |
| **213** · 72 deg split | [![Split Reveal motion, 72 deg split](../assets/studies/213-split-reveal-3.gif)](../assets/studies/213-split-reveal-3.gif) | [![Split Reveal at four sample times, 72 deg split](../assets/studies/213-split-reveal-3.png)](../assets/studies/213-split-reveal-3.png) |
| **214** · 108 deg split | [![Split Reveal motion, 108 deg split](../assets/studies/214-split-reveal-4.gif)](../assets/studies/214-split-reveal-4.gif) | [![Split Reveal at four sample times, 108 deg split](../assets/studies/214-split-reveal-4.png)](../assets/studies/214-split-reveal-4.png) |
| **215** · 144 deg split | [![Split Reveal motion, 144 deg split](../assets/studies/215-split-reveal-5.gif)](../assets/studies/215-split-reveal-5.gif) | [![Split Reveal at four sample times, 144 deg split](../assets/studies/215-split-reveal-5.png)](../assets/studies/215-split-reveal-5.png) |

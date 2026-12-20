# Shape & Graphic Animation

[Study index](README.md) · [Skill](../SKILL.md) · [Shape & Graphic Animation](../references/techniques/shape-animation.md)

Each row pairs 2 seconds of motion with four samples. Open the strip to inspect the timestamps.

## Shape Morphing

Interpolate radii at matching angles. Keep winding consistent and inspect the final corners for unwanted rounding.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **136** · Triangle | [![Shape Morphing motion, Triangle](../assets/studies/136-shape-morphing-1.gif)](../assets/studies/136-shape-morphing-1.gif) | [![Shape Morphing at four sample times, Triangle](../assets/studies/136-shape-morphing-1.png)](../assets/studies/136-shape-morphing-1.png) |
| **137** · Square | [![Shape Morphing motion, Square](../assets/studies/137-shape-morphing-2.gif)](../assets/studies/137-shape-morphing-2.gif) | [![Shape Morphing at four sample times, Square](../assets/studies/137-shape-morphing-2.png)](../assets/studies/137-shape-morphing-2.png) |
| **138** · Pentagon | [![Shape Morphing motion, Pentagon](../assets/studies/138-shape-morphing-3.gif)](../assets/studies/138-shape-morphing-3.gif) | [![Shape Morphing at four sample times, Pentagon](../assets/studies/138-shape-morphing-3.png)](../assets/studies/138-shape-morphing-3.png) |
| **139** · Hexagon | [![Shape Morphing motion, Hexagon](../assets/studies/139-shape-morphing-4.gif)](../assets/studies/139-shape-morphing-4.gif) | [![Shape Morphing at four sample times, Hexagon](../assets/studies/139-shape-morphing-4.png)](../assets/studies/139-shape-morphing-4.png) |
| **140** · Heptagon | [![Shape Morphing motion, Heptagon](../assets/studies/140-shape-morphing-5.gif)](../assets/studies/140-shape-morphing-5.gif) | [![Shape Morphing at four sample times, Heptagon](../assets/studies/140-shape-morphing-5.png)](../assets/studies/140-shape-morphing-5.png) |

## Path Morphing

Interpolate corresponding samples along an open path. The orange dots track positions along the changing contour.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **141** · 2 half waves | [![Path Morphing motion, 2 half waves](../assets/studies/141-path-morphing-1.gif)](../assets/studies/141-path-morphing-1.gif) | [![Path Morphing at four sample times, 2 half waves](../assets/studies/141-path-morphing-1.png)](../assets/studies/141-path-morphing-1.png) |
| **142** · 3 half waves | [![Path Morphing motion, 3 half waves](../assets/studies/142-path-morphing-2.gif)](../assets/studies/142-path-morphing-2.gif) | [![Path Morphing at four sample times, 3 half waves](../assets/studies/142-path-morphing-2.png)](../assets/studies/142-path-morphing-2.png) |
| **143** · 4 half waves | [![Path Morphing motion, 4 half waves](../assets/studies/143-path-morphing-3.gif)](../assets/studies/143-path-morphing-3.gif) | [![Path Morphing at four sample times, 4 half waves](../assets/studies/143-path-morphing-3.png)](../assets/studies/143-path-morphing-3.png) |
| **144** · 5 half waves | [![Path Morphing motion, 5 half waves](../assets/studies/144-path-morphing-4.gif)](../assets/studies/144-path-morphing-4.gif) | [![Path Morphing at four sample times, 5 half waves](../assets/studies/144-path-morphing-4.png)](../assets/studies/144-path-morphing-4.png) |
| **145** · 6 half waves | [![Path Morphing motion, 6 half waves](../assets/studies/145-path-morphing-5.gif)](../assets/studies/145-path-morphing-5.gif) | [![Path Morphing at four sample times, 6 half waves](../assets/studies/145-path-morphing-5.png)](../assets/studies/145-path-morphing-5.png) |

## Stroke Animation

Rotate the dash phase while increasing width inward. Check the inner radius at the thickest frame.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **146** · 8 px stroke | [![Stroke Animation motion, 8 px stroke](../assets/studies/146-stroke-animation-1.gif)](../assets/studies/146-stroke-animation-1.gif) | [![Stroke Animation at four sample times, 8 px stroke](../assets/studies/146-stroke-animation-1.png)](../assets/studies/146-stroke-animation-1.png) |
| **147** · 16 px stroke | [![Stroke Animation motion, 16 px stroke](../assets/studies/147-stroke-animation-2.gif)](../assets/studies/147-stroke-animation-2.gif) | [![Stroke Animation at four sample times, 16 px stroke](../assets/studies/147-stroke-animation-2.png)](../assets/studies/147-stroke-animation-2.png) |
| **148** · 24 px stroke | [![Stroke Animation motion, 24 px stroke](../assets/studies/148-stroke-animation-3.gif)](../assets/studies/148-stroke-animation-3.gif) | [![Stroke Animation at four sample times, 24 px stroke](../assets/studies/148-stroke-animation-3.png)](../assets/studies/148-stroke-animation-3.png) |
| **149** · 32 px stroke | [![Stroke Animation motion, 32 px stroke](../assets/studies/149-stroke-animation-4.gif)](../assets/studies/149-stroke-animation-4.gif) | [![Stroke Animation at four sample times, 32 px stroke](../assets/studies/149-stroke-animation-4.png)](../assets/studies/149-stroke-animation-4.png) |
| **150** · 40 px stroke | [![Stroke Animation motion, 40 px stroke](../assets/studies/150-stroke-animation-5.gif)](../assets/studies/150-stroke-animation-5.gif) | [![Stroke Animation at four sample times, 40 px stroke](../assets/studies/150-stroke-animation-5.png)](../assets/studies/150-stroke-animation-5.png) |

## Trim Paths

Advance the visible endpoint along the sampled path. Reparameterize by arc length when the drawing speed must be uniform.

These trims step through parameter samples. Compare the apparent pen speed on tight bends before choosing arc-length scheduling.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **151** · Circle | [![Trim Paths motion, Circle](../assets/studies/151-trim-paths-1.gif)](../assets/studies/151-trim-paths-1.gif) | [![Trim Paths at four sample times, Circle](../assets/studies/151-trim-paths-1.png)](../assets/studies/151-trim-paths-1.png) |
| **152** · Two lobes | [![Trim Paths motion, Two lobes](../assets/studies/152-trim-paths-2.gif)](../assets/studies/152-trim-paths-2.gif) | [![Trim Paths at four sample times, Two lobes](../assets/studies/152-trim-paths-2.png)](../assets/studies/152-trim-paths-2.png) |
| **153** · Three lobes | [![Trim Paths motion, Three lobes](../assets/studies/153-trim-paths-3.gif)](../assets/studies/153-trim-paths-3.gif) | [![Trim Paths at four sample times, Three lobes](../assets/studies/153-trim-paths-3.png)](../assets/studies/153-trim-paths-3.png) |
| **154** · Four lobes | [![Trim Paths motion, Four lobes](../assets/studies/154-trim-paths-4.gif)](../assets/studies/154-trim-paths-4.gif) | [![Trim Paths at four sample times, Four lobes](../assets/studies/154-trim-paths-4.png)](../assets/studies/154-trim-paths-4.png) |
| **155** · Five lobes | [![Trim Paths motion, Five lobes](../assets/studies/155-trim-paths-5.gif)](../assets/studies/155-trim-paths-5.gif) | [![Trim Paths at four sample times, Five lobes](../assets/studies/155-trim-paths-5.png)](../assets/studies/155-trim-paths-5.png) |

## Shape Deformation

Apply the same vertical offset to both edges of the band. Measure amplitude against the upper and lower crop margins.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **156** · 1 wave cycles | [![Shape Deformation motion, 1 wave cycles](../assets/studies/156-shape-deformation-1.gif)](../assets/studies/156-shape-deformation-1.gif) | [![Shape Deformation at four sample times, 1 wave cycles](../assets/studies/156-shape-deformation-1.png)](../assets/studies/156-shape-deformation-1.png) |
| **157** · 2 wave cycles | [![Shape Deformation motion, 2 wave cycles](../assets/studies/157-shape-deformation-2.gif)](../assets/studies/157-shape-deformation-2.gif) | [![Shape Deformation at four sample times, 2 wave cycles](../assets/studies/157-shape-deformation-2.png)](../assets/studies/157-shape-deformation-2.png) |
| **158** · 3 wave cycles | [![Shape Deformation motion, 3 wave cycles](../assets/studies/158-shape-deformation-3.gif)](../assets/studies/158-shape-deformation-3.gif) | [![Shape Deformation at four sample times, 3 wave cycles](../assets/studies/158-shape-deformation-3.png)](../assets/studies/158-shape-deformation-3.png) |
| **159** · 4 wave cycles | [![Shape Deformation motion, 4 wave cycles](../assets/studies/159-shape-deformation-4.gif)](../assets/studies/159-shape-deformation-4.gif) | [![Shape Deformation at four sample times, 4 wave cycles](../assets/studies/159-shape-deformation-4.png)](../assets/studies/159-shape-deformation-4.png) |
| **160** · 5 wave cycles | [![Shape Deformation motion, 5 wave cycles](../assets/studies/160-shape-deformation-5.gif)](../assets/studies/160-shape-deformation-5.gif) | [![Shape Deformation at four sample times, 5 wave cycles](../assets/studies/160-shape-deformation-5.png)](../assets/studies/160-shape-deformation-5.png) |

## Liquid Motion

Threshold the sum of radial fields. The outline joins before the centers coincide and separates on the return pass.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **161** · 2 sources | [![Liquid Motion motion, 2 sources](../assets/studies/161-liquid-motion-1.gif)](../assets/studies/161-liquid-motion-1.gif) | [![Liquid Motion at four sample times, 2 sources](../assets/studies/161-liquid-motion-1.png)](../assets/studies/161-liquid-motion-1.png) |
| **162** · 3 sources | [![Liquid Motion motion, 3 sources](../assets/studies/162-liquid-motion-2.gif)](../assets/studies/162-liquid-motion-2.gif) | [![Liquid Motion at four sample times, 3 sources](../assets/studies/162-liquid-motion-2.png)](../assets/studies/162-liquid-motion-2.png) |
| **163** · 4 sources | [![Liquid Motion motion, 4 sources](../assets/studies/163-liquid-motion-3.gif)](../assets/studies/163-liquid-motion-3.gif) | [![Liquid Motion at four sample times, 4 sources](../assets/studies/163-liquid-motion-3.png)](../assets/studies/163-liquid-motion-3.png) |
| **164** · 5 sources | [![Liquid Motion motion, 5 sources](../assets/studies/164-liquid-motion-4.gif)](../assets/studies/164-liquid-motion-4.gif) | [![Liquid Motion at four sample times, 5 sources](../assets/studies/164-liquid-motion-4.png)](../assets/studies/164-liquid-motion-4.png) |
| **165** · 6 sources | [![Liquid Motion motion, 6 sources](../assets/studies/165-liquid-motion-5.gif)](../assets/studies/165-liquid-motion-5.gif) | [![Liquid Motion at four sample times, 6 sources](../assets/studies/165-liquid-motion-5.png)](../assets/studies/165-liquid-motion-5.png) |

## Line Drawing Animation

Reveal samples in stroke order. At each reversal the orange pen must stay on the visible endpoint.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **166** · 1 wave drawing | [![Line Drawing Animation motion, 1 wave drawing](../assets/studies/166-line-drawing-animation-1.gif)](../assets/studies/166-line-drawing-animation-1.gif) | [![Line Drawing Animation at four sample times, 1 wave drawing](../assets/studies/166-line-drawing-animation-1.png)](../assets/studies/166-line-drawing-animation-1.png) |
| **167** · 2 wave drawing | [![Line Drawing Animation motion, 2 wave drawing](../assets/studies/167-line-drawing-animation-2.gif)](../assets/studies/167-line-drawing-animation-2.gif) | [![Line Drawing Animation at four sample times, 2 wave drawing](../assets/studies/167-line-drawing-animation-2.png)](../assets/studies/167-line-drawing-animation-2.png) |
| **168** · 3 wave drawing | [![Line Drawing Animation motion, 3 wave drawing](../assets/studies/168-line-drawing-animation-3.gif)](../assets/studies/168-line-drawing-animation-3.gif) | [![Line Drawing Animation at four sample times, 3 wave drawing](../assets/studies/168-line-drawing-animation-3.png)](../assets/studies/168-line-drawing-animation-3.png) |
| **169** · 4 wave drawing | [![Line Drawing Animation motion, 4 wave drawing](../assets/studies/169-line-drawing-animation-4.gif)](../assets/studies/169-line-drawing-animation-4.gif) | [![Line Drawing Animation at four sample times, 4 wave drawing](../assets/studies/169-line-drawing-animation-4.png)](../assets/studies/169-line-drawing-animation-4.png) |
| **170** · 5 wave drawing | [![Line Drawing Animation motion, 5 wave drawing](../assets/studies/170-line-drawing-animation-5.gif)](../assets/studies/170-line-drawing-animation-5.gif) | [![Line Drawing Animation at four sample times, 5 wave drawing](../assets/studies/170-line-drawing-animation-5.png)](../assets/studies/170-line-drawing-animation-5.png) |

## Repeater Animation

Divide a turn by the copy count. Apply a shared phase after the per-copy angular offset.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **171** · 5 spokes | [![Repeater Animation motion, 5 spokes](../assets/studies/171-repeater-animation-1.gif)](../assets/studies/171-repeater-animation-1.gif) | [![Repeater Animation at four sample times, 5 spokes](../assets/studies/171-repeater-animation-1.png)](../assets/studies/171-repeater-animation-1.png) |
| **172** · 8 spokes | [![Repeater Animation motion, 8 spokes](../assets/studies/172-repeater-animation-2.gif)](../assets/studies/172-repeater-animation-2.gif) | [![Repeater Animation at four sample times, 8 spokes](../assets/studies/172-repeater-animation-2.png)](../assets/studies/172-repeater-animation-2.png) |
| **173** · 11 spokes | [![Repeater Animation motion, 11 spokes](../assets/studies/173-repeater-animation-3.gif)](../assets/studies/173-repeater-animation-3.gif) | [![Repeater Animation at four sample times, 11 spokes](../assets/studies/173-repeater-animation-3.png)](../assets/studies/173-repeater-animation-3.png) |
| **174** · 14 spokes | [![Repeater Animation motion, 14 spokes](../assets/studies/174-repeater-animation-4.gif)](../assets/studies/174-repeater-animation-4.gif) | [![Repeater Animation at four sample times, 14 spokes](../assets/studies/174-repeater-animation-4.png)](../assets/studies/174-repeater-animation-4.png) |
| **175** · 17 spokes | [![Repeater Animation motion, 17 spokes](../assets/studies/175-repeater-animation-5.gif)](../assets/studies/175-repeater-animation-5.gif) | [![Repeater Animation at four sample times, 17 spokes](../assets/studies/175-repeater-animation-5.png)](../assets/studies/175-repeater-animation-5.png) |

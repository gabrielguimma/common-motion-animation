# Movement & Transform Techniques

[Study index](README.md) · [Skill](../SKILL.md) · [Movement & Transform Techniques](../references/techniques/movement.md)

Each row pairs 2 seconds of motion with four samples. Open the strip to inspect the timestamps.

## Position Animation

Dots mark equal time intervals. Read wider gaps as faster travel and measure distances in composition pixels.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **056** · Level | [![Position Animation motion, Level](../assets/studies/056-position-animation-1.gif)](../assets/studies/056-position-animation-1.gif) | [![Position Animation at four sample times, Level](../assets/studies/056-position-animation-1.png)](../assets/studies/056-position-animation-1.png) |
| **057** · Down 112 px | [![Position Animation motion, Down 112 px](../assets/studies/057-position-animation-2.gif)](../assets/studies/057-position-animation-2.gif) | [![Position Animation at four sample times, Down 112 px](../assets/studies/057-position-animation-2.png)](../assets/studies/057-position-animation-2.png) |
| **058** · Up 120 px | [![Position Animation motion, Up 120 px](../assets/studies/058-position-animation-3.gif)](../assets/studies/058-position-animation-3.gif) | [![Position Animation at four sample times, Up 120 px](../assets/studies/058-position-animation-3.png)](../assets/studies/058-position-animation-3.png) |
| **059** · Down 152 px | [![Position Animation motion, Down 152 px](../assets/studies/059-position-animation-4.gif)](../assets/studies/059-position-animation-4.gif) | [![Position Animation at four sample times, Down 152 px](../assets/studies/059-position-animation-4.png)](../assets/studies/059-position-animation-4.png) |
| **060** · Up 150 px | [![Position Animation motion, Up 150 px](../assets/studies/060-position-animation-5.gif)](../assets/studies/060-position-animation-5.gif) | [![Position Animation at four sample times, Up 150 px](../assets/studies/060-position-animation-5.png)](../assets/studies/060-position-animation-5.png) |

## Scale Animation

The orange anchor stays fixed. Scale each point relative to that anchor before restoring its world position.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **061** · Center pivot | [![Scale Animation motion, Center pivot](../assets/studies/061-scale-animation-1.gif)](../assets/studies/061-scale-animation-1.gif) | [![Scale Animation at four sample times, Center pivot](../assets/studies/061-scale-animation-1.png)](../assets/studies/061-scale-animation-1.png) |
| **062** · Left edge | [![Scale Animation motion, Left edge](../assets/studies/062-scale-animation-2.gif)](../assets/studies/062-scale-animation-2.gif) | [![Scale Animation at four sample times, Left edge](../assets/studies/062-scale-animation-2.png)](../assets/studies/062-scale-animation-2.png) |
| **063** · Right edge | [![Scale Animation motion, Right edge](../assets/studies/063-scale-animation-3.gif)](../assets/studies/063-scale-animation-3.gif) | [![Scale Animation at four sample times, Right edge](../assets/studies/063-scale-animation-3.png)](../assets/studies/063-scale-animation-3.png) |
| **064** · Top center | [![Scale Animation motion, Top center](../assets/studies/064-scale-animation-4.gif)](../assets/studies/064-scale-animation-4.gif) | [![Scale Animation at four sample times, Top center](../assets/studies/064-scale-animation-4.png)](../assets/studies/064-scale-animation-4.png) |
| **065** · Lower left | [![Scale Animation motion, Lower left](../assets/studies/065-scale-animation-5.gif)](../assets/studies/065-scale-animation-5.gif) | [![Scale Animation at four sample times, Lower left](../assets/studies/065-scale-animation-5.png)](../assets/studies/065-scale-animation-5.png) |

## Rotation Animation

Track the white point around the orange pivot. Its travel distance is the radius multiplied by the swept angle in radians.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **066** · Centered | [![Rotation Animation motion, Centered](../assets/studies/066-rotation-animation-1.gif)](../assets/studies/066-rotation-animation-1.gif) | [![Rotation Animation at four sample times, Centered](../assets/studies/066-rotation-animation-1.png)](../assets/studies/066-rotation-animation-1.png) |
| **067** · Offset 12 px | [![Rotation Animation motion, Offset 12 px](../assets/studies/067-rotation-animation-2.gif)](../assets/studies/067-rotation-animation-2.gif) | [![Rotation Animation at four sample times, Offset 12 px](../assets/studies/067-rotation-animation-2.png)](../assets/studies/067-rotation-animation-2.png) |
| **068** · Offset 24 px | [![Rotation Animation motion, Offset 24 px](../assets/studies/068-rotation-animation-3.gif)](../assets/studies/068-rotation-animation-3.gif) | [![Rotation Animation at four sample times, Offset 24 px](../assets/studies/068-rotation-animation-3.png)](../assets/studies/068-rotation-animation-3.png) |
| **069** · Offset 36 px | [![Rotation Animation motion, Offset 36 px](../assets/studies/069-rotation-animation-4.gif)](../assets/studies/069-rotation-animation-4.gif) | [![Rotation Animation at four sample times, Offset 36 px](../assets/studies/069-rotation-animation-4.png)](../assets/studies/069-rotation-animation-4.png) |
| **070** · Offset 48 px | [![Rotation Animation motion, Offset 48 px](../assets/studies/070-rotation-animation-5.gif)](../assets/studies/070-rotation-animation-5.gif) | [![Rotation Animation at four sample times, Offset 48 px](../assets/studies/070-rotation-animation-5.png)](../assets/studies/070-rotation-animation-5.png) |

## Path Animation

Orient the triangle using atan2 of the path derivative. Uniform horizontal speed gives variable speed along this curve.

For constant speed, tabulate cumulative chord lengths, invert the distance table and sample the tangent at that parameter. Reuse the previous tangent across zero-length segments.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **071** · 1 half-wave path | [![Path Animation motion, 1 half-wave path](../assets/studies/071-path-animation-1.gif)](../assets/studies/071-path-animation-1.gif) | [![Path Animation at four sample times, 1 half-wave path](../assets/studies/071-path-animation-1.png)](../assets/studies/071-path-animation-1.png) |
| **072** · 2 half-wave path | [![Path Animation motion, 2 half-wave path](../assets/studies/072-path-animation-2.gif)](../assets/studies/072-path-animation-2.gif) | [![Path Animation at four sample times, 2 half-wave path](../assets/studies/072-path-animation-2.png)](../assets/studies/072-path-animation-2.png) |
| **073** · 3 half-wave path | [![Path Animation motion, 3 half-wave path](../assets/studies/073-path-animation-3.gif)](../assets/studies/073-path-animation-3.gif) | [![Path Animation at four sample times, 3 half-wave path](../assets/studies/073-path-animation-3.png)](../assets/studies/073-path-animation-3.png) |
| **074** · 4 half-wave path | [![Path Animation motion, 4 half-wave path](../assets/studies/074-path-animation-4.gif)](../assets/studies/074-path-animation-4.gif) | [![Path Animation at four sample times, 4 half-wave path](../assets/studies/074-path-animation-4.png)](../assets/studies/074-path-animation-4.png) |
| **075** · 5 half-wave path | [![Path Animation motion, 5 half-wave path](../assets/studies/075-path-animation-5.gif)](../assets/studies/075-path-animation-5.gif) | [![Path Animation at four sample times, 5 half-wave path](../assets/studies/075-path-animation-5.png)](../assets/studies/075-path-animation-5.png) |

## Follow-Through

The upper joint stops first. Measure decay on the last joint from the stop frame and allow time for the chain to settle.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **076** · Tip gain 5 px | [![Follow-Through motion, Tip gain 5 px](../assets/studies/076-follow-through-1.gif)](../assets/studies/076-follow-through-1.gif) | [![Follow-Through at four sample times, Tip gain 5 px](../assets/studies/076-follow-through-1.png)](../assets/studies/076-follow-through-1.png) |
| **077** · Tip gain 7 px | [![Follow-Through motion, Tip gain 7 px](../assets/studies/077-follow-through-2.gif)](../assets/studies/077-follow-through-2.gif) | [![Follow-Through at four sample times, Tip gain 7 px](../assets/studies/077-follow-through-2.png)](../assets/studies/077-follow-through-2.png) |
| **078** · Tip gain 9 px | [![Follow-Through motion, Tip gain 9 px](../assets/studies/078-follow-through-3.gif)](../assets/studies/078-follow-through-3.gif) | [![Follow-Through at four sample times, Tip gain 9 px](../assets/studies/078-follow-through-3.png)](../assets/studies/078-follow-through-3.png) |
| **079** · Tip gain 11 px | [![Follow-Through motion, Tip gain 11 px](../assets/studies/079-follow-through-4.gif)](../assets/studies/079-follow-through-4.gif) | [![Follow-Through at four sample times, Tip gain 11 px](../assets/studies/079-follow-through-4.png)](../assets/studies/079-follow-through-4.png) |
| **080** · Tip gain 13 px | [![Follow-Through motion, Tip gain 13 px](../assets/studies/080-follow-through-5.gif)](../assets/studies/080-follow-through-5.gif) | [![Follow-Through at four sample times, Tip gain 13 px](../assets/studies/080-follow-through-5.png)](../assets/studies/080-follow-through-5.png) |

## Overlapping Action

Delay adjacent joints by a fraction of the active interval. Keep the final joint inside the available shot duration.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **081** · Lag 0.9% | [![Overlapping Action motion, Lag 0.9%](../assets/studies/081-overlapping-action-1.gif)](../assets/studies/081-overlapping-action-1.gif) | [![Overlapping Action at four sample times, Lag 0.9%](../assets/studies/081-overlapping-action-1.png)](../assets/studies/081-overlapping-action-1.png) |
| **082** · Lag 1.8% | [![Overlapping Action motion, Lag 1.8%](../assets/studies/082-overlapping-action-2.gif)](../assets/studies/082-overlapping-action-2.gif) | [![Overlapping Action at four sample times, Lag 1.8%](../assets/studies/082-overlapping-action-2.png)](../assets/studies/082-overlapping-action-2.png) |
| **083** · Lag 2.7% | [![Overlapping Action motion, Lag 2.7%](../assets/studies/083-overlapping-action-3.gif)](../assets/studies/083-overlapping-action-3.gif) | [![Overlapping Action at four sample times, Lag 2.7%](../assets/studies/083-overlapping-action-3.png)](../assets/studies/083-overlapping-action-3.png) |
| **084** · Lag 3.6% | [![Overlapping Action motion, Lag 3.6%](../assets/studies/084-overlapping-action-4.gif)](../assets/studies/084-overlapping-action-4.gif) | [![Overlapping Action at four sample times, Lag 3.6%](../assets/studies/084-overlapping-action-4.png)](../assets/studies/084-overlapping-action-4.png) |
| **085** · Lag 4.5% | [![Overlapping Action motion, Lag 4.5%](../assets/studies/085-overlapping-action-5.gif)](../assets/studies/085-overlapping-action-5.gif) | [![Overlapping Action at four sample times, Lag 4.5%](../assets/studies/085-overlapping-action-5.png)](../assets/studies/085-overlapping-action-5.png) |

## Squash & Stretch

Lock the contact point at frame 20. For a flat ellipse, scale width by the reciprocal of its height multiplier to preserve area.

Compute the support point after scaling. In a y-down coordinate system the center of a grounded ellipse is the floor coordinate minus its current vertical radius.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **086** · 10% compression | [![Squash & Stretch motion, 10% compression](../assets/studies/086-squash-stretch-1.gif)](../assets/studies/086-squash-stretch-1.gif) | [![Squash & Stretch at four sample times, 10% compression](../assets/studies/086-squash-stretch-1.png)](../assets/studies/086-squash-stretch-1.png) |
| **087** · 18% compression | [![Squash & Stretch motion, 18% compression](../assets/studies/087-squash-stretch-2.gif)](../assets/studies/087-squash-stretch-2.gif) | [![Squash & Stretch at four sample times, 18% compression](../assets/studies/087-squash-stretch-2.png)](../assets/studies/087-squash-stretch-2.png) |
| **088** · 26% compression | [![Squash & Stretch motion, 26% compression](../assets/studies/088-squash-stretch-3.gif)](../assets/studies/088-squash-stretch-3.gif) | [![Squash & Stretch at four sample times, 26% compression](../assets/studies/088-squash-stretch-3.png)](../assets/studies/088-squash-stretch-3.png) |
| **089** · 34% compression | [![Squash & Stretch motion, 34% compression](../assets/studies/089-squash-stretch-4.gif)](../assets/studies/089-squash-stretch-4.gif) | [![Squash & Stretch at four sample times, 34% compression](../assets/studies/089-squash-stretch-4.png)](../assets/studies/089-squash-stretch-4.png) |
| **090** · 42% compression | [![Squash & Stretch motion, 42% compression](../assets/studies/090-squash-stretch-5.gif)](../assets/studies/090-squash-stretch-5.gif) | [![Squash & Stretch at four sample times, 42% compression](../assets/studies/090-squash-stretch-5.png)](../assets/studies/090-squash-stretch-5.png) |

## Secondary Motion

Time the burst to the central pass. Keep the particles smaller than the moving hexagon throughout their lifetime.

| Study | Motion | Frame breakdown |
| --- | --- | --- |
| **091** · 8 sparks | [![Secondary Motion motion, 8 sparks](../assets/studies/091-secondary-motion-1.gif)](../assets/studies/091-secondary-motion-1.gif) | [![Secondary Motion at four sample times, 8 sparks](../assets/studies/091-secondary-motion-1.png)](../assets/studies/091-secondary-motion-1.png) |
| **092** · 11 sparks | [![Secondary Motion motion, 11 sparks](../assets/studies/092-secondary-motion-2.gif)](../assets/studies/092-secondary-motion-2.gif) | [![Secondary Motion at four sample times, 11 sparks](../assets/studies/092-secondary-motion-2.png)](../assets/studies/092-secondary-motion-2.png) |
| **093** · 14 sparks | [![Secondary Motion motion, 14 sparks](../assets/studies/093-secondary-motion-3.gif)](../assets/studies/093-secondary-motion-3.gif) | [![Secondary Motion at four sample times, 14 sparks](../assets/studies/093-secondary-motion-3.png)](../assets/studies/093-secondary-motion-3.png) |
| **094** · 17 sparks | [![Secondary Motion motion, 17 sparks](../assets/studies/094-secondary-motion-4.gif)](../assets/studies/094-secondary-motion-4.gif) | [![Secondary Motion at four sample times, 17 sparks](../assets/studies/094-secondary-motion-4.png)](../assets/studies/094-secondary-motion-4.png) |
| **095** · 20 sparks | [![Secondary Motion motion, 20 sparks](../assets/studies/095-secondary-motion-5.gif)](../assets/studies/095-secondary-motion-5.gif) | [![Secondary Motion at four sample times, 20 sparks](../assets/studies/095-secondary-motion-5.png)](../assets/studies/095-secondary-motion-5.png) |

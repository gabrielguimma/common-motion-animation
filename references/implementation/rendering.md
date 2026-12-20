# 11.7 Rendering & Compositing

[Common Motion Animations](../../SKILL.md)

Choose sampling, color and alpha conventions or inspect an export.

**Check the result** · Render a translucent edge over both black and white. Check decoded frames against the composition at the same timestamps.

A typical render pipeline resolves assets and fonts, evaluates the scene graph at presentation timestamps, rasterizes or renders layers, composites in the specified color space, encodes video and audio, then inspects the export. Keep simulation state deterministic and seekable so requesting frame N does not depend on rendering frames 0 through N-1, unless the simulation explicitly requires sequential evaluation.

Document alpha convention (straight or premultiplied), blend mode, working color space, transfer function, bit depth, and output tags when relevant. Premultiplication mismatches can create fringes around transparent edges. Specify motion blur using shutter angle or exposure fraction and sample count when available; reduce blur on text when it harms legibility.

Cache expensive geometry, text shaping, and static textures when useful. Invalidate caches when inputs change. Use seeded randomness and stable asset IDs for reproducible renders. Verify duration, dimensions, frame rate, color tags, audio rate/channel layout, alpha support, and codec/container requirements against the brief.

For premultiplied source S over destination D, use `C = Cs + (1 − αs)Cd` and `α = αs + (1 − αs)αd`. Inspect translucent edges over black and white. For a 50% red source over opaque blue, the linear result should be (0.5, 0, 0.5) at full opacity.

---

**Related modules** · [Visual Effects & Compositing](../techniques/visual-effects.md) · [Motion Blur](../shared-principles/motion-blur.md)

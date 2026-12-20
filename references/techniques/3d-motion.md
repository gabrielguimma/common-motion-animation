# 4.8 3D Motion Techniques

[Common Motion Animations](../../SKILL.md) · [Visual studies](../../examples/spatial.md)

Plan an object turn, extrusion, light pass or articulated shot.

**Check the result** · Fix world units, handedness and the camera axis first. Inspect face order, joint length and occlusion at extreme poses.

- [4.8.1 3D Object Animation](#481-3d-object-animation)
- [4.8.2 3D Camera Movement](#482-3d-camera-movement)
- [4.8.3 Extrusion Animation](#483-extrusion-animation)
- [4.8.4 3D Typography](#484-3d-typography)
- [4.8.5 Lighting Animation](#485-lighting-animation)
- [4.8.6 Material Animation](#486-material-animation)
- [4.8.7 Rigging & Character Animation](#487-rigging--character-animation)
- [4.8.8 3D Scene Transitions](#488-3d-scene-transitions)

<details>
<summary>Original references · 3D Motion Techniques</summary>

![Original 3D Motion Techniques · 3DMT2.gif](../../assets/movement-techniques/3DMT2.gif)

![Original 3D Motion Techniques · 3DMT1.gif](../../assets/movement-techniques/3DMT1.gif)

</details>

Explore the complete Euclidean space (X, Y, and Z axes), adding volume, physically based shading, realistic perspective, and complex spatial interactions to motion design.

## 4.8.1 3D Object Animation

Manipulates the spatial transformations and deformations of three-dimensional polygonal meshes, accounting for center of gravity, pivot points, and occlusion interactions with other objects.

**Study check** · Rotate a solid about its center. Project after orientation and resolve visible faces by depth.

[Motion preview](../../assets/studies/351-3d-object-animation-1.gif) · [Annotated frames](../../assets/studies/351-3d-object-animation-1.png) · [Five studies](../../examples/spatial.md#3d-object-animation)

## 4.8.2 3D Camera Movement

Enables unrestricted navigation of virtual cameras within complete three-dimensional environments, using smooth motion curves (*splines*) to explore depth, monumental scale, and cinematic framing.

**Study check** · Combine lateral travel with changing orientation. Watch the orange target drift as the two motions interact.

[Motion preview](../../assets/studies/356-3d-camera-movement-1.gif) · [Annotated frames](../../assets/studies/356-3d-camera-movement-1.png) · [Five studies](../../examples/spatial.md#3d-camera-movement)

## 4.8.3 Extrusion Animation

Dynamically converts two-dimensional vector shapes into three-dimensional volumes through depth projection (*extrusion*) and beveling, animating the growth of thickness over time.

**Study check** · Increase the local half-depth before rotation. The projected side face should widen while the front stays planar.

[Motion preview](../../assets/studies/361-extrusion-animation-1.gif) · [Annotated frames](../../assets/studies/361-extrusion-animation-1.png) · [Five studies](../../examples/spatial.md#extrusion-animation)

## 4.8.4 3D Typography

Applies volume, bevels, physical textures, and realistic lighting to typographic characters, allowing letters to interact physically with one another, cast shadows, and rotate in three-dimensional space.

**Study check** · Offset a stack of glyph silhouettes around the face. Inspect the counters where the apparent side wall is thickest.

[Motion preview](../../assets/studies/366-3d-typography-1.gif) · [Annotated frames](../../assets/studies/366-3d-typography-1.png) · [Five studies](../../examples/spatial.md#3d-typography)

## 4.8.5 Lighting Animation

Dynamically moves and modifies the intensity, color temperature, and angle of virtual light sources, including point, directional, and area lights, to sculpt volumes, reveal silhouettes, and guide dramatic focus.

**Study check** · Move a directional light across a sphere. Follow the diffuse terminator and the smaller specular highlight.

[Motion preview](../../assets/studies/371-lighting-animation-1.gif) · [Annotated frames](../../assets/studies/371-lighting-animation-1.png) · [Five studies](../../examples/spatial.md#lighting-animation)

## 4.8.6 Material Animation

Animates the physical surface properties of materials (*PBR shaders*), including roughness, metallic reflectivity, transparency, light emission, and texture displacement over time.

**Study check** · Compare Blinn highlights under a moving light. A higher exponent concentrates the highlight in a smaller region.

[Motion preview](../../assets/studies/376-material-animation-1.gif) · [Annotated frames](../../assets/studies/376-material-animation-1.png) · [Five studies](../../examples/spatial.md#material-animation)

## 4.8.7 Rigging & Character Animation

Creates hierarchical skeletons (*bones/joints*) and forward and inverse kinematics controllers (FK/IK) within characters or articulated objects, enabling fluid anatomical or mechanical movements.

**Study check** · Propagate joint offsets from root to tip. Keep each segment at 75 pixels and check the endpoint at full extension.

[Motion preview](../../assets/studies/381-rigging-character-animation-1.gif) · [Annotated frames](../../assets/studies/381-rigging-character-animation-1.png) · [Five studies](../../examples/spatial.md#rigging--character-animation)

## 4.8.8 3D Scene Transitions

Spatial transitions that use the rotation of three-dimensional environments, movement through geometric portals, or modular rearrangement of 3D blocks to switch between distinct scenes.

**Study check** · Attach scene markers to neighboring faces. A quarter turn exchanges their visibility through geometric occlusion.

[Motion preview](../../assets/studies/386-3d-scene-transitions-1.gif) · [Annotated frames](../../assets/studies/386-3d-scene-transitions-1.png) · [Five studies](../../examples/spatial.md#3d-scene-transitions)

---

**Related modules** · [Coordinates & Renderer Adaptation](../implementation/coordinates.md) · [Camera & Cinematic Techniques](camera.md)

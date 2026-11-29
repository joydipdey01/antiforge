---
name: af-threejs-3d-web
description: "Build performant 3D experiences in the browser with Three.js and React Three Fiber: scene setup, cameras, lighting, materials, models, interaction, and optimization. Use for 3D, WebGL, or immersive web visuals."
---

# 3D Web Development

> ANTIFORGE v1.1.0 | Category: Design and Experience | Created by Joydip Dey

## Goal
Create 3D scenes that run smoothly on average devices and degrade gracefully.

## Use this skill when
- Adding 3D scenes, product viewers, or animated backgrounds
- Loading glTF models
- Optimizing WebGL performance

## Do not use this skill when
- Simple 2D animation that CSS can handle

## Operating principles
- Frame rate is a feature: budget draw calls, triangles, and texture sizes
- Dispose of geometries, materials, and textures you create
- Use compressed assets: glTF with Draco or Meshopt, KTX2 textures
- Render on demand when the scene is static
- Provide a static fallback and honor reduced motion

## Workflow
1. Choose Three.js directly or React Three Fiber based on the host app
2. Set up renderer with capped device pixel ratio and a resize handler
3. Compose scene: camera, lights, environment, then models
4. Load assets asynchronously with loading and error states
5. Animate in a single render loop with delta time
6. Profile with stats and renderer info; reduce draw calls by instancing and merging
7. Verify on a mid-range mobile device or throttled profile

## Quality gates
- [ ] Stable frame rate on target devices
- [ ] Resources disposed on unmount
- [ ] Fallback for no-WebGL
- [ ] Canvas is keyboard and screen-reader considerate

## Anti-patterns
- Uncapped pixel ratio
- Loading uncompressed huge models
- Creating objects inside the render loop

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.

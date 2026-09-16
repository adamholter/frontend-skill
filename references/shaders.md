# Shaders and Generative Rendering

Read this reference only when live generative rendering materially helps the product.

## Choose the right medium

- Prefer CSS for ordinary gradients, masks, blur, and simple decorative motion.
- Prefer a static or generated asset when the visual does not need to react or evolve.
- Prefer Canvas 2D for modest procedural drawing without a GPU pipeline.
- Prefer WebGL or WebGPU when the effect needs per-pixel computation, dense particles, deformation, depth, lighting, or fluid interaction.

Use the simplest medium that produces the intended result reliably.

## Give the effect a job

A shader should communicate state, identity, depth, material, atmosphere, or interaction. Tie its inputs to meaningful product state when appropriate: time, audio, pointer position, progress, selection, simulation data, or live measurements. Avoid an interchangeable animated background that could be pasted into any product.

## Keep the interface intact

- Keep copy, controls, focus targets, and semantic structure in the DOM.
- Protect readability with deliberate contrast and placement; inspect every state over the live effect.
- Respect `prefers-reduced-motion`, pause when hidden, and offer a static fallback.
- Bound pixel ratio and workload. Adapt quality before dropping frames.
- Clean up animation frames, observers, listeners, textures, buffers, and GPU resources.

## Verify

- Test startup, resize, tab visibility, reduced motion, and fallback behavior.
- Inspect desktop and mobile screenshots at representative animation states.
- Check that the visual does not obscure controls or create illegible text.
- Check frame pacing on representative hardware; simplify the effect if it competes with interaction.
- Confirm that failure to initialize the renderer does not block the product.

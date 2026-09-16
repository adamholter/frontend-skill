# Frontend Asset Integration

Use the `visual-assets` skill to create or source the asset, then integrate it as a first-class project resource.

## Choose The Mode

- `STATIC ASSET:` Use a finished bitmap when the region does not need interaction or dynamic data and code would produce a visibly weaker result. Good candidates include polished Venn diagrams, atmospheric patterns, photography, textures, illustrations, and rendered decorative panels.
- `COMPUTATIONAL ASSET:` Use generated pixels as input to rendering code: masks, alpha mattes, gradient maps, displacement maps, texture maps, depth cues, chroma-key silhouettes, and custom framing shapes for parallax or compositing.
- `CODE-NATIVE:` Keep controls, changing data, exact charts, simple geometry, and accessibility-critical text in HTML, SVG, canvas, or the existing component system.

For exact diagrams, generate the visual structure when useful, then verify every label and value. Overlay exact code-rendered text when generated text is unreliable.

## Integration

1. Define the asset's role, dimensions, aspect ratio, crop behavior, theme variants, and responsive behavior before generation.
2. Generate with enough padding and edge clarity for the intended transform or crop.
3. Save the selected final under the project's asset convention. Never leave a referenced asset only in a generator output folder.
4. Use descriptive filenames and preserve source/license notes when applicable.
5. Add intrinsic dimensions or aspect-ratio constraints to prevent layout shift.
6. Provide meaningful alt text for informative assets and empty alt text for purely decorative ones.
7. Test light/dark backgrounds, mobile crops, high-density displays, and failure/loading behavior where relevant.

## Computational Checks

- Inspect mask edges, alpha, seams, tiling, banding, and color contamination.
- Keep source and processed derivatives when regeneration or retuning is likely.
- Apply masks and maps non-destructively in CSS, canvas, WebGL, shaders, or the project's rendering stack.
- Verify the effect in motion and at the real viewport; a correct source image can still fail after cropping, scaling, or parallax.

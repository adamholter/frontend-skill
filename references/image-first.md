# Image-First Frontend

Use image generation to decide the visual result before code invents it.

## Intent

### OPTIONS

1. Capture the product, audience, screen, platform, brand constraints, and current UI when one exists.
2. Generate several complete UI reference images, usually three. Make them structurally distinct, not color swaps.
3. Reject generic, illegible, over-carded, unrelated, editorial, brutalist, or over-dense directions.
4. Present the references and wait for the user to choose. Do not implement until they choose or redirect.

### FULL BUILD

1. Generate several quick reference directions when visual choice would improve the result.
2. Select or combine the strongest direction using the product requirements and existing system.
3. Continue through implementation and verification without pausing for reference approval.
4. Preserve the alternate references for after-the-fact comparison. Build multiple complete variants when the requested deliverable requires them.

### SURGICAL CHANGE

Capture the current UI first. Generate a targeted reference only when it clarifies the requested change. Preserve recognizable structure, tokens, interaction, and content density.

## Reference Prompt

Ask for a polished product UI screenshot or mockup, not an abstract moodboard. Specify:

- exact screen, workflow, and platform
- realistic content and data
- current brand and product constraints
- desired tone and visual density
- dominant visual anchor and hierarchy
- viewport or aspect ratio
- elements and structure that must remain

For iterations, identify the current screenshot as the product to improve. Do not ask for an unrelated replacement.

## Translation

1. Write down layout, hierarchy, spacing, type scale, geometry, color relationships, asset slots, layers, and responsive intent.
2. Match the largest decisions first: first-fold composition, scale, contrast, density, and visual anchor.
3. Match alignment, radii, borders, shadows, gaps, controls, icon scale, crop, and object position next.
4. Replace garbled generated text with concise realistic copy that preserves the target's line length, weight, and density.
5. Preserve accessibility and interaction quality while staying visually faithful.
6. Screenshot at the reference viewport and patch the largest visible mismatches before moving on.

The reference is the target. Do not add cards, badges, stats, icons, or explanatory copy absent from it unless functionality requires them.

---
name: frontend
description: "Always read anytime you're making any UI the user will see, whether that's a one-off HTML file or a tool they're building. Any visual artifact at all."
---

# Frontend

Read the brief, audience, brand, app, dependencies, assets, and user workflow before designing. Let the product decide the visual language. Avoid a default house style.

## Workflow

Choose the direction yourself and keep going without waiting for the user's approval. For a quick one-off, build one version. When the choice is something the user will care about, make distinct alternatives and show them together. Use UI reference images (generated or from the web) when they help.

## Build

Reuse existing components, icons, state, and dependencies. Check dependencies before importing. Use official packages for named design systems.

Build reachable loading, empty, error, focus, hover, active, disabled, and success states. Use stable grids, aspect ratios, min/max constraints, reserved asset space, and mobile-safe viewport units. Design mobile deliberately.

## Design

Choose readable type, clear hierarchy, consistent tokens, and deliberate spacing. Cards, centered layouts, bold color, and motion are valid when they serve the product. Avoid generic cards, decorative labels, fake product previews, and repeated filler sections. Match the interaction model to the product; don't substitute a static mockup for requested behavior.

## Assets

Reproduce selected references closely. Use images for static artwork or computational inputs such as masks and texture maps. Use assets where the content calls for them; don't fake imagery with decorative CSS.

Use shaders or generative rendering only when CSS or static assets cannot do the job as well. Keep semantic UI and accessible controls in code. Suggest useful asset approaches; in full builds, keep going.

## Copy

Almost any text you add to the website I will ask you to remove, because you love adding unnecessary text and subheadings. So just do that removing for me ahead of time and put the bare minimum. That doesn't mean your design has to be minimalist, but make sure you're not adding slop.

Keep functional labels, errors, and accessibility text. Preserve supplied copy unless asked to rewrite it. No invented testimonials, metrics, or specs.

## Motion

Include tasteful animation where useful, not just for the sake of it, though. As every animation is a spot where you can make a mistake.

## AI tells

Avoid these patterns unless the brief explicitly asks for them. The dash ban has no exceptions.

### Visuals
No neon or outer glows, pure black, oversaturated accents, excessive gradient headlines, or custom cursors. Prefer off-black, restrained accents, inner borders, and subtle tinted shadows.

### Typography
Don't default to Inter. Build hierarchy with weight and color, not oversized headings. Reserve serif for editorial, luxury, or publishing, not dashboards. Avoid forced italic line breaks and decorative rotated text.

### Layout
Keep spacing precise. No three-identical-card feature rows, awkward floating text, or decorative crosshair grids. Put supporting text below its heading or in an aligned column.

Use dividers sparingly, not above and below every row. For landing-page comparisons, prefer numbers or small trackless bars over filled progress tracks.

### Content
Use believable, locale-appropriate names, brands, avatars, and sample data. Avoid generic placeholders, startup-slop names, and fake-perfect numbers.

Use concrete verbs and functional labels. Cut marketing filler, mock humility, poetic section names, and explanations of your own design choices. Say "Trusted by," not "Quietly trusted by." Label steps by their action, not "Stage 1." Omit labels when the content explains itself.

### Assets and components
Use Phosphor, HugeIcons, Radix, or Tabler icons. Lucide only on request. Avoid hand-drawn decorative SVGs.

No fake screenshots assembled from decorative divs. Use a screenshot, generated image, working component preview, or no preview. Check image URLs.

Customize shadcn/ui to the project. Don't ship its default styling.

### Decorative clutter
Remove numbered eyebrows, brand/edition micro-labels, image pagination stamps, decorative text strips, and floating corner explanations.

No tags over photos. Put useful captions below; credit photographers only for their work, with permission.

No version footers on marketing pages or fake build/sync metadata in previews. Hero launch labels require a launch brief. Stock counters require a limited-run brief and real data.

Location, weather, and time strips belong only where place or timezone matters. A footer contact address is fine.

Status dots must communicate state, at most one per section. Use no more than one middle-dot separator per metadata line; prefer spacing, columns, or line breaks.

No decorative scroll cues.

### Dashes
Zero em dashes or en dashes anywhere in visible text or alt text. Rewrite with periods, commas, parentheses, or colons. Use ordinary hyphens for compound words, ranges, and attribution.

## Redesign

For surgical changes, preserve the design system, structure, content, and interactions. References do not authorize a redesign. Preserve routes, analytics, and accessibility when redesigning.

## Verify

Exercise the user-facing route and primary interactions. Inspect desktop and mobile screenshots against the target. Fix clipping and hierarchy failures before finishing.

## References

References help you improve designs. If the user provides references, use them appropriately. If designing from scratch, it's often good to find references on the web or use image generation to produce your own.

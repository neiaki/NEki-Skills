# Visual and copy banlist

Look for design choices that ignore the task. “Generation” describes a pattern and says nothing about who created the UI. Apply FE-002–010. Show the location, impact and a comparison before assigning Fail.

## Art Direction Brief (one concise page)

Write the brief in the work plan before coding a new screen or UI project. Keep it to one page at most. No new project file is necessary. In AUDIT, use an existing brief for context. A missing brief alone does not count as a product defect.

| Decision | What to verify | Fabric catalog example |
|---|---|---|
| Visual thesis | Task, main object, one distinctive feature and a deliberate omission | Match patterns using photos of repeats at the same scale. Omit the hero that crops the pattern. |
| Palette and rationale | Surface/text pairs, accents and states. Name tokens or colors, then measure the resulting contrast. | Neutral white and ink preserve fabric colors. An indigo accent and checkmark indicate selection. |
| Font pairing | Display, body and fallback fonts. One family can serve multiple roles. | Serif catalog headings, system sans for body text and tabular figures for prices. Try a three-line pattern name. |
| Elevation and radius | Define rules for edges, dividers, shadows and exceptions. | Square photo corners help compare seams. Give controls a 6-unit radius and reserve shadows for floating panels. |
| Motion style | Purpose, timing, cancellation and reduced motion behavior. | Fade between patterns over 140 ms. The latest choice wins. Switch instantly with reduced motion. |
| Density reference | Name a reference screen, two layouts considered and what must remain visible together. | Follow a swatch book. Choose two fabrics side by side with prices per meter over one full-size photo. Keep both swatches visible at 390px during comparison. |

Avoid turning the example into a default style. State assumptions when assets or brand guidelines are missing. After implementation, compare the result with the thesis at narrow and wide sizes. If a distinctive detail interferes with the task, change it and record the evidence.

## Hard limits

- Never present invented numbers, logos, testimonials, verification badges, terminal output, user activity or connection states as facts. Label simulations beside the example. Replace them with verified evidence before release.
- Avoid fake buttons, progress unrelated to actual work, random charts in real reports and false success states. In prototypes, provide clearly labeled local actions.
- Preserve labels, contrast, keyboard access and readability when adding effects. A visual brief cannot override these safeguards.

## 1st-Gen AI Slop · default decoration

Look for purple, indigo or cyan glows, meshes, blobs, neon on black, layered glass, stars in every heading, gradient text, repeated pill buttons and blocks that all appear in sequence. Disable one effect and compare two screenshots at the same size. Remove the effect if the task cues become clearer while preserving information and the requested identity. A neon festival design that meets contrast requirements can stay neon.

## 2nd-Gen AI Slop · copying Vercel or Linear

Look for equally weighted bento tiles with no hierarchy, fake terminal heroes, window-within-window mockups, hairline grids, arbitrary monospace labels, three KPIs above every table, unsourced Live indicators and monochrome landing pages that differ only by logo. Hide the branding and identify the distinctive object, action and consequence. Keep system dialogs, login screens and standard buttons familiar. A terminal showing accurate commands that readers can try is appropriate for CLI documentation.

## Before vs After

These examples are fictional. Adapt them to the features actually available.

| Situation | Before | After | Test |
|---|---|---|---|
| Marketing | “Unleash the next-gen experience” and three invented numbers | “Turn lecture notes into flashcards” with a sample note and the resulting card | Hide the logo and ask readers to name the input and output |
| Checkout dashboard | “The all-in-one solution of tomorrow” hero and three KPIs | Initial focus on SKU, with the latest row and total near Pay | Scan two items and check the updated total without hunting for controls |
| Catalog | Every item labeled “Best” | Unit prices, sourced stock levels and a size comparison | Compare two packs without a calculator |
| Auth | “Elevate your journey” and a transparent form over video | “Sign in to your campus account”, persistent labels and help when the OTP expires | Paste and correct the OTP without reentering identity details |
| Desktop | A C++ editor opens with a hero and “Get started” button | Open File, recent files if available and OS shortcuts | Open a document by keyboard, edit it and cancel closing |
| Motion | Success animation when a request starts | Pending state until server confirmation, then the result near the trigger | Interrupt the response and check for a false checkmark |

Flag phrases like “seamless”, “empower”, “revolutionize”, “crafted with love” and “revolutionary” when they replace concrete benefits. Preserve supplied trade names and quotations. When rewriting, name the object, action and verifiable result.

## Comparison tests

For new screens, sketch two sequences. A scanner-based checkout might use SKU → list → total, while a visual store might use photo → variant → cart. Choose based on user behavior. Compare the full design with a version stripped of decoration and motion. Check the focal point at 25% scale, then read the content and perform the action at full size. Report one choice you kept and one you dropped, with evidence for each.

Further reading on design direction · [Anthropic](https://claude.com/resources/articles/improving-frontend-design-through-skills) · [OpenAI](https://developers.openai.com/api/docs/guides/frontend-prompt).

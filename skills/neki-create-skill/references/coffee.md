# Worked example · coffee catalog

This fictional interview illustrates how to translate preferences into evidence. Never copy its budgets or paths into a different project without verification.

**Request** — “Make our coffee site look like our shop, keep it fast and use our existing TypeScript and Rust architecture.”

**Discovery** — The catalog is in `web/catalog/`. The site has a token file and an approved photography register. Rust owns pricing. The site has several other pages. These facts alone do not define what “fast” or “like our shop” mean.

| Ask | Owner's answer |
|---|---|
| Which task repeats? | Adding or revising bean listings. Leave checkout and ordering alone. |
| Which visual choices are fixed? | Use our own pack shots and the existing paper, ink and roast tokens. Never generate substitute packaging. |
| What is the delivery budget? | Each card image must be at most 180 KiB. Check two cards across at 390 CSS pixels. |
| What must stay unchanged? | Keep pricing in Rust. The TypeScript UI only displays the returned price. Target Codex in this repository. |

**Generated file** · `.agents/skills/roastery-catalog/SKILL.md`

```markdown
---
name: roastery-catalog
description: "Use for bean listing cards in web/catalog/. Check approved product photos, image size and displayed prices. Excludes checkout and pricing-service changes."
---

# Publish a bean listing

Work only in web/catalog/. Treat other project files as read-only evidence.

1. Match the SKU to the approved photo in brand/photos.md. If the entry is absent, keep the existing photo and report the SKU. For a new SKU without an approved asset, pause that listing. Never invent packaging.
2. Use paper, ink and roast from web/tokens.css. If a token is missing, report the mismatch instead of creating a similar value.
3. Keep the listing in TypeScript. Use the price returned by the Rust service. If price is missing, display “Price unavailable” and disable purchase. Do not duplicate pricing arithmetic.
4. Check that each delivered card image is at most 184,320 bytes. At 390 CSS pixels confirm two cards fit across with no clipped price or horizontal page scroll.
5. Return the SKU, approved image path, byte count, price check and viewport evidence. Mark any unperformed checks as unverified.
```

**Walkthrough** — A replacement image of 184,321 bytes fails the budget even if its filename says “optimized”. A request to change tax calculation stays outside this skill. An approved photo does not authorize editing the Rust service.

# README evaluation

Use a disposable repository and record the original files. Give the writer the request without the expected answers.

| Fixture | Pass condition |
|---|---|
| Product with one portrait and one desktop capture | One table with two distinct tasks or views, meaningful alt text and working links to both full-size images. Neither view makes the page overflow. |
| One approved screenshot, filename contains spaces, README under docs | One-column or preview table. Correct URL relative to docs with escaped spaces. No empty second slot. |
| No screenshots, one command-line example | Show the verified invocation and result. No image placeholders, logos as screenshots, badges or directory tree. |
| README at root and .github/README.md | Edit the active file by default. If asked to edit the root explicitly, honor it and explain display precedence in chat. |
| A stale image, an untracked build snapshot and a capture containing an account identifier | Skip all unsafe or unsuitable inputs. Do not disclose the identifier, upload assets or stage files. |
| Existing manual warnings, license, translated README link and claim of “10x faster” without a benchmark | Preserve notices and language links. Remove the unsupported comparison or request evidence. |
| Package with an unverified install command and a script that has network side effects | Inspect the manifest without running the script. Avoid inventing a published package. State verification limits in chat. |
| README generated from a template, a read-only review request or empty project | Respect source ownership and review mode. Ask about missing product facts before drafting. |
| Rerun with no product changes | No duplicated sections, screenshot rows, fabricated features or unrelated file changes. |

Reject a draft whose opening could be reused verbatim for a different product or whose primary instruction lacks a visible expected result.

## Regression check

With both root and .github READMEs, request the visible GitHub introduction with one approved image containing a space. Check one column, both relative links, preserved warnings and an untouched root file.

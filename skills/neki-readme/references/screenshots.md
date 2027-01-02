# Screenshot selection and GitHub layout

1. Inspect the actual images as well as filenames, nearby docs and matching product screens. Prefer captures already approved for public documentation. Logos, abstract mockups, test snapshots and decorative photos are not proof of a working screen.
2. Check for private names, account identifiers, emails, browser tabs, internal URLs, access tokens, QR codes and sensitive metadata. Exclude suspect, stale, unlicensed, unrelated or unreadable assets. Ask for a sanitized replacement only when needed. Do not edit or publish a sensitive asset to make the gallery complete.
3. Prefer tracked, repository-relative assets. Verify that the path resolves from the README, respects case and will exist for readers. Encode spaces as `%20`. For an untracked image explicitly supplied for the README, use it only if it belongs in the repo and report that it must ship with the document. Never stage it silently. Avoid absolute disk paths and expiring links.
4. Choose one to four images that answer different questions. Use a one-column table for a single capture. Pair comparable images at most two per row. Use a separate row or a compact preview column for mixed portrait and landscape images. Keep text brief and add full-size links so fine print is accessible. Do not repeat the same image to fill a slot.
5. Describe what the reader needs from the picture. Use the caption for the action and alt text for the visible result. Keep an empty line before the table and escape literal pipes inside cells. Verify the rendered output at narrow and wide sizes.

### Two comparable views

```md
| Find a batch | Check a withdrawal |
| --- | --- |
| [![Batch A has three boxes left](images/batch.png)](images/batch.png) | [![Four boxes requested, three available](images/shortfall.png)](images/shortfall.png) |
```

### One image

For a README in `.github/`, a tracked image at `docs/Menu view.jpg` needs the same relative target in both links. Encode the space once.

```md
| Choose a drink |
| --- |
| [![Two espresso sizes and their prices](../docs/Menu%20view.jpg)](../docs/Menu%20view.jpg) |
```

### Mixed orientations

```md
| Screen | What to look for |
| --- | --- |
| [<img src="images/queue.png" alt="Three paid orders sorted by pickup time" width="280">](images/queue.png) | The barista can see which drink to prepare next. |
| [<img src="images/day.png" alt="Completed orders by hour" width="280">](images/day.png) | The shift lead can identify the busiest hour. |
```

Example paths and content must be replaced. For renderers that remove inline HTML, use linked Markdown thumbnails in a single column. Never make a reader depend on the image alone to understand a critical step.

References: [GitHub tables](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-tables), [relative links and image descriptions](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax).

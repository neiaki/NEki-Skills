# Rules FE-001–140

For desktop and hybrid apps, continue to [FE-141–155](adapter-desktop.md). For browser behavior, see the [web adapter](adapter-web.md). Use the index to load selected sections.

**Index** · A 001–010 context · B 011–020 color · C 021–030 typography · D 031–040 components · E 041–050 layout · F 051–060 state · G 061–070 input · H 071–080 motion · I 081–090 accessibility · J 091–100 runtime · K 101–110 navigation · L 111–120 transactions · M 121–130 resilience · N 131–140 architecture. Search by section heading or exact ID.

## Selecting rules and handling exceptions

P0 is mandatory. Prioritize P1 fixes and treat P2 as polish. Applicability depends on existing features × renderer × mode. W covers the web including WebViews, D covers desktop including hybrid hosts, and H covers the hybrid bridge. Inline markers apply only to the clause they introduce. At the start of a rule, M means Marketing and C means Commerce. Prefix tiers with “scope” to distinguish them from Marketing mode. For unmarked rules, use the platform equivalent for the feature. Section letters A–O serve only as an index.

| Mode | Sample selections and exceptions |
|---|---|
| M Marketing / Editorial | Apply FE-008 to multiple promotional sections. A single static page without dynamic data may omit FE-051, 053, 056 and 091. FE-096 applies only to public pages. |
| A Dashboard / App | Check FE-049, 108, 116–119 for tables or charts. Grids may repeat equivalent objects. Exclude FE-096 for internal panels outside public indexes. |
| C E-commerce / Catalog | Apply FE-114 to comparisons or checkout and FE-115 to high-risk transactions. Read-only catalogs may omit transaction submission checks. |
| F Auth / Form | Apply FE-061–070 by field. FE-052 excludes restoring private values via URLs. Always keep sensitive data out of URLs. OTPs need no retention after failure. Exclude FE-112 for single-step forms without a wizard. |

For mixed modes, combine all triggers. An exception in one mode cannot override a feature in another. Test each relevant clause within an ID and skip only those that do not apply. For offline desktop apps, check local read failures and mark network scenarios N/A. Distinguish lack of dark mode support from failure to load a supported dark theme. Use style figures as starting points only. Accessibility requirements, stated conservative limits and project contracts still apply.


## A · Context and direction

- FE-001 [P0] Check instructions, local changes, manifests, locked versions, UI entry points, tokens and a comparable component. Record which files informed the decision or note that the project is new.
- FE-002 [P0] Identify the renderer and mode for each flow. Name the user, task and observable sign of completion, such as a cashier scanning a SKU and seeing the total change.
- FE-003 [P0] Remove default decoration that obscures the task. Disable prominent glows, blurs or ornaments one at a time. Keep each only if you can demonstrate its function or brand purpose.
- FE-004 [P0] Reject template copies that do not fit the task. Trace every figure, logo, status and terminal demo to its source. Label simulations beside the data and remove unsupported claims.
- FE-005 [P0] Run every changed action through to its outcome. Remove controls that do nothing or explain prerequisites when disabled. Label local simulations and never claim they sent anything or charged anyone.
- FE-006 [P1] Replace vague promises like “Revolutionize your work” with an object and a visible outcome, such as “Merge duplicate invoices.”
- FE-007 [P1] Check testimonial and logo attribution against supplied materials. Use placeholders only in labeled prototypes and remove them before release.
- FE-008 [P1] M · If two consecutive sections use the same three-card layout, try a list or comparison. Keep the repetition only when readers compare equivalent units.
- FE-009 [P1] Remove badges from headings. If no information such as “Draft” disappears, drop repeated badges.
- FE-010 [P1] View a screenshot at 25% scale. Identify what draws attention first and compare it with the task in FE-002. In an app, the workspace may matter more than a button.

## B · Color, surfaces and media

- FE-011 [P0] Distinguish the surfaces that exist. With a popover open, make its edges, content and the layer receiving input clear. Avoid inventing three layers on a flat screen.
- FE-012 [P0] Assign roles to accent colors. Compare the primary action with decoration and danger signals on the same screen. Remove accents that make static elements look clickable. Use 60/30/10 only as an initial sketch.
- FE-013 [P1] Compare neutrals alongside product colors and photos. Choose system neutrals if a tint changes how objects look, as in a photo editor.
- FE-014 [P1] Temporarily disable shadows. If input boundaries disappear, restore them with borders or surface contrast that passes FE-081.
- FE-015 [P1] For concentric corners with a uniform inset, try an inner radius equal to the outer radius minus the inset, with a minimum of 0. For example, 16 minus 6 gives 10. Check at 200% zoom.
- FE-016 [P1] Cold-start each supported theme. Check the first frame, native controls, autofill, shadows and logos. Switch themes and reopen to check the persistence policy. W · Also check `color-scheme` in the [web adapter](adapter-web.md).
- FE-017 [P1] For text over media, measure the lowest background contrast in each crop or scene. If FE-081 fails, move the text or add a contrasting layer. Use a stable backdrop for unpredictable video.
- FE-018 [P1] Reserve space using an aspect ratio or dimensions before downloading. Test portrait and landscape. Preserve key faces or labels and show the full image if cropping loses information.
- FE-019 [P2] Compare each asset with the object it describes. Replace stock illustrations that add nothing to a decision with sample output, a diagram or white space.
- FE-020 [P2] Test normal, pressed, focused, hover on supported pointers, selected, busy and disabled states where available. Distinguish persistent selection from a momentary press.

## C · Typography

- FE-021 [P1] Map font families to roles. Start with one for body text, one for headings and a monospace family for code if needed. Test fallbacks for unsupported scripts.
- FE-022 [P1] W · Test fonts with an empty cache and failed downloads. Keep text visible and buttons on the same line as fonts load. Try local fonts or the project loader and a fallback with similar metrics.
- FE-023 [P1] Compare headings, body text, labels and metadata against project size tokens. Web starting points include 14px for dense tables and 16px for prose. Test FE-090.
- FE-024 [P1] Test one-line and three-line headings with accents and descenders. Start with a line height of 1.1–1.2 for Latin display type. Increase it if letters overlap.
- FE-025 [P1] For Latin prose, try 55–72ch lines and a line height of 1.5–1.75. Read two paragraphs at minimum and maximum widths. Check that the next line is easy to find.
- FE-026 [P1] Change 111 to 888 in a numeric column or timer. If values shift, use tabular figures and align them to the end or decimal point.
- FE-027 [P1] Test headings and paragraphs on both sides of each breakpoint. Try `text-wrap: balance` or `pretty` for isolated final words. Avoid hard breaks that fail in translation.
- FE-028 [P1] Compare a four-line paragraph with a version aligned to the start of the reading direction. Center short lines only if they remain easy to follow.
- FE-029 [P2] Inventory font weights. Start with three roles such as 400, 500 and 700. Merge weights that look identical in the installed font.
- FE-030 [P2] Truncate long titles only if keyboard and touch users can access the full version, for example in a detail view. Keep differences between similar filenames visible.

## D · Component system

- FE-031 [P0] Use one token source for recurring colors, spacing, radii, typography and shadows. Change one token in preview and verify that all its consumers update without affecting other roles.
- FE-032 [P0] Test the actual stacking order, such as sticky header → menu → dialog → dialog popover. Check clipping, focus and click targets. Use project layer roles or OS primitives. Avoid prescribing global z-index values.
- FE-033 [P1] Compare label and group spacing with the project scale, such as 4 or 8 units. Explain optical adjustments outside the scale.
- FE-034 [P1] If a component handles data access, validation and presentation, separate responsibilities that change independently. Use 200 lines as a prompt for inspection only.
- FE-035 [P1] Emphasize one action per decision. For example, an exit dialog distinguishes Save, Discard and Cancel. Repeated rows may offer equivalent actions.
- FE-036 [P1] Compare three adjacent icons at actual sizes such as 16/20/24. Match style, weight and color by role. Preserve platform icons and logos with their own conventions.
- FE-037 [P1] Double the length of labels next to icons. Preserve optical centering and icon proportions. In Flexbox, use `flex-shrink: 0` if icons compress.
- FE-038 [P1] For charts, test minimum width, axes, units, legends, zero values, empty states and access to values via focus and touch. Check data integrity in FE-118.
- FE-039 [P2] Compare dismissal behavior and padding across two similar overlays. Avoid a blocking backdrop when a panel must leave the page accessible.
- FE-040 [P2] Change one navigation destination or input rule and check all consumers. Share definitions within each domain if divergent copies cause inconsistent behavior.

## E · Layout

- FE-041 [P0] Identify what causes overflow, such as a flex item's intrinsic minimum size. Adjust sizing or wrap content. Clip only decoration. Keep focus indicators, sticky elements and essential content visible.
- FE-042 [P0] Match density to mode. Count objects that must appear together, such as two products for comparison or the total and payment button. Reduce decorative space before shrinking targets.
- FE-043 [P1] W · Start with a narrow layout at 360–390 CSS px and widen it. Test just below and above each breakpoint. Preserve reading order and access at 320 CSS px.
- FE-044 [P1] W · For full-screen layouts, show and hide browser bars, rotate the device and check safe areas. Choose `svh` for stable height or `dvh` to track the dynamic viewport as needed.
- FE-045 [P1] W · Open and close a dialog on a scrolling page. If the scrollbar shifts content, try `scrollbar-gutter: stable` on the relevant container.
- FE-046 [P1] Place the component in a narrow panel and the main workspace. On the web, try Flexbox for one axis, Grid for two and container queries when parent width determines layout.
- FE-047 [P1] Reverse the reading direction. Use logical start/end properties for spacing and text. Preserve physical directions where meaningful, such as positions on a map.
- FE-048 [P1] Test the edges of small and ultrawide screens. Start with a 16 CSS px gutter on mobile web. Limit prose width per FE-025 and let tables use the available width.
- FE-049 [P1] Preserve header and cell relationships in narrow tables. Test local scrolling in both directions and frozen columns. Switch to a list only if users can still make the same comparisons.
- FE-050 [P1] W · Measure pointer targets. Prefer 44×44 CSS px for touch. AA 2.5.8 requires at least 24×24 CSS px unless a documented exception applies. Test sticky headers under FE-083.

## F · Flows and data

- FE-051 [P0] Test every possible data state, including loading, initially empty, failure, success and no filter matches. Provide distinct next steps for adding data, clearing filters and recovering from failure.
- FE-052 [P0] W · For shareable state, open the URL in a new tab, reload and press Back. Restore promised filters, sort order, tabs or page numbers. Always keep OTPs, passwords and sensitive searches out of URLs, even when sharing no state. Check history and logs without recording the values.
- FE-053 [P1] For delayed loads, match skeleton dimensions to final content or use a labeled progress indicator. Test fast connections for flicker.
- FE-054 [P1] Press Enter and double-click during submission. Show a busy state immediately and ensure one intended action cannot cause two mutations.
- FE-055 [P1] Test Undo for recoverable deletions. Avoid relying on a toast that disappears too soon. Show the object and consequences before permanent actions.
- FE-056 [P1] For optimistic updates, reject the first change after a second one occurs. Roll back only the failed change, notify the user and resync data.
- FE-057 [P1] Force a service failure. Name the object, impact and next step in the message, such as “Your draft is still on this device. Try saving again.” Verify that promise.
- FE-058 [P1] Try completing the main task without opening advanced settings. Summarize hidden options that affect cost or outcome.
- FE-059 [P2] Read action labels without surrounding paragraphs. Replace “OK” with “Send quote” and use the same terms in the result.
- FE-060 [P2] Disable hover. Keep prices and warnings discoverable and core actions easy to find and perform by touch or keyboard.

## G · Forms and input

- FE-061 [P0] Give fields accessible names and visible labels. Associate hints, invalid states and error messages using toolkit APIs or web `label`, `aria-describedby` and `aria-invalid`. Test announcements on focus.
- FE-062 [P0] Submit two errors far apart. Preserve safe values and focus a linked error summary or the first invalid field. Explain any need to reenter a secret without storing it.
- FE-063 [P1] Test partial entry, blur, submission and correction. Clear messages once values are valid. Keep unverified server errors until rechecked, even if one character changes.
- FE-064 [P1] W · Match `type`, `inputmode` and `enterkeyhint` to the task. Test email addresses, decimals and codes with leading zeros on a virtual keyboard.
- FE-065 [P1] W · Test autofill with suitable `autocomplete` tokens such as `email` or `one-time-code`. Ensure autocorrect leaves codes unchanged.
- FE-066 [P1] Open the virtual keyboard on the last field. Check that users can still scroll the input, error and submit button into view.
- FE-067 [P1] Use one convention for marking required or optional fields. Expose the state through accessibility APIs independently of the asterisk color.
- FE-068 [P1] Test password managers, pasting an entire OTP, password requirements, show/hide controls and expired codes. Offer an alternative when authentication requires a cognitive test.
- FE-069 [P2] Paste a locally formatted number, edit a middle digit and delete a separator. Keep the caret in a logical position and match the payload contract, including leading zeros in identifiers.
- FE-070 [P2] Edit a field, try to leave, cancel, save and leave again. Warn only when changes could be lost. Also test failed saves.

## H · Motion

- FE-071 [P0] Enable reduced motion on the platform. Stop nonessential movement, including JS effects. Keep the result readable immediately or with a short fade of at most 150 ms.
- FE-072 [P1] State what motion helps users track, such as a row changing position. Repeat the action ten times. Remove delays that slow the task.
- FE-073 [P1] Profile slow frames. On the web, favor `transform` and `opacity` and name properties explicitly. Measure paint costs before choosing `clip-path`, blur or layout changes.
- FE-074 [P1] Try 120–180 ms for toggles, 160–220 ms for menus and 220–320 ms for panels. Compare shorter exits. Accept other durations when justified by travel distance or OS conventions.
- FE-075 [P1] Review entrance and exit recordings. Ease into the destination and avoid bouncing past it. Linear motion works for progress representing real time.
- FE-076 [P1] Test the scroll wheel, touch and Page Down. Avoid forcing scroll speed or hiding main content until animations finish. Test without scroll triggers.
- FE-077 [P1] For staggered motion, try 25–45 ms intervals and cap the last item's delay at 350 ms. Keep the primary action available immediately.
- FE-078 [P1] Open and close the same panel. Check that it returns toward its origin and that the tab indicator follows selection, even during instant transitions.
- FE-079 [P2] Stop decorative pulsing. Simulate a disconnection and verify that the connection indicator changes state instead of continuing to signal activity.
- FE-080 [P2] W · Compare layers before and after five animation cycles. Remove unnecessary `will-change` on completion or cancellation.

## I · Accessibility and language

- FE-081 [P0] Measure contrast for normal text ≥4.5:1, large text ≥3:1 (web 18 pt = 24 CSS px or 14 pt bold = 18⅔ CSS px), and essential non-text cues in active controls or graphics ≥3:1 against adjacent colors. Document exceptions.
- FE-082 [P0] Remove color. Keep statuses, chart series, selections and errors distinguishable through text, patterns, shapes or named icons.
- FE-083 [P0] Move focus forward and backward. Keep the indicator visible and aim to keep the whole control clear of sticky headers and footers. Always replace an outline if removing it.
- FE-084 [P0] Complete the flow by keyboard following each control's interaction pattern. Only modals trap focus. Test cancellation, focus restoration to the trigger or logical successor, and ways to leave nonmodal panels.
- FE-085 [P0] Use native roles appropriate to each action. On the web, use links for navigation and buttons for actions. Avoid nested interactive controls. Check the main heading and page section hierarchy.
- FE-086 [P1] W · Navigate by landmarks and bypass repeated blocks via a skip link or equivalent. Match landmarks to content, such as a single active `main`.
- FE-087 [P1] Inspect the accessibility tree. Ensure names include visible labels, action icons have names, assistive technology ignores decoration and informative images have equivalent alternatives.
- FE-088 [P1] Trigger a result change without moving focus. Announce status once via the platform API or `role="status"`. Limit urgent alerts to avoid constant interruptions.
- FE-089 [P1] Test Indonesian (ID) and English (EN) with labels extended by +35%, plurals and local formats. Translate whole sentences. Check dates and currencies with platform formatters.
- FE-090 [P2] Enlarge text to 200% where supported. Check labels, errors, values and buttons for overlap. Test text size separately from page zoom and display scaling.

## J · Runtime and evidence

- FE-091 [P0] W · If hydration applies, test cold loads and slow JS. Match initial server and client markup for time, locale, theme and IDs. Preserve early input and prevent duplicate actions.
- FE-092 [P0] Keep secrets out of client code. Render untrusted data as text or sanitize it for its context. Validate link destinations and isolate untrusted external tabs from their opener.
- FE-093 [P1] W · Identify the LCP element for each viewport. Never lazy-load the LCP image. Set dimensions, format, `srcset` and `sizes` as needed. Prioritize only assets that network traces show are critical.
- FE-094 [P1] W · Compare JS transfer sizes and request chains before and after changes. Ship client code only for interactions that require it. Defer heavy editors or charts unless needed at startup.
- FE-095 [P1] Send requests A then B and reverse response order so A arrives last. Preserve B's results, errors and indicators. Clean up listeners, timers and requests. Try a 250–400 ms debounce only for suitable searches.
- FE-096 [P1] W · For public pages, check initial HTML, unique titles, descriptions, canonical URLs, favicons, sharing previews and relevant structured data. Keep private pages out of public indexes.
- FE-097 [P1] Test missing destinations, failed components and network loss. Isolate failures and provide a recovery path without repeated reloads.
- FE-098 [P1] For reports or receipts, preview two pages at the target paper size. Remove navigation and preserve headers, units and totals. Keep labels with their values.
- FE-099 [P0] Follow the [QA scope](qa-audit-template.md). Run project checks as the tier and permissions allow. In AUDIT, read available evidence and avoid commands that write. Inspect runtime logs, the console and unexpected requests. Separate new regressions from preexisting issues and report blockers.
- FE-100 [P0] Test the main flow and recovery using a QA matrix covering tier, renderer, theme, size, keyboard and motion. In BUILD/FIX, fix in-scope P0/P1 issues and retest. In AUDIT, report without editing.

## K · Access and navigation

- FE-101 [P1] W · Test reflow at 320 CSS px or in a 1280 CSS px viewport at 400% zoom. Limit two-way scrolling to content requiring a 2D layout, such as maps.
- FE-102 [P1] W · For Latin prose, apply a line height of 1.5, paragraph spacing of 2em, letter spacing of 0.12em and word spacing of 0.16em simultaneously. Ensure all content and actions remain available.
- FE-103 [P1] Enable system high contrast or `forced-colors` where available. Check boundaries, focus and selection without shadows or custom background colors.
- FE-104 [P1] Try names twice the usual length, URLs without spaces, negative values, numbers in the billions, broken images and zero. Distinguish zero from an empty value.
- FE-105 [P1] Test bidirectional text with Latin IDs and numbers in an RTL interface. Isolate mixed-direction runs. Check the document language and sections that switch languages.
- FE-106 [P1] Test birth dates, month-end dates and events near midnight in two time zones. Prevent UTC conversion from shifting calendar dates. Show the time zone for cross-region events.
- FE-107 [P1] Open details from a long list and return. Restore the item, focus and position. W · Repeat with Back, Forward and bfcache restoration. Mark the current page.
- FE-108 [P1] Search for an exact code, a phrase, a typo and a query with no results. Clear one filter, then all. Reset invalid page numbers and show how filters combine, such as red OR blue.
- FE-109 [P1] Test search suggestions with arrow keys, Enter, Escape, Tab and an IME. Prevent submission during composition. Announce the active option and preserve typed text on Escape.
- FE-110 [P1] Test tooltips on focus and hover. Move the pointer onto the tooltip without dismissing it. Close with Escape. Use a popover for interactive content.

## L · Tasks, transactions and data

- FE-111 [P1] Start a copy or share action and deny permission. Announce success only after the API succeeds. Offer a manual way to copy text.
- FE-112 [P1] Change an earlier answer from the review page. Preserve still-valid data and flag anything needing review. Avoid requesting the same data twice without a reason.
- FE-113 [P1] Test new and returning users. Place an example near the first task. Let users skip optional tours and reopen help.
- FE-114 [P1] C · Compare two products using the same units and time period. Change quantity and check rounding, recurring charges, add-ons, final total, corrections and cancellation before payment.
- FE-115 [P0] For high-risk transactions, simulate a timeout after the server records the transaction. Show that the outcome is uncertain. Reconcile status and verify duplicate protection before retrying. Never claim safety without server evidence.
- FE-116 [P1] Test tables with a screen reader. Associate headers with cells and announce sort order. Use an interactive grid only when cell navigation is necessary and test leaving edit mode.
- FE-117 [P1] Select a page of items and change filters. Distinguish “25 on this page” from “all 428 results.” Test partial failure and retry only failed items.
- FE-118 [P1] Check chart samples against the source, including missing and negative values. Start bars at zero. Provide a takeaway and an equivalent table or text. Explain any lines connecting gaps.
- FE-119 [P1] Ensure keyboard users can reach the end of a virtualized list and return. When items leave the rendered view, preserve focus and announce position and total when known.
- FE-120 [P1] For imports or uploads, test invalid types and sizes, cancel one file and retry one file. For exports, verify filters, counts, time zones, units and repeat downloads. Check server validation separately where applicable.

## M · Motion, media and resilience

- FE-121 [P1] Open, close and reopen, cancel midway, then try zero duration. Focus, state, backdrop and scroll lock must follow the last action independently of animation end events.
- FE-122 [P1] Test dragging, dropping outside the target and cancellation. Offer a click or tap alternative unless dragging is essential, plus a separate keyboard path.
- FE-123 [P1] For nonessential automatic motion lasting more than five seconds alongside other content, provide pause, stop or hide controls. Stop carousel rotation when focus enters until the user restarts it.
- FE-124 [P1] Preserve reading position when new data arrives. For nonessential automatic updates alongside other content, let users pause, stop, hide or adjust frequency regardless of the five-second threshold.
- FE-125 [P0] Avoid strobes. Apply NEki's conservative limit of three flashes in any one-second window, including looping effects and video. Remove risky effects if you cannot verify compliance.
- FE-126 [P1] Test keyboard playback controls, synchronized captions and descriptions of essential visual information. Start audio on user action. If autoplay lasts more than three seconds, provide pause, stop or independent volume controls.
- FE-127 [P1] Disconnect while editing. Recover without deleting drafts. On reconnect, check for version conflicts, missed or duplicate events and data freshness indicators.
- FE-128 [P0] Switch accounts and sign out across two tabs or windows. Check for leaks from caches, internal history and private drafts. Verify authorization at a trusted layer for every operation.
- FE-129 [P1] For timed sessions, check options to disable, adjust or extend the limit or verify an exception. Under the WCAG 2.2.1 extension option, allow ≥20 seconds to respond and at least ten opportunities to extend.
- FE-130 [P1] For consent-based permissions or tracking, inspect activity before a choice, after refusal and after withdrawal. Make refusal equally accessible and let users reopen settings.

## N · Architecture and performance

- FE-131 [P1] Map ownership of each piece of state, such as local drafts, shared accounts and derived totals. Edit an item in its detail view, then check the list, summary and cache after refresh. Avoid independently writable copies.
- FE-132 [P1] Have two editors change the same object. Simulate a version rejection, for example via `If-Match`. Preserve both versions so users can choose or merge them.
- FE-133 [P1] Render combinations of busy, icon, long-text and locked variants. Exclude impossible states such as simultaneous “success” and “failure” from the component contract.
- FE-134 [P1] W · Measure field p75 separately for mobile and desktop. Good targets are LCP ≤2.5 s, INP ≤200 ms and CLS ≤0.1. Record the period and sample. Lab results cannot establish field p75.
- FE-135 [P1] Record typing, opening a menu and sorting a large list. Report the input, time to visible change and longest task. Compare with the baseline on the same device under the same load.
- FE-136 [P1] W · Trace layout shifts as fonts, banners and media load. Record the triggering elements. Compare lab CLS before and after changes on the same route.
- FE-137 [P1] W · Simulate missing assets from a previous version after deployment and third-party script failures. Recover affected sections without reload loops or lost drafts.
- FE-138 [P1] W · Review session cookies, CSP, redirect destinations and uploaded content as the architecture warrants. Check server configuration evidence separately. Redact secrets in reports.
- FE-139 [P1] Test shortcuts while typing and with focus outside inputs. Allow users to disable single-character shortcuts or remap them with a modifier, or scope them to the focused component. Provide a standard control.
- FE-140 [P1] For recurring regressions, demonstrate the failure before fixing it. Test by role and name and stabilize data, fonts and time for snapshots. Review differences before accepting a new baseline.

## Evaluation criteria

[WCAG 2.2](https://www.w3.org/TR/WCAG22/) applies to the web. [WCAG2ICT](https://www.w3.org/TR/wcag2ict-22/) provides informative guidance for non-web software. For native apps, follow OS requirements and equivalent internal contrast targets for normal text unless evidence supports large-text classification. FE-083 aims for full control visibility, exceeding the minimum in [2.4.11](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html). Check [target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html), [Web Vitals](https://web.dev/articles/vitals), [animation profiling](https://web.dev/articles/animations-guide) and [authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) when relevant features appear.

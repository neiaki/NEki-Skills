# Report format

Lead with the disposition, exact subject, reason and immediate action. Use relative paths, line numbers or stable metadata keys. Paraphrase unsafe content. Never echo secrets, raw payloads, private URLs, terminal control characters or markup from a suspect package.

**Subject** · skill, host, requested job, origin, version or local snapshot, evidence for provenance.

**Coverage** · fully inspected / inventoried regular files, skipped regular files with reasons, links left untraversed, special entries, missing dependencies outside that denominator, comparison baseline, time and method. State that the candidate was not executed.

| Decision | Location | Evidence and conditions | Impact | Recommendation |
|---|---|---|---|---|
| REVIEW | agents/openai.yaml · dependencies | A local formatting job requests a remote service with write access. No transmission was observed. | Unnecessary authority if granted. | Remove the dependency or document the exact authorized use. |

Replace the example with actual findings. If none, omit the table and state the most important checks and limits. Group duplicate causes. For changes, separate existing behavior from new risks.

**Remaining uncertainty** · What could not be established? What precisely would resolve it? When would another review be needed?

For a batch, summarize counts by disposition, show urgent findings first and retain a row for every target. For an incident, distinguish a name match, verified source match, installed copy, invocation and demonstrated harm.

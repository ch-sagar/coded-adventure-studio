# Reference Videos, Feedback & Change Log

## Reference hierarchy

Use the latest user-approved video and feedback as the strongest quality reference. The Netflix explainer is the current composition/motion benchmark: its top section label and title, topic-specific main stage, lower divider, series identifier and `© TheCodedAdventure` footer should inform a reusable, topic-adapted template. Its references must be read as guidance on composition and delivery style, not permission to reuse third-party branding or protected imagery.

The Google explainer and database-index reference preserve the established VRS navy/teal visual language, technical diagram work, exact-audio timing records and production workflow. Use the best topic-appropriate elements from the approved reference set; do not assume every video is a pixel-for-pixel template.

## Accepted feedback: Netflix review

The user said the Netflix video is closer to the expected result and accepted its header/footer composition. The script was strong, but advanced terms need concise real-world examples while avoiding elementary detours (the example given was explaining what a cache is). Sync sometimes fails, so animation must use actual word-level timestamps from the final audio. Visuals sometimes feel static, so no unchanged composition should persist beyond 3–4 seconds; visual progression should explain the narration. Preserve the header/footer/copyright treatment as a topic-adapted reusable template. Treat quality improvement as ongoing.

Operational interpretation: preserve technical vocabulary, add a short practical scenario at the point of use, and show the concept changing on screen. Keep the mechanism accurate; analogies clarify, they do not replace it. The 3–4 second limit refers to unchanged composition, with meaningful progression rather than decorative activity.

## Feedback loop

After each delivery, capture feedback in this format:

| Field | Record |
|---|---|
| Video/version | Title, project path and handbook version |
| Observation | Specific moment or element; include timestamp when possible |
| User preference | What the user wants to keep, change or avoid |
| Rule change | The smallest reusable standard that addresses it |
| Scope | One production, one topic class, or all future productions |
| Acceptance check | How the next production will demonstrate the change |

Do not turn one-off preferences into permanent rules unless the user intends them to persist. Preserve existing standards unless feedback explicitly changes them. Record revisions with date, version, change, rationale and affected sections.

## Change log

### v2.3.1 — 2026-12-05

- Commit every editable Markdown change made for TCA productions or their standards to the canonical repository's `main` branch. Map workspace-specific instruction and handbook files to the matching `SKILL.md` or `references/` file; keep synced source folders read-only.

### v2.3.0 — 2026-12-05

- **Observation:** Hand-drawn SVG characters and detailed props did not match the expected illustration quality. The latest reel also used unnecessary movement across the entire frame, making camera motion feel forced.
- **User preference:** Source character and object artwork from third-party libraries or generation tools instead of drawing them as vectors. Keep camera movement purposeful and let the frame stay still when only the subject or diagram needs to change.
- **Rule change:** Prefer polished, consistent library or generated artwork for recognizable characters and detailed illustrative objects; use custom SVG for diagrams, arrows, simple UI and labels. Keep the camera stable by default. Move between clear focal objects only when the move clarifies narration, then settle. Meaningful progression every 3–4 seconds can come from object or diagram changes without moving the full frame.
- **Scope:** Future TCA VRS explainers while preserving topic-specific style and user-approved choices.
- **Acceptance check:** Preview character and object assets before rendering. For every planned camera move, specify its source, destination and narration purpose. Review the final cut for forced or repeated full-frame movement.

### v2.2.0 — 2026-12-04

- Require the exact spoken line “Follow for more tech explained simply.” as the final narration line of every script unless the user explicitly changes or omits it.

### v2.1.0 — 2026-12-04

- Keep names, titles, labels and all meaning-critical content inside a centered safe area that avoids Instagram Reels and YouTube Shorts interface overlays. Keep footer/copyright safe too; only secondary content may approach edges when obscuring it loses no meaning.
- Require a platform-style preview before delivery.

### v2.0 — 2026-12-04

- Retain advanced technical terms and pair them with concise, practical real-world examples.
- Avoid elementary detours that do not serve the explanation.
- Require meaningful visual progression at least every 3–4 seconds.
- Synchronise scene timing to word-level timestamps from the exact final audio; document a disclosed silence-detection fallback when timestamps are unavailable.
- Establish the Netflix header/title/main-stage/footer composition as a reusable, topic-adapted template, including the series identifier and © TheCodedAdventure treatment.
- Add a feedback-to-versioned-rule loop for continuous improvement.

### v2.1 — 2026-12-04

- Keep names and all meaning-critical content in a centered safe area clear of Instagram Reels and YouTube Shorts interface overlays.
- Permit edge placement only for secondary visual elements that can be partly obscured without affecting comprehension; check the export in a platform-style preview.

### v2.2 — 2026-12-04

- Require every script to end with the spoken line: “Follow for more tech explained simply.”
- Include the line in the approved narration and voice recording as the final narration, unless the user explicitly asks to change or omit it.

### v1.0 baseline

Original standards are retained in the project instructions supplied by the user: educational explainer workflow, research and approval gates, VRS palette, character and diagram craft, scene composition, subtitles, timestamps, output format, QA, thumbnail and concise delivery. This handbook supplements those standards rather than removing them.

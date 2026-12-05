# Production, QA & Delivery

## Production order

Research → approved script → approved voice → exact-file word timestamps → scene timing table → visual plan/storyboard → animation → render → thumbnail → inspection → delivery. Respect all approval gates and obtain explicit credit-cost approval before paid voice generation. Do not spend credits or incur avoidable costs without approval.

Reuse existing assets and scripts when suitable. For each new topic adapt the approved frame system rather than rebuilding its layout. Do not modify synced files under `sources/`; treat them as reference material.

## Default export

- Vertical 9:16, 1080 × 1920
- 30 FPS
- H.264 video and AAC audio
- Dedicated thumbnail/cover for each video, designed for the topic and readable at small size

Follow any user-approved platform or format requirements that differ from these defaults.

## Required quality review

Before delivery inspect at least two representative preview frames and the rendered video at the opening, character introduction (if any), complex diagrams/arrows, payoff and closing. Inspect more points for complex motion. Listen to the full audio against the picture or use a reliable playback review that covers the full timeline.

Run the automated render check on every export before the manual review:

```
python3 scripts/qa_check.py path/to/final.mp4
```

It reports resolution, frame rate, codecs, unchanged holds over 4 seconds, and near-blank frames. A flagged hold is a prompt to look at that moment; a clear hold is not automatically a failure, and a passing result does not replace the manual review. Known limit: small caption changes count as motion, so holds where only text changes can be missed.

Check and fix:

- No unchanged composition runs beyond 3–4 seconds; meaningful motion is connected to the explanation.
- No near-blank frames between scenes, unless they are a deliberate fade or beat.
- No third-party logos, artwork or franchise branding appear on screen (see the Third-party content rule in the script reference).
- The footer uses the series identifier at lower left and `© TheCodedAdventure` at lower right, and the required closing line is the final narration line.
- Visual claims, object relationships, arrow direction and process order are accurate.
- Header, title, footer and copyright remain consistent and inside safe areas.
- Reels/Shorts interface overlays do not cover names, titles or other meaning-critical content; edge elements are secondary and safe to obscure.
- Text is legible, correctly spelled, not clipped, overlapping or repeated unnecessarily.
- Vector elements and text are crisp; no detached arrowheads or broken paths.
- No unexpected visual jumps; character/object continuity is preserved.
- Voice and visual events are synchronised; the final narration and closing are complete.
- Duration, aspect ratio, resolution, frame rate and audio/video encoding match the intended output.
- The thumbnail is a dedicated, topic-specific cover rather than an arbitrary video frame.

Do not claim a check that was not performed. If a limitation prevents a check, disclose it clearly.

## Delivery

Provide verified links to the final MP4, thumbnail and any requested assets. Include duration and resolution when useful. Keep the handoff concise; report any unresolved limitation. If a published artifact must be removed, tell the user that manual removal is required.

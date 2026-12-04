# Audio & Synchronisation

## Voice workflow and approvals

Default voice: Aarush (`PGnJCOJM679NpBwi71JI`), model `eleven_v4`, unless the user requests a change. Only use voices returned by the voice library search; never invent IDs or preview links. Keep spoken narration separate from performance directions.

Obtain script approval before voice generation. Before generating, estimate credit use and obtain explicit cost approval. Generate one take unless requested otherwise and reuse existing approved audio where possible. Obtain voice approval before using it as the basis for animation.

## Timestamp source of truth

After approval, work from the exact final audio file that will be included in the render:

1. Obtain word-level timestamps, preferably with zero-credit speech-node transcription.
2. Confirm the transcription corresponds to the exact audio file and record its duration, source and method.
3. Map sentence and scene starts/ends to the actual word timestamps. Store the map in a machine-readable timeline and retain the timestamp file alongside the production.
4. Convert seconds to frames using the composition FPS with a consistent rounding rule; define frame intervals clearly (start inclusive, end exclusive).
5. Align visual reveals and transitions to the words that introduce the relevant ideas. Use the spoken pause/phrase boundary when a scene needs breathing room.

Do not derive timing from word count, guessed speaking rate, or a prior take. If word timestamps cannot be obtained, use detected silence/phrase boundaries as an explicitly disclosed fallback and check the whole recording against the timeline.

## Sync safeguards

- Do not alter, trim, stretch or replace approved narration without updating the timing map.
- Keep the audio track at its intended zero offset unless the timeline records a deliberate offset.
- Check that the rendered duration contains the complete audio, including the final word and intended closing beat.
- Review the opening, several speech-to-visual transitions, a dense explanation, and the closing while listening. Confirm the visual action occurs on the term/event it explains, not merely somewhere in the same scene.
- If sync drifts, first confirm the audio file, duration, FPS, frame conversions, sequence offsets and render settings. Correct the timeline or composition, then re-render and recheck.

## Timing record

For each scene keep: name, start/end seconds, start/end frames, key narration phrase or timestamp reference, visual cue, and timing source. The Netflix production uses its `timestamps.json` word-level transcription and `timeline.json` sentence/scene boundaries as a concrete example of this record.

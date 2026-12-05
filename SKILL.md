---
name: tca-vrs-explainer-production
description: Plan, script, produce, animate, synchronize, quality-check, or deliver short educational technology explainer videos for TheCodedAdventure (TCA) on Reels, Shorts, or similar vertical-video platforms. Use when creating or revising a TCA video, script, storyboard, timing map, animation, thumbnail, or production standard.
metadata:
  version: "2.4.0"
---

# TCA VRS Explainer Production

Apply this workflow to create accurate, clear, professionally produced short-form explainers. Visuals must explain the concept, not decorate narration. For detailed criteria, load the relevant files in `references/` before production.

## 1. Inspect and scope

- Inspect existing project files and approved video references before changing or recreating anything. Reuse suitable assets.
- Confirm topic, language, duration, theme, and tone; ask only for missing details.
- Follow the production sequence: research → script approval → voice approval → final-audio timestamps → scene plan → animation → render → thumbnail → QA → delivery.
- Respect host-platform policies and user instructions. Keep these content standards portable; choose available tools on the current platform.
- Do not overwrite existing content without inspecting it first. Treat explicitly synced or source-reference folders as read-only.

## 2. Research and script

- Verify the technical mechanism, causal sequence, examples, and claims. Cite time-sensitive rates, policies, dates, and statistics in production notes.
- Use a hook → introduction → step-by-step development → payoff → deliberate closing/sign-off story arc. Target about 2.5 spoken words per second unless the user specifies otherwise.
- Keep meaningful technical terms. At first use, pair an unfamiliar term with a concise real-world example, analogy, or consequence. Avoid elementary prerequisite detours and generic basics that do not serve the explanation. The analogy must support, not replace, the accurate mechanism.
- Support two narration languages: English, or Hinglish (conversational Roman Hindi with English technical terms). Confirm the language at scoping; do not mix languages within one script unless the user asks. The required closing line stays exactly “Follow for more tech explained simply.” in both languages.
- Keep videos within about 60–90 seconds for Reels/Shorts. Split longer topics into a series.
- Do not show third-party logos, artwork, or franchise branding (for example streaming, search, social, film, or TV brands) on screen, and do not imply endorsement. Use generic stand-ins such as “a streaming service” or “a search engine”.
- Present the complete narration and keep direction/pronunciation notes separate. Obtain script approval before voice generation.
- Every script must end with this exact spoken line as its final narration line: “Follow for more tech explained simply.” Include it in the script and recorded narration unless the user explicitly changes or omits it.

## 3. Voice and synchronization

- Use the voice provider and voice settings configured by the project owner. Reuse approved audio where possible. Before any paid or credit-consuming operation, estimate cost and get explicit approval. Generate one take unless asked otherwise; obtain voice approval before animating.
- For the exact approved final audio, obtain actual word-level timestamps. Map sentence and scene boundaries to those timestamps; never estimate scene timing from word count. Record timestamp source, audio duration, frame rate, frame conversion, and scene boundaries in a machine-readable timing file.
- If word timestamps cannot be obtained, use detected pauses as a clearly disclosed fallback and verify against playback. Re-time after any narration/audio change. Check synchronization through the ending.

## 4. Visual system and motion

- Use TCA's established identity unless the user approves a change: dark navy, teal flows/success, restrained amber warnings, light text, subtle grid, cohesive illustrations, and relevant topic-specific objects. Prefer polished characters and detailed illustrative objects from reputable third-party asset libraries; use image-generation tools when suitable library assets are unavailable. Check usage rights and attribution. Reserve custom SVG vectors for diagrams, arrows, simple interface elements, and labels. Characters are consistent identifiers; diagrams and topic objects lead after introductions.
- Adapt the approved Netflix-video composition as a reusable TCA template: compact top section label/accent, large scene title, optional concise context, dominant topic-specific visual, lower divider, series identifier, and `© TheCodedAdventure` footer. Adapt it to the topic; do not imply third-party endorsement or reuse uncleared protected assets.
- Keep the essential composition centered inside a safe area for Reels/Shorts UI overlays. Names, titles, labels, and meaning-critical content must remain fully visible. Only secondary objects/decorative movement may approach edges, and only if obscuring them loses no meaning. Keep footer/copyright safe too.
- No unchanged composition may last beyond 3–4 seconds. Use meaningful changes tied to narration: reveal a step, update a state, trace a real path, refocus, or transform a diagram; the camera does not need to move for this progression. Keep the full frame/camera still by default. Move it only to travel between meaningful objects or enter a detail that improves understanding; give each move a clear source and destination, then let it settle. Avoid continuous whole-frame pans/zooms, repeated nudges, and movement that does not clarify the narration. Ambient motion alone does not count. Avoid clutter and excessive transitions.
- Signature TCA explainer patterns (adopted in v2.4.0 from the approved DNS-style reference). Use them in every explainer unless the user approves otherwise:
  - **Synced keyword highlights:** the headline underlines or highlights the key term at the moment it is spoken, using word-level timestamps. Show keywords, not a full transcript.
  - **State chips:** a short, all-caps pill names each beat or state (for example “CACHE MISS”, “TTL 300s”). Teal marks success, red marks failure, amber marks warnings.
  - **Progress rail:** for any multi-step process, a persistent rail along the top shows which stage is active. Keep its labels readable or drop the words and keep only the icons.
  - **Object kit:** define the recurring objects once (for example device, server, cache, chip) with their states and reuse them across scenes, so viewers recognise them.
  - **Numbered routes:** show multi-hop paths as numbered, dashed, directional segments with the real hop order.
  - **Hook and payoff:** the first two seconds state the stake (why it matters, for example for an interview or exam). The ending shows a clear payoff card before the closing line.
- Diagrams must accurately show relationships, direction, ownership, dependencies, and state. Arrows need clear origins/destinations, integrated arrowheads, smooth paths, and indicators that follow the real path.

## 5. Render, inspect, deliver

- Default export: vertical 9:16, 1080 × 1920, 30 FPS, H.264 video, AAC audio. Follow a user-approved platform-specific format when different.
- Make a dedicated, readable, topic-specific thumbnail.
- Run `python3 scripts/qa_check.py <video.mp4>` on every render. It reports unchanged holds over 4 s, near-blank frames, and any drift from the default export format. Treat its holds as prompts for a human look, not verdicts: it counts small caption changes as motion, so it can miss holds where only text moves.
- Inspect the rendered video and at least two representative frames; review the opening, introduction, complex diagrams/arrows, payoff, and closing, adding points for complex motion. Check spelling, clipping, overlap, visual correctness, motion cadence, safe areas, sync, complete ending, duration, aspect ratio, frame rate, and encoding. Do not claim checks not performed; disclose limitations.
- Deliver verified links to the final video, thumbnail, and requested assets. Mention duration/resolution when useful. Keep the handoff concise.

## 6. Improve without drift

- Treat the latest user-approved videos and feedback as the strongest references. Preserve unaffected earlier standards when a rule changes.
- Convert material feedback into the smallest reusable rule; record the observation, scope, resulting rule, acceptance check, date, and version in `references/05-reference-videos-feedback-and-change-log.md`.
- Keep one canonical version in the repository. Update the version and relevant handbook copy together. Platform-specific setup notes belong in `adapters/`, never as competing copies of the production rules.
- Commit every editable Markdown file changed for a TCA production or its standards to this repository's `main` branch. Map workspace-specific instructions and handbook files to the corresponding `SKILL.md` or `references/` file. If the workspace has no Git checkout, use the connected GitHub tools. Keep synced source folders read-only and never commit their files.

## Reference guide

- `scripts/qa_check.py` — render QA: holds, blank frames, export format.
- `references/01-content-and-scriptwriting.md`
- `references/02-visual-design-and-animation.md`
- `references/03-audio-and-synchronisation.md`
- `references/04-production-qa-and-delivery.md`
- `references/05-reference-videos-feedback-and-change-log.md`
- `references/tca-production-profile.md` — current TCA voice-provider preset; adapt if the host environment does not have that provider.

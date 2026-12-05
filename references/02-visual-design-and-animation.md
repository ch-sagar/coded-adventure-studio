# Visual Design & Animation

## Visual identity

Use the existing VRS visual language as the default: dark navy background, teal for flows and successful actions, restrained amber/orange for emphasis or warnings, light text and a subtle grid where useful. The Netflix reference uses a darker near-black/red treatment suited to that subject. Preserve the composition and hierarchy when reusing it, while adapting palette and labels to the topic and the established VRS identity.

Maintain consistent typography, spacing, contrast and vector-quality rendering. Use professionally illustrated, recognisable characters when a person helps explain the story. Preserve identity and proportions across appearances; introduce characters when narration introduces them, then let systems, objects and diagrams lead.

## Character and object assets

- Prefer cohesive, ready-made character or object illustrations from reputable third-party libraries. Use an image-generation tool when a suitable asset is unavailable. Do not hand-draw recognizable people or detailed illustrative props from scratch as SVG vectors; this has repeatedly produced generic, visibly weak artwork.
- Check usage rights and required attribution before using third-party assets. Use custom SVG vectors for accurate diagrams, arrows, simple interface elements and labels.
- Keep chosen character and object artwork consistent in scale, crop, color treatment and proportions across scenes. Animate these assets through meaningful staging and state changes rather than rebuilding them from primitive shapes.

## DNS-style visual kit (adopted v2.4.0)

Use these patterns in every explainer. They give the series its professional, consistent look.

- **Depth and lighting:** render or source objects with soft shading, subtle rim light and a contact shadow, so they read as physical objects on a dark stage rather than flat cards. Use the same light direction in every scene.
- **Object kit:** define each recurring object once (device, server, DNS chip, cache, database) with its named states (idle, active, failed, updated). Reuse the same asset in every scene where it appears.
- **Kinetic headline:** the top title is large and bold. Highlight the key term as it is spoken, using word-level timestamps.
- **State chips:** place a short all-caps chip below the stage naming each beat. Use teal for success, red for failure, amber for warnings.
- **Progress rail:** for any multi-step process, keep a thin rail across the top with the stages and the active stage highlighted. Its labels must stay legible at phone size.
- **Numbered routes:** draw multi-hop paths as dashed, directional segments numbered in the real order. Move a highlight or packet along the same path.
- **Failure and recovery:** show the failure in red and the fix in teal, for example a cache miss followed by a fresh lookup.
- **Characters:** when a character helps tell the story, use cohesive illustrated people in the style of the approved Deadlock thumbnail (clear expression, consistent palette, the same outfit and proportions every time). Introduce them when the narration introduces them.
- **Payoff:** end on a clear payoff card, then the required closing line.

## Series footer

Every explainer uses the same lower-left label (the topic or series identifier) and `© TheCodedAdventure` at lower right. Do not use other brand names in the footer.

## Netflix-derived reusable frame template

Carry forward the layout the user approved from `netflix-explainer/`:

- **Header:** compact topic/section label with a short accent rule near the upper margin.
- **Title:** one large, clear statement that frames the scene’s idea.
- **Support line:** optional short context that adds information rather than repeating narration.
- **Main stage:** the dominant topic-specific visual, kept within a consistent safe area.
- **Footer:** a thin divider, a topic/series identifier at lower left, and `© TheCodedAdventure` at lower right.

Keep these elements aligned and legible across scenes. Adapt the section label, title, palette and series identifier to each topic. Avoid adding Netflix logos, artwork, or implying endorsement; the approved reference is the composition and production style. Keep the footer unobtrusive and persistent unless a purposeful opening/closing treatment is approved.

## Platform safe area

Compose essential content in a centered safe area that avoids the controls and labels overlaid by Instagram Reels and YouTube Shorts. Protect the full title, every meaningful label, and the name of any person, place, product, system or component viewers need to identify. Keep names well inside the frame; never let a platform button, caption or crop cover them. Keep the footer and copyright visible within the safe area as well.

Secondary visual blocks and decorative motion may sit closer to the edges if they can be partly obscured without hiding a name, changing the meaning or breaking a diagram. Review the actual export in a platform-style preview for each target format; adjust margins for the relevant interface instead of assuming one universal pixel measurement.

## Visual explanation and motion

Core principle: visuals explain the concept; they are not decoration. Convert important narration into visible state changes, flows, comparisons, dependencies, ownership or outcomes. Use relevant topic assets (accounts for banking, servers and storage for cloud, and so on).

- No unchanged composition should hold for longer than 3–4 seconds. Plan a meaningful change within that interval: reveal a step, move a packet along its actual route, update a state, shift focus, or transform a diagram. The camera does not need to move for this progression.
- Motion can continue within a held composition, but ambient pulses alone do not satisfy the rule. Viewers should see clear visual progression tied to narration.
- Keep the full frame/camera still by default. Move it only to travel between meaningful objects or enter a detail that improves understanding; give each move a clear source and destination, then let it settle. Avoid continuous whole-frame pans/zooms, repeated nudges, and movement that does not clarify the narration.
- Meaningful progression every 3–4 seconds can come from object or diagram changes while the frame stays steady. Vary scale and composition when it helps comprehension, preserving orientation and continuity. Avoid excessive transitions, random movement, and static slide pacing.
- Build arrows from clear origin to destination, with integrated arrowheads and indicators that follow the same path and direction. Keep labels centered in cohesive components and prevent crossings, overlaps or ambiguous ownership.
- Use short contextual labels. Headline keywords may be highlighted in sync with the narration; do not put the full narration on screen word for word.
- Keep named and meaning-critical content inside the centered platform safe area; edge placement is acceptable only for secondary elements whose partial obstruction does not affect comprehension.
- The first frame introduces the question, not an early character portrait. The ending resolves the explanation before the sign-off.

## Planning and review

For every scene, note the narration beat, intended viewer takeaway, visual state at entry, meaningful change(s) during the scene, and exit state. Review for continuity and causal accuracy, not just attractive frames. Consult the Netflix reference and the current script together before animating.

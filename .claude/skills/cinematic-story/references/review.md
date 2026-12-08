# Final polish and review

Run this before every delivery: on stills taken just before and after each cut and each big move (`python3 -m storyforge cine <name> stills ...`), and on the 1-fps contact sheets of the full render. Fix, rebuild and re-render until it all passes. Add new lessons at the bottom.

## Every paused frame is a production still

- Composition holds up on its own: clear subject, foreground, middle ground and background, nothing awkwardly cropped at the frame edge.
- Lines are tapered and varied. No uniform vector strokes anywhere.
- Shading is cel: designed shadow shapes, restrained and never black. No glossy highlights, no airbrushed gradients.
- Backgrounds read as painted: brush marks, paper texture, weathering. No stamped, repeated assets.
- Nothing flickers between frames: textures, grain and line wobble are fixed per drawing.
- The light comes from the same side for everything in a scene.

## Continuity across transitions

- Characters keep the same proportions, colors and costume details from shot to shot and in every pose.
- Each shot follows from the one before: same things in the same places, same screen direction, the action continues across the cut.
- Every pickup, hand-off and change of state happens on screen.
- The camera never shows the edge of a painted plate (make plates bigger than the frame when the camera moves).

## Acting and motion

- Key poses read in silhouette and are held long enough to register.
- Anticipation before big moves, weight on landings, follow-through in hair, cloth and tails. Nothing floats on one smooth ease.
- Arms and legs are the right length and bend the right way. Hands and feet touch what they use; feet are on the ground (no floating or sinking).
- Characters never overlap or pass through each other; nothing clips through walls, trees or props.
- Secondary motion agrees with the wind and the action.
- Faces read: eyes visible in the shots that matter, expressions match the beat.

## Story

- There's a clear progression from the first shot to the last, and the emotional turn lands. It isn't an aimless loop.
- The film opens with a catchy title on screen (a name and a one-line hook), readable in a still and clear of other words.
- Everything on screen belongs to this premise. Nothing was invented beyond what was asked for without saying so.

## Sound

- Sound lands on its action: steps match feet, the thud matches the landing, the gust matches the grass.
- The music supports the emotional turn and doesn't fight the effects.

## Lessons

- A different narrator voice changes every line's length (Ryan reads about 30% faster than the default storyteller). When the voice is
  changed, move the cues in `beats.json` so the gaps between lines stay short, and give acting that follows the words a minimum time
  of its own (`Math.max(said(i, f), previous + 1.1)`), as `PT` does in `stories/ai_a_childs_play`, so a fast voice cannot crowd it.
  Use the same rule in `audio.py` so the effects still land on the actions.
- Three films made from research papers showed only the paper's citation at the start and their own title in the last seconds; the
  person noticed. The opening title is part of the first shot, not something the end card covers (8 December 2026).

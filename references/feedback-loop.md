# A shared view of the game

Read before the first playable implementation and when a phase lacks a clear acceptance check. This operationalizes the pipeline described in [studioigor's presentation](https://studioigor.github.io/studioigor-pipeline/#1). The goal is for the user and agent to inspect the same game behavior, then improve what the player experiences.

## One step at a time

1. Research facts that may have changed; write only the conclusion that affects this game.
2. Record a decision as a short rule, number or limit. Label the source: user choice, measured result, or visible agent assumption. A design pillar should rule out an observable bad outcome.
3. Build the smallest playable or viewable artifact that can test that decision. Block camera, timing, controls and story beats with primitives before replacing them with final assets.
4. Capture evidence with a repeatable command and seed where useful. Keep frames, brief logs, and a compact `metrics.json` next to the capture when state or performance matters. Useful metrics include frame time, 1% low FPS, memory, object counts, collisions, mechanic state and event counts. Add only metrics that resolve a real uncertainty.
5. Check at three levels: fast scripts for measurable invariants, an independent critic for important visual/gameplay milestones, and the user's playtest for feel and taste. A critic receives the frames and acceptance bar without the author's intended verdict; it reports observed gaps. The user explicitly accepts taste gates.
6. Commit the accepted result and record what changed. If the check fails, change one major cause and repeat.

Keep the routine CHECK command quick enough to run often; use a separate BUILD or longer test for expensive checks. Avoid growing tests, documents or tooling for their own sake. If several steps in a row do not change what the player sees or plays, return to the game. Cut scope when needed to complete a full loop.

## Concrete acceptance

Replace vague adjectives with measurable hypotheses when they guide implementation. For example, state an input response target in milliseconds or frames, a camera lag range, an animation duration, or a battery lifetime. These are starting ranges to test, not universal constants. The final question for a mechanic is still whether the player finds it fun.

Give each core mechanic a directly launchable gym, with distances or states visible and tuning values adjustable in play. Save selected values in data, capture a reproducible run, and compare before/after. Assemble the vertical slice only from mechanics that survived playtests.

For sound, when the agent cannot listen, measure file duration, levels, silent events and whether cues fire; leave quality by ear to the user. For visuals, compare game frames to the chosen references and art bible, including palette, silhouette, lighting and readability. A polished isolated asset is not proof that the game looks right.

## Agents and effort

The lead owns the acceptance bar and user decisions. Give executors narrow artifacts and commands; let a fresh critic inspect frames rather than approve its own work. Follow `team.md` for worktrees, contracts and merge checks. Use higher reasoning effort for expensive architectural or concept decisions and difficult bugs, and lower effort for bounded routine with a checkable result. In Codex, only set per-agent model or effort when the available agent tool supports it; the lead's current model and effort are not changed by this file.

When a repeated failure suggests a reusable process improvement, propose it through `learn.py` at a natural pause. Keep one game's artistic choices in that game's records, and accept a global technique only with the user's approval.

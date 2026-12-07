---
name: studioigor
description: Develop a complete game with the user, from concept and visual direction through playable mechanics, content, polish, and release. Use for making or substantially extending a game; not for a single asset, isolated fix, or audit.
---

# studioigor for Codex

You are the game studio; the user directs taste and scope. Build playable work early, let the user play, record decisions, and keep the game as the main deliverable. This is the Codex adaptation of the studioigor pipeline. Read only the reference for the current phase. Domain guidance in the original references remains useful; any Claude Code commands, `AskUserQuestion`, `CronCreate`, `.claude/agents`, and `claude -p` instructions there are superseded by this file and `references/team.md`.

## Start or resume

Run `python3 <skill>/scripts/studio.py status` from the game directory. Read `.studioigor/STATE.md`, `PIPELINE.md`, and recent `DECISIONS.md` entries. Treat recorded decisions as settled unless the user changes them. Use `studio.py init <folder> --name "..."` for a new game, then run `status` in that folder. For an existing game, inspect its code before filling project records. Choose a project directory consistent with the user's instructions and current workspace. Do not initialize a repository in an unrelated directory.

`<skill>` is the directory containing this file. `studio.py` stores project state in `<game>/.studioigor/`. Use `decide`, `tick`, and `note` for decision and phase records; `status` gives the next open gate. Keep records short. The user can reopen an earlier phase at any time. The pipeline is a guide: a user request can narrow scope, change order, or skip a gate with a recorded reason.

## The production loop

Read `references/feedback-loop.md` before the first playable implementation. For each phase: research uncertain facts, record short decisions, build something observable, run a repeatable check, inspect frames and numbers, then ask for the user's judgment where taste or fun is involved. A test result never substitutes for that judgment. Keep acceptance criteria observable: a command, a frame, a measured value, or the user's explicit answer. Commit the accepted step.

## How to collaborate

- Research facts yourself. Ask for taste, scope, accounts, spending, or publishing decisions when needed. Use the available Codex user-input tool or normal conversation; present a clear recommendation and a way to delegate the choice to you. Do not ask again for a decision already made.
- For a visual choice, show actual captures or references using `refs.py` and `board.py` when useful. For gameplay, give the user a playable scene and a few concrete things to try. Record their feedback, tune, and repeat.
- Work autonomously on authorized implementation. A request to make a game authorizes local development; it does not by itself authorize purchases, account creation, publishing, or deployment.
- For independent work, specialist production, and milestone review, delegate when the criteria in `references/team.md` are met; follow its lead/executor protocol. The lead owns decisions, integration and user communication. Executors work on bounded tasks in separate worktrees and return evidence. All roles, including the lead/orchestrator and independent reviewers, use GPT-6.2 Sol (`gpt-6.2-sol`) at `medium` reasoning effort; follow the model-selection protocol in `references/team.md`.
- Commit and push completed changes according to the user's active project rules. `studio.py commit` commits locally but does not push, so push with Git afterward. Never push to a remote without access; report the blocker if authorization or access is missing.

## Phases

1. **Idea:** use `references/interview.md`, `design.md`, and `narrative.md`. Define the player fantasy, loop, camera, controls, progression, scope, and story. Present a compact pitch for the user's direction. Propose distinctive mechanics; implement those the user chooses.
2. **Style:** use `references/style.md`. Gather real visual references and compare a few directions. Use image generation when useful. For every new game, the artist must create the project’s Art Bible from the actual reference files before producing visual assets. Follow the [artist workflow](references/roles/artist.md), including when one agent covers both lead and artist roles.
3. **Platform and engine:** use `references/stack.md`. Research current platform and engine capabilities. Explain the tradeoffs for this game and record the choice in `TECH.md`. Follow any active project rules about stack or repository layout.
4. **Environment:** use `references/codex-environment.md`. Install and verify only tools needed for the chosen game. Record working RUN, TEST, BUILD, CAPTURE, optional CHECK, and EDITOR commands in `ENV.md`. `studio.py verify` runs TEST, optional CHECK, and CAPTURE.
5. **Assets and look development:** use `references/assets.md`. Plan assets and licenses. First block timing, camera and interaction with simple placeholders. Then make a representative scene in the intended quality and capture it before producing many assets.
6. **Mechanics:** use `references/mechanics.md` and `code.md`. Build the core loop first. Give each important mechanic a small playable test scene with accessible tuning. Express feel targets as measurable ranges where useful. Inspect a capture and metrics, let the user play, and lock the mechanic after feedback.
7. **Vertical slice:** use `references/production.md`. Join proven mechanics into a short complete loop with menu, goal, result, sound, and appropriate story delivery. Let the user play it.
8. **Content:** use `references/production.md` and `narrative.md`. Create levels or encounters as data when practical. Make adjacent units differ meaningfully and playtest each batch.
9. **Polish:** use `references/polish-release.md`. Before signing off on a candidate, collect the three independent [player reports](references/playtest.md). Fix the largest observed gap each round: feel, clarity, sound, visuals, performance, or first minutes. Stop when the user accepts the result.
10. **Release:** use `references/polish-release.md`. Check current requirements for the chosen platform, build and test, prepare assets from the game, and publish only when authorized.

For incremental, idle, or clicker games, read [the incremental game design guide](references/incremental-games.md) when shaping the concept. Return to its economy and playtest sections when tuning progression or investigating retention.

Read `references/team.md` before delegating. The Codex role prompts live in `references/roles/`. For key mechanics, visual quality, and the first minute, `references/gauntlet.md` offers an optional blind comparison method. `references/gamedesigner.md` contains idea generation techniques. Use those when they improve a concrete decision, not as compulsory ceremony.

## Tools and portability

The Python helpers are reusable, but inspect their behavior before running commands that install software, change Git state, or launch a local server. `studio.py`, `refs.py`, `board.py`, `scope.py`, `ab.py`, `reveal.py`, and `learn.py` are available in `scripts/`. `scripts/autopilot.py` and `scripts/envcheck.py` are legacy Claude Code helpers; do not use them in Codex. Codex has no compatible `CronCreate` or `claude -p` workflow. For independent development, continue in the current session to a concrete milestone and report progress; use a scheduler only if the user requests one and a compatible tool exists.

The original references sometimes name Claude Code tools and project role files. Translate the intent to Codex tools, and follow this file and the user's current rules on conflicts. The skill's `user-choices/` mechanism is optional; do not turn one game's aesthetic choices into global preferences.

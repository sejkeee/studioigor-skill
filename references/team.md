# Studio team in Codex

Read this before delegating game work. The lead agent owns the user conversation, project state, shared files, integration, and final verification. Executors receive bounded tasks. Use Codex `collaboration.spawn_agent`, `send_message` or `followup_task`, `wait_agent`, and `list_agents`; these tools do not create isolated checkouts automatically.

## When to delegate

The lead normally works alone. Delegate when two or three tasks can proceed independently on different files, when a specialist can review a milestone with fresh context, or when a long mechanical task can run while the lead does other work. Do not delegate a short task merely to fill a role. Do not parallelize dependent mechanics, shared configuration, main scene or player controller changes, the user's playtest loop, or live editor operations. Prepare interfaces and common files yourself before splitting work. At most three executors may run concurrently, and the lead reserves one of the four agent slots.

Every role, including the lead/orchestrator, coding, creative, mechanical, QA and independent review roles, uses GPT-6.2 Sol (`gpt-6.2-sol`) with `medium` reasoning effort. Set `model: "gpt-6.2-sol"`, `reasoning_effort: "medium"`, and `fork_turns: "none"` explicitly when spawning through collaboration.spawn_agent; provide the necessary context in the task prompt. For other tools use equivalent supported parameters. Do not substitute another model or effort unless the user explicitly requests it. The lead cannot change its own model or effort from the skill; report a mismatch rather than claiming it changed. Do not build an agent hierarchy; executors do not spawn agents.

## Responsibilities and roles

| Role | Purpose | Write access |
| --- | --- | --- |
| [game-designer](roles/game-designer.md) | Hooks, mechanic variants, balance, design review | Task specific tuning data in a worktree; idea/review mode is read-only |
| [artist](roles/artist.md) | Reference intake, visual specification and production review | Assigned artwork and project art direction |
| [art-director](roles/art-director.md) | Style review and reference collection | No game files; only an assigned reference set if needed |
| [tech-artist](roles/tech-artist.md) | Blender assets, materials, VFX, game-frame check | Assigned asset files in a worktree |
| [gameplay-programmer](roles/gameplay-programmer.md) | Mechanic gym, systems, tuning controls | Assigned code, scene and data files in a worktree |
| [level-designer](roles/level-designer.md) | Levels, arenas, pacing and placement | Assigned level files in a worktree |
| [sound-designer](roles/sound-designer.md) | Sound and music assets, hooks, mix | Assigned audio and hook files in a worktree |
| [narrative-designer](roles/narrative-designer.md) | Dialogue, story content and cutscenes | Assigned content files in a worktree |
| [qa-tester](roles/qa-tester.md) | Acceptance checks, captures and bug reports | No source edits; run in a worktree if tools generate files |

Only the lead asks the user questions, shows boards, changes `.studioigor/STATE.md`, `DECISIONS.md` or `PIPELINE.md` through `studio.py`, marks a mechanic locked, merges, pushes or publishes. Executors may recommend decisions but do not make taste, money, account or publishing decisions. Give live editor MCP or a single interactive Blender session only to the lead; executors use headless engine/Blender commands. Do not let two agents write the same file or operate on one live scene.

## Worktree setup and launch

1. Prepare shared interfaces, then commit the base. Record `git rev-parse HEAD`. A worktree does not contain uncommitted changes or ignored files.
2. For each writing task, create a sibling worktree outside the repository so `git add -A` in the main checkout cannot add it: `mkdir -p ../<repo>-worktrees` then `git worktree add -b studio/<task> ../<repo>-worktrees/<task> HEAD`. Use unique branch and path names. Set up any required `npm ci`, Godot import, LFS files or small ignored inputs there. Do not copy secrets into a task that does not need them.
3. Spawn a Codex agent with its role file path, absolute worktree path, base SHA, goal, acceptance criteria, allowed paths and verified commands from `.studioigor/ENV.md`. State that every filesystem command must use the worktree as its `workdir`; agents share one host and default cwd. Instruct it to change no files outside its allowlist, not to push or launch agents, and to return the contract below. The executor commits its own branch with a short lowercase message.
4. Read-only research or review may use the main checkout if it truly writes nothing. Give each reference collector a separate `.studioigor/refs/<set>/`. If a test or capture command writes tracked files, use a worktree. Assign no more than three agents at once and continue independent lead work while they run.

Prompt skeleton:

```text
Role: follow <absolute skill path>/references/roles/<role>.md.
Game: <name>; engine: <engine>. Main checkout: <absolute path>.
Worktree: <absolute path> (or read-only main checkout). Base commit: <full SHA>.
Goal: <one concrete playable or reviewable outcome>.
Context: <the needed design, art, mechanic and relevant file paths>.
Acceptance: <observable behaviors, frame or build evidence>.
May edit: <exact paths>. Shared and .studioigor state files are excluded unless named.
Commands: RUN ..., TEST ..., optional CHECK ..., BUILD ..., CAPTURE ... from .studioigor/ENV.md.
Prepare: <import, npm ci, git lfs pull or none>.
Use the worktree as workdir for every command. Do not touch the main checkout.
Do not ask the user, push, publish, use the live editor, or spawn agents.
Commit only your branch. Return the team contract.
```

## Executor return contract

```text
SUMMARY: done | partial | BLOCKED
BRANCH: <branch and worktree path> | read-only
FILES: <changed paths> | none
DONE: <up to five concrete outcomes>
HOW TO SEE: <scene or command and controls; capture paths>
VERIFIED: <commands, exit codes and inspected frames> | NOT VERIFIED: <reason>
LICENSES: <third-party asset entries> | none
BLOCKED: <missing input or decision> | none
```

Reviewers use `VERDICT: OK | FIXES | NOT ASSESSED` and up to five evidence-backed findings instead of claiming implementation. The QA role adds criterion-level PASS/FAIL/NOT ASSESSED and reproducible bugs. A smooth summary is not proof: inspect commits, files, logs and images.

## Review, merge, recover

1. Check `git worktree list`, `git log --oneline <lead-branch>..<agent-branch>`, `git diff --stat <lead-branch>...<agent-branch>`, key file diffs, and the agent worktree's `git status --short`. Confirm edits stayed inside the allowlist. Inspect captures before removing the worktree.
2. If the contract or evidence is missing, use `collaboration.send_message` or `followup_task` with the same agent and specify the missing item. Do not accept a claim that the build works without an observed run. Review findings marked unverified before acting on them.
3. Merge **one branch at a time** into the lead branch with `git merge --no-ff <agent-branch> -m "merge <role>: <task>"`. Check conflicts carefully. After each merge, import new engine assets if required, run CAPTURE and inspect the frame; run TEST/BUILD when code or assets affected them. If integration fails, fix or revert the merge while preserving unrelated work. Do not use a destructive reset on a dirty checkout.
4. Remove the worktree after verification (`git worktree remove <path>`), delete its merged branch (`git branch -d <branch>`), then handle the next branch. For a read-only review worktree with no commits, remove it and delete its unused branch without merging. The lead records decisions and playtests with `studio.py` and pushes completed changes according to active project rules.

## Specialist review

For a key frame, look-dev scene, mechanic gym, vertical slice or release candidate, a fresh agent can review against the art bible or acceptance criteria. Give it captures, compact metrics and the bar without your intended conclusion; visual critics need no source code. Ask it to find observable problems. It returns `OK`, `FIXES`, or `NOT ASSESSED`; inability to inspect is not approval. For release candidates also run the [three independent player sessions](playtest.md). Its review does not replace the user's playtest.

Keep prompts concise: give a short context summary and only the files needed. The lead integrates findings; executors do not modify project decisions. Agents can be resumed with feedback rather than replaced when their first pass is incomplete.

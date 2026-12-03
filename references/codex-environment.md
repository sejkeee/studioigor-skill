# Environment setup in Codex

Use this in phase 4 instead of `environment.md`, whose MCP and plugin commands target Claude Code.

1. Check the chosen engine and export targets against current official documentation. Record a short dated summary in `.studioigor/research/environment.md` when compatibility is uncertain.
2. Check installed tools with their own CLIs. Install the engine, export templates, Blender, ffmpeg, linters, or capture tooling only when this project needs them. Use Codex tools and available MCP connectors when they offer the required function; do not run `claude mcp` or install Claude plugins.
3. Create a minimal project and record commands for RUN, TEST, BUILD, CAPTURE, optional quick CHECK, and EDITOR in `.studioigor/ENV.md`. Use the capture templates in `scripts/templates/` when they fit the engine. Review a captured frame yourself. Add compact metrics beside captures when state or performance cannot be judged from images alone; see `feedback-loop.md`.
4. Run `python3 <skill>/scripts/studio.py verify` after TEST and CAPTURE are configured; it also runs CHECK when recorded. Open or serve the game so the user can play. If the local environment cannot display it, provide the build and exact run command.
5. When the game has a web client, follow any active user or repository rules for framework, backend, and hosting. For engine based games, use the engine's supported export path.

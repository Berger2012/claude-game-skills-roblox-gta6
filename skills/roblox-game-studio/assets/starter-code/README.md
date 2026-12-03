# Starter code

These templates require integration and review before use. Place server modules in ServerScriptService, client entry code in StarterPlayerScripts, and shared modules in ReplicatedStorage as appropriate.

- `init.server.luau` — explicit server lifecycle entry point.
- `init.client.luau` — client character lifecycle entry point.
- `Remotes.luau` — bounded shared RemoteEvent lookup; create remotes on the server. Validate and rate-limit each handler.
- `DataManager.luau` — fail-closed persistence integration boundary; it does not save data. Install and integrate a maintained session-locking library before enabling persistent actions. Wire autosave, release and shutdown and test failure paths.
- `ErrorReporter.luau` — bounded, local, explicitly invoked error categories.
- `Analytics.luau` — disabled-by-default local aggregate counters.
- `GameConfig.luau` — example configuration.
- `Logger.luau` — logging helper.
- `RateLimiter.luau` — rate-limiting helper; integrate and clean up per-player state.

Do not put secrets in replicated modules. Review the reference guides for validation, session ownership and production testing.

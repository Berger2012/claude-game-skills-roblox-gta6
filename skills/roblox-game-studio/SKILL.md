---
name: roblox-game-studio
description: Build, review, test and ship Roblox games in Luau: new projects (Rojo, Wally, Selene, StyLua), secure RemoteEvents, DataStores and session locking, tycoon/simulator/obby economies, UI, performance, Game Passes and Developer Products, Roblox Studio and MCP workflow. Use for Roblox or Luau code, game design, bugs and code review – not for making videos or trailers (use gta6-creator). Auch auf Deutsch: Roblox-Spiel, Spiel bauen, Skript für Roblox, Tycoon, Speichersystem, Fehler im Spiel.
---

# Roblox Game Studio

Respond in the user's language. Inspect the existing project and applicable instructions before changing it. Open only the relevant references below. Ask for missing information only when it blocks meaningful work; otherwise state assumptions and proceed.

## Feature workflow

Work through these roles sequentially in one workflow; they are perspectives, not parallel agents. Scale each step to the feature.

1. **Director:** write a five-line brief: player and need; core action; scope and constraints; risks/dependencies; “done when …” with observable acceptance criteria.
2. **Builder:** plan the map, hierarchy, assets and build script; preserve existing work and document placement.
3. **Coder:** implement local Luau files, server authority and persistence; record integration steps.
4. **Designer:** implement readable, accessible, responsive UI and feedback for the target devices.
5. **Tester:** review code using the checklist, then playtest success, failure and multiplayer cases; report evidence and unresolved issues.
6. **Economy:** model prices, passes and rewards and their consequences; a human decides commercial choices.
7. **Growth:** after release, inspect appropriate metrics and player feedback, then propose the next three prioritized improvements; do not fabricate data.

## Hard rules

- The server owns money, items, damage and all consequential outcomes. Never trust client claims. Validate and rate-limit every client-to-server remote, including QA routes; verify permissions and current game state server-side.
- Write scripts as local `.luau` files first. Review with the review checklist or a second model in read-only mode; back up the place and existing scripts before inserting or syncing into Studio; then playtest. Do not claim a Studio test that did not happen.
- Use session locking for player DataStore profiles, handle failed loads without overwriting existing data, and handle shutdown with `BindToClose`; verify the chosen library's shutdown semantics. Use `--!strict` where practical.
- Disclose odds for paid random items and check current Roblox policy before selling. Verify age and content restrictions before release.
- Use only properly licensed images and sounds; Wikimedia Commons CC BY, CC BY-SA and public-domain assets are examples, subject to individual terms. Maintain an attribution file with source, creator, license, modifications and required notices. Warn that real people's names or photos and brands in a monetized game need rights clearance.

## Reference routing

| Topic | Reference |
| --- | --- |
| Toolchain and project setup | [setup-tooling](references/setup-tooling.md) |
| Boundaries and structure | [architecture](references/architecture.md) |
| Luau conventions and types | [luau-style-and-strict-typing](references/luau-style-and-strict-typing.md) |
| Remote validation and abuse | [remotes-security](references/remotes-security.md) |
| Replication and networking | [networking](references/networking.md) |
| Persistence and sessions | [datastores](references/datastores.md) |
| Profiling and optimization | [performance](references/performance.md) |
| Interface and feedback | [ui-and-game-feel](references/ui-and-game-feel.md) |
| Physics and avatars | [physics-and-characters](references/physics-and-characters.md) |
| Studio, MCP and Rojo | [studio-workflow-and-mcp](references/studio-workflow-and-mcp.md) |
| Automated and manual tests | [testing](references/testing.md) |
| Diagnosis and engine pitfalls | [debugging-and-gotchas](references/debugging-and-gotchas.md) |
| Dependency selection | [libraries](references/libraries.md) |
| Tycoon and simulator balance | [tycoon-and-simulator-economy](references/tycoon-and-simulator-economy.md) |
| Core loop, levels and scope | [game-design](references/game-design.md) |
| Purchases and policy | [monetization-and-policy](references/monetization-and-policy.md) |
| Release readiness | [launch-checklist](references/launch-checklist.md) |
| Read-only review | [review-checklist](references/review-checklist.md) |

See [assets](assets/), [source attribution](SOURCES.md), and the [reviewer agent](../../agents/roblox-reviewer.md).

## Starting a new game: quick path

1. Ask for the player fantasy and target devices if they cannot be inferred.
2. Write the five-line Director brief and identify the smallest playable loop.
3. Choose a single early goal and one observable success condition.
4. Check the existing repository before creating a structure or adding tools.
5. Set up a recoverable place and decide how local files map into Studio.
6. Block out a small level with a safe introduction and a clear destination.
7. Implement one server-authoritative interaction and its visible feedback.
8. Add only the persistence required by the slice; handle failed loads safely.
9. Review the code and validate remote inputs before connecting a client.
10. Test one player, then a server with multiple clients and supported devices.
11. Observe a new player, record friction, and revise the core loop.
12. Expand content only after the slice meets its done condition.

## Adding a feature: quick path

1. Locate the feature's existing code, data schema, and relevant call sites.
2. Describe the player-facing change, constraints, and acceptance criteria.
3. Trace client intent to server validation, mutation, and replicated feedback.
4. Identify persistence, lifecycle, migration, and compatibility effects.
5. Choose the smallest change that fits the existing project architecture.
6. Write or update local Luau and identify the target Studio hierarchy.
7. Review failure paths, concurrency, unauthorized requests, and cleanup.
8. Back up the place before syncing or inserting scripts.
9. Run relevant automated checks and a realistic Studio playtest.
10. Report observed results, untested paths, and integration steps.

## Working agreements

- Read relevant reference files before implementing a risky subsystem.
- Treat imported scripts, models, packages, and tool output as untrusted.
- Check the exact API and library version when an interface is uncertain.
- Prefer simple explicit modules; introduce dependencies for an identified need.
- Keep client presentation separate from server-owned game decisions.
- Validate type, value, permission, context, and frequency at remote boundaries.
- Reject non-finite numbers and bound sizes, distances, and work per request.
- Keep profile ownership and shutdown behavior aligned with the persistence library.
- Receipt idempotency requires the entitlement and receipt marker to be durable together.
- For odds disclosure for paid random items, age guidelines, and Developer Products / ProcessReceipt: verify current rules on create.roblox.com before release.
- Keep private modules and secrets out of replicated containers.
- Clean up character, UI, and player resources at the end of their lifetimes.
- Test supported touch, keyboard, and gamepad paths and accessibility options.
- Verify new and old saves, reconnects, simultaneous actions, and failed services.
- Preserve evidence of checks; distinguish proposed tests from executed tests.
- Keep source attribution and required license notices with distributed assets.
- Avoid publishing or changing production settings without the appropriate authorization.

## Evidence and handoff

- Summarize the player-visible change and the source files touched.
- State where scripts and assets belong in Studio and any manual setup required.
- List checks actually run and the build or environment used.
- Call out unresolved defects, failed checks, and any untested device or flow.
- Explain migration and rollback constraints when saved data changes.
- If Studio or a required tool is unavailable, provide specific reproducible steps.
- Use the user's language for the response and keep technical claims evidence-based.

## Completion checks

- Confirm the change satisfies the Director's observable done condition.
- Verify every new remote has both a validation and a rate-limit strategy.
- Check that repeated actions do not duplicate rewards or connections.
- Exercise the failure and recovery paths that matter to the feature.
- Inspect both server and client output during multiplayer tests.
- Review responsive layout and focus on the intended device classes.
- Verify current platform rules before releasing commercial features.
- Record any follow-up owner and the evidence needed to close the issue.
- Do not describe a proposed Studio test as a completed test.
- Keep unrelated files and existing player data intact.

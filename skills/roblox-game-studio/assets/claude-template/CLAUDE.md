# Roblox project instructions

Document the game's core loop, supported devices, acceptance criteria, project structure and source-of-truth boundaries here. Keep this file specific to the project.

- Write and review local Luau scripts before Studio insertion; back up the place and scripts before syncing.
- The server owns purchases, rewards, inventory and damage. Validate and rate-limit all client-to-server remotes.
- Use session-locked profiles, safe failed-load handling and shutdown saves; test migrations and duplicate receipts.
- Use strict typing where practical. Run the project's format, lint, type and test commands, then playtest the changed feature with appropriate clients.
- Record asset sources, licenses and attribution; verify current Roblox policies before release. Never commit secrets.

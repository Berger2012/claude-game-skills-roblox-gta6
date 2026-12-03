# Setup and tooling

## Decide what owns each asset
- Use Studio for visual editing and a local source tree for scripts.
- Define the Rojo mapping before synchronizing; avoid two owners for one instance.
- Back up the place before connecting or applying a mapping.
- Keep raw art, licenses, and attribution in version control where practical.
- Export Studio-authored models deliberately and record which place is authoritative.
- A fully managed build is useful only when the team can reproduce its inputs.

## Project shape
A typical project maps `src/server` to ServerScriptService, `src/client` to
StarterPlayerScripts, and `src/shared` to ReplicatedStorage. Server-only packages
and configuration must stay outside replicated containers. Inspect the project's
actual `default.project.json`; names here are illustrative.

## Toolchain
- Pin tool versions with a project tool manager such as Rokit.
- Install dependencies with Wally and commit the lockfile.
- Map package output into the correct server or shared realm with Rojo.
- Generate a sourcemap for the Luau language server when the project tree changes.
- Run StyLua, Selene, and type analysis using the project's pinned configuration.
- Avoid claiming a formatter or linter verifies game behavior.
- Check tool documentation for installation, flags, and compatibility.

```sh
rojo sourcemap default.project.json -o sourcemap.json
rojo build default.project.json -o build.rbxl
```

Build output is an artifact, not proof that the published place works. Inspect the
mapping and test the resulting place in Studio. Keep generated files out of source
control when the project can reliably regenerate them.

## Startup probe
Place this in a server script to verify the mapped service and a shared folder:

```luau
--!strict
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local shared = ReplicatedStorage:WaitForChild("Shared", 10)
if not shared then
    error("Shared folder missing: inspect the Rojo mapping")
end
print("Shared available", shared:GetFullName())
```

A timeout exposes a broken mapping instead of leaving initialization waiting forever.
A successful lookup does not prove that modules inside the folder are correct.

## Team workflow
1. Agree on script and place ownership before editing.
2. Install pinned tools and dependencies on a clean checkout.
3. Review the project tree and backup the target place.
4. Start synchronization using the team's documented commands.
5. Review the diff, run checks, then test in Studio.
6. Save a recoverable place and document the build and release steps.

## Common mistakes and repairs
- **Missing package:** install dependencies and check the Rojo package mapping.
- **Duplicated scripts:** remove the competing Studio copy after taking a backup.
- **Secrets in shared modules:** move them to server-only storage and rotate secrets.
- **Outdated editor types:** regenerate the sourcemap and refresh the language server.
- **Different local tool versions:** pin versions and reinstall from the project manifest.
- **Untracked place edits:** export or document their authoritative location.
- **Blind sync:** inspect destructive mapping changes against a backup first.


## Questions for the project review
- Which exact mapping owns each service?
- Can a clean checkout build the same place?
- Where are assets and their licenses recorded?
- Who owns Studio-authored changes?
- Is a backup available before synchronizing?
- Are lockfiles and tool versions committed?
- Does the team know how to restore a place?
- Are server packages absent from replicated containers?
## Practical checks
- Verify Rojo build output before opening it in Studio.
- Keep the sync server bound to a trusted local interface.
- Do not run two sync systems over the same instance tree.
- Review changes to the project mapping like code.
- Store tool configuration at the project root.
- Document the command for installing pinned tools.
- Run formatting in check mode in CI.
- Run static analysis using the same configuration in CI.
- Regenerate the sourcemap after changing the mapping.
- Check package lockfile changes in reviews.
- Separate test fixtures from shipping assets.
- Record a repeatable publish and rollback procedure.
- Check that a fresh clone has all required configuration.
- Do not commit API keys, cookies or access tokens.
- Protect the published place with an independent backup.
- Give each asset a stable owner and source record.
- Confirm that the generated build opens without missing dependencies.
- Test the Studio plugin and CLI versions together.
- Document how artists export and restore assets.
- Inspect the final place after every mapping change.
- Use a separate test experience for experimental scripts.
- Use official tool documentation when upgrading versions.
- Preserve the lockfile when reproducing a build.
- Confirm no private server package is mapped into ReplicatedStorage.
- Check the output for startup errors in both contexts.

## Review before integration
- Confirm the example's script context, object names, and dependencies in your project.
- Review the assumptions at the client/server boundary and identify the state owner.
- Check the failure path, cleanup path, and behavior after a player leaves.
- Test the smallest useful scenario, then test it with more than one client.
- Record what was actually verified and retain a reproducible failure case.

## Checklist
- [ ] Responsibilities and assumptions are documented.
- [ ] Server-owned state remains authoritative.
- [ ] Runtime inputs and failure cases are handled.
- [ ] Lifecycle cleanup and cancellation are covered.
- [ ] Relevant automated checks and Studio playtests are recorded.

# Libraries and dependency decisions

## Choose the smallest useful dependency
- Start with Roblox services and explicit modules when they satisfy the need.
- Add a library for a concrete problem, not merely for a fashionable stack.
- Evaluate maintenance, license, security, API stability, and team familiarity.
- Inspect source and transitive dependencies before installing.
- Check release dates and repository status at selection time.
- Pin reviewed versions and commit the relevant dependency lock information.
- Record origin, license, version, and update procedure in the project.
- Keep server-only packages out of replicated client containers.
- Plan a removal or upgrade path before a library owns critical state.
- Test a package against the project's actual Roblox and Luau setup.
- Do not assume a package is safe because it is popular.
- Avoid copying deprecated examples without checking their current documentation.

## Common categories
| Need | Starting point | Decision |
| --- | --- | --- |
| Replication | RemoteEvent | Validate, authorize, and limit on the server. |
| Profile sessions | ProfileStore or equivalent | Verify locking, release, save, and recovery semantics. |
| Cleanup | Trove or Janitor | Choose one owner for each resource. |
| Async composition | Promise library | Ensure cancellation and error handling fit the project. |
| Local events | BindableEvent or signal package | Define ownership and disconnection behavior. |
| UI | Native instances, Fusion, or React Lua | Match complexity and team experience. |
| Testing | TestEZ or Jest Lua | Confirm runner support and CI integration. |
| Tooling | Rojo, Wally, StyLua, Selene | Pin compatible versions and configure mappings. |

Package status, names, versions, and APIs change; check upstream before adopting.
A package does not replace server validation or an explicit persistence design.
Do not treat examples from a different major version as working installation steps.

## Example: dependency-free cleanup
This ModuleScript owns connections created by its caller.
```luau
--!strict
local function makeCleanup()
    local connections: {RBXScriptConnection} = {}
    local function add(connection: RBXScriptConnection)
        table.insert(connections, connection)
    end
    local function clean()
        for _, connection in connections do
            connection:Disconnect()
        end
        table.clear(connections)
    end
    return add, clean
end
return makeCleanup
```
Call `clean` when the screen, character, or feature lifetime ends.
This small example does not manage instances, promises, or nested scopes.
Adopt a tested cleanup library if the real lifetime model needs those features.

## Evaluation procedure
1. Write down the required behavior and its failure cases.
2. Compare native APIs against a small set of maintained candidates.
3. Inspect the license and any redistribution obligations.
4. Read the API and migration notes for the exact release.
5. Check security exposure and whether code runs on client or server.
6. Prototype the smallest end-to-end usage in an isolated place.
7. Test errors, cancellation, shutdown, and cleanup where applicable.
8. Pin the version, document its owner, and add an upgrade test.
9. Reassess the dependency when its requirements or maintenance change.

## Persistence packages
- Confirm one active session owns each profile before allowing mutations.
- On failed load, block writes; do not overwrite a real profile with defaults.
- Understand how session loss is signaled and stop granting immediately.
- Confirm save acknowledgments, retries, release, and shutdown behavior.
- Test migration from real representative old schemas in an isolated store.
- A receipt marker and entitlement must be durable together to avoid duplication.
- Never assume a library automatically implements game-specific idempotency.

## Common mistakes and fixes
- Installing latest on every build: pin and review upgrades.
- Replicating server secrets: keep private modules server-side.
- Two cleanup systems own the same instance: designate one lifetime owner.
- Assuming a library guarantees security: validate remote inputs yourself.
- Migrating data by copying a snippet: design an atomic, tested migration.
- Depending on an undocumented method: verify the exact version's API.
- Adding a framework for one signal: use a small native or focused solution.
- Treating an archived package as automatically broken: inspect maintenance and risk.

## Additional checks
- Review transitive packages as well as direct dependencies.
- Prefer an explicit changelog and reproducible installation process.
- Check whether the package requires privileged or external network access.
- Restrict dependency update permissions to the intended maintainers.
- Test a version upgrade against representative saves before deploying.
- Keep a rollback plan for incompatible package or schema changes.
- Review initialization order and cycles between module dependencies.
- Avoid leaking package-specific types across every public interface.
- A wrapper can isolate an external API but must preserve its failure semantics.
- Do not silently replace a failed profile library with unprotected writes.
- Check package provenance against the official project before installation.
- Remove unused dependencies and their associated attack surface.

## Checklist
- [ ] Define the relevant player action and its expected result.
- [ ] Verify server authority and validate untrusted input where applicable.
- [ ] Exercise failure, retries, and lifecycle cleanup.
- [ ] Test the actual supported devices and multiplayer context.
- [ ] Record evidence, remaining risks, and ownership of follow-up.

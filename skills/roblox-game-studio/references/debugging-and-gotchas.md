# Debugging and gotchas

## Reproduce and narrow
Write down the build, role (server or client), device, exact steps, expected result,
and observed result. Reproduce with the smallest scenario, then inspect the first
error and stack trace in Studio Output. Filter server and client output separately.
Use breakpoints, watches, and the call stack to inspect the state before failure.

## Structured, bounded diagnostics
```luau
--!strict
local function requireChild(parent: Instance, name: string): Instance
    local child = parent:WaitForChild(name, 10)
    if not child then
        error(`Missing {name} under {parent:GetFullName()}`, 2)
    end
    return child
end

return requireChild
```
Use a timeout only where failure is actionable. A missing child can indicate a
mapping problem, replication timing, or streaming rather than an incorrect name.
Avoid logging user-provided payloads, secrets, or identifying player information.

## Common symptoms
- **Attempt to index nil:** inspect the first nil and its lifecycle, not only the line.
- **Invalid member:** verify class and name; narrow with `IsA` before use.
- **Infinite yield warning:** check expected parent, startup order, and replication.
- **Works in solo but not multiplayer:** compare client and server authority and timing.
- **State resets on rejoin:** inspect load/save failures and session ownership.
- **Lag grows over time:** inspect retained connections, player maps, and instances.
- **Changes disappear:** check Rojo ownership, the active place, and saved version.
- **UI is stale:** connect to updates and request or read an initial snapshot.

## Lifecycle traps
Connect PlayerAdded before processing existing players, with an idempotent handler.
CharacterAdded can fire repeatedly; clean up listeners from the previous character.
A player may leave during a yielding load or remote handler. Recheck session and
ancestry after the yield. A streamed object can disappear and return on a client.
ModuleScripts execute once per environment on first require, so server and client
have separate module state; circular dependencies can stall initialization.

## Tooling traps
- Rojo mappings can replace or remove expected instances; back up before sync.
- A Wally package in a shared location is visible to clients.
- Regenerate language-server sourcemaps after tree changes.
- A place file and a published place can be different versions.
- Enabling Studio API access can touch a real DataStore; isolate test data.
- A `pcall` catches errors but does not make an operation successful.
- A delay is not proof that another system has initialized.

## Investigation loop
1. Preserve a minimal reproduction and the first relevant error.
2. Check recent changes and whether the problem follows the server or client.
3. Inspect types, object ancestry, state, and lifecycle at the failing boundary.
4. Change one hypothesis at a time; compare before and after.
5. Add a focused regression check and rerun the original reproduction.
6. Record remaining uncertainty and remove noisy temporary instrumentation.

## Common mistakes and repairs
- **Suppressing errors with pcall:** report the failure and handle its outcome.
- **Adding arbitrary waits:** synchronize on events and handle timeout or cancellation.
- **Debugging only client output:** inspect the authoritative server as well.
- **Logging every frame:** sample or aggregate diagnostics and cap their lifetime.
- **Assuming replication order:** add explicit readiness and snapshot behavior.
- **Ignoring a second failure:** preserve the original trace and verify the full path.
- **Fixing without reproducing:** record a targeted regression scenario first.


## Questions for the project review
- Can the issue be reproduced from a clean start?
- Is the first error from the server or client?
- What changed in the most recent working build?
- Which assumption fails before the error?
- Did a yield allow the player or instance to leave?
- Is the active place the expected version?
- Does the fix pass the original reproduction?
- Were temporary logs and test hooks removed?
## Practical checks
- Check the earliest error, not only the last symptom.
- Confirm the output filter includes the relevant execution context.
- Use a breakpoint before adding large volumes of logging.
- Log operation names and bounded non-sensitive values.
- Check whether a callback is connected more than once.
- Check whether a character was replaced after a yield.
- Check whether a player left before an asynchronous load completed.
- Check whether a remote exists in the expected replicated folder.
- Check remote argument types at the server boundary.
- Check the server-side authorization result, not only the client UI.
- Check that a DataStore error was not mistaken for empty data.
- Check whether a session lock was lost before a save.
- Check for stale references when replicated objects are replaced.
- Check timeout paths for objects created after startup.
- Check Rojo ownership before syncing a Studio-built subtree.
- Check the project mapping and package install when require fails.
- Check dependencies and sourcemap before suppressing type errors.
- Check for event connections or tasks that outlive their owner.
- Check the network and device conditions used to reproduce.
- Reduce the reproduction to the smallest relevant feature.
- Compare with a known-good version or source diff.
- Change one variable at a time and record the result.
- Verify a proposed fix with both positive and negative cases.
- Keep a regression case for the original failure.
- Remove temporary diagnostic output once the issue is resolved.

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

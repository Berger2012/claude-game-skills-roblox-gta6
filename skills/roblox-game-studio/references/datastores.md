# DataStores and session ownership

## Persistence contract
DataStore calls are network operations that can fail or be throttled. Keep an
in-memory server-owned profile for each active player, and persist at controlled
intervals, on departure, and during shutdown. Never save defaults over a failed
load. Separate test and production stores and test with disposable data.

## Session locking
A player may join another server before the old one has saved. Use a maintained,
reviewed profile library with session ownership, or implement an atomic lease with
`UpdateAsync`, expiry, renewal, fencing, and ownership checks on every write.
If the lease is lost, stop mutations and prevent a stale server overwriting data.
A simple `GetAsync` followed by `SetAsync` is not a session lock. Check the chosen
library's current shutdown, retry, and migration behavior before integration.

## Atomic transform example
This illustrates an isolated counter, not a player profile or session lock.
`UpdateAsync` may rerun the callback; it must not yield or perform side effects.

```luau
--!strict
local DataStoreService = game:GetService("DataStoreService")
local store = DataStoreService:GetDataStore("ExampleCounter_v1")

local function increment(key: string): boolean
    local ok, result = pcall(function()
        return store:UpdateAsync(key, function(old: unknown)
            local count = if type(old) == "number" then old else 0
            return count + 1
        end)
    end)
    if not ok then
        warn("Counter update failed", result)
    end
    return ok
end

return increment
```
Do not grant an item or send an event inside the callback: retries could repeat it.
Retry failures with bounded backoff and jitter while respecting request budgets.

## Schema and lifecycle
- Stamp each profile with a version and validate stored values on load.
- Migrate old versions in ordered, deterministic steps; test each saved fixture.
- Refuse a newer unknown version instead of replacing it with defaults.
- Reconcile missing optional fields only after validating the surrounding shape.
- Save plain serializable data, not Instances or functions.
- Handle a player leaving while load is in flight; release a newly acquired session.
- Autosave gradually rather than issuing a burst for all players at once.
- BindToClose must await bounded save/release work; shutdown time is limited.
- Track load, save, lock-loss, and retry failures without exposing personal data.
- For purchases, persist an idempotency record with the grant in the same profile.

## Recovery and testing
Exercise failed loads, throttling, retries, rapid rejoin, two servers competing for
the same profile, stale owners, shutdown, and migration from each shipped version.
Verify that lock renewal and loss stop writes; rehearse recovery from a known good
version using Roblox's supported tooling and your own operational procedures.
Studio API access affects real stores if configured; isolate test environments.

## Common mistakes and repairs
- **Defaults after a failed read:** deny progression and retry or ask for rejoin.
- **Read-modify-write with SetAsync:** use an atomic transform and session ownership.
- **Side effects inside UpdateAsync:** return data only; commit effects elsewhere.
- **Only PlayerRemoving saves:** add autosave and bounded BindToClose handling.
- **Stale server writes after lock loss:** fence every write and end the session.
- **Migration overwrites a future schema:** reject unknown newer versions.
- **Retry storm:** use capped backoff, jitter, and observable failure states.


## Questions for the project review
- Can two servers acquire the same session?
- Does every save check the current owner?
- What happens when lease renewal fails?
- Can an old server overwrite a newer profile?
- Are migrations tested against old fixtures?
- Is a newer schema rejected safely?
- Do shutdown callbacks wait for bounded work?
- Are test stores separate from production?
## Practical checks
- Use separate test and production stores or experiences.
- Key profiles by stable player identifier rather than display name.
- Keep a schema version with each stored record.
- Test every migration against representative old records.
- Refuse records from a newer schema version.
- Do not treat a failed load as a new player.
- Do not save defaults over a failed or invalid load.
- Do not expose a writable profile object to arbitrary modules.
- Ensure active session ownership before each mutation.
- Stop accepting economy operations immediately on lock loss.
- Use fencing so an expired owner cannot commit a stale write.
- A local in-memory mutex does not protect against another server.
- Keep `UpdateAsync` transforms free of yields and external effects.
- Do not send analytics or grant items inside a retried transform.
- Limit retries and distinguish a failed operation from cancellation.
- Spread autosaves to avoid synchronized spikes.
- Measure request budgets, throttling and failed saves.
- Check the return outcome of the library release operation.
- Wait for shutdown work instead of launching a detached task.
- Assume crashes can bypass shutdown hooks.
- Consider restore procedures and DataStore version history.
- Test a rapid leave and rejoin while saving is still in progress.
- Store receipt processing state durably with the associated grant.
- Define recovery for any operation spanning more than one key.
- Review current platform limits and library documentation before release.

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

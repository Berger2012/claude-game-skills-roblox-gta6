# Testing

## Test layers
Use pure unit tests for calculations and validation. Use integration tests for
service boundaries, remotes, and persistence adapters. Use Studio multi-client
playtests for replication, input, physics, and lifecycle. Automated checks cannot
replace a human test of usability and feel on the target device.

## Example: rule test
Assume `WalletRules` is the pure module described in architecture.md. This minimal
script can run in a server test environment with the module as a sibling.

```luau
--!strict
local rules = require(script.Parent.WalletRules)

local wallet = { coins = 10 }
assert(rules.trySpend(wallet, 4))
assert(wallet.coins == 6)
assert(not rules.trySpend(wallet, 7))
assert(wallet.coins == 6)
assert(not rules.trySpend(wallet, 0 / 0))
assert(wallet.coins == 6)
print("Wallet rules passed")
```
A project may use TestEZ or another pinned runner; document how to execute it and
ensure test failures fail the build. Include negative tests and observable outcomes.

## Remote test matrix
- Valid input from an eligible player updates server state exactly once.
- Wrong type, missing field, oversized payload, NaN, infinity, and invalid ID fail.
- Insufficient balance, distance, cooldown, and unauthorized ownership fail.
- Rapid repeated requests are bounded and cleanup occurs on departure.
- A client cannot alter another player's state or supply the authoritative price.
- Rejoin, delayed replication, and a player leaving mid-request are handled.

## Persistence test matrix
- New profile and each prior schema version load correctly.
- Failed load does not create a writable default profile.
- Retry and throttling behavior remain bounded and visible.
- Concurrent servers cannot both write the same player session.
- Lock loss stops writes; shutdown attempts bounded save and release.
- Repeated receipt processing does not grant the same purchase twice.
Use isolated stores and disposable accounts; never point destructive tests at live data.

## Playtest record
Capture build, device, player count, exact steps, expected and actual behavior,
logs, frequency, and a screenshot or recording when useful. Test first-time flow,
respawn, controller and touch input, slow network, and a sustained session. Record
what was actually run and what remains unverified; make bugs reproducible.

## QA controls
Keep any debug remote out of production builds where possible. If retained for a
private test environment, enforce server-side environment and authorization gates,
validate and rate-limit it, and verify denial from an ordinary client. Never depend
on a hidden UI or a client-side flag as access control.

## Common mistakes and repairs
- **Only happy-path tests:** add boundary, abuse, and failure cases.
- **Mocks pass but game fails:** cover integration in a real Studio session.
- **Only one client:** exercise two clients and server authority.
- **Tests touch live data:** configure an isolated test store.
- **Unrepeatable bug reports:** record environment and exact steps.
- **QA access controlled by UI:** enforce server authorization and remove at release.
- **Passing lint called a playtest:** report static checks and runtime evidence separately.


## Questions for the project review
- Does each test assert an observable outcome?
- Are boundary and invalid inputs included?
- Does the runner fail on a failed assertion?
- Are server and client both exercised?
- Are persistence tests isolated from live data?
- Is a rapid rejoin scenario covered?
- Was the actual device and build recorded?
- Are QA controls denied in production?
## Practical checks
- Name tests for behavior and expected outcome.
- Include a regression test when fixing a reproducible defect.
- Keep pure rule tests independent of engine timing.
- Use a fake persistence adapter to exercise failure deterministically.
- Keep integration stores separate from live data.
- Test load failure without writing default values.
- Test two simultaneous attempts to acquire the same profile.
- Verify that stale session owners cannot save.
- Test an action before its data session is ready.
- Test a player leaving while a yielding operation is pending.
- Test repeated character respawns for duplicate listeners.
- Test concurrent purchases near the balance boundary.
- Send arbitrary remote arguments without the normal UI.
- Test size limits for strings and nested collections.
- Test numeric edge cases including NaN and infinity.
- Verify cooldown behavior at the boundary.
- Test with two or more clients and inspect the server.
- Test snapshots for late joiners.
- Test visual prediction and rejection recovery.
- Verify UI at small screens and with gamepad focus.
- Run a representative long-session memory test.
- Capture a profiler baseline for performance-sensitive features.
- Gate QA-only commands behind server-side access controls.
- Remove or disable QA facilities before production release.
- Document unresolved failures and the affected build.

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

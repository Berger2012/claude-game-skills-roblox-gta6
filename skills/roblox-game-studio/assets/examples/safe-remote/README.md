# Safe remote example

Adapted from roblox-dev (MIT); see the bundled license. Put `SafeRemote` and `Validators` together in a replicated shared folder and register each remote once from a server script. Set a positive per-second rate and burst for every registration. Choose validators appropriate to each argument; the example's `isString` alone has no size limit. A valid payload is not authorization: handlers must independently check permissions, proximity, state, server-side prices and resource availability before mutation.

`SafeRemote.spec.luau` is a TestEZ spec for validator behavior. Run it in a Roblox TestEZ test environment with the modules accessible as siblings; configure the runner and exclude specs from production builds. Add integration tests for rate limits, concurrency and game-specific checks. This example does not validate arbitrary nested tables or implement an aggregate request budget.

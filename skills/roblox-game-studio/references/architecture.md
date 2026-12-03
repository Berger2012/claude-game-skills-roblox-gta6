# Architecture

## Authority and boundaries
The server owns currency, inventory, rewards, combat outcomes, and persistence.
Clients own input, local presentation, and prediction. ReplicatedStorage contains
shared contracts and public assets; it is readable by clients and is not secret.
ServerScriptService and ServerStorage hold authoritative implementation and data.

## Separate responsibilities
- Bootstrap scripts assemble systems and manage lifecycle.
- Services own game rules and authoritative state on the server.
- Controllers render state and translate input into requests on the client.
- Shared modules contain pure calculations, public types, and constants.
- Adapters isolate engine services and external dependencies for tests.
- One system owns each piece of mutable state; others request changes through it.
- Keep dependencies directional and avoid circular `require` chains.

## Example: pure rule and injected storage
```luau
--!strict
export type Wallet = { coins: number }

local WalletRules = {}

function WalletRules.trySpend(wallet: Wallet, price: number): boolean
    if price ~= price or price < 0 or price == math.huge then
        return false
    end
    if price % 1 ~= 0 or wallet.coins < price then
        return false
    end
    wallet.coins -= price
    return true
end

return WalletRules
```
The caller supplies a server-owned wallet and a server-owned price. This function
must not yield between checking and mutation; serialize larger transactions that do.
The client can display a price but must not set the price used here.

## Lifecycle
1. Construct dependencies without relying on side effects in `require`.
2. Connect listeners once, then start services in a documented order.
3. Handle players already present after connecting PlayerAdded.
4. Guard against duplicate initialization when startup and join overlap.
5. Release connections, pending tasks, and references on player removal.
6. Stop mutation after a persistence session ends.
7. Finish bounded shutdown work in BindToClose.

## Feature design
Write a short contract: input, server validation, owned state, output, failure
behavior, cleanup, and test evidence. Make the smallest playable vertical slice,
then split modules along real responsibilities rather than one module per line.
Document intentional coupling and decide where network and persistence failures
are surfaced to the player.

## Common mistakes and repairs
- **Client calculates the reward:** compute it from server-owned rules and state.
- **Shared module hides a secret:** move it to a server-only module.
- **Require cycles:** extract a shared contract or inject the dependency at startup.
- **Hidden module side effects:** expose explicit start and stop methods.
- **Two writers modify the same balance:** route changes through a single owner.
- **Unbounded listeners after respawn:** retain and disconnect character connections.
- **A huge generic framework:** extract only boundaries supported by real use cases.


## Questions for the project review
- Which service is the single writer for this state?
- Which values can the client observe?
- What happens if startup fails halfway through?
- Can the domain logic be tested without Studio?
- Which operation is allowed to yield?
- Who disconnects every listener?
- What happens when the profile session ends?
- How are dependencies initialized without cycles?
## Practical checks
- Assign one service to own each piece of mutable state.
- Avoid two services independently changing the same balance.
- Expose operations instead of exposing a mutable data table.
- Pass immutable identifiers across boundaries when possible.
- Keep client presentation replaceable without changing server rules.
- Document which operations may yield.
- Avoid holding a partially updated state across a yield.
- Define what happens when initialization fails.
- Define when a player becomes eligible to perform actions.
- Publish a clear loading state while data is unavailable.
- Treat cancellation as a normal lifecycle event.
- Use one cleanup owner per player session.
- Ensure character cleanup is separate from player cleanup.
- Make repeated initialization harmless or explicitly reject it.
- Use server-side catalogs for item definitions and prices.
- Replicate only the fields needed by each audience.
- Keep networking transport separate from domain rules.
- Give a service one well-defined responsibility.
- Prevent unbounded queues between services.
- Do not place credentials in shared modules.
- Document the transaction boundary for each mutation.
- Use tests to enforce public service contracts.
- Plan recovery for partial cross-service failures.
- Avoid requiring modules solely for hidden side effects.
- Review dependency cycles when splitting a feature.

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

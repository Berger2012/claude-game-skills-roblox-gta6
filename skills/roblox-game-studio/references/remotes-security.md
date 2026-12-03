# Remote security

## Trust boundary
Every client can call accessible remotes with arbitrary arguments and frequency.
The server receives the actual sender as the first OnServerEvent argument. Never
accept a claimed player identity, balance, price, damage, or reward as authority.
Validate type, size, range, context, permissions, distance, and current state.
Limit request frequency independently for each player and action.

## Example: request a server-priced item
Create `BuyItem` as a RemoteEvent under ReplicatedStorage.Remotes on the server.
The example performs an in-memory transaction; integrate a locked profile before
using it for real inventory and persistence.

```luau
--!strict
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local folder = ReplicatedStorage:WaitForChild("Remotes")
local remote = folder:WaitForChild("BuyItem") :: RemoteEvent
local prices: { [string]: number } = { potion = 20 }
local balances: { [Player]: number } = {}
local lastRequest: { [Player]: number } = {}

remote.OnServerEvent:Connect(function(player: Player, itemId: unknown)
    local now = os.clock()
    if now - (lastRequest[player] or -math.huge) < 0.25 then
        return
    end
    lastRequest[player] = now
    if type(itemId) ~= "string" or #itemId > 32 then
        return
    end
    local price = prices[itemId]
    local balance = balances[player]
    if not price or not balance or balance < price then
        return
    end
    -- Also verify inventory capacity and entitlement before committing.
    balances[player] = balance - price
    -- Grant the item in the same non-yielding server transaction.
end)

Players.PlayerRemoving:Connect(function(player)
    balances[player] = nil
    lastRequest[player] = nil
end)
```
The commented grant must be implemented atomically with the debit before shipping.
A cooldown is illustrative; tune a token bucket for bursty actions.

## Validation sequence
1. Apply a cheap rate limit before expensive work.
2. Reject unexpected types, oversized strings and tables, NaN and infinity.
3. Resolve identifiers against a server-owned allowlist.
4. Check alive state, ownership, cooldown, proximity, and line of sight as needed.
5. Recheck mutable conditions after yielding; do not trust a stale snapshot.
6. Commit the operation once, without an intervening yield where possible.
7. Return only information the recipient may see; aggregate rejection metrics.

## Common mistakes and repairs
- **Client sends price or damage:** look up the value from server rules.
- **Valid type but invalid value:** enforce bounds and finite integers.
- **Only a client cooldown:** enforce a separate server rate limit.
- **Accepting any Instance:** verify ancestry, class, ownership, and proximity.
- **Deep arbitrary tables:** constrain schema, depth, length, and allowed keys.
- **Trusting a GUI button as authorization:** validate the request on the server.
- **Logging every rejected request:** sample or aggregate to prevent log flooding.


## Questions for the project review
- Can the caller affect another player?
- What is the maximum payload size?
- Is the action legal at the current location?
- Does the server own the price and reward?
- Can repeated calls race the transaction?
- Are limiter entries removed on departure?
- Can logs be flooded by rejected requests?
- Does every failure leave state unchanged?
## Practical checks
- Limit both total request size and nested collection counts.
- Do not iterate a client-supplied table without a size bound.
- Validate the action against the current game phase.
- Validate that the requested item exists in the server catalog.
- Recalculate the price and reward on the server.
- Check ownership before equipping or consuming an item.
- Use server-observed position for interaction checks.
- Allow a carefully chosen tolerance for normal latency.
- Verify target ancestry and class before accessing it.
- Do not trust client-side hit detection as final damage authority.
- Use a per-action budget for expensive requests.
- Ensure rejected traffic cannot grow a log or queue without bound.
- Clean limiter state when the player leaves.
- Keep rate limits independent for unrelated actions where needed.
- Prevent duplicate transaction processing with durable identifiers.
- Check session availability before changing persistent state.
- Do not yield between checking a balance and deducting it.
- Consider contention if a request invokes multiple services.
- Return generic errors when details could disclose sensitive state.
- Test calls from a client without using the intended UI.
- Test spam, malformed arguments and stale object references.
- Do not treat a secret remote name as access control.
- Do not use a client-sent timestamp as proof of elapsed time.
- Avoid server-to-client synchronous calls for critical progress.
- Review every new remote as a public interface.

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

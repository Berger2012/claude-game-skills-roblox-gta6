# Networking

## Model the contract
Use RemoteEvent for asynchronous messages. A RemoteFunction yields while waiting
for a response; avoid server-to-client invocation for critical server work because
a client may fail to respond. Choose a direction and payload for each message.
The server remains authoritative even when the client predicts a local effect.

## State and events
- Replicate durable state using appropriate replicated instances or explicit snapshots.
- Use events for transient actions and notifications, not as the only source of truth.
- Send only the data and recipients needed; avoid broadcast for private state.
- Give client UI an initial snapshot as well as later changes.
- Register listeners before requesting that snapshot to avoid missing updates.
- Handle streaming: a referenced world instance may not be present on a client yet.
- Account for latency, disconnects, respawn, and out-of-order application work.
- Include a revision or request ID when the application must reject stale responses.

## Example: display a replicated attribute
The server sets this attribute on the player's instance after authoritative updates.
The client reads current state before listening for future changes.

```luau
--!strict
local Players = game:GetService("Players")
local player = Players.LocalPlayer

local function renderCoins(): ()
    local value = player:GetAttribute("Coins")
    if type(value) == "number" then
        print("Coins:", value) -- Replace with a UI update.
    else
        print("Coins loading")
    end
end

player:GetAttributeChangedSignal("Coins"):Connect(renderCoins)
renderCoins()
```
A client-side attribute change does not authorize a purchase. Keep the actual
balance on the server and treat this attribute only as a public display copy.

## Latency and physics
Predict reversible cosmetic feedback locally and reconcile with the server result.
Do not treat client-owned physics as proof of a hit or a legitimate movement.
Validate interactions with server observations and tolerances appropriate to the
game. Investigate network ownership for moving assemblies and test at latency.
Roblox replication and streaming reduce manual work but do not validate intent.

## Multi-client test
1. Start a local server with at least two clients.
2. Make one client request an action and inspect the server result.
3. Verify other clients see only intended public state.
4. Simulate latency and packet conditions with Studio's available test controls.
5. Rejoin, respawn, and stream distant objects in and out.
6. Check a denied request cannot change server state.

## Common mistakes and repairs
- **Fire before a listener exists:** provide a snapshot or explicit ready handshake.
- **Broadcast private inventory:** use a targeted message or private presentation.
- **Trust a client physics position:** validate against server state and plausible motion.
- **Wait indefinitely for client response:** use an asynchronous, bounded protocol.
- **Send full state every frame:** send changes or a bounded periodic snapshot.
- **Assume a streamed instance exists:** resolve it when available and handle removal.
- **Treat prediction as confirmation:** correct or roll back after server rejection.


## Questions for the project review
- How does a late joiner obtain current state?
- What if an instance is not streamed yet?
- Who is allowed to receive this payload?
- Can a delayed reply overwrite newer UI state?
- Is the predicted effect reversible?
- What happens if a client disconnects mid-request?
- Can event volume be reduced without hurting play?
- Have two clients been tested with latency?
## Practical checks
- Use a separate identifier when multiple requests can overlap.
- Bound the number of outstanding requests per player.
- Handle a response arriving after a screen or character is gone.
- Do not assume the client remains connected until a response.
- Provide a timeout and retry policy for user-visible pending states.
- Make retries safe before automatically resending a request.
- Use sequence numbers if snapshots and updates may interleave.
- Ignore older state versions after applying a newer snapshot.
- Treat a transient event and a durable state change differently.
- Initialize late joiners from a server-owned snapshot.
- Send private results with `FireClient` to the intended player.
- Use `FireAllClients` only for data every client may see.
- Avoid publishing hidden inventory or server-only rules.
- Batch compatible updates when measurement shows excessive traffic.
- Do not batch so much that input becomes visibly delayed.
- Test behavior with delay, loss and player disconnects.
- Use server-side limits independently of client request throttling.
- Replicate confirmed state after the server changes it.
- Reconcile or undo client prediction on rejection.
- Avoid long-running work inside a remote callback.
- Check that the player and session still exist after yielding.
- Document the schema and allowed values for each message.
- Version the message contract when compatibility matters.
- Keep irreversible rewards behind a durable server transaction.
- Test concurrent requests against the same server state.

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

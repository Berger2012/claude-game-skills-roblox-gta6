# Tycoon and simulator economy

## Define the loop
- Describe earn, spend, upgrade, and return in one observable sequence.
- Define the action a new player can complete within the first session.
- Keep the first goal affordable without hiding its cost or effect.
- Track each source and sink of currency in a balance sheet.
- Decide whether progress is permanent, session-based, or reset by prestige.
- The server owns balances, upgrade levels, prices, and rewards.
- Clients request a named action; they never submit an authoritative price.
- Validate ownership, proximity, unlocks, cooldowns, and available balance.
- Reject NaN, infinity, negative, fractional, or excessive inputs when inappropriate.
- Apply deductions and rewards as one non-yielding server-side state transition.
- Handle duplicate requests and concurrent interactions explicitly.
- Persist only after the profile loads and is exclusively owned by this server.

## Model progression
- Start with a baseline earnings rate and an explicit target time to each purchase.
- Model upgrade costs and yields using bounded, tunable formulas.
- Calculate time to afford as remaining cost divided by effective earnings per second.
- Include travel, collection, downtime, and player skill in effective income.
- Compare cumulative cost with cumulative earnings, not a single next price.
- Check whether a late upgrade pays for itself before the next reset.
- Use caps or alternate sinks before numbers exceed safe or readable ranges.
- Simulate both active and casual play; state assumptions and sample size.
- Prestige should explain what resets, what remains, and what is gained.
- Avoid rewards that require purchases or social pressure to make progress.
- A human decides commercial prices and acceptable tradeoffs.

## Example: pure pricing function
Use this shared calculation only for display and server-owned calculations.
The server chooses the level from its own profile, never from the client.
```luau
--!strict
local function priceForLevel(level: number): number?
    if level ~= level or level == math.huge or level == -math.huge then
        return nil
    end
    if level < 0 or level > 50 or level % 1 ~= 0 then
        return nil
    end
    local price = math.floor(25 * (1.15 ^ level) + 0.5)
    return price
end
return priceForLevel
```
The constants are illustrative; derive them from a playtested economy model.
The function alone does not deduct currency, lock a profile, or save data.

## Purchase transaction
1. Receive an upgrade identifier and check its type and allowed length.
2. Rate-limit the request per player before expensive work.
3. Find the server-side definition and current profile session.
4. Check distance, ownership, prerequisites, level cap, and cooldown.
5. Compute the cost from server-owned state and verify sufficient balance.
6. Without yielding, subtract the cost and apply the upgrade together.
7. Notify the client of the resulting state, including failure where appropriate.
8. Persist through the session owner's normal save mechanism.
9. On session loss, stop changes and prevent a stale server from writing.
10. Test simultaneous requests, retry, disconnect, and server shutdown.

## Tycoon-specific concerns
- Assign a plot on the server and release it when its owner leaves.
- Resolve a touched purchase pad to the owning player and plot.
- Recheck distance and state; contact events may repeat or be spoofed indirectly.
- Use an explicit purchased flag before creating a permanent upgrade.
- Destroy or disable the pad only after the server transition succeeds.
- Restore already purchased structures from saved identifiers on join.
- Test two players touching the same pad and a respawn during purchase.

## Common mistakes and fixes
- Client sends the price: look it up from server-owned definitions.
- Multiple touches grant duplicates: guard the state transition before yielding.
- Idle earnings explode: cap elapsed time and calculate on trusted timestamps.
- Level growth overflows: cap the input and validate the resulting amount.
- Failed profile load starts a blank economy: block spending and saving.
- A boost pays for itself instantly forever: simulate its cumulative return.
- Prestige silently destroys purchased items: show and test the reset contract.
- Metrics dictate a price automatically: present evidence for human review.

## Additional checks
- Compare earnings for players who collect frequently and infrequently.
- Set a maximum offline accrual window and communicate it clearly.
- Track sources and sinks separately when analyzing inflation.
- Check whether a new upgrade makes older choices strictly pointless.
- Simulate the slowest reasonable path as well as an optimal path.
- Keep configuration versioned so balance changes can be traced.
- Explain rounded display values without rounding authoritative balances unexpectedly.
- Prevent a sold upgrade from being restored by stale saved state.
- Use a single transaction owner when multiple systems modify one balance.
- Check that respawning or switching plots cannot reset a purchase flag.
- Do not use client clocks as the authority for offline rewards.
- Test the maximum level and next-price display at the boundary.
- Reconcile analytics with server outcomes rather than button presses.
- Review whether a reward can be obtained repeatedly through reconnects.
- Record balance assumptions and revisit them after real playtests.
- Keep monetized boosts within the policy and design review process.

## Checklist
- [ ] Define the relevant player action and its expected result.
- [ ] Verify server authority and validate untrusted input where applicable.
- [ ] Exercise failure, retries, and lifecycle cleanup.
- [ ] Test the actual supported devices and multiplayer context.
- [ ] Record evidence, remaining risks, and ownership of follow-up.

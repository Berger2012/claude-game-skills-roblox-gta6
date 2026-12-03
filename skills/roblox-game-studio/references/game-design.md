# Game design and playtesting

## Start from a player promise
- Identify the intended audience, fantasy, and primary player action.
- Express the core loop as action, feedback, reward, and next goal.
- Specify why repeating the action remains interesting over time.
- Write a five-line brief with a measurable done condition.
- Separate assumptions from observations and mark unresolved risks.
- Define a short first-session goal visible without a tutorial wall.
- Prototype one satisfying interaction before adding many systems.
- Choose an explicit non-goal to protect the vertical slice.
- Build with temporary assets until the interaction is worth polishing.
- Include failure, recovery, and a reason to try again.
- Ensure social features remain understandable when playing alone.
- Respect the player's time; avoid friction inserted only to increase engagement.

## Level and learning design
- Introduce one mechanic in a safe, legible situation.
- Let the player practice before combining it with another demand.
- Twist the context, then test mastery with a fair consequence.
- Make the critical path reachable with abilities acquired in order.
- Use sightlines, lighting, and landmarks to suggest the next destination.
- Distinguish required route from optional rewarding branches.
- Check that one-way drops do not trap players without a recovery route.
- Alternate pressure with rest so difficult moments remain meaningful.
- Block out the map and test traversal before detailed decoration.
- Measure actual jumps and camera visibility using target avatar sizes.
- Provide checkpoints proportional to the cost of failure.
- Test navigation without leading a new player verbally.

## Example: simple checkpoint state
This server-only sketch stores an in-memory checkpoint identifier.
It is not a persistence implementation or a complete spawn system.
```luau
--!strict
local Players = game:GetService("Players")
local checkpointByUserId: {[number]: number} = {}
local function recordCheckpoint(player: Player, index: number)
    if index % 1 ~= 0 or index < 1 or index > 10 then
        return
    end
    local previous = checkpointByUserId[player.UserId] or 0
    if index == previous + 1 then
        checkpointByUserId[player.UserId] = index
    end
end
Players.PlayerRemoving:Connect(function(player)
    checkpointByUserId[player.UserId] = nil
end)
return recordCheckpoint
```
The caller must validate actual server-observed contact and game state.
It must also decide how checkpoint progress is restored after respawn.

## Run a useful playtest
1. State the question, target player, build, and success criteria.
2. Recruit participants who have not learned the solution from the team.
3. Explain controls only as the shipped game would explain them.
4. Observe where players hesitate, fail, quit, or invent an unintended strategy.
5. Record a timestamp and context instead of interpreting every action immediately.
6. Ask open questions after the task, then compare reports with observed behavior.
7. Separate usability problems from preference and technical defects.
8. Choose a small change, repeat the test, and compare the result.
9. Avoid claiming retention improvements without enough real longitudinal data.

## Scope and retention
- Estimate work for code, content, testing, accessibility, and release together.
- Cut breadth before the quality of the core interaction.
- Gate extra content on a playable, tested vertical slice.
- Offer new goals, mastery, or social play without manufactured urgency.
- Use aggregated, appropriate analytics and follow platform privacy requirements.
- Compare cohorts and account for small samples before interpreting a change.
- Protect a clear stopping point; not every session needs a long checklist.
- Prioritize bugs that prevent a player reaching the intended fun.

## Common mistakes and fixes
- A design begins with twenty mechanics: test one complete loop first.
- Players get lost: improve a sightline or landmark and retest.
- A required jump appears before it is taught: add safe practice.
- A tutorial relies on lengthy text: put the instruction near the action.
- A retention chart proves causation: compare cohorts and alternative explanations.
- A checkpoint trusts a client index: validate contact and order on the server.
- Scope ignores content and QA: estimate the whole feature lifecycle.
- Designer explanations mask confusion: observe the player unaided.

## Additional checks
- Write a specific hypothesis before adjusting a progression curve.
- Track where a player first understands the core objective.
- Make a failed attempt explain enough to support a better next attempt.
- Separate difficulty caused by mechanics from difficulty caused by unclear controls.
- Check that color, audio, and motion are not sole carriers of instructions.
- Let optional exploration reward curiosity without hiding required progress.
- Test the camera at the same time as the geometry it reveals.
- Keep the next objective visible or recoverable after an interruption.
- Review what a returning player remembers after a break.
- Time-box the prototype and capture decisions before adding production polish.
- Remove an activity if it adds time but no meaningful choice.
- Use observed behavior and qualitative feedback together.

## Checklist
- [ ] Define the relevant player action and its expected result.
- [ ] Verify server authority and validate untrusted input where applicable.
- [ ] Exercise failure, retries, and lifecycle cleanup.
- [ ] Test the actual supported devices and multiplayer context.
- [ ] Record evidence, remaining risks, and ownership of follow-up.

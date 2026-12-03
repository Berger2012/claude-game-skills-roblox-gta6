# Physics and characters

## Authority and simulation
- Separate visual prediction from server-approved damage and rewards.
- Network ownership affects who simulates an assembly; it is not proof of a hit.
- Treat position and velocity from client-owned physics as untrusted evidence.
- Validate hit distance, timing, state, and plausible movement on the server.
- Choose collision groups deliberately; test character, world, and projectile pairs.
- Use constraints and attachments for physical relationships.
- Anchor static scenery and avoid unnecessary moving assemblies.
- Prefer impulses for instant changes and forces or constraints for sustained motion.
- Apply forces at the correct assembly and account for mass.
- Avoid setting velocity every rendered frame to fake a force.
- Handle high-speed objects with swept queries to reduce tunneling.
- Do not rely on Touched as the sole authority for valuable rewards.
- Clamp client-supplied directions and reject non-finite numbers.
- Profile physics cost with representative player and object counts.

## Character lifecycle
- A Player can have many characters over a session.
- Subscribe to CharacterAdded and also handle an already-present character.
- Wait for required children with a bounded timeout where appropriate.
- Treat a missing Humanoid or root part as an ordinary failure path.
- Disconnect character-specific listeners on replacement or removal.
- Never retain an old Humanoid across respawns.
- Reapply character-specific effects after spawn and remove them on death.
- Test different avatar sizes, rigs, and network conditions.
- Animation feedback should not be the authority for a combat hit.
- Stop or replace tracks intentionally when state changes.

## Example: bounded server raycast
This server-side helper accepts already validated origins and directions.
It excludes the character and returns a hit, not permission to award damage.
```luau
--!strict
local Workspace = game:GetService("Workspace")
local MAX_DISTANCE = 80
local function cast(character: Model, origin: Vector3, direction: Vector3): RaycastResult?
    local magnitude = direction.Magnitude
    if magnitude ~= magnitude or magnitude == math.huge or magnitude < 0.001 then
        return nil
    end
    local params = RaycastParams.new()
    params.FilterType = Enum.RaycastFilterType.Exclude
    params.FilterDescendantsInstances = {character}
    params.IgnoreWater = true
    return Workspace:Raycast(origin, direction.Unit * math.min(magnitude, MAX_DISTANCE), params)
end
return cast
```
Before calling it, derive or bound origin against the server character position.
Check every vector component for finite values when the vector came from a remote.
Check target eligibility, cooldown, obstruction, and damage rules separately.

## Ownership and queries
1. Identify the assembly root and who currently simulates it.
2. For critical server-controlled objects, assess server ownership and latency cost.
3. Check `CanSetNetworkOwnership` before setting ownership where applicable.
4. Test ownership changes when players enter, leave, and respawn.
5. Define raycast exclusion lists rather than temporarily disabling collision.
6. Filter hits to the intended classes and verify the object's ancestry.
7. Repeat tests under latency; compare client visuals with server decisions.
8. Keep query distance and frequency bounded.

## Common mistakes and fixes
- Trusting a client hit target: recompute or validate the hit server-side.
- A fast projectile crosses a thin wall: sweep the segment between positions.
- A listener follows a dead character: disconnect it and bind the new character.
- An unbounded force launches a model: clamp force and account for assembly mass.
- An anchored part is expected to move physically: unanchor the intended assembly.
- A ray hits its owner: exclude the character in RaycastParams.
- A fake humanoid is rewarded: check player, target, distance, and game state.
- A visual animation implies a confirmed hit: wait for authoritative feedback.

## Additional checks
- Use collision filtering to reduce unnecessary contacts and queries.
- Keep cosmetic debris from changing authoritative collision outcomes.
- Check whether a welded assembly contains an unexpectedly anchored part.
- Test slopes, moving platforms, and narrow passages in the target rig.
- For a moving target, compare plausibility against server-observed history.
- Document acceptable latency and the fairness tradeoff for hit validation.
- A server ray should originate near the actual weapon or character.
- Do not accept an arbitrary client origin on the other side of a wall.
- Check that a destroyed target cannot receive a second reward.
- Prevent repeated contact events from stacking damage without a cooldown.
- Bound query volume as well as range for area effects.
- Release character-owned constraints and temporary effects at teardown.
- Do not assume client ownership remains fixed through a whole session.
- Test what happens when an assembly changes owner during an interaction.
- Separate collision behavior from whether a part can be queried.
- Use the smallest collision shape that preserves expected gameplay.
- Measure physics work with realistic density, not only an empty place.
- Log rejected hits in a bounded way to avoid creating a new performance problem.
- Ensure respawn restores controls and camera state after temporary effects.
- Treat test results under ideal latency as incomplete for online play.
- For ragdolls, restore intended constraints and collision settings on recovery.
- Avoid changing humanoid state from multiple independent competing scripts.

## Checklist
- [ ] Define the relevant player action and its expected result.
- [ ] Verify server authority and validate untrusted input where applicable.
- [ ] Exercise failure, retries, and lifecycle cleanup.
- [ ] Test the actual supported devices and multiplayer context.
- [ ] Record evidence, remaining risks, and ownership of follow-up.

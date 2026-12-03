# Performance

## Measure before changing code
Choose representative devices, scene, player count, graphics settings, and duration.
Record frame time and spikes, not only average FPS. At 60 FPS the frame budget is
about 16.7 ms; decide the actual target for the experience and hardware. Compare
server and client costs separately, and test sustained mobile performance.

## Profiling loop
1. Reproduce the slow scene and capture a baseline.
2. Use Studio's MicroProfiler and performance tools to locate the expensive work.
3. Distinguish script, physics, rendering, network, and memory pressure.
4. Change the dominant cost, then repeat under the same conditions.
5. Keep the change only if measurements and gameplay justify it.
6. Test a long session to reveal accumulating connections or instances.

## Bound periodic work
```luau
--!strict
local RunService = game:GetService("RunService")
local interval = 0.25
local elapsed = 0

local connection = RunService.Heartbeat:Connect(function(dt: number)
    elapsed += dt
    if elapsed < interval then
        return
    end
    elapsed = 0
    -- Refresh a non-critical display or schedule a bounded batch here.
end)

-- Call when the owning system is destroyed:
connection:Disconnect()
```
This example drops excess elapsed time; it is suitable for approximate refreshes,
not a deterministic simulation clock. Keep the connection until actual teardown.

## Reduce work
- Prefer events over polling when changes are naturally event-driven.
- Stagger independent expensive updates rather than running all in one frame.
- Cache stable lookups; invalidate the cache when the underlying object changes.
- Avoid repeated descendants scans and unbounded per-frame allocations.
- Reduce expensive transparent effects, shadows, geometry, and UI redraw work.
- Pool frequently created objects only if profiling supports it; cap and reset pools.
- Use spatial filtering and lower update frequency for distant, noncritical agents.
- Batch network updates and avoid replicating effects that can remain local.
- Review physics assemblies and network ownership before optimizing calculations.
- Use streaming where appropriate, and explicitly handle missing streamed instances.

## Memory and cleanup
Disconnect long-lived event connections when their owner ends. Remove per-player
maps on departure and cancel work that no longer has an owner. Destroy temporary
instances and clear references; measure memory across repeated join/leave cycles.
Pooling retains memory by design, so track peak pool size and set a ceiling.

## Common mistakes and repairs
- **Optimize by intuition:** capture a trace and address the measured bottleneck.
- **Average FPS hides spikes:** inspect frame-time distribution and worst scenes.
- **Every NPC scans every frame:** stagger checks and restrict candidates spatially.
- **Unbounded pooling:** cap the pool and destroy overflow.
- **Profiling only desktop Studio:** repeat on representative devices and live conditions.
- **Listener per respawn never removed:** disconnect the previous character's listeners.
- **One giant optimization pass:** measure each change separately for attribution.


## Questions for the project review
- Which device and scene produced the baseline?
- Is the cost on the server or client?
- Which frame-time spike dominates the capture?
- Is the bottleneck CPU, physics, network, or rendering?
- Are changes measured under the same conditions?
- Does a pool have a maximum size?
- Do instances and connections stabilize over time?
- Was a sustained mobile session measured?
## Practical checks
- Measure server heartbeat pressure under realistic player load.
- Measure client rendering separately from script time.
- Capture a baseline before changing render distance or effects.
- Look at frame-time spikes during respawn and loading.
- Test representative low-end mobile hardware.
- Use frame-driven callbacks only when a frame is truly required.
- Avoid creating a new connection during every frame.
- Disconnect listeners that retain obsolete characters.
- Check that repeated joins do not grow persistent tables.
- Bound every queue and pool and observe its high-water mark.
- Remove unused effects and expensive transparent overdraw.
- Simplify collisions where visual detail is unnecessary.
- Reduce repeated raycasts and filter candidates early.
- Avoid excessive unanchored assemblies in crowded areas.
- Measure the network effect of replicated moving objects.
- Keep UI updates event-driven when state changes infrequently.
- Use object pooling only after identifying allocation pressure.
- Reset pooled objects completely before reuse.
- Stagger periodic work to avoid synchronized spikes.
- Do not rely on average FPS alone.
- Use stable test routes and camera positions for comparisons.
- Inspect memory after repeated character replacement.
- Test long-running servers, not only fresh sessions.
- Make a single targeted change and compare profiler captures.
- Keep the readable implementation if a change does not measurably help.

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

# Roblox review checklist

## Review contract
- Work read-only unless the user explicitly requests implementation separately.
- Inspect the changed code, callers, trust boundaries, and relevant configuration.
- Identify the server, client, shared, and persistence execution contexts.
- Prioritize concrete defects over style preferences.
- Report only issues supported by code or clearly identified missing context.
- Give file and line, impact, failure scenario, and an actionable fix.
- Explain what was inspected, what was not run, and remaining uncertainty.
- Do not infer a production exploit solely from a hypothetical configuration.
- Escalate data loss, unauthorized grants, and irreversible failures first.
- Avoid claiming security or correctness is proven by a partial review.
- Group duplicate symptoms under their shared root cause.
- Report no findings explicitly when none are supported.

## Severity
| Level | Use for | Example |
| --- | --- | --- |
| Critical | Immediate widespread or irreversible harm | A client can grant arbitrary currency to any player. |
| High | Serious exploitable or data-loss risk | Concurrent sessions overwrite a player's saved progress. |
| Medium | Material failure with narrower conditions | Respawn leaves a stale listener applying effects twice. |
| Low | Limited impact or maintainability concern with a concrete consequence | An unbounded UI connection grows during repeated opens. |

Calibrate to impact, likelihood, and the evidence in the actual project.
State assumptions when access control or deployment context is not visible.
Do not inflate severity merely because a pattern appears in a checklist.

## Security review
- Enumerate every client-to-server remote, including QA and admin routes.
- Check argument types, finite numeric values, string lengths, and allowed IDs.
- Check per-player rate limiting and cleanup of limiter state.
- Verify permission, ownership, proximity, timing, and current game state.
- Trace server-owned price, damage, inventory, and reward calculations.
- Look for race conditions between validation, mutation, and yielding calls.
- Treat client-controlled physics and instances as untrusted evidence.
- Ensure sensitive server modules and secrets are not replicated.
- Check that test-only routes require server-side environment and authorization gates.
- Test replay, malformed values, rapid calls, and concurrent requests where feasible.

## Persistence and lifecycle
- Verify failed loads cannot be saved as defaults over existing data.
- Check session ownership, lock loss, concurrent servers, and release.
- Inspect retries, request budgets, shutdown handling, and error reporting.
- Review schema versions, migrations, and rollback compatibility.
- Trace receipt IDs and rewards through the same durable transaction.
- Check that repeated receipts do not duplicate rewards.
- Follow player, character, UI, task, and connection cleanup paths.
- Look for stale references after respawn or player removal.
- Assess expensive work by frequency and scale; profile before optimizing.
- Check strict types and nil handling at boundaries without assuming types validate remotes.

## Example: finite-value guard
A reviewer can use this as a reference when assessing server validation.
```luau
--!strict
local function validAmount(value: unknown): boolean
    if typeof(value) ~= "number" then
        return false
    end
    if value ~= value or value == math.huge or value == -math.huge then
        return false
    end
    return value % 1 == 0 and value >= 1 and value <= 100
end
return validAmount
```
A valid number still requires authorization and a server-owned business rule.
Rate limiting alone does not make an otherwise unsafe operation safe.

## Output format
1. Findings in Critical, High, Medium, Low order.
2. For each: severity, short title, file and line, scenario, impact, fix.
3. Note any conditions required for the issue to occur.
4. List material unanswered questions and assumptions.
5. Summarize actual checks and tests, including any that could not run.
6. If there are no supported findings, say so and describe residual risk.

## Common mistakes and fixes
- Client types are treated as validation: check actual values on the server.
- A finding cites only a line: trace a concrete route and consequence.
- A style issue is labeled critical: calibrate severity to real impact.
- The reviewer assumes a save succeeded: inspect the acknowledgment path.
- A suspected issue is presented as fact: state the missing context.
- A scan ignores callers: follow data from the entry point to the mutation.
- A clean review implies proof: list untested paths and limitations.
- Proposed fixes introduce a new race: check their ordering and durability.

## Additional checks
- Inspect whether each security decision depends on server-owned state.
- Check whether validation occurs before expensive work or side effects.
- Review failure paths as carefully as the successful path.
- Distinguish a missing test from a demonstrated implementation defect.
- Check that evidence points to the current version of each relevant file.
- Prefer a concise root-cause finding over multiple speculative duplicates.
- Identify the affected users and the preconditions for each scenario.
- Review that a proposed fix does not expose a new trust boundary.
- Flag a policy uncertainty as a verification task rather than a legal conclusion.

## Checklist
- [ ] Define the relevant player action and its expected result.
- [ ] Verify server authority and validate untrusted input where applicable.
- [ ] Exercise failure, retries, and lifecycle cleanup.
- [ ] Test the actual supported devices and multiplayer context.
- [ ] Record evidence, remaining risks, and ownership of follow-up.

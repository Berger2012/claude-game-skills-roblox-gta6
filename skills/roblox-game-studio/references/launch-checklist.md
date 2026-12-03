# Launch checklist

## Establish release evidence
- Identify the build, place, owner, release window, and decision maker.
- Define the player-facing scope and known limitations.
- Keep a candidate build and a recoverable previous version.
- Record test results with date, environment, and reproduction evidence.
- Assign an owner to every blocker and unresolved high-severity issue.
- Do not claim a test passed because code merely looks correct.
- Keep launch, rollback, and incident contacts available to the team.
- Separate a private test from a production release.
- Decide who can stop or roll back the release and on what evidence.
- Verify permissions and publishing access before the release window.
- Check that production configuration does not point to test resources.
- Preserve attribution and license records with the release artifacts.

## Gameplay and experience
- Complete the first-session path without developer assistance.
- Test core actions, failure, recovery, checkpoint, and respawn.
- Test joining, leaving, reconnecting, and two-player interactions.
- Test supported touch, keyboard, and controller paths.
- Check small screens, safe areas, text scaling, and focus navigation.
- Verify error, loading, empty, and offline-service states.
- Observe performance on representative low-end devices and busy servers.
- Check audio levels, motion options, and readable feedback.
- Confirm assets load and have the necessary rights and attribution.
- Check content, localization, and age classification against the actual build.

## Security and persistence
- Review every remote for type, range, context, authorization, and rate limits.
- Verify server authority over money, items, damage, and progression.
- Test malformed inputs, replayed requests, and simultaneous transactions.
- Check QA and admin capabilities are server-gated and unavailable to players.
- Load existing profiles without overwriting on failure.
- Exercise session ownership, lock loss, retries, save, and shutdown.
- Test schema migration using representative historical profiles.
- Test duplicate receipt delivery and durable entitlement handling.
- Verify that errors and alerts contain no secrets or personal data.
- Validate rollback compatibility with newly written save schemas.

## Example: release readiness assertion
This pure helper checks a small subset of locally recorded gates.
It does not publish a place or replace a human release decision.
```luau
--!strict
type Evidence = {
    multiplayer: boolean,
    persistence: boolean,
    securityReview: boolean,
    rollback: boolean,
}
local function ready(evidence: Evidence): boolean
    return evidence.multiplayer
        and evidence.persistence
        and evidence.securityReview
        and evidence.rollback
end
return ready
```
Each boolean must refer to recorded results, not an assumption.
Add project-specific gates and review outstanding severity separately.

## Policy and commerce
- Review product identifiers, prices, descriptions, and server grant mapping.
- Verify repeatable products with duplicate and failed receipt scenarios.
- Check pass ownership and entitlement recovery on rejoin.
- For odds disclosure for paid random items, age guidelines, and Developer Products / ProcessReceipt: verify current rules on create.roblox.com before release.
- Review privacy, regional availability, and applicable platform requirements.
- Confirm odds and the implemented random distribution match.
- Check commercial decisions with the responsible human owner.
- Verify rights clearance for real names, likenesses, and brands where needed.

## Rollout and monitoring
1. Run the release candidate through the agreed test matrix.
2. Record open issues and obtain the release decision from the owner.
3. Publish through the project's authorized process.
4. Smoke-test joining, the core loop, saving, and purchase recovery.
5. Monitor errors, latency, load failures, and relevant player feedback.
6. Compare signals to agreed thresholds, including missing telemetry.
7. Pause or roll back when a trigger is reached; preserve incident evidence.
8. Confirm the rollback does not corrupt newer player data.
9. Record the outcome and prioritize fixes after stabilization.

## Common mistakes and fixes
- Testing a different build: identify and verify the release candidate.
- Solo testing only: add server and multiple-client scenarios.
- Assuming saving works after one join: test failure, rejoin, and shutdown.
- Publishing with unknown critical issues: assign owners and block release.
- Rolling back code into an incompatible schema: rehearse data compatibility.
- Counting prompt success as purchase delivery: verify durable server grants.
- No owner watches launch: assign a monitoring and incident lead.
- Reporting proposed checks as passed: keep evidence and pending work distinct.

## Additional checks
- Confirm the incident owner can disable a broken feature without deleting data.
- Review the release notes against the actual candidate build.
- Check that test credentials and debug panels are absent from production.
- Capture baseline performance before the release for comparison.
- Check whether the previous build understands data written by the new build.
- Verify that the rollback operator can access the required version.

## Checklist
- [ ] Define the relevant player action and its expected result.
- [ ] Verify server authority and validate untrusted input where applicable.
- [ ] Exercise failure, retries, and lifecycle cleanup.
- [ ] Test the actual supported devices and multiplayer context.
- [ ] Record evidence, remaining risks, and ownership of follow-up.

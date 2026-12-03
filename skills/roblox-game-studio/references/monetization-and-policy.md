# Monetization and policy

## Product principles
- Make the value, price, and purchase outcome understandable before confirmation.
- Keep the core game enjoyable without a purchase.
- Do not use misleading scarcity, disguised costs, or coercive prompts.
- A human reviews prices, product descriptions, and commercial decisions.
- Separate permanent entitlements from repeatable consumable purchases.
- A Game Pass typically represents a persistent entitlement.
- A Developer Product is appropriate for a repeatable purchase.
- Check the current platform documentation for availability and behavior.
- For odds disclosure for paid random items, age guidelines, and Developer Products / ProcessReceipt: verify current rules on create.roblox.com before release.
- Verify regional and account restrictions before offering random paid items.
- Present applicable odds before purchase in the place players make the decision.
- Keep displayed odds consistent with the server's actual distribution.
- Review age and content classification and update it when content changes.

## Server-side entitlement design
- Prompt completion is not proof that a repeatable product was granted.
- Handle Developer Product receipts centrally on the server.
- Dispatch by the actual product identifier to a known grant operation.
- Unknown products and temporary failures must not be acknowledged as granted.
- Use the platform receipt's unique purchase identifier for deduplication.
- Record the receipt marker and entitlement in the same durable transaction.
- An in-memory set or a separate save after granting is not sufficient.
- Retry safely after crashes, timeouts, rejoin, and cross-server handoff.
- Return the granted decision only after durable confirmation.
- If a player or their locked profile is unavailable, return the retry decision.
- Keep receipt handling coordinated with the profile's session lock and saves.
- A callback may be retried; design every grant for repeated delivery.
- Test the chosen storage library's exact durability and transaction semantics.

## Example: receipt dispatch contract
This sketch intentionally delegates durability to a project-specific operation.
Implement that operation with a single durable atomic update or equivalent.
```luau
--!strict
local MarketplaceService = game:GetService("MarketplaceService")
local function grantDurably(_userId: number, _purchaseId: string, _productId: number): boolean
    -- Implement atomic receipt deduplication plus entitlement persistence.
    return false
end
MarketplaceService.ProcessReceipt = function(receiptInfo)
    local ok, granted = pcall(
        grantDurably,
        receiptInfo.PlayerId,
        receiptInfo.PurchaseId,
        receiptInfo.ProductId
    )
    if ok and granted then
        return Enum.ProductPurchaseDecision.PurchaseGranted
    end
    return Enum.ProductPurchaseDecision.NotProcessedYet
end
```
As shown, this safely grants nothing; it is not a deployable purchase system.
Only one central handler should coordinate all product identifiers.
Check current platform documentation and test in an appropriate test environment.

## Passes and presentation
- Query or cache ownership with a documented refresh and failure strategy.
- Handle request failures without treating them as proof of ownership.
- Grant pass benefits on the server and prevent duplicate initialization.
- Explain persistent and temporary benefits in plain language.
- Ensure a purchase dialog is not opened repeatedly by accidental activation.
- Test users who already own the pass and users whose query fails.
- Do not promise benefits the implementation cannot actually deliver.
- Review licensed assets and rights to names, likenesses, and brands.

## Random rewards
- Define a server-owned distribution with explicit, testable weights.
- Check that probabilities sum correctly, including conditional pools.
- Describe relevant conditions before the transaction is confirmed.
- Test edge cases such as empty pools and removed items.
- Make a purchased reward and its receipt durable as one transaction.
- Do not silently change a disclosed distribution during a purchase.
- Verify current rules on create.roblox.com before release.

## Common mistakes and fixes
- Granting from a client prompt callback: process receipts on the server.
- Saving a receipt marker after a separate reward: make both durable atomically.
- Returning granted on a failed save: return the retry decision.
- Retrying a grant without a purchase ID: persist and check the unique ID.
- Assuming a policy excerpt remains current: verify current rules before release.
- Hiding odds in an unrelated page: disclose them at the purchase decision.
- Treating a failed pass query as ownership: handle the error explicitly.
- Selling an unclear temporary boost: state duration, effect, and price.

## Additional checks
- Review how a player obtains support after a failed delivery.
- Use an auditable internal mapping from product identifiers to benefits.
- Never log payment details or unnecessary personal information.
- Test the recovery path if the player leaves during receipt processing.
- Define how a removed outstanding product receipts are still handled.
- Check that a server restart cannot erase an acknowledged entitlement.
- Use the same persisted purchase identifier for every retry.
- Review regional applicability and updated documentation for the actual experience.
- Offer truthful descriptions of probability and reward eligibility.

## Checklist
- [ ] Define the relevant player action and its expected result.
- [ ] Verify server authority and validate untrusted input where applicable.
- [ ] Exercise failure, retries, and lifecycle cleanup.
- [ ] Test the actual supported devices and multiplayer context.
- [ ] Record evidence, remaining risks, and ownership of follow-up.

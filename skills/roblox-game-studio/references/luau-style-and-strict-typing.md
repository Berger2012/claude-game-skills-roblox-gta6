# Luau style and strict typing

## Core rules
Start new modules with `--!strict`. Give exported functions explicit argument and
return types, and define record types for domain data. Let inference handle clear
locals. Type annotations aid review; they do not validate network input at runtime.
Use `local`, descriptive names, early returns, and consistent formatting.
Prefer immutable configuration and small functions with a single responsibility.

## Typed boundary
```luau
--!strict
export type Purchase = { itemId: string, quantity: number }

local function parsePurchase(value: unknown): Purchase?
    if type(value) ~= "table" then
        return nil
    end
    local record = value :: { [string]: unknown }
    local itemId = record.itemId
    local quantity = record.quantity
    if type(itemId) ~= "string" or #itemId > 40 then
        return nil
    end
    if type(quantity) ~= "number" or quantity ~= quantity then
        return nil
    end
    if quantity < 1 or quantity > 10 or quantity % 1 ~= 0 then
        return nil
    end
    return { itemId = itemId, quantity = quantity }
end

return parsePurchase
```
The cast only describes the table for the checker; the field checks establish the
runtime contract. The caller must still check ownership, price, and game state.
Never treat a type cast as sanitization.

## Nil and instances
`FindFirstChild` may return nil. `WaitForChild` can yield and may also return nil
when a timeout is supplied. Narrow an instance with `IsA` before using properties
specific to a class. A player or character can disappear while a function yields.

```luau
--!strict
local function findRoot(character: Model): BasePart?
    local root = character:FindFirstChild("HumanoidRootPart")
    if root and root:IsA("BasePart") then
        return root
    end
    return nil
end
return findRoot
```

## Data and concurrency
- Model optional values with `T?` and check before accessing them.
- Use union types for a finite set of states and handle each case.
- Keep arrays and dictionaries distinct; do not rely on iteration order of maps.
- Freeze configuration tables deliberately; freezing is shallow.
- `task.spawn` schedules work; it does not make shared mutation atomic.
- Use `task.wait` for timed scheduling, not as a substitute for an event.
- Always re-check state after a yield when lifecycle can change.
- Keep error messages useful without logging private player information.

## Common mistakes and repairs
- **`any` at every boundary:** use `unknown` and narrow before use.
- **Assuming annotations validate a remote:** perform runtime checks on the server.
- **Unchecked child lookup:** handle nil and verify `IsA`.
- **Cast to silence an error:** model the actual shape or validate first.
- **Frozen outer config with mutable children:** freeze nested tables separately.
- **Race after a yield:** recheck the player's session and instance ancestry.
- **Legacy scheduler functions:** use `task.wait`, `task.spawn`, or event signals.


## Questions for the project review
- What values can arrive from outside the type checker?
- Have optional instances been narrowed before use?
- Does the cast have a runtime validation beside it?
- Can a number be NaN or infinite?
- Does the function yield while state can change?
- Are all nested configuration tables actually frozen?
- Does an exported type describe the real data shape?
- Are formatting and type checks reproducible?
## Practical checks
- Prefer `number?` to a magic sentinel for absent data.
- Check optional results before accessing instance members.
- Annotate public function returns when they clarify the contract.
- Use singleton string unions for a small closed set of states.
- A union still needs runtime validation at network boundaries.
- Keep table shapes consistent instead of adding keys ad hoc.
- Avoid mutating shared tables from unrelated systems.
- Use named fields rather than positional arrays for records.
- Check integer constraints with modulo after validating finiteness.
- Reject NaN before comparisons that assume an ordinary number.
- Bound strings and arrays before processing external input.
- Do not deserialize arbitrary data into executable code.
- Annotate empty tables when type inference lacks context.
- Return early on invalid input to keep the valid path clear.
- Use `IsA` to narrow an Instance to the expected class.
- Use `FindFirstChild` when absence is expected and handle nil.
- Use a timeout when waiting for a dynamically created child.
- Format consistently with the project StyLua configuration.
- Use Selene or equivalent static checks along with the type checker.
- Do not equate static type checking with runtime security.
- Keep cross-module types near the public interface.
- Keep arithmetic functions deterministic when possible.
- Separate domain-specific validation from generic type checks.
- Give scheduled callbacks an explicit cancellation owner.
- Test malformed nested structures as well as ordinary inputs.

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

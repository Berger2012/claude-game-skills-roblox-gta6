# UI and game feel

## Design for the player
- Give each screen one primary task and a clear way back.
- Show the next action, its cost, and its result near the control.
- Keep critical information visible while the player moves.
- Use scale and layout constraints, not only fixed pixel positions.
- Test narrow phones, tall screens, desktop windows, and television viewing.
- Respect the device safe area and avoid covering Roblox controls.
- Make touch targets generous and separate destructive actions.
- Leave room for translated text and larger accessibility settings.
- Communicate state with text or shape as well as color.
- Show disabled, pending, success, and failure states.
- Give keyboard and gamepad users visible, predictable focus.
- Opening a modal must move focus into it; closing restores focus.
- Prevent interaction with controls behind a modal.
- Support reduced motion and avoid essential information in flashing effects.

## State and feedback
- A client may animate a request immediately, but the server decides its outcome.
- Mark a purchase pending until an authoritative response arrives.
- On rejection, restore the previous display and explain the reason.
- Avoid using a sound or color as the only confirmation.
- Tune response latency, anticipation, impact, and recovery separately.
- Stack modest sound, animation, and visual cues instead of one overwhelming cue.
- Compare the same action with feedback enabled and disabled in a playtest.
- Pool or destroy short-lived effects and disconnect listeners on teardown.
- Limit simultaneous feedback so repeated actions remain legible.

## Example: responsive local button
Place a TextButton and a UIStroke under a ScreenGui in StarterGui.
This LocalScript gives local feedback only; it does not grant an item.
```luau
--!strict
local TweenService = game:GetService("TweenService")
local button = script.Parent
assert(button:IsA("TextButton"))
local stroke = button:WaitForChild("UIStroke")
assert(stroke:IsA("UIStroke"))
local normal = button.BackgroundColor3
local highlight = Color3.fromRGB(75, 120, 170)
local info = TweenInfo.new(0.12, Enum.EasingStyle.Quad)
local current: Tween? = nil
local function setHighlighted(active: boolean)
    if current then
        current:Cancel()
    end
    local color = if active then highlight else normal
    current = TweenService:Create(button, info, {BackgroundColor3 = color})
    current:Play()
    stroke.Thickness = if active then 3 else 1
end
button.MouseEnter:Connect(function() setHighlighted(true) end)
button.MouseLeave:Connect(function() setHighlighted(false) end)
button.SelectionGained:Connect(function() setHighlighted(true) end)
button.SelectionLost:Connect(function() setHighlighted(false) end)
button.Activated:Connect(function()
    print("Request action; await server confirmation")
end)
```
Add a separate pressed state for touch and test focus when switching devices.
Use Activated for an action shared across supported input modes.
The sample does not implement a modal focus trap or a purchase request.

## Interaction flow
1. Identify the player's immediate objective and expected response.
2. Sketch the smallest screen and define the information hierarchy.
3. Implement a readable static layout before motion and decoration.
4. Wire controls to intent, not direct client-side economy mutation.
5. Add pending, failure, empty, and loading states.
6. Test focus order and back/cancel behavior on each input device.
7. Observe a new player without prompting; record where they hesitate.
8. Adjust one high-impact friction point and compare again.

## Common mistakes and fixes
- Tiny fixed-size text clips on a phone: use constraints and test actual viewport sizes.
- A green icon alone indicates success: add a label or distinctive shape.
- A button grants currency locally: send intent and render the server result.
- Every event creates a new connection: own and disconnect it with the screen.
- Repeated tweens fight over one property: cancel the previous tween first.
- A modal looks closed but remains interactive: disable its input and focus.
- A shake obscures the target: reduce amplitude and offer an off setting.
- The shop has no error state: keep the choice visible and explain retry options.

## Additional checks
- Measure the time from input to visible acknowledgment.
- Show a pending indicator for operations that can take noticeable time.
- Use consistent labels for the same action across screens.
- Keep confirm and cancel actions visually distinct.
- Do not reset keyboard focus on every frame.
- Make important text readable against changing backgrounds.
- Check UI overlap with inventory, chat, and other platform interface.
- Let the player dismiss nonessential notifications.
- Limit simultaneous toasts and merge repeated messages.
- Verify the screen remains usable when translations expand.
- Check that a state update after screen closure does not recreate it.
- Disconnect selection and data listeners when their owner is destroyed.

## Checklist
- [ ] Define the relevant player action and its expected result.
- [ ] Verify server authority and validate untrusted input where applicable.
- [ ] Exercise failure, retries, and lifecycle cleanup.
- [ ] Test the actual supported devices and multiplayer context.
- [ ] Record evidence, remaining risks, and ownership of follow-up.

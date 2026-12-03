--!strict
-- StarterPlayerScripts entry point.
local Players = game:GetService("Players")
local player = Players.LocalPlayer
local function onCharacterAdded(character: Model): ()
    -- Replace old character-specific connections before binding new ones.
    print("Character ready", character.Name)
end
player.CharacterAdded:Connect(onCharacterAdded)
if player.Character then
    task.spawn(onCharacterAdded, player.Character)
end

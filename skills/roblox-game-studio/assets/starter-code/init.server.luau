--!strict
-- ServerScriptService entry point. Wire services explicitly here.
local Players = game:GetService("Players")
local initialized: { [Player]: boolean } = {}
local function onPlayerAdded(player: Player): ()
    if initialized[player] or player.Parent ~= Players then return end
    initialized[player] = true
    -- Start a session-locked data load before allowing persistent actions.
end
local function onPlayerRemoving(player: Player): ()
    -- Release the player's data session and clean up owned resources.
    initialized[player] = nil
end
Players.PlayerAdded:Connect(onPlayerAdded)
Players.PlayerRemoving:Connect(onPlayerRemoving)
for _, player in Players:GetPlayers() do
    task.spawn(onPlayerAdded, player)
end
-- Once persistence is wired, BindToClose must wait for session release.

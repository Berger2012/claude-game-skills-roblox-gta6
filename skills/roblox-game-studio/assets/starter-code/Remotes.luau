--!strict
-- Shared lookup only. Create the folder and events on the server or in Studio.
-- Handlers must independently validate and rate-limit every client request.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Remotes = {}
function Remotes.getEvent(name: string): RemoteEvent
    local folder = ReplicatedStorage:WaitForChild("Remotes", 10)
    assert(folder and folder:IsA("Folder"), "Remotes folder missing or invalid")
    local event = folder:WaitForChild(name, 10)
    assert(event and event:IsA("RemoteEvent"), "RemoteEvent missing or invalid: " .. name)
    return event
end
return Remotes

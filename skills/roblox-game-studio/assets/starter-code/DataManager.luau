--!strict
-- Server-only integration boundary, deliberately fail-closed until a maintained
-- session-locking persistence library is installed and wired to this interface.
-- A production adapter must load, validate and migrate data, fence stale owners,
-- autosave, release on leave and wait for release in BindToClose.
export type PlayerData = { version: number, coins: number }
local DataManager = {}
function DataManager.getData(_player: Player): PlayerData?
    return nil -- No active session: callers must reject persistent actions.
end
function DataManager.isReady(_player: Player): boolean
    return false
end
return DataManager

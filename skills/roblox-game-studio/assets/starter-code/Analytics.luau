--!strict
-- Disabled by default. Local counters only; no player identifiers or transport.
local Analytics = {}
local enabled = false
local counts: { [string]: number } = {}
local allowed: { [string]: boolean } = { TutorialCompleted = true, RoundCompleted = true }
function Analytics.setEnabled(value: boolean): ()
    enabled = value
end
function Analytics.track(eventName: string): ()
    if not enabled or not allowed[eventName] then return end
    counts[eventName] = (counts[eventName] or 0) + 1
end
function Analytics.getCount(eventName: string): number
    return counts[eventName] or 0
end
return Analytics

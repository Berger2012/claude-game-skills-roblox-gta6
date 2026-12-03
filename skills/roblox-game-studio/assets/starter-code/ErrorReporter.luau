--!strict
-- Explicit, local reporting only; no automatic collection or network export.
local ErrorReporter = {}
local counts: { [string]: number } = {}
local MAX_KEYS = 100
function ErrorReporter.report(category: string): ()
    if #category > 80 then return end
    if counts[category] == nil then
        local n = 0
        for _ in counts do n += 1 end
        if n >= MAX_KEYS then return end
        counts[category] = 0
    end
    local count = (counts[category] or 0) + 1
    counts[category] = count
    if count == 1 then warn("[ErrorReporter]", category) end
end
return ErrorReporter

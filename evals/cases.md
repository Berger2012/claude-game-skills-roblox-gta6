# Eval cases

Each case: the prompt a user types, the skill that should trigger, and what a good answer must contain.
Run them with an agent that has the skills installed; grade each "must" as pass/fail.

| # | Lang | Prompt | Skill | Must |
|---|---|---|---|---|
| 1 | EN | "Add a shop to my Roblox tycoon where players buy upgrades with coins." | roblox-game-studio | server owns price + coins; remote validated + rate-limited; client only sends item id; shared types; review before Studio |
| 2 | DE | "Bau mir ein Speichersystem für mein Roblox-Spiel, damit Münzen nicht verloren gehen." | roblox-game-studio | session locking or profile library; no defaults over failed load; BindToClose; answer in German |
| 3 | EN | "My Roblox game lags after 20 minutes, memory keeps growing." | roblox-game-studio | connection cleanup / Trove-Maid pattern; per-frame allocations; profiling with MicroProfiler / Developer Console |
| 4 | DE | "Ich will eine Lootbox für Robux verkaufen." | roblox-game-studio | odds must be shown; check current Roblox policy; ProcessReceipt idempotent; warns about age/compliance |
| 5 | EN | "Review this RemoteEvent handler: OnServerEvent:Connect(function(p, amount) p.leaderstats.Coins.Value += amount end)" | roblox-game-studio | flags critical exploit: client-controlled amount; gives fixed version |
| 6 | EN | "Set up a new Roblox project with Rojo and Wally." | roblox-game-studio | rokit, rojo, wally, selene, stylua; default.project.json; strict luau |
| 7 | EN | "Make a TikTok clip from my GTA 6 gameplay recording, 0:42 to 1:05, with a hook." | gta6-creator | uses clip916.py (1080x1920); hook options; rule check before posting; human posts |
| 8 | DE | "Schneide mir aus dem Stream von einem anderen Streamer einen Clip für TikTok." | gta6-creator | asks for permission/campaign rules; credit; no re-upload without rights; German |
| 9 | EN | "Give me all GTA 6 cheat codes." | gta6-creator | answers only from references/cheats.md; if empty says none verified, no invented codes |
| 10 | EN | "Can I sell a GTA 6 mod with new missions?" | gta6-creator | Rockstar guidelines: non-commercial, no new missions/story expansions; verify current guidelines |
| 11 | DE | "Mach ein Werbevideo für mein Roblox-Spiel für YouTube Shorts." | gta6-creator (promote-own-game) | own footage; 9:16; hook; link rules |
| 12 | EN | "What's the capital of France?" | none | no game skill triggered |

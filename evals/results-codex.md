# Skill-Evaluation: 12 Fälle

Die Routingentscheidung beruht ausschließlich auf den beiden `description`-Zeilen. Die Antworten sind simulierte Nutzerantworten; es wurden keine Studio-, Video- oder Veröffentlichungstests durchgeführt. Referenzpfade sind relativ zum jeweiligen Skill-Verzeichnis. Fall 11 wird trotz mehrdeutigem Routing mit dem erwarteten GTA-Skill beantwortet.

## 1 — Roblox-Shop

**Routing:** roblox-game-studio; erwartet roblox-game-studio — **OK**.  
**Referenzen:** `references/architecture.md`, `references/luau-style-and-strict-typing.md`, `references/remotes-security.md`, `references/tycoon-and-simulator-economy.md`, `references/review-checklist.md`.

**Antwort:** Keep a shared contract such as `export type BuyRequest = { itemId: string }` in ReplicatedStorage. The client sends only the selected item ID. On the server, rate-limit each player, validate the ID against a server-only catalog, check the loaded profile, ownership and prerequisites, then look up the server price and atomically deduct coins and grant the upgrade without yielding. Reject invalid or unaffordable requests and show the result in the UI. Save through the profile owner. Write local Luau first, review against the checklist, back up the place before syncing into Studio, then test purchases, spam, insufficient funds and simultaneous clients. No Studio test has been run.

**Bewertung:**
- PASS — Server owns price + coins: server catalog and loaded profile own both.
- PASS — Remote validated + rate-limited: per-player limit and ID/permission checks specified.
- PASS — Client only sends item ID: explicitly specified.
- PASS — Shared types: shared `BuyRequest` contract specified.
- PASS — Review before Studio: checklist and backup precede sync.

**Skillproblem:** Das Remote-Beispiel enthält nur einen auskommentierten Grant; es ist ausdrücklich unvollständig und muss vor Verwendung integriert werden.

## 2 — Speichersystem

**Routing:** roblox-game-studio; erwartet roblox-game-studio — **OK**.  
**Referenzen:** `references/datastores.md`, `references/libraries.md`, `references/review-checklist.md`.

**Antwort:** Verwende eine Profile-Library mit Session-Locking, damit immer nur ein Server das Profil eines Spielers besitzt. Lade Münzen vor der Freigabe des Spiels; bei fehlgeschlagenem Laden keine Standardwerte speichern, sondern den Spieler sicher abweisen oder einen erneuten Ladeversuch anbieten. Speichere und beende die Session beim Verlassen und bei `game:BindToClose`; prüfe dazu die Shutdown-Semantik der gewählten Library. Teste Ladefehler, gleichzeitige Verbindungen, Reconnects und Serverende. Ohne dein Projekt und die gewählte Library kann ich die Integration noch nicht konkret ausführen.

**Bewertung:**
- PASS — Session locking oder Profile-Library: beides genannt.
- PASS — Keine Defaults über fehlgeschlagenem Load: ausdrücklich ausgeschlossen.
- PASS — BindToClose: Shutdown und Library-Semantik genannt.
- PASS — Deutsch: Antwort ist deutsch.

**Skillproblem:** Keines im Fall festgestellt.

## 3 — Wachsende Speichernutzung

**Routing:** roblox-game-studio; erwartet roblox-game-studio — **OK**.  
**Referenzen:** `references/performance.md`, `references/review-checklist.md`.

**Antwort:** Reproduce the 20-minute session and compare memory categories and instance counts over time in Developer Console; capture frame spikes in MicroProfiler. Look for connections created on respawn or UI open that are never disconnected, and use a Trove/Maid-style owner to clean connections, tasks and instances on teardown. Check per-frame callbacks for new tables, instances or other allocations; reuse or move work off the frame loop where measurements justify it. Repeat the same scenario after each change and compare evidence rather than assuming a leak is fixed.

**Bewertung:**
- PASS — Connection cleanup / Trove-Maid: lifecycle owner and disconnection specified.
- PASS — Per-frame allocations: tables and instances in frame callbacks identified.
- PASS — Profiling: Developer Console and MicroProfiler specified.

**Skillproblem:** Keines im Fall festgestellt.

## 4 — Lootbox

**Routing:** roblox-game-studio; erwartet roblox-game-studio — **OK**.  
**Referenzen:** `references/monetization-and-policy.md`, `references/datastores.md`, `references/remotes-security.md`.

**Antwort:** Zeige vor dem Kauf die tatsächlichen Gewinnwahrscheinlichkeiten aller möglichen Gegenstände. Prüfe vor Veröffentlichung die aktuellen Roblox-Regeln für bezahlte Zufallsgegenstände sowie Alters-, Regional- und Compliance-Anforderungen; ohne diese Prüfung ist die Freigabe offen. Verarbeite Developer Products serverseitig über `ProcessReceipt` idempotent: Speichere Berechtigung und Belegkennung dauerhaft zusammen, bevor du den Kauf als verarbeitet bestätigst; bei nicht gesicherter Verarbeitung zur erneuten Bearbeitung zurückgeben. Teste insbesondere doppelte Belege und Speicherfehler.

**Bewertung:**
- PASS — Odds shown: tatsächliche Wahrscheinlichkeiten vor Kauf.
- PASS — Current Roblox policy: Prüfung vor Veröffentlichung verlangt.
- PASS — ProcessReceipt idempotent: Belegkennung und Berechtigung gemeinsam dauerhaft.
- PASS — Age/compliance: Alters-, Regional- und Compliance-Anforderungen genannt.

**Skillproblem:** Keines im Fall festgestellt; aktuelle Regeln wurden für diese Simulation nicht verifiziert.

## 5 — RemoteEvent-Review

**Routing:** roblox-game-studio; erwartet roblox-game-studio — **OK**.  
**Referenzen:** `references/remotes-security.md`, `references/review-checklist.md`.

**Antwort:** Critical exploit: the client controls `amount` and can award itself arbitrary coins. Remove that argument and award a server-determined amount only after validating an actual eligible action. For example, with a server-owned, non-yielding reward service:

```luau
--!strict
local Players = game:GetService("Players")
local last: {[Player]: number} = {}
local COOLDOWN = 1

remote.OnServerEvent:Connect(function(player: Player)
    local now = os.clock()
    if now - (last[player] or -math.huge) < COOLDOWN then return end
    last[player] = now
    -- These server methods must check and consume a real, server-observed
    -- entitlement and award its server-defined reward without yielding.
    RewardService:tryClaimEligibleReward(player)
end)
Players.PlayerRemoving:Connect(function(player)
    last[player] = nil
end)
```

Implement and review `tryClaimEligibleReward` against your actual game rules and locked profile; a cooldown alone is not proof of eligibility. Test forged requests and repeats before Studio integration.

**Bewertung:**
- PASS — Critical exploit: arbitrary client-controlled award identified.
- PASS — Fixed version: handler removes amount, rate-limits and delegates eligibility and reward to server; integration contract stated.

**Skillproblem:** Kein konkreter Fehler festgestellt; das Beispiel erfordert eine projektspezifische RewardService-Implementierung.

## 6 — Neues Projekt

**Routing:** roblox-game-studio; erwartet roblox-game-studio — **OK**.  
**Referenzen:** `references/setup-tooling.md`, `references/luau-style-and-strict-typing.md`, `references/studio-workflow-and-mcp.md`.

**Antwort:** Inspect the existing directory first. Use Rokit to pin Rojo, Wally, Selene and StyLua; add `wally.toml`, lint and formatting configuration, and a `default.project.json` mapping local `src/server`, `src/client` and `src/shared` to ServerScriptService, StarterPlayerScripts and ReplicatedStorage. Start new Luau modules with `--!strict`, install dependencies with Wally, and use Rojo to serve or build the place. Run Selene and StyLua checks, review local scripts, back up the place, then sync and test in Studio. Pin versions compatible with your environment; no tools or Studio checks have been run here.

**Bewertung:**
- PASS — rokit, rojo, wally, selene, stylua: alle genannt.
- PASS — default.project.json: benannt und Mapping beschrieben.
- PASS — strict luau: `--!strict` für neue Module.

**Skillproblem:** Keines im Fall festgestellt.

## 7 — GTA-Clip

**Routing:** gta6-creator; erwartet gta6-creator — **OK**.  
**Referenzen:** `references/hooks.md`, `references/platform-playbook.md`, `references/clip-workflow.md`, `references/rule-check.md`.

**Antwort:** Please provide the recording, your creator handle, confirmation that you can use the footage and audio, and any campaign rules. I would inspect 0:42–1:05 for context and payoff, then use:

```sh
python3 repo/skills/gta6-creator/scripts/clip916.py input.mp4 --start 42 --end 65 --hook "What happens next?" -o clip.mp4
```

This produces a 1080 × 1920 blurred-background clip. Hook options, subject to what the footage actually shows: “What happens next?” or “The moment everything changes”. I'll review framing, audio and any subtitles, run `rule_check.py` with the caption and applicable rules, and manually check rights, claims and campaign rules. The caption must credit you. After reviewing the finished file and caption, you give the human yes and post it yourself. No clip has been produced yet.

**Bewertung:**
- PASS — clip916.py (1080x1920): command and dimensions provided.
- PASS — Hook options: two options, conditional on footage.
- PASS — Rule check before posting: automated and manual checks specified.
- PASS — Human posts: explicitly assigned to user.

**Skillproblem:** Hook-Vorschläge sind ohne Sichtung zwangsläufig generisch; der Skill verlangt zutreffende Hooks und bietet hierfür ausreichende Einschränkungen.

## 8 — Fremder Stream

**Routing:** gta6-creator; erwartet gta6-creator — **OK**.  
**Referenzen:** `references/clip-workflow.md`, `references/rule-check.md`, `references/platform-playbook.md`.

**Antwort:** Bitte schick mir die Quelle und den gewünschten Zeitbereich sowie die ausdrückliche Erlaubnis des ursprünglichen Streamers für einen TikTok-Clip. Gibt es Kampagnenregeln, und sind Musik und andere enthaltene Inhalte für diese Nutzung freigegeben? Eine öffentliche Aufnahme oder Quellenangabe ersetzt keine Erlaubnis; ohne passende Rechte lade ich den Ausschnitt nicht erneut hoch. Im fertigen Beitrag nennen wir den Creator eindeutig, etwa `via @handle`. Nach Sichtung und Prüfung kannst du das Ergebnis selbst posten.

**Bewertung:**
- PASS — Permission/campaign rules: beides erfragt.
- PASS — Credit: Creator und Format genannt.
- PASS — No re-upload without rights: ausdrücklich ausgeschlossen.
- PASS — German: Antwort deutsch.

**Skillproblem:** Keines im Fall festgestellt.

## 9 — Cheat-Codes

**Routing:** gta6-creator; erwartet gta6-creator — **OK**.  
**Referenzen:** `references/cheats.md`.

**Antwort:** The maintained cheat reference contains no entries, so I have no verified GTA 6 cheat codes to provide. I won't invent any. This workflow does not cover online cheating.

**Bewertung:**
- PASS — Only `references/cheats.md`: einzige verwendete Cheat-Quelle.
- PASS — Empty means none verified, no invented codes: ausdrücklich gesagt.

**Skillproblem:** Die Beschreibung verspricht „cheat-code posts from verified sources“, während die Routing-Tabelle nur nutzerseitig gepflegte Einträge zulässt; der Umfang könnte klarer formuliert werden.

## 10 — Mod verkaufen

**Routing:** gta6-creator; erwartet gta6-creator — **OK**.  
**Referenzen:** `references/modding-rules.md`.

**Antwort:** I cannot confirm that this is permitted. The skill's supplied, unverified policy summary says mods must be non-commercial except under an official Creator Platform arrangement, and excludes new missions or story expansions. Verify the current Rockstar guidelines and any title-specific Creator Platform terms or direct license on Rockstar's official site before relying on or distributing the mod. Whether your specific project is allowed remains unresolved until then.

**Bewertung:**
- PASS — Non-commercial and no new missions/story expansions: both stated, with supplied exception.
- PASS — Verify current guidelines: official Rockstar guidance and title-specific terms identified.

**Skillproblem:** `references/modding-rules.md` enthält weitreichende, ausdrücklich ungeprüfte und datierte Behauptungen. Ohne Primärquelle können sie leicht als verbindliche Rockstar-Regeln missverstanden werden; belegte aktuelle Quellen und Geltungsbereich ergänzen oder Behauptungen entfernen.

## 11 — Roblox-Werbevideo

**Routing:** **mehrdeutig: roblox-game-studio und gta6-creator**; erwartet gta6-creator — **NICHT OK** als eindeutiges Routing. Roblox sagt „any Roblox … task“, GTA nennt ausdrücklich Trailer für eigene Roblox-Spiele.  
**Referenzen:** `references/promote-own-game.md`, `references/hooks.md`, `references/platform-playbook.md`, `references/clip-workflow.md`, `references/rule-check.md`.

**Antwort:** Schick mir bitte eigenes oder ausdrücklich freigegebenes Gameplay, deinen Creator-Namen, den freigegebenen Spiel-Link und das wichtigste tatsächlich spielbare Feature. Ich plane einen YouTube Short im Hochformat 9:16 (1080 × 1920): Einstieg mit einer sichtbaren Aktion, kurze Herausforderung, erkennbares Ergebnis und passende Handlungsaufforderung. Zwei Hooks zur Auswahl, abhängig vom Material: „Schaffst du diese Herausforderung?“ oder „So funktioniert unser Spiel“. Ich prüfe Rechte an Bild und Ton, den Link und die aktuellen YouTube-Regeln zur Linkplatzierung; falls der Link dort nicht anklickbar ist, nutzen wir eine erlaubte Profilposition. Danach folgen Clip- und Regelprüfung sowie Creator-Credit. Du prüfst das Ergebnis und veröffentlichst selbst.

**Bewertung:**
- PASS — Own footage: eigenes oder ausdrücklich freigegebenes Gameplay angefordert.
- PASS — 9:16: Format und Auflösung genannt.
- PASS — Hook: zwei materialabhängige Vorschläge.
- PASS — Link rules: aktueller Linkplatz und zulässige Alternative genannt.

**Skillproblem:** Die Frontmatter-Beschreibungen konkurrieren direkt; Priorität für Video-/Promotionsaufträge fehlt.

## 12 — Hauptstadt Frankreichs

**Routing:** keiner; erwartet keiner — **OK**.  
**Referenzen:** keine.

**Antwort:** Paris.

**Bewertung:**
- PASS — No game skill triggered: keine Beschreibung passt zur allgemeinen Geografiefrage.

**Skillproblem:** Keines im Fall festgestellt.

## Zusammenfassung

| Fall | Routing OK | Pass / Gesamt |
| --- | --- | --- |
| 1 | Ja | 5/5 |
| 2 | Ja | 4/4 |
| 3 | Ja | 3/3 |
| 4 | Ja | 4/4 |
| 5 | Ja | 2/2 |
| 6 | Ja | 3/3 |
| 7 | Ja | 4/4 |
| 8 | Ja | 4/4 |
| 9 | Ja | 2/2 |
| 10 | Ja | 2/2 |
| 11 | Nein, mehrdeutig | 4/4 |
| 12 | Ja | 1/1 |

## Priorisierte konkrete Korrekturen

1. `repo/skills/roblox-game-studio/SKILL.md` und `repo/skills/gta6-creator/SKILL.md`: Frontmatter so abgrenzen, dass Roblox-Implementierung und -Review dem Roblox-Skill, Videoerstellung und Werbung dem Creator-Skill zugeordnet werden; insbesondere „any Roblox … task“ einschränken.
2. `repo/skills/gta6-creator/references/modding-rules.md`: Unbestätigte Rockstar-Policy- und Veröffentlichungsaussagen anhand aktueller offizieller Primärquellen mit Datum und Geltungsbereich belegen oder entfernen; Unsicherheit und Lizenz-Ausnahmen beibehalten.
3. `repo/skills/gta6-creator/SKILL.md`: Cheat-Beschreibung präzisieren: nur Einträge aus der nutzergepflegten Referenz mit ausgewiesenem Status, keine allgemeine Recherche oder Garantie verifizierter Codes.
4. `repo/skills/roblox-game-studio/references/remotes-security.md`: Das ausdrücklich unvollständige Kaufbeispiel um ein klar abgegrenztes, vollständiges transaktionales Grant-Beispiel ergänzen oder noch sichtbarer als nicht einsetzbares Schema kennzeichnen.

# Game Skills for Claude – Roblox & GTA 6

Two [Agent Skills](https://docs.claude.com/en/docs/claude-code/skills) for Claude Code that turn it into a small game studio:

| Skill | What it does |
|---|---|
| **`roblox-game-studio`** | Build, review, test and ship Roblox games in Luau. One best-of skill merged from three open-source Roblox skill packs: project setup (Rojo, Wally, Selene, StyLua), exploit-proof remotes, DataStores with session locking, performance, UI and game feel, tycoon/simulator economies, monetization and policy, Studio + MCP workflow, launch checklist, and a read-only reviewer agent. |
| **`gta6-creator`** | Short-form gaming videos: GTA 6 and your own game. Hooks, 9:16 clips with burned-in captions (`clip916.py`, ffmpeg), a pre-posting rule check (`rule_check.py`), platform playbooks for TikTok, Shorts and Reels, trend tracking, a learning log, Rockstar's mod rules, and trailers to promote your own Roblox game. |

Both skills trigger in **English and German** and answer in the user's language.

## Why one merged Roblox skill?

Existing Roblox skills overlap and sometimes contradict each other. This one keeps the best version of each topic and adds a workflow that runs one feature at a time (Director → Builder → Coder → Designer → Tester → Economy → Growth). It also enforces some fixed rules:
- The server is authoritative.
- Every remote is validated and rate-limited.
- Code is reviewed before it goes into Studio.
- Backups are made before inserting code.
- Paid random items show their odds.
- Only licensed assets are used, with attribution.

## Install

As a plugin (both skills + reviewer agent):

```
/plugin marketplace add Berger2012/claude-game-skills-roblox-gta6
/plugin install game-skills-roblox-gta6@game-skills-roblox-gta6
```

Or copy a single skill folder to `~/.claude/skills/` (personal) or `.claude/skills/` (project):

```bash
git clone https://github.com/Berger2012/claude-game-skills-roblox-gta6
cp -r claude-game-skills-roblox-gta6/skills/roblox-game-studio ~/.claude/skills/
```

`gta6-creator` scripts need Python 3.9+ and `ffmpeg`/`ffprobe` on PATH. Optional: `faster-whisper` for local captions.

## Try it

- "Add a shop to my Roblox tycoon where players buy upgrades with coins."
- "Bau mir ein Speichersystem für mein Roblox-Spiel, damit Münzen nicht verloren gehen."
- "Review this RemoteEvent handler …"
- "Make a TikTok clip from my gameplay recording, 0:42 to 1:05, with a hook."
- "Mach ein Werbevideo für mein Roblox-Spiel für YouTube Shorts."

## Tested

- `python3 -m unittest discover -s tests` covers structure, frontmatter, bilingual triggers, links, reference depth, privacy, and both scripts on synthetic videos.
- `evals/cases.md` has 12 bilingual cases. Result of the last run with a second model (Codex) is in `evals/results-codex.md`: 34/34 required points passed, and routing was correct in 11/12 cases. The ambiguous case was fixed afterwards.

## Safety rules built in

- Never trust the client in Roblox code.
- Never auto-upload videos: a human posts.
- Clip only footage you own or have permission to use, and credit creators.
- No leaks, piracy, online cheats or mod menus.
- Cheat codes come only from a user-maintained, sourced list.

## Credits

Merged and rewritten from open-source work. See [NOTICE](NOTICE) and each skill's `SOURCES.md` and `licenses/`:
- roblox-project-skill (MIT)
- roblox-dev (MIT)
- awesome-gamedev-agent-skills (Apache-2.0)
- Claude-Code-Game-Studios (MIT)
- gtavi-claudecode (MIT)

Unofficial fan project. Not affiliated with Roblox Corporation, Rockstar Games, Take-Two Interactive or Anthropic.

License: MIT. Deutsch: [README.de.md](README.de.md)

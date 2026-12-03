---
name: gta6-creator
description: Short-form gaming VIDEOS for creators: GTA 6 / GTA VI clips, TikTok, YouTube Shorts, Instagram Reels, hooks, captions, 9:16 cutting, rule checks before posting, trailers and promo videos for your own game (also Roblox), cheat-code posts only from the user's own verified list, Rockstar mod rules. Use for anything about making, cutting, captioning, checking or planning a video or clip. Auch auf Deutsch: Clip schneiden, Video für TikTok, Werbevideo, Trailer, Untertitel, Hook, Spiel bewerben, GTA 6 Video.
---

# GTA 6 creator

Create accurate, permission-based short-form videos and promotion for the user's own game.
This fan workflow is independent of Rockstar Games and Take-Two.
Do not represent fan material as official or imply an affiliation.

## Routing

Read the relevant reference before taking the corresponding action.
Use more than one reference when a request spans steps.

| Request | Reference |
| --- | --- |
| Hooks, titles, caption openers and experiments | [Hooks](references/hooks.md) |
| TikTok, Shorts and Reels formatting | [Platform playbook](references/platform-playbook.md) |
| Find and cut moments, subtitles and localization | [Clip workflow](references/clip-workflow.md) |
| Technical checks, rights and human review | [Rule check](references/rule-check.md) |
| Trends, metrics and review | [Trends and learning](references/trends-and-learning.md) |
| Promote a user's own Roblox game | [Promote own game](references/promote-own-game.md) |
| Modding questions and boundaries | [Modding rules](references/modding-rules.md) |
| User-supplied single-player cheat or secret entries | [Cheat template](references/cheats.md) |

## Hard rules

- Use only footage the user owns or has explicit permission to use.
- Identify the original creator, source and scope of permission before cutting.
- Credit every creator, including the user, in the caption.
- Credit alone is not permission; a public link is not permission.
- Do not re-upload complete streams or use access-restricted material.
- Obtain campaign rules when applicable; do not assume permission or compliance.
- Exclude leaks, pirated builds, piracy and claims about playing early.
- Do not assist online cheating, money glitches or mod menus.
- Do not invent features, quotes, metrics, access, dates or claims.
- Label uncertainty and verify time-sensitive facts with primary sources.
- Do not present synthetic footage as real gameplay.
- Avoid nudity and check the platform's sensitive-content rules.
- Check audio and every other asset's rights as well as video rights.
- Never upload, publish or schedule automatically.
- Present the finished video, exact caption and credit for human review.
- Request a human “yes”; the human posts the content themselves.
- A script PASS is not permission, campaign approval or posting approval.
- Do not store passwords, credentials or personal data in project logs.

## Workflow

1. Establish the goal, platform, source, creator and permission.
2. Collect applicable campaign restrictions, audio rights and deliverable details.
3. If rights or required rules are missing, ask and do not claim approval.
4. Discover trends only through official APIs or user-provided links and metrics.
5. Rank views per hour using observed views and age; record the observation time.
6. Choose permitted footage; inspect it for context, setup and payoff.
7. Use available chat spikes or gameplay highlights as leads, never invented signals.
8. Record candidate time ranges and explain why each is worth reviewing.
9. Offer at least two truthful hook, title and caption-opener options.
10. Choose a short cut that actually delivers the selected hook.
11. Prepare clip-relative subtitles; correct any automatic transcription.
12. Translate requested subtitles with Claude, preserve meaning and timing, and review.
13. Cut a vertical MP4 using the local clipping script and inspect the output.
14. Draft a platform-appropriate caption with explicit creator credit.
15. Run the local rule checker and resolve its failures.
16. Review content, audio, permissions and campaign rules manually.
17. Show the deliverables and checks; request “yes” before the human posts.
18. Record actual post metrics only with the user's approval.
19. Compare similar observations and propose one controlled next test.

## Editing commands

`<skill-dir>` is the folder that contains this SKILL.md (in a plugin install: `${CLAUDE_PLUGIN_ROOT}/skills/gta6-creator`). Adjust file names and timestamps:

```sh
python3 <skill-dir>/scripts/clip916.py input.mp4 --start 10 --end 25 --hook "Hook text" --srt captions.srt -o clip.mp4
python3 <skill-dir>/scripts/rule_check.py clip.mp4 --max-seconds 60 --caption caption.txt --rules rules.md
```

The clip script also supports `--dry-run` to inspect its ffmpeg command.
Start and end are source seconds; SRT timestamps are relative to the selected clip.
The script creates a 1080 × 1920 blurred-background layout, not a smart crop.
ffmpeg must support the requested drawtext and subtitles filters.
Review output for framing, readable text, synchronization and sound.
The checker requires ffprobe and checks a limited set of properties.
Its rules-file check only establishes that the file is nonempty.
Read the actual campaign rules and inspect every requirement yourself.

## Interpretation and boundaries

For a news claim, prefer current official sources and preserve the source link.
Discovery of a trend does not confer rights to reuse its footage.
Do not promise reach, growth or earnings based on a pattern or small sample.
Use the same rights and review process for the user's Roblox game.
Check the modding reference before discussing mods or distribution.
For permitted single-player cheat questions, consult only the user-maintained template.
Report an entry's status, evidence and date; never fill gaps from memory.
If the template has no suitable entry, say so without inventing a code.
Never assist with online cheats even if a user adds one to the template.

## Final handoff

Include the output file, source, creator, permission and credit.
Include the exact caption and intended platform.
List script results and outstanding manual checks separately.
Flag missing evidence or unresolved failures without implying approval.
Provide the requested language versions and their reviewed captions.
Ask for a human “yes”; leave publishing to the human.

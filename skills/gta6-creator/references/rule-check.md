# Rule check

Use this gate before offering a clip for posting.
The script checks measurable properties and a short list of caption patterns.
It cannot establish rights, content safety, truth or campaign compliance.
A PASS does not authorize publication.

## Run the local checker

The checker is [rule_check.py](../scripts/rule_check.py).
Run from the repository root after preparing UTF-8 text files:

```sh
python3 <skill-dir>/scripts/rule_check.py clip.mp4 --max-seconds 60 --caption caption.txt --rules rules.md
```

`ffprobe` must be installed and available on PATH.
The default maximum is 60 seconds; set the actual applicable limit explicitly.
The clip must have a positive duration no greater than that maximum.
The video stream must report exactly 1080 × 1920 pixels.
At least one audio stream must be present.
The caption must contain `via @handle` or `credit: creator`.
The caption is screened case-insensitively for listed risky phrases.
Those patterns cover leaks, play early, piracy and pirated wording.
They also cover mod menus, money glitches, online cheats and “official”.
The pattern is a narrow text match, not semantic content analysis.
If `--rules` is supplied, the file must be readable and nonempty.
The script does not interpret the rules or decide campaign compliance.
If no rules file is supplied, it prints a review reminder instead of failing.
The tool prints a manual content review reminder in either case.
Missing ffprobe, unreadable media or invalid media metadata causes failure.
Unreadable caption or rules files also cause a failure.
Fix failures, then rerun the checker on the final export and caption.

## Manual content review

- Watch the full clip and inspect its visual and audio context.
- Reject leaks, pirated builds, piracy and “play early” claims.
- Reject online cheats, money glitches and mod menus.
- Exclude nudity and review platform rules for sensitive content.
- Do not invent gameplay, quotes, results or creator reactions.
- Do not misrepresent synthetic imagery as gameplay.
- Check the hook, subtitle, title, caption and cover for accuracy.
- Avoid story spoilers in hooks and covers; label story clips in the caption.
- Check every language version, including localized credit and claim wording.
- Check music, voice, imagery, overlays and footage separately.

## Permissions and campaign rules

- Identify the original creator and source, not merely a reposting account.
- Obtain ownership or explicit permission covering this use and platform.
- Credit does not replace permission; public visibility is not permission.
- Credit every creator, including the user, in each post caption.
- Check the scope of audio, visual and other third-party rights.
- Read each applicable campaign rule and assess it manually.
- If required rules or permissions are missing, ask for them.
- Do not mark missing or ambiguous requirements as approved.
- Keep a source and permission record without passwords or personal data.
- Honor applicable takedown requests promptly.

## Review and handoff

- Report each automated PASS, FAIL and REVIEW accurately.
- Describe manual checks and any remaining uncertainty separately.
- Include the exact file, platform, caption, source and credit.
- A passing technical check is not legal or campaign clearance.
- Show the final package and request a human “yes”.
- The human posts it; never auto-upload, schedule or publish.

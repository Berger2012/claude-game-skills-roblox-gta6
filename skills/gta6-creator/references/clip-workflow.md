# Clip workflow

Find, cut and review short moments from permitted material.
The source must be owned by the user or explicitly licensed for this use.
Record the source, creator, permission scope and relevant campaign rules.
A public video, discovery link or credit does not grant permission.

## Find candidate moments

- Start with the user's own gameplay highlights or permitted recordings.
- Ask for local footage, timestamps or a user-provided source where needed.
- Watch enough lead-in and aftermath to understand each event.
- Look for an identifiable setup, turning point and payoff.
- Note visual clarity, audio quality and whether context fits a short cut.
- Available chat spikes can suggest timestamps for manual inspection.
- Use chat data only when supplied or obtained through an authorized API.
- Spikes are leads, not proof that the moment is good or reusable.
- A transcript or loudness change can also suggest a candidate.
- Skip unavailable signals; never invent heatmaps, chat or transcripts.
- Exclude leaks, explicit nudity and prohibited material.
- Avoid story spoilers in the hook and cover; label story clips in captions.
- Record start, end, duration, reason and the relevant spoken line.
- Offer several candidates and recommend the clearest payoff.

## Prepare subtitles

- Transcribe speech and meaningful on-screen context when needed.
- Local faster-whisper is optional if installed and appropriate.
- Review its output against the recording; names and slang can be wrong.
- Create a UTF-8 SRT with timestamps relative to the selected clip.
- Break long lines for small screens and allow enough reading time.
- Preserve the speaker's meaning and do not invent dialogue.
- Keep text clear of the main action and platform controls.
- Captions are optional at the script level but useful for accessibility.

## Translate with Claude

- Start with a corrected source-language SRT.
- Have Claude translate requested languages, including their hook and caption.
- Preserve each time range and the actual meaning of each line.
- Adapt natural wording without adding facts, claims or invented quotes.
- Check proper names, tone, readability and line length.
- Ask a competent reviewer when the target language cannot be verified.
- Render and review each language version separately.
- Use no cloud translation API for this workflow.

## Cut the video

The cutter is [clip916.py](../scripts/clip916.py).
From the repository root, for a 10 to 25 second selection:

```sh
python3 <skill-dir>/scripts/clip916.py input.mp4 --start 10 --end 25 --hook "A clear hook" --srt captions.srt -o clip.mp4
```

- Source times are seconds; `--end` must be greater than `--start`.
- `--srt` and `--hook` are optional; add `--dry-run` to inspect the command.
- Install ffmpeg with drawtext and subtitles support when those filters are used.
- The script centers the full frame over a blurred background at 1080 × 1920.
- It does not track subjects or automatically choose a facecam layout.
- It maps available audio; the checker requires an audio stream.
- Output can overwrite an existing destination; choose the path carefully.
- A subtitle at 00:00:02 appears two seconds into the selected cut.

## Review and handoff

- Watch the entire export with sound and again at phone size.
- Check the first seconds, final payoff, framing and text contrast.
- Check subtitle timing and meaning, including every translated version.
- Check that audio is present, intelligible and authorized.
- Run the rule checker and complete its manual review.
- Include source, permission, credit and exact post caption in the handoff.
- Ask for a human yes and let the human post; never auto-upload.

## If text is missing

Some ffmpeg builds (e.g. the default Homebrew build) lack `drawtext` (libfreetype) and `subtitles` (libass). `clip916.py` detects this and stops with exit code 2. Install a full build (Homebrew `ffmpeg-full` or a static build) or rerun with `--skip-missing-text` to cut the clip without burned-in text and add the hook/captions in the platform editor.

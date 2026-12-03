#!/usr/bin/env python3
"""Cut a permitted source into a captioned portrait clip using ffmpeg."""
import argparse
import math
import os
import shlex
import shutil
import subprocess
import sys


def filter_path(value):
    # Escape for ffmpeg's filter parser (no shell is involved).
    return os.path.abspath(value).replace('\\', '\\\\').replace(':', '\\:').replace("'", "'\\\\\\''").replace(',', '\\,').replace('[', '\\[').replace(']', '\\]')


def missing_filters(names):
    try:
        out = subprocess.run(['ffmpeg', '-hide_banner', '-filters'], capture_output=True, text=True, check=False).stdout
    except OSError:
        return list(names)
    have = {line.split()[1] for line in out.splitlines() if len(line.split()) > 2}
    return [n for n in names if n not in have]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input')
    p.add_argument('--start', type=float, required=True)
    p.add_argument('--end', type=float, required=True)
    p.add_argument('--hook', default='')
    p.add_argument('--srt')
    p.add_argument('-o', '--output', required=True)
    p.add_argument('--dry-run', action='store_true')
    p.add_argument('--skip-missing-text', action='store_true', help='cut without hook/captions if this ffmpeg lacks drawtext/subtitles')
    a = p.parse_args()
    if not all(math.isfinite(x) for x in (a.start, a.end)) or a.start < 0 or a.end <= a.start:
        p.error('start and end must be finite, with 0 <= start < end')
    if not a.dry_run and not shutil.which('ffmpeg'):
        print('Error: ffmpeg must be installed and available on PATH.', file=sys.stderr)
        return 1
    if not a.dry_run:
        need = (['drawtext'] if a.hook else []) + (['subtitles'] if a.srt else [])
        lacking = missing_filters(need)
        if lacking and not a.skip_missing_text:
            print('Error: this ffmpeg build lacks the filter(s) ' + ', '.join(lacking) +
                  ' (drawtext needs libfreetype, subtitles needs libass). Install a full build '
                  '(e.g. Homebrew "ffmpeg-full" or a static build from ffmpeg.org) or rerun with '
                  '--skip-missing-text to cut without burned-in text.', file=sys.stderr)
            return 2
        if 'drawtext' in lacking:
            print('Warning: skipping hook text (no drawtext).', file=sys.stderr)
            a.hook = ''
        if 'subtitles' in lacking:
            print('Warning: skipping captions (no subtitles filter).', file=sys.stderr)
            a.srt = None
    # Text lives in a temporary file so arbitrary hook text cannot become filter syntax.
    import tempfile
    hook_file = None
    try:
        if a.hook:
            if a.dry_run:
                hook_file = 'HOOK_TEXT_FILE.txt'
            else:
                try:
                    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', suffix='.txt', dir=os.path.dirname(os.path.abspath(a.output)), delete=False) as f:
                        hook_file = f.name
                        f.write(a.hook)
                except (OSError, UnicodeError) as e:
                    print(f'Error: cannot write hook text file: {e}', file=sys.stderr)
                    return 1
        graph = ('[0:v]split=2[bg][fg];'
                 '[bg]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:10[blur];'
                 '[fg]scale=1080:1920:force_original_aspect_ratio=decrease,format=rgba,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=black@0[front];'
                 '[blur][front]overlay=0:0:format=auto')
        if a.hook:
            graph += ",drawtext=textfile='{}':expansion=none:fontcolor=white:fontsize=52:box=1:boxcolor=black@0.75:boxborderw=20:x=(w-text_w)/2:y=140".format(filter_path(hook_file))
        if a.srt:
            graph += ",subtitles=filename='{}'".format(filter_path(a.srt))
        graph += ',setsar=1[v]'
        cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'warning', '-stats', '-y', '-ss', str(a.start), '-i', a.input, '-t', str(a.end-a.start), '-filter_complex', graph, '-map', '[v]', '-map', '0:a?', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', a.output]
        if a.dry_run:
            print(shlex.join(cmd))
            return 0
        try:
            return subprocess.run(cmd, check=False).returncode
        except OSError as e:
            print(f'Error: cannot start ffmpeg: {e}', file=sys.stderr)
            return 1
    finally:
        if hook_file and not a.dry_run:
            try:
                os.unlink(hook_file)
            except OSError:
                pass


if __name__ == '__main__':
    sys.exit(main())

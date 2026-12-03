#!/usr/bin/env python3
"""Check measurable clip properties and flag risky caption language."""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

BANNED = re.compile(r'\b(?:leaks?|leaked|play\s+early|pirac(?:y|ked)|pirated|mod\s+menus?|money\s+glitches?|online\s+cheat(?:s|ing)?|official)\b', re.I)
CREDIT = re.compile(r'(?:\bvia\s+@\S+|\bcredit\s*:\s*\S+)', re.I)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('clip')
    p.add_argument('--max-seconds', type=float, default=60)
    p.add_argument('--caption')
    p.add_argument('--rules')
    a = p.parse_args()
    results = []
    def check(name, ok, detail):
        results.append(ok)
        print('{} {}: {}'.format('PASS' if ok else 'FAIL', name, detail))
    if not shutil.which('ffprobe'):
        print('FAIL ffprobe: install ffprobe and add it to PATH')
        return 1
    try:
        probe = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', a.clip], capture_output=True, text=True, check=True)
        data = json.loads(probe.stdout)
        duration = float(data['format']['duration'])
        streams = data.get('streams', [])
        video = next((s for s in streams if s.get('codec_type') == 'video'), {})
        check('duration', 0 < duration <= a.max_seconds, '{:.2f}s (max {}s)'.format(duration, a.max_seconds))
        check('resolution', video.get('width') == 1080 and video.get('height') == 1920, '{}x{}'.format(video.get('width', '?'), video.get('height', '?')))
        check('audio', any(s.get('codec_type') == 'audio' for s in streams), 'audio stream required')
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError, json.JSONDecodeError) as e:
        print('FAIL media: unable to inspect clip ({})'.format(e))
        return 1
    try:
        caption = Path(a.caption).read_text(encoding='utf-8') if a.caption else ''
        check('credit', bool(CREDIT.search(caption)), 'include via @handle or credit: creator in caption')
        check('banned phrases', bool(a.caption) and not BANNED.search(caption), 'caption required and screened for listed phrases')
        if a.rules:
            rules = Path(a.rules).read_text(encoding='utf-8').strip()
            check('campaign rules supplied', bool(rules), 'manual review required; compliance is not automated')
        else:
            print('REVIEW campaign rules: not supplied; human review required')
        print('REVIEW content: inspect video, audio, permissions and campaign rules manually')
    except (OSError, UnicodeError) as e:
        check('input files', False, str(e))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())

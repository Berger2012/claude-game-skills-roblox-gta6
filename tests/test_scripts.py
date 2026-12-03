import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / 'skills' / 'gta6-creator' / 'scripts'


class ScriptTests(unittest.TestCase):
    def test_dry_run(self):
        result = subprocess.run([sys.executable, str(SCRIPTS / 'clip916.py'), 'input.mp4', '--start', '1', '--end', '3', '--hook', 'Hello', '--srt', 'captions.srt', '-o', 'out.mp4', '--dry-run'], capture_output=True, text=True, check=True)
        for part in ('scale=', 'pad=', 'subtitles=', 'boxblur', 'drawtext='):
            self.assertIn(part, result.stdout)

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'ffmpeg and ffprobe required')
    def test_rule_check(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            caption = folder / 'caption.txt'
            caption.write_text('A great moment. via @creator', encoding='utf-8')
            for size, expected in [('1080x1920', 0), ('1920x1080', 1)]:
                clip = folder / (size + '.mp4')
                subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'color=c=black:s=' + size + ':r=1:d=1', '-f', 'lavfi', '-i', 'anullsrc=r=8000:cl=mono', '-t', '1', '-c:v', 'mpeg4', '-c:a', 'aac', str(clip)], check=True)
                result = subprocess.run([sys.executable, str(SCRIPTS / 'rule_check.py'), str(clip), '--caption', str(caption)], capture_output=True, text=True)
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
                self.assertIn(('PASS' if expected == 0 else 'FAIL') + ' resolution', result.stdout)


if __name__ == '__main__':
    unittest.main()

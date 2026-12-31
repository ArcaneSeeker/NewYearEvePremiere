"""Build the standalone Windows player from the prepared local media."""
from pathlib import Path
import subprocess
import sys

import schulmann as app

base = Path(__file__).resolve().parent
icon = base / 'web' / 'favicon.ico'
assets = set(app.files.values()) | {
    icon,
    base / 'web' / 'schulmann.html',
    base / 'playlist_schulmann.json',
    app.audio_dir / 'winter.header',
}
work = base / 'build'
work.mkdir(exist_ok=True)
args = [sys.executable, '-m', 'PyInstaller', '--onefile', '--icon', str(icon), '--clean', '--noupx', '--noconfirm',
        '--name', 'NewYearEvePremiere - Schulmann edition', '--specpath', str(work),
        '--log-level', 'WARN', '--console']
for path in sorted(assets):
    args.extend(['--add-data', f'{path}:{path.parent.relative_to(base).as_posix()}'])
subprocess.run(args + [str(base / 'schulmann.py')], cwd=base, check=True)

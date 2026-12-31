"""Build the standalone Windows player from the prepared local media."""
from pathlib import Path
import subprocess
import sys

import app

base = Path(__file__).resolve().parent
icon = base / 'web' / 'favicon.ico'
assets = set(app.files.values()) | {
    icon,
    base / 'web' / 'index.html',
    base / 'playlist.json',
    app.audio_dir / 'winter.header',
}
work = base / 'build'
work.mkdir(exist_ok=True)
args = [sys.executable, '-m', 'PyInstaller', '--onefile', '--icon', str(icon), '--clean', '--noupx', '--noconfirm',
        '--name', 'NewYearEvePremiere', '--specpath', str(work),
        '--log-level', 'WARN', '--console']
for path in sorted(assets):
    args.extend(['--add-data', f'{path}:{path.parent.relative_to(base).as_posix()}'])
subprocess.run(args + [str(base / 'standalone.py')], cwd=base, check=True)

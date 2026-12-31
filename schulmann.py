import sys
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json, re, webbrowser, ctypes

root = Path(__file__).resolve().parent
media = root / 'media'
audio_dir = media / 'audio'
playlist = json.loads((root / 'playlist_schulmann.json').read_text(encoding='utf8'))
files = {}
tracks = []


def require(path):
    if not path.is_file():
        raise SystemExit(f"Missing file: {path.name}. Extract the media folder next to app.py.")
    return path


def duration_seconds(path):
    with require(path).open('rb') as stream:
        header = stream.read(26)
    info = int.from_bytes(header[18:26], 'big')
    rate = info >> 44
    samples = info & ((1 << 36) - 1)
    if header[:4] != b'fLaC' or not rate or not samples:
        raise SystemExit(f"Invalid FLAC: {path.name}")
    return samples / rate


for i, item in enumerate(playlist):
    audio = audio_dir / item['audio']
    video = item['video']
    source = i if video else 1
    files[f'/a{i}'] = audio
    if video:
        files[f'/v{i}'] = require(media / 'video' / video)
    artist, name = item['artist'], item['title']
    title = f'{artist} - {name}' if artist else name
    tracks.append(dict(d=duration_seconds(audio), v=source, title=title, artist=artist, name=name, once=item.get('once', False), strike=item.get('strike')))

files['/v1'] = require(audio_dir / 'winter.mp4')
# FFmpeg faststart index for 132 identical, consecutive H.264 sample groups.
# Serve arbitrary browser byte ranges without storing 132 copies of the video.
winter_header = require(audio_dir / 'winter.header').read_bytes()
winter_file = files['/v1'].read_bytes()
winter_samples = memoryview(winter_file)[winter_file.index(b'mdat')+4:]
winter_size = len(winter_header) + 132 * len(winter_samples)
assert int.from_bytes(winter_header[-8:-4], 'big') == 8 + 132 * len(winter_samples)
files['/winter.mp4'] = files['/v1']

def winter_range(start,end):
    while start<=end:
        if start<len(winter_header):
            data,offset=winter_header,start
        else:
            data,offset=winter_samples,(start-len(winter_header))%len(winter_samples)
        count=min(262144,end-start+1,len(data)-offset)
        yield data[offset:offset+count]
        start+=count

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/favicon.ico':
            icon = (root / 'web' / 'favicon.ico').read_bytes()
            self.send_response(200)
            self.send_header('Content-Type', 'image/x-icon')
            self.send_header('Content-Length', str(len(icon)))
            self.end_headers()
            self.wfile.write(icon)
            return
        if self.path in ('/', '/tracks'):
            data = (root/'web'/'schulmann.html').read_bytes() if self.path=='/' else json.dumps(tracks).encode()
            self.send_response(200)
            self.send_header('Content-Type','text/html; charset=utf-8' if self.path=='/' else 'application/json')
            self.send_header('Cache-Control','no-store')
            self.send_header('Content-Length',str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        path = files.get(self.path)
        if not path:
            return self.send_error(404, 'Not Found: ' + ascii(self.path.partition('?')[0])[:200])
        continuous = self.path == '/winter.mp4'
        size = winter_size if continuous else path.stat().st_size
        r = re.fullmatch(r'bytes=(\d+)-(\d*)',self.headers.get('Range',''))
        start,end = (int(r[1]),min(size-1,int(r[2] or size))) if r else (0,size-1)
        if not 0<=start<=end:
            return self.send_error(416)
        self.send_response(206 if r else 200)
        if r:
            self.send_header('Content-Range',f'bytes {start}-{end}/{size}')
        self.send_header('Accept-Ranges','bytes')
        self.send_header('Content-Type','audio/flac' if path.suffix=='.flac' else 'video/'+path.suffix[1:])
        self.send_header('Content-Length',str(end-start+1))
        self.end_headers()
        try:
            if continuous:
                for chunk in winter_range(start,end):
                    self.wfile.write(chunk)
                return
            with path.open('rb') as f:
                f.seek(start)
                while start<=end:
                    chunk=f.read(min(262144,end-start+1))
                    if not chunk: break
                    self.wfile.write(chunk)
                    start+=len(chunk)
        except ConnectionError:
            pass



class PlayerHandler(Handler):
    def log_request(self, code='-', size='-'):
        pass


def main():
    kernel = ctypes.windll.kernel32
    kernel.SetConsoleTitleW('NewYearEvePremiere - Schulmann edition')
    with ThreadingHTTPServer(('127.0.0.1', 0), PlayerHandler) as server:
        url = f'http://127.0.0.1:{server.server_port}/'
        print('NewYearEvePremiere - Schulmann edition', url, flush=True)
        print('Keep this window open. Press Ctrl+C to exit.', flush=True)
        kernel.SetThreadExecutionState(0x80000003)
        try:
            if '--no-browser' not in sys.argv:
                webbrowser.open(url)
            server.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            kernel.SetThreadExecutionState(0x80000000)


if __name__ == '__main__':
    main()

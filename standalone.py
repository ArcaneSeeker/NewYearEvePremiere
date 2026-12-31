"""Standalone entry point. Leave the console open while the player is running."""
import ctypes
import sys
import webbrowser
from http.server import ThreadingHTTPServer

import app


class PlayerHandler(app.Handler):
    def log_request(self, code='-', size='-'):
        pass


def main():
    kernel = ctypes.windll.kernel32
    kernel.SetConsoleTitleW('NewYearEvePremiere')
    with ThreadingHTTPServer(('127.0.0.1', 0), PlayerHandler) as server:
        url = f'http://127.0.0.1:{server.server_port}/'
        print('NewYearEvePremiere', url, flush=True)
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

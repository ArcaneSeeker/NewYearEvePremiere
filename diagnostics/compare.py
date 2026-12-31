import platform
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
import app

class Diagnostic(app.Handler):
 def log_message(self,*a):pass
 def do_GET(self):
  if self.path not in ('/test','/wide'):return super().do_GET()
  code=(here/('compare-wide.js' if self.path=='/wide' else 'compare.js')).read_text('utf-8-sig').replace('PYVER',platform.python_version())
  body=(app.root/'web'/'index.html').read_text('utf-8-sig').replace('</script>',code+'</script>').encode()
  self.send_response(200)
  self.send_header('Content-Type','text/html; charset=utf-8')
  self.send_header('Content-Length',str(len(body)))
  self.end_headers()
  self.wfile.write(body)
if __name__=='__main__':
 print(platform.python_version(),sys.argv[1],flush=True)
 app.ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1])),Diagnostic).serve_forever()

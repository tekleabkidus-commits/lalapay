from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import mimetypes

ROOT = Path(__file__).resolve().parent
APPS = ('agent-portal', 'backoffice', 'iframe-checkout', 'saas-admin')
FILES = {'/': ROOT / 'index.html'}
for app in APPS:
    directory = ROOT / 'built' / app / 'dist'
    FILES[f'/{app}/'] = directory / 'index.html'
    for asset in (directory / 'assets').iterdir():
        key = '/assets/' + asset.name
        if key in FILES and FILES[key].read_bytes() != asset.read_bytes():
            raise RuntimeError('Conflicting build asset')
        FILES[key] = asset


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.respond(True)

    def do_HEAD(self):
        self.respond(False)

    def respond(self, body):
        path = urlsplit(self.path).path
        if path == '/favicon.ico':
            self.send_response(204)
            self.end_headers()
            return
        file = FILES.get(path)
        if file is None:
            self.send_error(404)
            return
        data = file.read_bytes()
        content_type = mimetypes.guess_type(file.name)[0] or 'application/octet-stream'
        if file.suffix == '.js':
            content_type = 'text/javascript'
        self.send_response(200)
        self.send_header('Content-Type', content_type + ('; charset=utf-8' if file.suffix in ('.html', '.css', '.js') else ''))
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        if body:
            self.wfile.write(data)


if __name__ == '__main__':
    print('LalaPay UI review: http://127.0.0.1:4870/', flush=True)
    ThreadingHTTPServer(('127.0.0.1', 4870), Handler).serve_forever()

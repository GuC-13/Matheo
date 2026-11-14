#!/usr/bin/env python3
"""Lokaler Testserver für Matheo:  python3 werkstatt/server.py [Port]

Wie «python3 -m http.server», aber mit Range-Anfragen. Ohne sie kann man im Video
nicht springen (Schritt-Knöpfe), und Safari/iPad spielt MP4 gar nicht ab.
"""
import http.server, os, re, sys

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=APP, **kw)

    def send_head(self):
        self._bereich = None
        m = re.fullmatch(r'bytes=(\d*)-(\d*)', self.headers.get('Range', '').strip())
        pfad = self.translate_path(self.path)
        if not m or not os.path.isfile(pfad) or not (m.group(1) or m.group(2)):
            return super().send_head()
        gross = os.path.getsize(pfad)
        if m.group(1):
            start, ende = int(m.group(1)), int(m.group(2)) if m.group(2) else gross - 1
        else:
            start, ende = max(0, gross - int(m.group(2))), gross - 1
        ende = min(ende, gross - 1)
        if start > ende:
            self.send_error(416)
            return None
        f = open(pfad, 'rb')
        f.seek(start)
        self._bereich = ende - start + 1
        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(pfad))
        self.send_header('Content-Range', f'bytes {start}-{ende}/{gross}')
        self.send_header('Content-Length', str(self._bereich))
        self.send_header('Accept-Ranges', 'bytes')
        self.end_headers()
        return f

    def copyfile(self, quelle, ziel):
        if self._bereich is None:
            return super().copyfile(quelle, ziel)
        rest = self._bereich
        while rest > 0:
            stueck = quelle.read(min(65536, rest))
            if not stueck:
                break
            ziel.write(stueck)
            rest -= len(stueck)

    def end_headers(self):
        if self.command == 'GET' and getattr(self, '_bereich', None) is None:
            self.send_header('Accept-Ranges', 'bytes')
        super().end_headers()


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8790
    print(f'Matheo läuft auf http://localhost:{port}')
    http.server.ThreadingHTTPServer(('', port), Handler).serve_forever()

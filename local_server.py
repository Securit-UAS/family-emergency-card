"""Local-only studio server. No request logging or external network calls."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os, io, base64, re, webbrowser, threading
import qrcode
os.chdir(Path(__file__).resolve().parent)
PORT=8765
HOST=f"127.0.0.1:{PORT}"
ALLOWED={"studio.html","studio.js","studio.css","style.css","crypto.js"}
class Handler(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
    def do_GET(self):
        if self.headers.get("Host") != HOST or self.path.lstrip("/") not in ALLOWED:
            self.send_error(403); return
        super().do_GET()
    def end_headers(self):
        self.send_header("Cache-Control","no-store")
        self.send_header("X-Content-Type-Options","nosniff")
        super().end_headers()
    def do_POST(self):
        if self.path!="/qr" or self.headers.get("Host")!=HOST or self.headers.get("Origin")!="http://"+HOST:
            self.send_error(403); return
        try:
            n=int(self.headers.get("Content-Length","0"))
            if not 0<n<512: raise ValueError()
            url=self.rfile.read(n).decode("ascii")
            if not re.fullmatch(r"https://securit-uas\.github\.io/family-emergency-card/#id=[a-f0-9]{32}&key=[a-f0-9]{32}",url): raise ValueError()
            qr=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,box_size=10,border=4)
            qr.add_data(url); qr.make(fit=True)
            buf=io.BytesIO(); qr.make_image(fill_color="black",back_color="white").save(buf,format="PNG")
            data=b"data:image/png;base64,"+base64.b64encode(buf.getvalue())
            self.send_response(200); self.send_header("Content-Type","text/plain"); self.send_header("Content-Length",str(len(data))); self.end_headers(); self.wfile.write(data)
        except Exception: self.send_error(400)
if __name__=="__main__":
    server=ThreadingHTTPServer(("127.0.0.1",PORT),Handler)
    print("FEI local studio: http://"+HOST+"/studio.html — Ctrl-C to stop.")
    threading.Timer(.5,lambda:webbrowser.open("http://"+HOST+"/studio.html")).start()
    try: server.serve_forever()
    except KeyboardInterrupt: server.server_close()

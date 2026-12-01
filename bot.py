import os, time, json, threading, urllib.request, urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer
TOKEN = os.environ.get("BOT_TOKEN", "").replace(" ", "").strip()
GKEY = os.environ.get("GEMINI_KEY", "").replace(" ", "").strip()
class KeepAlive(BaseHTTPRequestHandler):
    def do_GET(self): self.send_response(200); self.end_headers(); self.wfile.write(b"RASEL AI 24/7 LIVE")
    def do_HEAD(self): self.send_response(200); self.end_headers()
    def log_message(self, *a): return
threading.Thread(target=lambda: HTTPServer(("0.0.0.0", int(os.environ.get("PORT", 10000))), KeepAlive).serve_forever(), daemon=True).start()
def reply_ai(t):
    if GKEY:
        for m in ["gemini-2.5-flash", "gemini-2.0-flash", "gemini-1.5-flash"]:
            try:
                u = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={GKEY}"
                d = json.dumps({"contents":[{"parts":[{"text":f"তুমি RASEL স্যারের তৈরি RASEL AI রোবট। সংক্ষেপে সুন্দর বাংলায় উত্তর দাও: {t}"}]}]}).encode()
                r = urllib.request.Request(u, data=d, headers={"Content-Type":"application/json"})
                return json.loads(urllib.request.urlopen(r, timeout=10).read().decode())["candidates"][0]["content"]["parts"][0]["text"]
            except Exception: pass
    if "কে" in t or "নাম" in t: return "আসসালামু আলাইকুম! আমি RASEL স্যারের তৈরি ২৪ ঘণ্টার ক্লাউড AI রোবট (RASEL AI)!"
    return f"জি রাসেল স্যার! ক্লাউড সার্ভার থেকে বলছি, আপনার মেসেজ পেয়েছি: {t}"
off = 0
while True:
    try:
        if TOKEN:
            res = json.loads(urllib.request.urlopen(f"https://api.telegram.org/bot{TOKEN}/getUpdates?offset={off}&timeout=10", timeout=15).read().decode()).get("result", [])
            for u in res:
                off = u["update_id"] + 1
                m = u.get("message", {})
                cid, txt = m.get("chat", {}).get("id"), m.get("text", "")
                if cid and txt:
                    urllib.request.urlopen(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data=urllib.parse.urlencode({"chat_id":cid, "text":reply_ai(txt)}).encode(), timeout=10)
        else: time.sleep(5)
    except Exception: time.sleep(3)

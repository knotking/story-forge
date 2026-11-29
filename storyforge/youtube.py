"""Post a finished film to YouTube. NOT YET TRIED AGAINST A REAL ACCOUNT - it needs credentials only you can create.

One-time setup (about ten minutes, in a browser):
  1. https://console.cloud.google.com -> create a project -> enable "YouTube Data API v3".
  2. APIs & Services -> OAuth consent screen: External, add yourself as a test user.
  3. Credentials -> Create credentials -> OAuth client ID -> Desktop app -> download the JSON.
  4. Save that file as ~/.config/storyforge/youtube_client.json
  5. Run `storyforge youtube-login` and approve access in the browser.

Uploads are private unless you pass --public. Until Google has verified your project, it keeps uploads private anyway.
Nothing is ever posted except by the `post` command or the studio's "Post to YouTube" button.
"""
import http.server, json, os, secrets, urllib.parse, urllib.request, webbrowser

CONFIG = os.path.expanduser("~/.config/storyforge")
CLIENT = os.path.join(CONFIG, "youtube_client.json"); TOKEN = os.path.join(CONFIG, "youtube_token.json")
SCOPE = "https://www.googleapis.com/auth/youtube.upload"


def ready():
    return os.path.exists(CLIENT) and os.path.exists(TOKEN)


def _client():
    if not os.path.exists(CLIENT):
        raise RuntimeError(f"YouTube is not set up: {CLIENT} is missing. See the steps at the top of storyforge/youtube.py.")
    d = json.load(open(CLIENT)); return d.get("installed") or d.get("web") or d


def _post(url, fields):
    req = urllib.request.Request(url, urllib.parse.urlencode(fields).encode(), {"Content-Type": "application/x-www-form-urlencoded"})
    return json.load(urllib.request.urlopen(req, timeout=60))


def login(port=8766):
    """Open the browser for Google's consent page and save the resulting token on this computer."""
    c = _client(); state = secrets.token_urlsafe(16); redirect = f"http://127.0.0.1:{port}"; got = {}

    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a): pass

        def do_GET(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query); got.update({k: v[0] for k, v in q.items()})
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers()
            self.wfile.write(b"<p>story-forge is connected to YouTube. You can close this tab.</p>")
    url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({"client_id": c["client_id"], "redirect_uri": redirect,
        "response_type": "code", "scope": SCOPE, "access_type": "offline", "prompt": "consent", "state": state})
    srv = http.server.HTTPServer(("127.0.0.1", port), H); print("Opening your browser to sign in to Google...\n", url); webbrowser.open(url)
    while "code" not in got and "error" not in got: srv.handle_request()
    srv.server_close()
    if got.get("state") != state or "code" not in got: raise RuntimeError("Sign-in was cancelled or did not match: " + str(got.get("error", "")))
    tok = _post(c.get("token_uri", "https://oauth2.googleapis.com/token"), {"code": got["code"], "client_id": c["client_id"],
                "client_secret": c["client_secret"], "redirect_uri": redirect, "grant_type": "authorization_code"})
    os.makedirs(CONFIG, exist_ok=True)
    with open(os.open(TOKEN, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as f: json.dump(tok, f)
    print("Connected. Token saved to", TOKEN)


def _access_token():
    c = _client()
    if not os.path.exists(TOKEN): raise RuntimeError("Not signed in to YouTube yet: run `storyforge youtube-login`.")
    tok = json.load(open(TOKEN))
    return _post(c.get("token_uri", "https://oauth2.googleapis.com/token"), {"client_id": c["client_id"], "client_secret": c["client_secret"],
                 "refresh_token": tok["refresh_token"], "grant_type": "refresh_token"})["access_token"]


def upload(video, title, description, tags=(), public=False, shorts=False):
    """Upload one video. Returns its watch URL."""
    access = _access_token(); size = os.path.getsize(video)
    meta = {"snippet": {"title": title[:100], "description": description[:4900], "tags": list(tags)[:30], "categoryId": "1"},
            "status": {"privacyStatus": "public" if public else "private", "selfDeclaredMadeForKids": False}}
    req = urllib.request.Request("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status", json.dumps(meta).encode(),
                                 {"Authorization": "Bearer " + access, "Content-Type": "application/json; charset=UTF-8",
                                  "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    session = urllib.request.urlopen(req, timeout=60).headers["Location"]
    with open(video, "rb") as f:
        put = urllib.request.Request(session, f.read(), {"Authorization": "Bearer " + access, "Content-Type": "video/mp4", "Content-Length": str(size)}, method="PUT")
        vid = json.load(urllib.request.urlopen(put, timeout=1800))["id"]
    return f"https://youtu.be/{vid}" if not shorts else f"https://www.youtube.com/shorts/{vid}"

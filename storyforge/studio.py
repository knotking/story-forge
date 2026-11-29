"""story-forge studio: a local browser workspace for a story - script, timeline, previews, render, ask Claude.

    python3 -m storyforge studio        then open http://127.0.0.1:8765

Serves only on this machine (127.0.0.1). Long jobs (voices, build, stills, render, Claude edits) run one at a time.
"""
import json, mimetypes, os, re, shutil, subprocess, sys, threading, time, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import castinfo, share, timing, tts

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORIES = os.path.join(REPO, "stories")
NAME = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
JOB = {"running": False, "title": "", "log": "", "code": None, "story": ""}
LOCK = threading.Lock()


def sdir(name):
    if not NAME.match(name) or not os.path.isfile(os.path.join(STORIES, name, "story.json")):
        raise KeyError(name)
    return os.path.join(STORIES, name)


def chat_path(name):
    return os.path.join(sdir(name), "build", "chat.json")


def chat_load(name):
    p = chat_path(name)
    return json.load(open(p)) if os.path.exists(p) else {"session": None, "messages": []}


def chat_add(name, role, text, **extra):
    c = chat_load(name); c["messages"].append({"role": role, "text": text, "time": time.time()}); c.update(extra)
    os.makedirs(os.path.dirname(chat_path(name)), exist_ok=True); json.dump(c, open(chat_path(name), "w"), indent=1)
    return c


def playable(path):
    """True once an MP4 is complete: a file still being rendered has no 'moov' section yet."""
    try:
        size = os.path.getsize(path)
        with open(path, "rb") as f:
            pos = 0
            while pos + 8 <= size:
                f.seek(pos); head = f.read(16); n = int.from_bytes(head[:4], "big"); kind = head[4:8]
                if n == 1: n = int.from_bytes(head[8:16], "big")
                if kind == b"moov": return True
                if n < 8: return False
                pos += n
    except OSError:
        pass
    return False


def load(name):
    d = sdir(name); b = os.path.join(d, "build"); cfg = json.load(open(os.path.join(d, "story.json")))
    mpath = os.path.join(b, "audio", "manifest.json"); manifest = json.load(open(mpath)) if os.path.exists(mpath) else []
    xpath = os.path.join(b, "audio", "mix.json"); mix = json.load(open(xpath)) if os.path.exists(xpath) else {}
    T, D, END = timing.timeline(manifest, cfg) if manifest else ({}, {}, 0.0)
    stills = sorted(os.listdir(os.path.join(b, "stills"))) if os.path.isdir(os.path.join(b, "stills")) else []
    video = os.path.join(b, name + ".mp4"); draft = os.path.join(b, name + "_draft.mp4")
    done = playable
    return dict(name=name, cfg=cfg, scene=open(os.path.join(d, "scene.py")).read(), fps=cfg.get("fps", 24),
                timeline=[dict(id=m["id"], voice=m["voice"], text=m["text"], start=T[m["id"]], seconds=m["seconds"]) for m in manifest],
                sfx=[dict(name=s["name"], at=s["at"]) for s in mix.get("sfx", [])], music=bool(mix.get("music")), end=END,
                chat=chat_load(name)["messages"],
                exports={k: dict(ready=playable(os.path.join(b, "export", f"{name}_{v['shape']}.mp4")), file=f"export/{name}_{v['shape']}.mp4",
                                 warnings=share.warnings(k, END) if END else []) for k, v in share.PLATFORMS.items()},
                portraits=sorted(os.listdir(os.path.join(b, "cast"))) if os.path.isdir(os.path.join(b, "cast")) else [], stills=stills, video=done(video), video_mtime=os.path.getmtime(video) if done(video) else 0,
                draft=done(draft), draft_mtime=os.path.getmtime(draft) if done(draft) else 0,
                voices_stale=[l["text"] for l in cfg.get("lines", [])] != [m["text"] for m in manifest])


def preview_frames(name):
    s = load(name); fps = s["fps"]
    fr = sorted({int(round((l["start"] + l["seconds"] / 2) * fps)) + 1 for l in s["timeline"]} | {1})
    return ",".join(map(str, fr))


def start_job(title, story, steps, on_done=None):
    with LOCK:
        if JOB["running"]:
            return False
        JOB.update(running=True, title=title, log="", code=None, story=story)

    def work():
        code = 0; outputs = []
        for cmd in steps:
            cmd = cmd() if callable(cmd) else cmd; text = ""
            JOB["log"] += f"$ {' '.join(c if len(c) < 60 else c[:57] + '...' for c in cmd[:5])}\n"
            try:
                p = subprocess.Popen(cmd, cwd=REPO, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, stdin=subprocess.DEVNULL)
                for line in p.stdout:
                    text += line; JOB["log"] = (JOB["log"] + line)[-20000:]
                code = p.wait()
            except FileNotFoundError as e:
                JOB["log"] += f"{e}\n"; code = 127
            outputs.append(text)
            if code: break
        if on_done:
            try: on_done(outputs, code)
            except Exception as e: JOB["log"] += f"{e}\n"
        JOB.update(running=False, code=code)
    threading.Thread(target=work, daemon=True).start()
    return True


def sf(*args):
    return [sys.executable, "-m", "storyforge", *args]


def claude_cmd(name, prompt, session, first):
    """Claude Code, run non-interactively on this machine against one story. One conversation per story."""
    exe = shutil.which("claude")
    if not exe:
        raise FileNotFoundError("the `claude` command (Claude Code) is not installed")
    brief = (f"You are the assistant inside story-forge studio, a chat-driven editor for narrated 3D stories. Read CLAUDE.md first. "
             f"The open story is stories/{name}: story.json holds the words, voices, music and sound effects; scene.py holds "
             f"the pictures. The person talks to you in plain words, often dictated, and does not read code. Make the change "
             f"they ask for by editing those two files, check it with `python3 -m storyforge voices {name}` and "
             f"`python3 -m storyforge stills {name} <frames>` and look at the stills. The studio re-renders the preview after "
             f"you finish, so do not render the video. Reply in two or three plain sentences: what changed, and anything that "
             f"did not work. If the request is unclear, make the most sensible choice and say what you assumed.")
    cmd = [exe, "-p", prompt if not first else f"{brief}\n\nRequest: {prompt}"]
    cmd += ["--session-id", session] if first else ["--resume", session]
    return cmd + ["--permission-mode", "acceptEdits", "--allowedTools", "Read,Edit,Write,Glob,Grep,Bash(python3 -m storyforge:*)"]


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, obj, code=200):
        body = json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)

    def body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n) or b"{}")

    def file(self, path):
        if not os.path.isfile(path):
            return self.send({"error": "not found"}, 404)
        size = os.path.getsize(path); start, end = 0, size - 1; rng = self.headers.get("Range")
        m = re.match(r"bytes=(\d*)-(\d*)", rng or "")
        if m and (m.group(1) or m.group(2)):
            if m.group(1): start = int(m.group(1)); end = int(m.group(2)) if m.group(2) else end
            else: start = max(0, size - int(m.group(2)))
            end = min(end, size - 1); self.send_response(206); self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        else:
            self.send_response(200)
        self.send_header("Content-Type", mimetypes.guess_type(path)[0] or "application/octet-stream")
        self.send_header("Accept-Ranges", "bytes"); self.send_header("Content-Length", str(end - start + 1))
        self.send_header("Cache-Control", "no-store"); self.end_headers()
        with open(path, "rb") as f:
            f.seek(start); left = end - start + 1
            while left > 0:
                chunk = f.read(min(1 << 16, left))
                if not chunk: break
                try: self.wfile.write(chunk)
                except (BrokenPipeError, ConnectionResetError): return
                left -= len(chunk)

    def do_GET(self):
        try:
            path = self.path.split("?")[0]
            if path == "/":
                return self.file(os.path.join(os.path.dirname(__file__), "studio.html"))
            if path == "/api/stories":
                names = sorted(n for n in os.listdir(STORIES) if os.path.isfile(os.path.join(STORIES, n, "story.json")))
                return self.send({"stories": names, "claude": bool(shutil.which("claude")), "presets": tts.presets(), "piper_voices": tts.piper_voices(), "kinds": castinfo.KINDS, "platforms": share.PLATFORMS, "shapes": share.SHAPES,
                                  "flite_voices": [v for v in tts.FLITE_VOICES if v != "kal"], "piper": bool(shutil.which("piper"))})
            if path == "/api/job":
                return self.send(JOB)
            m = re.fullmatch(r"/api/story/([^/]+)", path)
            if m:
                return self.send(load(m.group(1)))
            m = re.fullmatch(r"/file/([^/]+)/(.+)", path)
            if m:
                base = os.path.realpath(os.path.join(sdir(m.group(1)), "build")); target = os.path.realpath(os.path.join(base, m.group(2)))
                if not target.startswith(base + os.sep):
                    return self.send({"error": "forbidden"}, 403)
                return self.file(target)
            self.send({"error": "not found"}, 404)
        except KeyError:
            self.send({"error": "unknown story"}, 404)
        except Exception as e:
            self.send({"error": str(e)}, 500)

    def do_POST(self):
        try:
            if self.headers.get("Origin") and not re.match(r"^http://(127\.0\.0\.1|localhost)(:\d+)?$", self.headers["Origin"]):
                return self.send({"error": "forbidden"}, 403)
            path = self.path.split("?")[0]; data = self.body()
            if path == "/api/new":
                name = data.get("name", "")
                if not NAME.match(name): return self.send({"error": "use letters, numbers, - and _ only"}, 400)
                if os.path.exists(os.path.join(STORIES, name)): return self.send({"error": "a story with that name exists"}, 400)
                shutil.copytree(os.path.join(os.path.dirname(__file__), "template"), os.path.join(STORIES, name))
                return self.send({"ok": True})
            m = re.fullmatch(r"/api/story/([^/]+)/(config|scene|run|ask|newchat|sample)", path)
            if not m:
                return self.send({"error": "not found"}, 404)
            name, what = m.group(1), m.group(2); d = sdir(name)
            if what == "sample":
                out = os.path.join(d, "build", "audio"); os.makedirs(out, exist_ok=True)
                with LOCK:
                    tts.say((data.get("text") or "Hello! This is how I sound in your story.")[:300], os.path.join(out, "_sample.wav"), data["voice"])
                return self.send({"ok": True, "url": f"/file/{name}/audio/_sample.wav?t={time.time()}"})
            if what == "newchat":
                if os.path.exists(chat_path(name)): os.remove(chat_path(name))
                return self.send({"ok": True})
            if what == "config":
                json.dump(data["cfg"], open(os.path.join(d, "story.json"), "w"), indent=2); return self.send({"ok": True})
            if what == "scene":
                compile(data["scene"], "scene.py", "exec")
                open(os.path.join(d, "scene.py"), "w").write(data["scene"]); return self.send({"ok": True})
            if what == "run":
                steps = {"voices": [sf("voices", name)], "cast": [sf("cast", name)],
                         "preview": [sf("voices", name), sf("build", name), lambda: sf("stills", name, preview_frames(name)), sf("draft", name)],
                         "render": [sf("voices", name), sf("build", name), sf("render", name)]}.get(data.get("cmd"))
                if data.get("cmd", "").startswith("export:") and data["cmd"][7:] in share.PLATFORMS:
                    steps = [sf("voices", name), sf("build", name), sf("export", name, data["cmd"][7:], "--reuse")]
                if not steps: return self.send({"error": "unknown command"}, 400)
                return self.send({"ok": start_job(data["cmd"], name, steps)})
            if what == "ask":
                prompt = data.get("prompt", "").strip()
                if not prompt: return self.send({"error": "empty request"}, 400)
                if JOB["running"]: return self.send({"error": "still working on the previous request"}, 409)
                c = chat_load(name); first = not c.get("session"); session = c.get("session") or str(uuid.uuid4())

                def done(outputs, code, name=name):
                    reply = "\n".join(l for l in (outputs[0] if outputs else "").splitlines() if not l.startswith("Warning:")).strip() or "(no reply)"
                    if code and len(outputs) > 1: reply += "\n\nThe preview could not be rebuilt after this change; see the log."
                    chat_add(name, "claude", reply[-4000:])
                steps = [claude_cmd(name, prompt, session, first), sf("voices", name), sf("build", name),
                         lambda: sf("stills", name, preview_frames(name)), sf("draft", name)]
                chat_add(name, "you", prompt, session=session)
                return self.send({"ok": start_job("claude", name, steps, done)})
        except KeyError:
            self.send({"error": "unknown story"}, 404)
        except SyntaxError as e:
            self.send({"error": f"scene.py line {e.lineno}: {e.msg}"}, 400)
        except Exception as e:
            self.send({"error": str(e)}, 500)


def serve(port=8765):
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"story-forge studio: http://127.0.0.1:{port}  (Ctrl+C to stop)")
    try: srv.serve_forever()
    except KeyboardInterrupt: pass

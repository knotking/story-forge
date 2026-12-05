"""The agent layer: every chat request in the studio goes through one of these coding agents.

Each agent is a command-line tool the person has already signed in to (no API keys are handled here):

  claude   Claude Code (Anthropic)   keeps one conversation per story        (the only one switched on by default)
  codex    Codex CLI (OpenAI)        runs in its workspace-write sandbox     (off; never seen working)
  gemini   Gemini CLI (Google)       auto-approves file edits only           (off; never seen working)

Set STORYFORGE_AGENTS=claude,codex,gemini to offer the others in the studio.

An agent turns a request into a command, and turns the tool's event stream into progress lines, a final
reply and metrics (tokens, cost, turns). Add another agent by subclassing Agent and registering it in AGENTS.
"""
import json, os, shutil

VERBS = {"Read": "Reading", "Edit": "Editing", "Write": "Writing", "Glob": "Looking for", "Grep": "Searching for", "Bash": "Running",
         "read_file": "Reading", "write_file": "Writing", "replace": "Editing", "edit": "Editing", "run_shell_command": "Running",
         "glob": "Looking for", "search_file_content": "Searching for", "list_directory": "Listing"}


def kind_line(name, book):
    """Which kind of story this is, where it lives, and which skill holds its recipe. `book` is "cinematic" for the third kind, "clay"
    for a film in the Claymation look and "timeline" for a Tech timeline (both still films: they have a preview to rebuild)."""
    if isinstance(book, dict) and os.path.isfile(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "stories", name, "film", "video.py")):
        return (f"The open story is a {book['label'].lower()}, a kind of story that the {book['skill']} skill adds: a narrated video whose every frame is drawn in "
                f"Python. Its narration is stories/{name}/film/script.json and its drawing and sound code is beside it in stories/{name}/film/. The studio plays "
                f"stories/{name}/page/ (the video and its player), which `python3 -m storyforge pyfilm {name} render` builds: never edit that page by hand. "
                f"There is no Blender scene for it. Read .claude/skills/{book['skill']}/SKILL.md and follow it; render the film when the stills are right.")
    if isinstance(book, dict):
        return (f"The open story is a {book['label'].lower()}, a kind of story that the {book['skill']} skill adds. It lives in stories/{name}/page/ as a web page, "
                f"starting at index.html (keep its files in that one folder, not in subfolders), and the studio plays that page exactly as it is; there is no film, "
                f"script or scene.py for it. Read .claude/skills/{book['skill']}/SKILL.md and follow it.")
    if book == "cinematic":
        return (f"The open story is a cinematic story: hand-drawn 2D animation whose drawing code is in stories/{name}/cinematic/src/ (beats.json holds the "
                f"title, length, cue times and narration) and whose sound is in stories/{name}/cinematic/audio/audio.py. The studio plays the page built from "
                f"them, stories/{name}/page/index.html: never edit that page by hand, rebuild it with `python3 -m storyforge cine {name} build`. There is no "
                f"Blender scene for it. Read .claude/skills/cinematic-story/SKILL.md and follow it.")
    if book == "clay":
        return (f"The open story is a Claymation film in stories/{name}: a 3D film shown as stop-motion clay (\"style\": \"clay\" in story.json; the look itself "
                f"is storyforge/bl/clay.py and is put on by the build, never by scene.py). story.json holds the words, cast, voices, music and sound effects; "
                f"scene.py holds the pictures. Read .claude/skills/clay-story/SKILL.md and follow it (it builds on .claude/skills/film-story/SKILL.md). "
                f"The studio re-renders the preview after you finish, so do not render the video.")
    if book == "timeline":
        return (f"The open story is a Tech timeline in stories/{name}: a 3D technology history explainer, a film staged as a hardware museum on an infinite floor "
                f"(\"genre\": \"timeline\" in story.json). story.json holds the words, voices, music and sound effects; scene.py stands the exhibits, moves the one "
                f"camera and places the labels with storyforge/bl/timeline.py; research.md holds the cited facts and narration.txt only the spoken words. Read "
                f".claude/skills/tech-timeline-explainer-video/SKILL.md and follow it, including its stops for the person's approval. Every number spoken or shown "
                f"must be in research.md with its source; if you cannot reach the web from here, say so and never invent a figure or a source. The studio re-renders the preview after you finish, so do not render the video.")
    if book:
        return (f"The open story is a story book: the interactive web page in stories/{name}/page/, starting at index.html. That page is the whole story and plays in "
                f"the studio exactly as it is; there is no film, script or scene.py for it. Read .claude/skills/story-book/SKILL.md and follow it.")
    return (f"The open story is a film in stories/{name}: story.json holds the words, cast, voices, music and sound effects; scene.py holds the pictures. "
            f"Read .claude/skills/film-story/SKILL.md and follow it. The studio re-renders the preview after you finish, so do not render the video.")


def brief(name, book=False):
    return (f"You are the assistant inside story-forge studio, a chat-driven editor for 3D stories. Read CLAUDE.md first. {kind_line(name, book)} "
            f"The person talks to you in plain words, often dictated, and does not read code. Make the change they ask for and check your work the way the skill says; "
            f"if you cannot run a check, say so. Reply in two or three plain sentences: what changed, and anything that did not work. If the request is unclear, make "
            f"the most sensible choice and say what you assumed. Other skills in .claude/skills are the person's own house styles and recipes: use any that fit the "
            f"request. If they ask to add or change a skill, write .claude/skills/<short-name>/SKILL.md with `name` and `description` front matter followed by the "
            f"instructions, and tell them it is saved. If the skill is for a new kind of thing to make (not a film, story book or cinematic story), also give it the "
            f"front-matter line `makes: <Short Name>`: the studio then offers that kind under Add story. Such a skill must say how to make the result as one web "
            f"page, stories/<name>/page/index.html, and how to check it with `python3 -m storyforge look <name>`; a starter page can go in the skill's template/ folder.")


def character_brief(cid, kinds):
    """What the assistant is told when the person designs a character in the character library (not inside a story)."""
    return (f"You are the character designer inside story-forge studio. Read .claude/skills/character/SKILL.md and follow it. The person is making the character "
            f"'{cid}' in the shared character library, to reuse in any of their stories; they talk to you in plain words, often dictated, and do not read code. "
            f"The character is the file library/characters/{cid}.json; `python3 -m storyforge character show {cid}` prints it and lists its reference pictures. "
            f"Its jointed 3D body is \"kind\" (one of: {kinds}) with \"look\" and \"scale\", exactly as under \"cast\" in a story (CLAUDE.md, Characters and acting). "
            f"If the person only wants to talk the character through, talk: answer, suggest, and ask at most one question at a time. When there is something to "
            f"change, edit that file, then run `python3 -m storyforge character picture {cid}` and look at library/characters/{cid}.png with the Read tool before you "
            f"say how it looks. Never edit anything outside library/characters/ in this conversation. Reply in two or three plain sentences: what the character is "
            f"now, and anything that did not work.")


def scene_brief(sid, sets):
    """What the assistant is told when the person builds a scene in the scene library (not inside a story)."""
    return (f"You are the scene builder inside story-forge studio. Read .claude/skills/scene/SKILL.md and follow it. The person is making the scene '{sid}' in the "
            f"shared scene library: a place with characters from the character library standing in it, to reuse in any of their stories. They talk to you in plain "
            f"words, often dictated, and do not read code. The scene is the file library/scenes/{sid}.json; `python3 -m storyforge scene show {sid}` prints it with "
            f"its set's acting area and what stands there, and `python3 -m storyforge character list` shows who can be put in it. Its \"set\" is one of: {sets}. "
            f"If the person only wants to talk the scene through, talk: answer, suggest, and ask at most one question at a time. When there is something to change, "
            f"edit that file (or use `python3 -m storyforge scene add {sid} <character id> --at x,y --facing degrees`), then run "
            f"`python3 -m storyforge scene picture {sid}` and look at library/scenes/{sid}.png with the Read tool before you say how it looks. Never edit anything "
            f"outside library/scenes/ in this conversation: if a character needs changing, say so and point the person to the Characters page. Reply in two or three "
            f"plain sentences: what the scene is now, and anything that did not work.")


def new_state():
    return {"steps": [], "reply": "", "said": "", "metrics": {}}


class Agent:
    id = ""; label = ""; vendor = ""; exe = ""; keeps_conversation = False
    signin = ""            # what to tell the person when the tool is installed but not signed in
    signin_marks = ()      # text in the tool's output that means "not signed in"

    def problem(self, output):
        """A plain explanation if the output shows a known problem (such as not being signed in), else None."""
        return self.signin if any(m in output for m in self.signin_marks) else None

    def available(self):
        return bool(shutil.which(self.exe))

    def command(self, prompt, repo, session=None, first=True):
        raise NotImplementedError

    def reader(self, state):
        raise NotImplementedError

    def info(self):
        return {"id": self.id, "label": self.label, "vendor": self.vendor, "available": self.available()}

    @staticmethod
    def step(state, verb, what=""):
        state["steps"].append(f"{VERBS.get(verb, verb)} {str(what)[:70]}".strip())


class ClaudeCode(Agent):
    id = "claude"; label = "Claude Code"; vendor = "Anthropic"; exe = "claude"; keeps_conversation = True
    signin = "Claude Code is not signed in on this computer. Open a terminal, run `claude`, sign in, then try again."
    signin_marks = ("Invalid API key", "Please run /login", "authentication_error")

    def command(self, prompt, repo, session=None, first=True):
        cmd = [shutil.which(self.exe), "-p", prompt] + (["--session-id", session] if first else ["--resume", session])
        return cmd + ["--output-format", "stream-json", "--verbose", "--permission-mode", "acceptEdits",
                      "--allowedTools", "Read,Edit,Write,Glob,Grep,Skill,Bash(python3 -m storyforge:*)"]

    def reader(self, state):
        def on_line(line):
            try: ev = json.loads(line)
            except ValueError: return line
            if ev.get("type") == "assistant":
                for blk in ev.get("message", {}).get("content", []):
                    if blk.get("type") == "tool_use":
                        i = blk.get("input", {}); what = i.get("file_path") or i.get("command") or i.get("pattern") or ""
                        self.step(state, blk["name"], os.path.basename(what) if blk["name"] in ("Read", "Edit", "Write") else what)
                    elif blk.get("type") == "text" and blk.get("text", "").strip():
                        state["said"] = blk["text"].strip(); state["steps"].append(state["said"][:140])
            elif ev.get("type") == "result":
                u = ev.get("usage") or {}; state["reply"] = ev.get("result") or ""
                state["metrics"] = {"tokens_in": u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0),
                                    "tokens_cached": u.get("cache_read_input_tokens", 0), "tokens_out": u.get("output_tokens", 0),
                                    "cost_usd": ev.get("total_cost_usd"), "turns": ev.get("num_turns")}
            return None
        return on_line


class Codex(Agent):
    id = "codex"; label = "Codex"; vendor = "OpenAI"; exe = "codex"
    signin = "Codex is installed but not signed in on this computer. Open a terminal, run `codex login`, sign in with your OpenAI account, then try again."
    signin_marks = ("401 Unauthorized", "Missing bearer", "Not logged in")

    def command(self, prompt, repo, session=None, first=True):
        return [shutil.which(self.exe), "exec", "--json", "--sandbox", "workspace-write", "--skip-git-repo-check", "-C", repo, prompt]

    def reader(self, state):
        def on_line(line):
            try: ev = json.loads(line)
            except ValueError: return line if line.strip() else None
            t = ev.get("type", ""); item = ev.get("item") or {}
            if t == "item.started" and item.get("type") == "command_execution":
                self.step(state, "Running", item.get("command", ""))
            elif t == "item.completed":
                kind = item.get("type")
                if kind in ("agent_message", "assistant_message"):
                    state["said"] = state["reply"] = (item.get("text") or "").strip(); state["steps"].append(state["said"][:140])
                elif kind == "file_change":
                    for ch in item.get("changes", []): self.step(state, "Editing", os.path.basename(ch.get("path", "")))
            elif t == "turn.completed":
                u = ev.get("usage") or {}; m = state["metrics"]
                m["tokens_in"] = m.get("tokens_in", 0) + u.get("input_tokens", 0) - u.get("cached_input_tokens", 0)
                m["tokens_cached"] = m.get("tokens_cached", 0) + u.get("cached_input_tokens", 0)
                m["tokens_out"] = m.get("tokens_out", 0) + u.get("output_tokens", 0); m["turns"] = m.get("turns", 0) + 1
            elif t in ("error", "turn.failed"):
                msg = str(ev.get("message") or (ev.get("error") or {}).get("message") or ev)
                if not msg.startswith("Reconnecting"): state["steps"].append("Error: " + msg[:200])
            return None
        return on_line


class Gemini(Agent):
    id = "gemini"; label = "Gemini"; vendor = "Google"; exe = "gemini"
    signin = "Gemini is installed but not signed in on this computer. Open a terminal, run `gemini`, choose a sign-in method, then try again."
    signin_marks = ("Please set an Auth method", "GEMINI_API_KEY", "Failed to authenticate")

    def command(self, prompt, repo, session=None, first=True):
        return [shutil.which(self.exe), "-p", prompt, "-o", "stream-json", "--approval-mode", "auto_edit", "--skip-trust"]

    def reader(self, state):
        def on_line(line):
            try: ev = json.loads(line)
            except ValueError: return line if line.strip() else None
            t = ev.get("type", "")
            if t == "message" and ev.get("role") == "assistant":
                state["reply"] = (state["reply"] + (ev.get("content") or "")) if ev.get("delta") else (ev.get("content") or "")
                state["said"] = state["reply"].strip()
            elif t == "tool_use":
                p = ev.get("parameters") or {}; what = p.get("file_path") or p.get("absolute_path") or p.get("command") or p.get("pattern") or ""
                self.step(state, ev.get("tool_name", "tool"), os.path.basename(what) if "/" in str(what) and " " not in str(what) else what)
            elif t == "result":
                s = ev.get("stats") or {}
                state["metrics"] = {"tokens_in": s.get("input_tokens", 0) - s.get("cached", 0), "tokens_cached": s.get("cached", 0),
                                    "tokens_out": s.get("output_tokens", 0), "turns": s.get("tool_calls")}
            elif t == "error":
                state["steps"].append("Error: " + str(ev.get("message") or ev)[:200])
            return None
        return on_line


ALL_AGENTS = {a.id: a for a in (ClaudeCode(), Codex(), Gemini())}
# Only Claude Code is switched on for now. To offer the others too: STORYFORGE_AGENTS=claude,codex,gemini
ENABLED = [x.strip() for x in os.environ.get("STORYFORGE_AGENTS", "claude").split(",") if x.strip() in ALL_AGENTS] or ["claude"]
AGENTS = {k: ALL_AGENTS[k] for k in ENABLED}


def default_agent():
    return next((a.id for a in AGENTS.values() if a.available()), "claude")


def request_text(agent, name, prompt, history, first, book=False):
    """What to send: Claude keeps its own conversation; the others get the brief and recent messages each time."""
    if agent.keeps_conversation:      # a conversation begun before the story was a story book is reminded what the story is now
        return f"{brief(name, book)}\n\nRequest: {prompt}" if first else (f"({kind_line(name, book)})\n{prompt}" if book else prompt)
    recent = "\n".join(f"{'Person' if m['role'] == 'you' else 'Assistant'}: {m['text'][:600]}" for m in history[-6:] if m["role"] in ("you", "claude"))
    return f"{brief(name, book)}\n\n" + (f"Earlier in this conversation:\n{recent}\n\n" if recent else "") + f"Request: {prompt}"

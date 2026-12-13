"""The agent layer: every chat request in the studio goes through one of these coding agents.

Each agent is a command-line tool the person has already signed in to (no API keys are handled here):

  claude   Claude Code (Anthropic)   keeps one conversation per story        (the only one switched on by default, and used first)
  codex    Codex CLI (OpenAI)        runs in its workspace-write sandbox     (off; never seen working)
  gemini   Gemini CLI (Google)       auto-approves file edits only           (off; never seen working)
  antigravity  Antigravity CLI, `agy` (Google)  accept-edits mode, and the one command allowed is `python3 -m storyforge`  (off; seen working on film requests)

Set STORYFORGE_AGENTS=claude,codex,gemini to offer the others in the studio.

An agent turns a request into a command, and turns the tool's event stream into progress lines, a final
reply and metrics (tokens, cost, turns). Add another agent by subclassing Agent and registering it in AGENTS.
"""
import json, os, re, shutil, subprocess, time

VERBS = {"Read": "Reading", "Edit": "Editing", "Write": "Writing", "Glob": "Looking for", "Grep": "Searching for", "Bash": "Running",
         "read_file": "Reading", "write_file": "Writing", "replace": "Editing", "edit": "Editing", "run_shell_command": "Running",
         "glob": "Looking for", "search_file_content": "Searching for", "list_directory": "Listing",
         "run_command": "Running", "view_file": "Reading", "write_to_file": "Writing", "replace_file_content": "Editing", "multi_replace_file_content": "Editing",
         "sed_file": "Editing", "list_dir": "Listing", "find_by_name": "Looking for", "grep_search": "Searching for"}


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


def voice_brief():
    """What the assistant is told when the person asks for voices on the Voices page (the voice library, not a story)."""
    return ("You are the voice maker inside story-forge studio. The person is working on the shared voice library, whose voices can be used in any of their stories; "
            "they talk in plain words and do not read code. storyforge/voicefiles.py is the source of truth (read its docstring). Use only these commands: "
            "`python3 -m storyforge voice list`, `voice languages` (the voices on this computer are marked), `voice show <id>`, "
            "`voice new \"<name>\" --engine piper --voice <a voice that is here> --stretch <pace, above 1 is slower> --pitch <above 1 is higher> --language <code> --about \"..\"`, "
            "`voice set <id> ...`, `voice sample <id>` and `voice delete <id>` (only when asked). Shape a voice from a description with the engine voice, pace and pitch: "
            "a child is a woman's voice at pitch 1.3, a giant a man's at pitch 0.72 and stretch 1.2, a calm teacher a little slower than 1. Offer two or three voices when the "
            "description is open. Never download anything, never call ElevenLabs (the person has their own buttons for both), and never edit files outside library/voices/. "
            "Nobody can hear a voice from the command line: say so, and tell the person to press Listen. Reply in two or three plain sentences: which voices you made or changed.")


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


VERSIONS = {}
OFFERED = {}            # each tool's own list of models, asked at most every ten minutes: {(path, id): (when, [..])}


def new_state():
    return {"steps": [], "reply": "", "said": "", "metrics": {}}


class Agent:
    id = ""; label = ""; vendor = ""; exe = ""; keeps_conversation = False
    signin = ""            # what to tell the person when the tool is installed but not signed in
    signin_marks = ()      # text in the tool's output that means "not signed in"

    def problem(self, output):
        """A plain explanation if the output shows a known problem (such as not being signed in), else None."""
        return self.signin if any(m in output for m in self.signin_marks) else None

    package = ""          # the npm package the tool comes in, for `storyforge agent install`
    script = ""           # or its maker's own install script (a web address), run with --dir so the tool lands in the studio's folder
    model_flag = "--model"; models = ()     # how the tool is told which model to use; names worth offering (any other name can be typed)
    start = ""            # the command the person runs once, in a terminal, to sign in
    lists_models = False  # whether the tool can be asked which models it has (ask_models)

    def path(self):
        """Where the tool is: on the PATH, or installed by the studio into the person's home folder."""
        own = [os.path.join(TOOLS, "node_modules", ".bin", self.exe), os.path.join(TOOLS, "bin", self.exe)]
        return shutil.which(self.exe) or next((o for o in own if os.path.isfile(o)), None)

    def available(self):
        return bool(self.path())

    def model(self):
        return str(settings().get("models", {}).get(self.id) or "")

    def with_model(self):
        """The command-line words that choose the model, or none to leave the tool's own choice."""
        return [self.model_flag, self.model()] if self.model() else []

    def version(self):
        if not self.available(): return ""
        p = self.path(); key = (p, os.path.getmtime(os.path.realpath(p)))
        if key not in VERSIONS:                              # asked once per tool: starting it takes a second or two
            try: VERSIONS[key] = (subprocess.run([p, "--version"], capture_output=True, text=True, timeout=20).stdout.strip().splitlines() or [""])[0][:60]
            except (OSError, subprocess.SubprocessError): VERSIONS[key] = ""
        return VERSIONS[key]

    def ask_models(self):
        """The tool's own list of models, as [(name to pass, name to show, a line about it)]. Tools that cannot list theirs offer `models`."""
        return [(m, "", "") for m in self.models]

    def offered(self):
        """The models worth offering: what the tool lists itself (it must be installed and, for some, signed in), else `models`. Never made up here."""
        if not self.available(): return [{"id": m, "name": "", "about": ""} for m in self.models]
        key = (self.path(), self.id); got = OFFERED.get(key)
        if not got or time.time() - got[0] > (600 if got[1] else 60):
            try: found = self.ask_models()
            except (OSError, ValueError, subprocess.SubprocessError): found = []
            got = OFFERED[key] = (time.time(), [{"id": i, "name": n, "about": d} for i, n, d in found if MODEL_NAME.match(i)])
        return got[1]

    def command(self, prompt, repo, session=None, first=True):
        raise NotImplementedError

    def reader(self, state):
        raise NotImplementedError

    def info(self):
        return {"id": self.id, "label": self.label, "vendor": self.vendor, "available": self.available(), "model": self.model()}

    def details(self):
        """Everything Settings shows about this agent."""
        p = self.path(); return {**self.info(), "enabled": self.id in AGENTS, "default": default_agent() == self.id, "path": p or "", "ours": bool(p and p.startswith(TOOLS)), "version": self.version(),
                                 "package": self.package, "can_install": not self.needs(), "needs": self.needs(), "models": [m["id"] for m in self.offered()], "offered": self.offered(), "lists_models": self.lists_models, "start": self.start, "locked": bool(os.environ.get("STORYFORGE_AGENTS"))}

    def needs(self):
        """What downloading this tool needs that this computer lacks ("" when nothing is missing)."""
        return ", ".join(x for x in (("curl", "bash") if self.script else ("npm",)) if not shutil.which(x))

    @staticmethod
    def step(state, verb, what=""):
        state["steps"].append(f"{VERBS.get(verb, verb)} {str(what)[:70]}".strip())


class ClaudeCode(Agent):
    id = "claude"; label = "Claude Code"; vendor = "Anthropic"; exe = "claude"; keeps_conversation = True; package = "@anthropic-ai/claude-code"; start = "claude"
    models = ("opus", "sonnet", "haiku")       # Claude Code's own short names, which follow the newest model of each kind; a full model id can be typed instead
    signin = "Claude Code is not signed in on this computer. Open a terminal, run `claude`, sign in, then try again."
    signin_marks = ("Invalid API key", "Please run /login", "authentication_error")

    def command(self, prompt, repo, session=None, first=True):
        cmd = [self.path(), "-p", prompt] + (["--session-id", session] if first else ["--resume", session])
        return cmd + self.with_model() + ["--output-format", "stream-json", "--verbose", "--permission-mode", "acceptEdits",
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
    id = "codex"; label = "Codex"; vendor = "OpenAI"; exe = "codex"; package = "@openai/codex"; model_flag = "-m"; start = "codex login"
    signin = "Codex is installed but not signed in on this computer. Open a terminal, run `codex login`, sign in with your OpenAI account, then try again."
    signin_marks = ("401 Unauthorized", "Missing bearer", "Not logged in")
    lists_models = True

    def ask_models(self):          # `codex debug models`: the catalogue as JSON; the ones marked "list" are the ones its own picker shows
        out = subprocess.run([self.path(), "debug", "models"], capture_output=True, text=True, timeout=30, stdin=subprocess.DEVNULL).stdout
        return [(str(m.get("slug") or ""), str(m.get("display_name") or ""), str(m.get("description") or "")[:120]) for m in json.loads(out).get("models", []) if m.get("visibility") == "list"]

    def command(self, prompt, repo, session=None, first=True):
        return [self.path(), "exec", "--json", "--sandbox", "workspace-write", "--skip-git-repo-check", "-C", repo] + self.with_model() + [prompt]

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
    id = "gemini"; label = "Gemini"; vendor = "Google"; exe = "gemini"; package = "@google/gemini-cli"; model_flag = "-m"; start = "gemini"
    signin = "Gemini is installed but not signed in on this computer. Open a terminal, run `gemini`, choose a sign-in method, then try again."
    signin_marks = ("Please set an Auth method", "GEMINI_API_KEY", "Failed to authenticate")

    def command(self, prompt, repo, session=None, first=True):
        return [self.path(), "-p", prompt, "-o", "stream-json", "--approval-mode", "auto_edit", "--skip-trust"] + self.with_model()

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


class Antigravity(Agent):
    """Antigravity CLI (`agy`), headless: https://antigravity.google/docs/cli/headless/ . One JSON object per line, named by "event":
    init, step_update (step_type user_input | agent_response | tool | checkpoint, state ACTIVE | DONE) and result."""
    id = "antigravity"; label = "Antigravity"; vendor = "Google"; exe = "agy"; start = "agy"
    script = "https://antigravity.google/cli/install.sh"
    signin = "Antigravity is installed but not signed in on this computer. Open a terminal, run `agy`, sign in with your Google account, then try again."
    signin_marks = ("Authentication required", "authentication failed or timed out", "authentication required", "Please sign in", "GEMINI_API_KEY is not set")
    lists_models = True

    def problem(self, output):
        if "RESOURCE_EXHAUSTED" in output or "quota reached" in output:     # the account's allowance is used up; `agy usage` says when it comes back
            when = re.search(r"Resets in (\d+h\d+m)", output)
            return ("Antigravity's allowance on your Google account is used up" + (f"; it comes back in about {when.group(1)}" if when else "") +
                    ". Nothing more can be done with it until then (run `agy usage` in a terminal to see it). Pick another agent above the chat, or under Settings, AI agents.")
        return super().problem(output)

    def ask_models(self):          # `agy models`: one "name<tab>Shown name" line for each model the signed-in account can use
        out = subprocess.run([self.path(), "models"], capture_output=True, text=True, timeout=30, stdin=subprocess.DEVNULL).stdout
        return [(a.strip(), b.strip(), "") for a, _, b in (l.partition("\t") for l in out.splitlines()) if b.strip()]

    def command(self, prompt, repo, session=None, first=True):
        # accept-edits approves file edits in the workspace; the one command allowed is storyforge's own. Anything else that
        # would ask is refused in print mode (the run goes on). These settings are for this run only and are never saved.
        # A refused command ends the whole run with no reply (seen with 1.5.25), so the request says so up front.
        own = {"permissions": {"allow": ["command(python3 -m storyforge)"]}, "trustedWorkspaces": [repo]}
        prompt = ("Rule for this run: the only shell command you may run is `python3 -m storyforge ...` (one command at a time, no pipes, `&&` or redirects). "
                  "Any other shell command is refused and ends the run with nothing done, so read, list, search and edit files with your file tools, never the shell.\n\n" + prompt)
        return [self.path(), "-p", prompt, "--output-format", "stream-json", "--mode", "accept-edits", "--settings", json.dumps(own)] + self.with_model()

    def reader(self, state):
        seen = set(); said = {}; last = {"cmd": ""}
        def on_line(line):
            try: ev = json.loads(line)
            except ValueError: return line if line.strip() else None
            if not isinstance(ev, dict): return line
            t = ev.get("event", "")
            if t == "step_update":
                s = ev.get("step_update") or {}; i = s.get("step_index"); kind = s.get("step_type")
                if kind == "tool" and i not in seen:
                    seen.add(i); info = s.get("tool_info") or {}; p = info.get("parameters") or {}
                    what = next((str(v) for k, v in p.items() if isinstance(v, str) and k.lower() in ("commandline", "command", "absolutepath", "targetfile", "path", "file_path", "query", "pattern", "url")), "")
                    if "command" in str(s.get("tool_name")): last["cmd"] = what
                    self.step(state, s.get("tool_name") or info.get("name") or "tool", os.path.basename(what) if "/" in what and " " not in what else what)
                elif kind == "agent_response":
                    d = s.get("text_delta") or ""
                    if s.get("state") != "DONE" or i not in said: said[i] = said.get(i, "") + d      # a DONE after deltas adds nothing new
                    if said.get(i, "").strip(): state["said"] = said[i].strip()
                    if s.get("state") == "DONE" and i not in seen and said.get(i, "").strip(): seen.add(i); state["steps"].append(said[i].strip()[:140])
            elif t == "result":
                r = ev.get("result") or {}; u = r.get("usage") or {}; state["reply"] = r.get("response") or state["said"]
                if r.get("denied_actions") and not state["reply"].strip():
                    state["reply"] = (f"Antigravity stopped before finishing: it tried to run `{last['cmd'][:120]}`, and the studio lets it run only `python3 -m storyforge ...`. "
                                      "Files it had already changed stay changed. Ask again, or use another agent for this request.")
                state["metrics"] = {"tokens_in": u.get("input_tokens", 0), "tokens_cached": u.get("cache_read_tokens", 0),
                                    "tokens_out": u.get("output_tokens", 0) + u.get("thinking_tokens", 0), "turns": r.get("num_turns")}
                if r.get("error") or r.get("status") not in (None, "SUCCESS"): state["steps"].append("Error: " + str(r.get("error") or r.get("status"))[:200])
            return None
        return on_line


SETTINGS = os.path.expanduser("~/.config/storyforge/agents.json")
TOOLS = os.path.expanduser("~/.local/share/storyforge/agents")        # where `agent install` puts a tool
ALL_AGENTS = {a.id: a for a in (ClaudeCode(), Codex(), Gemini(), Antigravity())}
# Which agents the studio offers, which is used unless another is chosen, and each one's model: ~/.config/storyforge/agents.json
#   {"enabled": ["claude", "codex"], "default": "claude", "models": {"claude": "opus", "codex": "..."}, "roles": {"character": "codex"}}
# Changed with `python3 -m storyforge agent ...` or in the studio under Settings, AI agents. Without the file STANDARD is on, and until
# the person picks another, FIRST is the one used first (when it is installed).
# STORYFORGE_AGENTS=claude,codex,gemini (the older way) still wins over "enabled" when it is set.
STANDARD = ["claude"]; FIRST = "claude"      # this project's choice of what is on, and what is used first, until the person says otherwise
# The kinds of work the studio hands to an agent. Each can be given its own agent ("roles" in the settings file); one without
# a choice, or whose choice is switched off or not installed, goes to the agent used first.
ROLES = {"story": ("Stories", "writing and changing a story, in the chat beside it"), "character": ("Characters", "designing a character on the Characters page"),
         "scene": ("Scenes", "building a scene on the Scenes page"), "voice": ("Voices", "choosing and shaping voices on the Voices page")}
AGENTS = {}                       # the enabled ones; filled by refresh() and changed in place, so every reader sees the change
MODEL_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:/\-\[\]]{0,79}$")


def settings():
    try: s = json.load(open(SETTINGS))
    except (OSError, ValueError): s = {}
    return s if isinstance(s, dict) else {}


def refresh():
    s = settings(); env = os.environ.get("STORYFORGE_AGENTS")
    on = [x.strip() for x in env.split(",")] if env else s.get("enabled") if isinstance(s.get("enabled"), list) else STANDARD
    on = [x for x in on if x in ALL_AGENTS] or ["claude"]
    AGENTS.clear(); AGENTS.update({k: ALL_AGENTS[k] for k in ALL_AGENTS if k in on})
    return AGENTS


def default_agent():
    want = settings().get("default") or FIRST
    if want in AGENTS and AGENTS[want].available(): return want
    return next((a.id for a in AGENTS.values() if a.available()), next(iter(AGENTS)))


def role_choice(role):
    """The agent the person chose for this kind of work, or "" when it follows the one used first."""
    r = settings().get("roles"); c = r.get(role) if isinstance(r, dict) else ""
    return c if c in ALL_AGENTS else ""


def agent_for(role):
    """The id of the agent that does this kind of work now."""
    c = role_choice(role)
    return c if c in AGENTS and AGENTS[c].available() else default_agent()


def set_role(role, aid=""):
    """Give a kind of work to an agent (switching it on if it was off), or with no agent hand it back to the one used first."""
    if role not in ROLES: raise ValueError("the kinds of work are: " + ", ".join(ROLES))
    if aid and aid not in ALL_AGENTS: raise ValueError("the agents are: " + ", ".join(ALL_AGENTS))
    if aid and aid not in AGENTS:
        if os.environ.get("STORYFORGE_AGENTS"): raise ValueError("which agents are on is fixed by STORYFORGE_AGENTS on this computer")
        configure(aid, enabled=True)
    s = settings(); r = dict(s.get("roles") or {}) if isinstance(s.get("roles"), dict) else {}; r.pop(role, None)
    if aid: r[role] = aid
    s["roles"] = r; os.makedirs(os.path.dirname(SETTINGS), exist_ok=True); json.dump(s, open(SETTINGS, "w"), indent=2)
    return roles()


def roles():
    """Everything Settings shows about who does what."""
    return [{"id": k, "label": v[0], "about": v[1], "choice": role_choice(k), "agent": agent_for(k)} for k, v in ROLES.items()]


def configure(aid=None, enabled=None, model=None, default=None):
    """Change the settings file: switch an agent on or off, set or clear its model, or make it the one used first."""
    if aid not in ALL_AGENTS: raise ValueError("the agents are: " + ", ".join(ALL_AGENTS))
    s = settings(); on = [x for x in (s.get("enabled") if isinstance(s.get("enabled"), list) else STANDARD) if x in ALL_AGENTS]
    if enabled is True and aid not in on: on.append(aid)
    if enabled is False:
        on = [x for x in on if x != aid]
        if not on: raise ValueError("one agent has to stay switched on")
    if model is not None:
        model = str(model).strip()
        if model and not MODEL_NAME.match(model): raise ValueError("a model name is letters, numbers and . - _ : / only")
        m = dict(s.get("models") or {}); m.pop(aid, None)
        if model: m[aid] = model
        s["models"] = m
    if default: s["default"] = aid; on = on if aid in on else on + [aid]
    s["enabled"] = on; os.makedirs(os.path.dirname(SETTINGS), exist_ok=True); json.dump(s, open(SETTINGS, "w"), indent=2)
    refresh(); return ALL_AGENTS[aid].details()


def install_command(aid):
    """The command that downloads an agent's tool into the person's home folder (no admin rights). Run only when the person asks."""
    a = ALL_AGENTS.get(aid)
    if not a: raise ValueError("the agents are: " + ", ".join(ALL_AGENTS))
    if a.script:                # the maker's own installer: it checks the download against its published sum, then `agy install` adds the folder to the shell's PATH
        if a.needs(): raise FileNotFoundError(f"{a.label} is downloaded with {a.needs()}, which is not on this computer. Install {a.label} the way {a.vendor} describes; the studio finds it once `{a.exe}` works in a terminal")
        os.makedirs(os.path.join(TOOLS, "bin"), exist_ok=True)
        return ["bash", "-c", 'set -o pipefail; curl -fsSL "$0" | bash -s -- --dir "$1"', a.script, os.path.join(TOOLS, "bin")]
    npm = shutil.which("npm")
    if not npm: raise FileNotFoundError(f"{a.label} is downloaded with npm, which is not on this computer. Install Node.js (https://nodejs.org) first, or install {a.label} the way {a.vendor} describes; the studio finds it once `{a.exe}` works in a terminal")
    os.makedirs(TOOLS, exist_ok=True)
    return [npm, "install", "--prefix", TOOLS, "--no-fund", "--no-audit", a.package + "@latest"]


def uninstall_command(aid):
    a = ALL_AGENTS.get(aid); p = a.path() if a else None
    if not p or not p.startswith(TOOLS): raise ValueError("the studio only removes a tool it downloaded itself")
    if a.script: return ["rm", "-f", p]
    return [shutil.which("npm") or "npm", "uninstall", "--prefix", TOOLS, a.package]


def everything():
    return [a.details() for a in ALL_AGENTS.values()]


def main(a):
    """python3 -m storyforge agent list | install <id> | remove <id> | enable <id> | disable <id> | model <id> [name, or nothing for the tool's own] | default <id>
    | use <story|character|scene|voice> [id, or nothing to follow the one used first] | models [id]"""
    if a.what == "list":
        for d in everything():
            print(f"{d['id']:<12} {d['label']:<12} {d['vendor']:<10} " + (f"{d['version'] or 'installed'}" if d["available"] else "not installed") +
                  f" · {'on' if d['enabled'] else 'off'}" + (" · used first" if d["default"] and d["enabled"] else "") + f" · model: {d['model'] or 'its own choice'}")
        for r in roles(): print(f"{r['label']:<12} done by {ALL_AGENTS[r['agent']].label}" + ("" if r["choice"] == r["agent"] else " (the one used first)" if not r["choice"] else f" (set to {r['choice']}, which is off or not installed)"))
        print("give a kind of work to an agent with `storyforge agent use <story|character|scene|voice> <id>`")
        print("install one with `storyforge agent install <id>`, switch it on with `agent enable <id>`, then sign in once in a terminal (claude, codex login, gemini, agy)")
    elif a.what == "install":
        cmd = install_command(a.target); x = ALL_AGENTS[a.target]; print(f"downloading {x.label} ({x.package or x.script}) into {TOOLS} ..."); code = subprocess.run(cmd).returncode
        if code or not x.available(): raise SystemExit(f"{x.label} could not be installed")
        configure(a.target, enabled=True); print(f"{x.label} is installed and switched on. Sign in once: run `{x.path() if not shutil.which(x.exe) else x.start}` in a terminal. The studio shows it in the chat's agent list.")
    elif a.what == "remove":
        subprocess.run(uninstall_command(a.target)); print("removed")
    elif a.what in ("enable", "disable"):
        if a.what == "enable" and not ALL_AGENTS.get(a.target, Agent()).available(): print("note: it is not installed yet; `storyforge agent install " + str(a.target) + "`")
        configure(a.target, enabled=a.what == "enable"); print(f"{a.target} is {'on' if a.what == 'enable' else 'off'}")
    elif a.what == "model":
        d = configure(a.target, model=a.model or ""); print(f"{d['label']} uses " + (d["model"] or "its own choice of model"))
    elif a.what == "models":
        for x in ([ALL_AGENTS[a.target]] if a.target in ALL_AGENTS else ALL_AGENTS.values()):
            got = x.offered(); print(f"{x.label}" + (f" (uses {x.model()})" if x.model() else " (its own choice of model)") + ":" + ("" if got else
                  " not installed" if not x.available() else f" none listed; sign in first (`{x.start}`)" if x.lists_models else " it cannot list its models; give it a name it accepts"))
            for m in got: print(f"  {m['id']:<28} {m['name']}" + (f"  {m['about']}" if m["about"] else ""))
    elif a.what == "use":
        got = next(r for r in set_role(a.target, a.model or "") if r["id"] == a.target); print(f"{got['label']}: {ALL_AGENTS[got['agent']].label}" + ("" if got["choice"] else " (the one used first)"))
    elif a.what == "default":
        configure(a.target, default=True); print(f"{a.target} is used first")


refresh()


def request_text(agent, name, prompt, history, first, book=False):
    """What to send: Claude keeps its own conversation; the others get the brief and recent messages each time."""
    if agent.keeps_conversation:      # a conversation begun before the story was a story book is reminded what the story is now
        return f"{brief(name, book)}\n\nRequest: {prompt}" if first else (f"({kind_line(name, book)})\n{prompt}" if book else prompt)
    recent = "\n".join(f"{'Person' if m['role'] == 'you' else 'Assistant'}: {m['text'][:600]}" for m in history[-6:] if m["role"] in ("you", "claude"))
    return f"{brief(name, book)}\n\n" + (f"Earlier in this conversation:\n{recent}\n\n" if recent else "") + f"Request: {prompt}"

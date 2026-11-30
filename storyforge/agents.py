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


def brief(name):
    return (f"You are the assistant inside story-forge studio, a chat-driven editor for narrated 3D stories. Read CLAUDE.md first. "
            f"The open story is stories/{name}: story.json holds the words, cast, voices, music and sound effects; scene.py holds "
            f"the pictures. The person talks to you in plain words, often dictated, and does not read code. Make the change "
            f"they ask for by editing those two files. If you are able to run commands, check your work with "
            f"`python3 -m storyforge voices {name}` and `python3 -m storyforge stills {name} <frames>` and look at the stills; "
            f"if you cannot, say so. The studio re-renders the preview after you finish, so do not render the video. Reply in two "
            f"or three plain sentences: what changed, and anything that did not work. If the request is unclear, make the most "
            f"sensible choice and say what you assumed. Skills in .claude/skills are the person's own house styles and recipes: "
            f"use any that fit the request. If they ask to add or change a skill, write .claude/skills/<short-name>/SKILL.md with "
            f"`name` and `description` front matter followed by the instructions, and tell them it is saved. "
            f"The folder library/ is the person's shared library for every story: library/characters/<id>.json (name, kind, look, voice) and "
            f"library/music/<id>.json. When they ask for a character or music 'from the library', copy that entry into this story's "
            f"story.json (the character under \"cast\", its voice under \"voices\" with the same id) rather than inventing a new one. "
            f"`python3 -m storyforge doctor` lists the voices on this computer; if it lists ElevenLabs voices and the person asks for "
            f"them, use {{\"engine\": \"elevenlabs\", \"voice\": \"<name>\"}} (their words are sent to ElevenLabs and use their credits).")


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


def request_text(agent, name, prompt, history, first):
    """What to send: Claude keeps its own conversation; the others get the brief and recent messages each time."""
    if agent.keeps_conversation:
        return prompt if not first else f"{brief(name)}\n\nRequest: {prompt}"
    recent = "\n".join(f"{'Person' if m['role'] == 'you' else 'Assistant'}: {m['text'][:600]}" for m in history[-6:] if m["role"] in ("you", "claude"))
    return f"{brief(name)}\n\n" + (f"Earlier in this conversation:\n{recent}\n\n" if recent else "") + f"Request: {prompt}"

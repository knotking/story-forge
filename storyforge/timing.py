"""Story timing shared by the command line and the Blender side (no Blender imports here)."""
import re


def timeline(manifest, cfg):
    """Return (T, D, END): start second and duration of each voice line, and the film length."""
    T, D, t = {}, {}, cfg.get("lead", 0.0)
    for m in manifest:
        t += m.get("gap", 0.6); T[m["id"]] = t; D[m["id"]] = m["seconds"]; t += m["seconds"]
    if not manifest:
        t = cfg.get("duration", 10.0)
    return T, D, t + cfg.get("tail", 1.6)


def at(expr, T, D, END):
    """Resolve a time expression: 12.5, "n3" (start of a line), "n3+1.2", "n3.end-0.5", "end-2"."""
    if isinstance(expr, (int, float)):
        return float(expr)
    m = re.fullmatch(r"\s*([A-Za-z_]\w*)(\.end)?\s*([+-]\s*[\d.]+)?\s*", expr)
    if not m:
        return float(expr)
    name, is_end, off = m.group(1), m.group(2), float((m.group(3) or "0").replace(" ", ""))
    if name == "end":
        return END + off
    if name == "start":
        return off
    return T[name] + (D[name] if is_end else 0.0) + off


def srt(manifest, T):
    def stamp(s):
        ms = int(round(s * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    return "\n".join(f"{i}\n{stamp(T[m['id']])} --> {stamp(T[m['id']] + m['seconds'])}\n{m['text']}\n"
                     for i, m in enumerate(manifest, 1))

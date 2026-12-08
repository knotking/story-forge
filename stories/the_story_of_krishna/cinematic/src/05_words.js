// ---------- words on screen: quiet captions, and subtitles for the narration ----------
// B.narration is filled in by the build from beats.json: [{ t, d, text }] with real start times and lengths.
function wrapText(g, text, maxW) {
  const out = []; let line = '';
  for (const w of String(text).split(/\s+/)) { const tryL = line ? line + ' ' + w : w; if (line && g.measureText(tryL).width > maxW) { out.push(line); line = w; } else line = tryL; }
  if (line) out.push(line); return out;
}
// caption(g, text, { x, y, size, a, col, maxW, align, weight, italic }): serif lettering with a soft dark edge so it reads on any painting
function caption(g, text, o = {}) {
  const size = o.size ?? 44, x = o.x ?? W / 2, y = o.y ?? H - 120, a = o.a ?? 1; if (a <= 0) return;
  g.save(); g.font = `${o.italic ? 'italic ' : ''}${o.weight ?? 500} ${size}px "Noto Serif Devanagari", "Noto Sans Devanagari", Georgia, "Times New Roman", serif`; g.textAlign = o.align || 'center'; g.textBaseline = 'alphabetic';
  const lines = wrapText(g, text, o.maxW ?? W * 0.74), lh = size * 1.28, y0 = y - (lines.length - 1) * lh;
  g.lineJoin = 'round'; g.globalAlpha = a;
  lines.forEach((l, i) => {
    g.strokeStyle = css(o.edge || '#1a1210', 0.55); g.lineWidth = size * 0.16; g.strokeText(l, x, y0 + i * lh);
    g.fillStyle = css(o.col || '#fff6e2'); g.fillText(l, x, y0 + i * lh);
  });
  g.restore();
}
// the line being spoken at time t, faded in and out. Set "subtitles": false in beats.json to hide them.
function subtitles(g, t) {
  if (B.subtitles === false) return;
  for (const n of B.narration || []) {
    const a = Math.min(seg(t, n.t - 0.15, n.t + 0.15), 1 - seg(t, n.t + n.d + 0.15, n.t + n.d + 0.5));
    if (a > 0) caption(g, n.text, { y: H - 78, size: 40, a });
  }
}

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
  g.save(); g.font = `${o.italic ? 'italic ' : ''}${o.weight ?? 500} ${size}px Georgia, "Times New Roman", serif`; g.textAlign = o.align || 'center'; g.textBaseline = 'alphabetic';
  const lines = wrapText(g, text, o.maxW ?? W * 0.74), lh = size * 1.28, y0 = y - (lines.length - 1) * lh;
  g.lineJoin = 'round'; g.globalAlpha = a;
  lines.forEach((l, i) => {
    g.strokeStyle = css(o.edge || '#1a1210', 0.55); g.lineWidth = size * 0.16; g.strokeText(l, x, y0 + i * lh);
    g.fillStyle = css(o.col || '#fff6e2'); g.fillText(l, x, y0 + i * lh);
  });
  g.restore();
}
// the line being spoken at time t, faded in and out. Set "subtitles": false in beats.json to hide them.
// In this film a long line is shown a sentence (or half a sentence) at a time, each for its share of the line's length, so the words
// never stand more than two rows high and stay clear of the figures' feet.
const _subParts = {};
function subParts(text) {
  if (_subParts[text]) return _subParts[text];
  let parts = text.split(/(?<=[.?!])\s+/), out = [];
  for (const p of parts) { if (p.length > 96) { const cs = [...p.matchAll(/[,:;] /g)].map(m => m.index + 1); let best = -1; for (const c of cs) if (best < 0 || Math.abs(c - p.length / 2) < Math.abs(best - p.length / 2)) best = c; if (best > 20 && best < p.length - 20) { out.push(p.slice(0, best), p.slice(best + 1)); continue; } } out.push(p); }
  const merged = []; for (const p of out) { if (merged.length && merged[merged.length - 1].length + p.length < 70) merged[merged.length - 1] += ' ' + p; else merged.push(p); }
  const tot = merged.reduce((a, p) => a + p.length + 8, 0); let acc = 0;
  return _subParts[text] = merged.map(p => { const o = { text: p, f0: acc / tot, f1: (acc + p.length + 8) / tot }; acc += p.length + 8; return o; });
}
function subtitles(g, t) {
  if (B.subtitles === false) return;
  for (const n of B.narration || []) {
    if (t < n.t - 0.2 || t > n.t + n.d + 0.6) continue;
    const ps = subParts(n.text);
    ps.forEach((p, i) => { const t0 = n.t + n.d * p.f0, t1 = n.t + n.d * p.f1, last = i === ps.length - 1;
      const a = Math.min(seg(t, t0 - (i ? 0 : 0.15), t0 + 0.15), 1 - (last ? seg(t, t1 + 0.15, t1 + 0.5) : seg(t, t1 - 0.12, t1)));
      if (a > 0) caption(g, p.text, { y: H - 70, size: 40, a }); });
  }
}

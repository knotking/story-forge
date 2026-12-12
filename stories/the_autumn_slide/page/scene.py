"""The shots of The Autumn Slide. Run by make.py inside headless Blender; the kit is dockit.py (read its docstring first).

One function per shot of shots.json, named shot_<id>. Time everything from L(i), D(i), W(i, f) and END, never typed-in seconds.
Camera looks along +Y, Z is up, units are metres. Every figure shown is in ../research.md, and every index level, percentage and chart
height is computed here from ../data/closes.csv (the one table of daily closes), never typed in.
"""
import sys, os, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dockit import *

DAY = datetime.date
SP = closes("sp500"); NQ = closes("nasdaq_composite"); DJ = closes("djia"); VX = closes("vix"); NF50 = closes("nifty50"); SX = closes("sensex"); Y10 = closes("us10y")
def on(series, y, m, d): return dict(series)[DAY(y, m, d)]
def pct(a, b): return (b / a - 1.0) * 100.0
def day_pct(series, y, m, d):
    i = [x[0] for x in series].index(DAY(y, m, d)); return pct(series[i - 1][1], series[i][1])
def num(v, places=2): return f"{v:,.{places}f}"
def sgn(v, places=1): return ("+" if v >= 0 else "−") + f"{abs(v):.{places}f}%"
def dm(d): return f"{d.day} {d.strftime('%b')}"
PEAK = max(SP, key=lambda x: x[1]); LOW = min(SP, key=lambda x: x[1]); LAST = SP[-1]; NQPEAK = max(NQ, key=lambda x: x[1]); DJPEAK = max(DJ, key=lambda x: x[1])
SRC_US = "Closes: S&P Dow Jones Indices, Nasdaq, Cboe via FRED. Checked 11 Dec 2026"
assert PEAK[0] == DAY(2026, 10, 6) and LOW[0] == DAY(2026, 11, 20) and LAST[0] == DAY(2026, 12, 11)


def shot_title():
    """An empty trading floor at night: rows of dark monitors, one left on. The title and the hook stand alone for the first seconds."""
    LOOK.update(exposure=2.6, bloom=0.3, grain=0.07, vignette=0.55)
    tf = trading_floor(lit=(-1, 7.4), fill=2.5, lit_strength=0.8)
    camera((0.55, 0.6, 1.30), (0.40, 1.8, 1.28), (-1.1, 12, 1.0), (-1.2, 12, 0.98), lens=30, fstop=2.0, focus=tf["lit"], shake=0.012)
    t1 = L(1) - 0.35
    title(CFG["title"], CFG["subtitle"], CFG["hook"], 0.3, t1, y=1.35, size=1.5, dim=0.5)
    notice(0.9, t1)
    figure(num(PEAK[1]), "S&P 500, record close, 6 October 2026", SRC_US, W(1, 0.55), L(2) - 0.3)
    figure(sgn(pct(PEAK[1], LOW[1])), "S&P 500, 6 October to 20 November 2026", SRC_US, W(2, 0.45), END - 0.3)


def shot_calm():
    """A ticker band of light along a wall: generic index names in plain type, the levels of the record day."""
    LOOK.update(exposure=1.9, bloom=0.4, grain=0.06)
    d = DAY(2026, 10, 6); tag = "6 OCT 2026"
    items = [f"S&P 500   {num(on(SP, 2026, 10, 6))}   RECORD CLOSE   {tag}", f"VIX   {num(on(VX, 2026, 10, 6))}   {tag}",
             f"NASDAQ COMPOSITE   {num(on(NQ, 2026, 10, 6))}   RECORD CLOSE   {tag}", f"DOW JONES INDUSTRIAL AVERAGE   {num(on(DJ, 2026, 10, 6))}   {tag}",
             f"US 10-YEAR TREASURY YIELD   {num(on(Y10, 2026, 10, 6))}%   {tag}"]
    ticker(items, speed=0.62, start=-0.4, strength=2.2)
    camera((-3.6, 0.2, 0.95), (-3.2, 0.15, 0.97), (1.2, 3.0, 1.85), (1.5, 3.0, 1.85), lens=35, fstop=2.0, shake=0.012)
    lower_third("The VIX", "Cboe Volatility Index: the size of swing in the S&P 500 that option prices imply", L(1) + 0.3, L(2) - 0.2)
    figure(num(on(VX, 2026, 10, 6)), "VIX close, 6 October 2026", "Cboe via FRED", W(1, 0.6), L(2) - 0.2)
    figure(num(NQPEAK[1]), "Nasdaq Composite, record close, 6 October 2026", "Nasdaq via FRED; listed as the closing record on Wikipedia's milestones page", W(2, 0.5), END - 0.3)


def shot_october():
    """A wall of screens seen out of focus, turning from green to red, behind the dark edge of a monitor."""
    LOOK.update(exposure=0.0, bloom=0.3, grain=0.07)
    screen_wall(L(0) + D(0) * 0.6, L(2) + D(2), y=9.0, cols=26, rows=12, w=0.42, h=0.25, gap=0.06, strength=0.8)
    plastic = principled("plastic", (0.012, 0.012, 0.014), 0.35)
    boxes("near", [((0.42, 1.5, 1.30), (0.50, 0.03, 0.30), 0.25), ((0.42, 1.52, 1.10), (0.05, 0.04, 0.22)), ((0.2, 1.45, 0.985), (2.4, 0.8, 0.03))], plastic)
    camera((-0.10, 0.0, 1.25), (0.12, 0.0, 1.26), (0.1, 9, 2.55), (0.2, 9, 2.5), lens=85, fstop=2.5, focus=1.5, shake=0.008)
    caption("As described in market reports of late October 2026 (Reuters, cited in research.md)", L(1) + 0.4, L(2) - 0.2, y=-3.6, size=0.24)
    oct30 = on(NQ, 2026, 10, 30)
    figure("−5.3%", "Nasdaq Composite, October 2026", "Perigon Wealth, October 2026 market commentary", L(2) + 0.2, END - 0.3)


PAPER = {"masthead": "The Daily Tally", "date": "FRIDAY, 6 NOVEMBER 2026", "edition": "MARKETS",
         "headline": ["S&P 500 falls " + f"{abs(day_pct(SP, 2026, 11, 5)):.1f}%", "in a single day"],
         "deck": f"Nasdaq Composite down {abs(day_pct(NQ, 2026, 11, 5)):.1f}% on Thursday; chip makers lead the fall"}


def shot_nov5():
    """A desk: the morning paper (an invented masthead; the headline is the verified fall), a cooling cup, a phone face down."""
    LOOK.update(exposure=0.2, bloom=0.15, grain=0.07, vignette=0.6)
    ds = desk_set(PAPER)
    camera((-0.10, -0.80, 0.60), (0.02, -0.74, 0.56), (0.03, 0.17, 0.0), (0.06, 0.18, 0.0), lens=42, fstop=2.4, focus=ds["headline"], shake=0.004)
    caption("The newspaper is a prop made for this film. Its figures are the real closes.", 0.5, L(1) - 0.3, y=-3.8, size=0.2, col=GREY)
    stat([("S&P 500", sgn(day_pct(SP, 2026, 11, 5), 2), "5 Nov 2026, close to close"), ("Nasdaq Composite", sgn(day_pct(NQ, 2026, 11, 5), 2), "its steepest one-day fall in 19 months (Chase)")],
         L(1) + 0.3, L(2) - 0.2, x=-7.0, y=3.3, source=SRC_US)
    caption("Reason given in press reports (CNBC, 5 and 6 Nov 2026): fear of limits on data-center building", L(2) + D(2) * 0.3, END - 0.3, y=-3.6, size=0.24)


def shot_spread():
    """Glass towers at dusk through a window with rain on it."""
    LOOK.update(exposure=0.0, bloom=0.35, grain=0.07)
    city_window(dusk=1.0, lights=3.0)
    camera((0.0, 0.0, 71.55), (0.10, 0.0, 71.52), (0.5, 60, 67.5), (0.5, 60, 67.2), lens=40, fstop=2.8, focus=0.56, shake=0.006)
    panel(-7.35, -3.75, 8.6, 2.75, L(1) + 0.1, END - 0.2)
    run7 = [d for d, _ in SP if DAY(2026, 11, 12) <= d <= DAY(2026, 11, 20)]; assert len(run7) == 7 and all(day_pct(SP, d.year, d.month, d.day) < 0 for d in run7)
    ys = [v for d, v in Y10 if DAY(2026, 11, 12) <= d <= DAY(2026, 11, 19)]; assert min(ys) > 5.0
    stat([("S&P 500", "7 falls in a row", "12 to 20 Nov 2026", L(1) + 0.4), ("Nikkei 225, Tokyo", "−5.1%", "20 Nov 2026", L(2) + 0.2), ("Kospi, Seoul", "−5.2%", "20 Nov 2026", L(2) + 0.7),
          ("US 10-year yield", f"{min(ys):.2f} to {max(ys):.2f}%", "12 to 19 Nov 2026", L(3) + D(3) * 0.75)], L(1), END - 0.3, y=-1.55,
         source="S&P DJI and Federal Reserve via FRED; Nikkei and Korea Exchange closes via Yahoo Finance. Checked 11 Dec 2026")


def shot_worst():
    """The worst days as objects: six red bars in a dark room, each as tall as that day's fall."""
    LOOK.update(exposure=0.3, bloom=0.45, grain=0.06)
    dark_room()
    falls = sorted(sorted(((pct(SP[i - 1][1], SP[i][1]), SP[i][0]) for i in range(1, len(SP))))[:6], key=lambda x: x[1]); k = 0.55
    ink = glow("bar_ink", (1.0, 0.86, 0.8), 2.2); dim = glow("bar_date", (0.75, 0.78, 0.82), 1.2)
    for i, (p, d) in enumerate(falls):
        x = (i - 2.5) * 1.15; h = abs(p) * k; worst = d == LOW[0]
        o = mesh_obj("bar", lambda bm: _box_from_floor(bm, 0.56, 0.56, h), glow("bar%d" % i, RED, 0.45), (x, 0, 0), smooth=False)
        grow(o, 0.3 + 0.25 * i, 1.4 + 0.25 * i)
        if worst:                                                        # the day the narrator is on burns brighter
            em = next(n for n in o.data.materials[0].node_tree.nodes if n.type == "EMISSION").inputs["Strength"]
            em.default_value = 0.45; em.keyframe_insert("default_value", frame=fr(L(1) - 0.2)); em.default_value = 1.5; em.keyframe_insert("default_value", frame=fr(L(1) + 0.8))
        a = wtext(sgn(p, 1), (x, -0.05, h + 0.34), 0.26, ink, "black", "CENTER", check=True); b = wtext(dm(d).upper(), (x, -0.05, h + 0.12), 0.15, dim, "bold", "CENTER", check=True, space=1.2)
        for t in (a, b): K(t, "scale", 0, (0.001,) * 3); K(t, "scale", 1.3 + 0.25 * i, (0.001,) * 3); K(t, "scale", 1.7 + 0.25 * i, (1, 1, 1))
        print(f"BARS {d} fall {p:.2f}% -> height {h:.3f} m ({h / abs(p):.3f} m per 1%)")
    camera((-1.5, -8.2, 1.45), (1.1, -7.9, 1.40), (0, 0, 1.25), lens=35, fstop=2.8, shake=0.012)
    caption("S&P 500: the six largest one-day falls, 1 October to 11 December 2026. Bar height is the size of the fall, from zero.", 1.0, END - 0.3, x=-7.2, y=3.75, size=0.21, ax="LEFT", col=GREY)
    figure(num(LOW[1]), f"S&P 500 close, 20 November 2026: {abs(pct(PEAK[1], LOW[1])):.1f}% below its 6 October record", SRC_US, L(1) + 0.5, W(1, 0.6), y=-2.3)
    lower_third("Correction", "A fall of 10% or more from a recent peak", W(1, 0.64), L(2) - 0.2)
    figure(num(on(VX, 2026, 11, 20)), f"VIX close, 20 November 2026 ({num(on(VX, 2026, 10, 6))} on 6 October). Nasdaq Composite: {abs(pct(NQPEAK[1], on(NQ, 2026, 11, 20))):.0f}% below its record", SRC_US, W(2, 0.5), END - 0.3, y=-2.3)


def _box_from_floor(bm, w, d, h):
    bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation((0, 0, h / 2)) @ Matrix.Diagonal((w, d, h, 1.0)))


def shot_blame():
    """Back on the floor, closer: the one screen still lit, seen across the dark desks."""
    LOOK.update(exposure=1.5, bloom=0.35, grain=0.07, vignette=0.55)
    tf = trading_floor(lit=(-1, 10.5), lit_strength=0.8); c = tf["at"]
    camera((0.55, 6.3, 1.32), (0.35, 6.9, 1.30), (c[0] + 0.75, c[1] + 0.2, 1.05), lens=58, fstop=2.0, focus=tf["lit"], shake=0.01)
    x = 0.9; y = 1.6; t1 = L(2) - 0.2
    h = text("WHAT ANALYSTS AND REPORTERS POINTED TO", x, y, 0.2, "bold", col=GREY, space=1.4); show(h, L(1), t1, dur=0.5)
    for i, (body, f) in enumerate((("Doubts about spending on AI", 0.17), ("Anthropic's record $81.3 billion share sale, 19 Nov", 0.36), ("Inflation, and expected Fed rate rises", 0.78))):
        n = text(str(i + 1), x, y - 0.75 - i * 0.72, 0.42, "display", col=SAND); o = fit(text(body, x + 0.5, y - 0.75 - i * 0.72, 0.33, "med"), 5.8)
        show(n, W(1, f), t1, dur=0.5); show(o, W(1, f) + 0.1, t1, dur=0.5)
    s = text("CNBC, 20 Nov 2026; J.P. Morgan strategists in Chase's November recap. These are attributions, not established causes.", x, y - 2.75, 0.15, "light", col=GREY); fit(s, 6.4); show(s, L(1) + 0.3, t1, dur=0.5)
    figure("about −14%", "Nvidia shares, Friday 20 November 2026", "CNBC, 20 Nov 2026", L(2) + 0.2, END - 0.3)


def _chart_x(d): return day_x(d, -3.9, 0.11)


def shot_chart():
    """The whole episode as one glowing wire in a dark room: every daily close of the S&P 500 from data/closes.csv."""
    LOOK.update(exposure=0.2, bloom=0.5, grain=0.06)
    dark_room(); base = 6800.0; per = 400.0; z0 = 0.35
    zf = lambda v: z0 + (v - base) / per
    pts = [(_chart_x(d), 0.0, zf(v)) for d, v in SP]
    for (d, v), p in zip(SP, pts):
        if d in (SP[0][0], PEAK[0], DAY(2026, 11, 5), LOW[0], DAY(2026, 11, 23), DAY(2026, 12, 3), DAY(2026, 12, 10), LAST[0]): print(f"CHART {d} close {v:.2f} -> x {p[0]:.3f} m, height {p[2]:.4f} m (floor {base:.0f} at {z0} m, {per:.0f} points per metre)")
    w = wire(pts, AMBER, 9.0, 0.013); td = W(0, 0.92); draw_on(w, 0.5, td)
    grid = glow("grid", (0.45, 0.5, 0.6), 0.5); gink = glow("grid_ink", (0.6, 0.65, 0.72), 1.0)
    for lv in (6800, 7200, 7600):
        wire([(-4.15, 0.02, zf(lv)), (4.15, 0.02, zf(lv))], (0.45, 0.5, 0.6, 1), 0.45, 0.003, name="grid%d" % lv)
        wtext(num(lv, 0), (-4.25, 0.0, zf(lv) - 0.045), 0.13, gink, "med", "RIGHT", check=True)
    for mth_, nm in ((10, "OCTOBER"), (11, "NOVEMBER"), (12, "DECEMBER")):
        wtext(nm, (_chart_x(DAY(2026, mth_, 1)) + 0.05, 0.0, 0.12), 0.11, gink, "bold", space=1.5, check=True)
        wire([(_chart_x(DAY(2026, mth_, 1)), 0.02, 0.08), (_chart_x(DAY(2026, mth_, 1)), 0.02, 0.30)], (0.45, 0.5, 0.6, 1), 0.45, 0.003, name="tick")
    ink = glow("chart_ink", (1.0, 0.9, 0.78), 2.0)
    def mark(d, label, dz, ax="CENTER", t=None, col=WHITE, dx=0.0):
        i = [x[0] for x in SP].index(d); p = pts[i]; t = 0.5 + (td - 0.5) * i / (len(SP) - 1) if t is None else t
        dot((p[0], -0.01, p[2]), col, 16.0, 0.04, t)
        o = wtext(label, (p[0] + dx, -0.02, p[2] + dz), 0.14, ink, "bold", ax, check=True, space=1.1); K(o, "scale", 0, (0.001,) * 3); K(o, "scale", t, (0.001,) * 3); K(o, "scale", t + 0.4, (1, 1, 1))
    mark(PEAK[0], f"{dm(PEAK[0]).upper()}   {num(PEAK[1])}   RECORD CLOSE", 0.16)
    mark(LOW[0], f"{dm(LOW[0]).upper()}   {num(LOW[1])}", -0.06, "RIGHT", dx=-0.14)
    mark(LAST[0], f"{dm(LAST[0]).upper()}   {num(LAST[1])}", -0.32, "RIGHT")
    mark(DAY(2026, 11, 23), "", 0.1, t=L(1) + 0.3, col=COOL); mark(DAY(2026, 12, 3), "", 0.1, t=L(2) + 0.3, col=COOL)
    camera((-0.9, -8.6, 1.75), (0.9, -8.2, 1.65), (0, 0, 1.55), lens=30, fstop=2.8, shake=0.012)
    caption("S&P 500, every daily close, 1 October to 11 December 2026. The floor of the chart is 6,800, not zero; grid lines are 400 points apart.", 1.2, END - 0.3, x=-7.2, y=3.75, size=0.21, ax="LEFT", col=GREY)
    caption("Source: S&P Dow Jones Indices via FRED (Federal Reserve Bank of St. Louis), checked 11 December 2026", 1.4, END - 0.3, x=-7.2, y=3.42, size=0.17, ax="LEFT", col=GREY)
    figure(sgn(day_pct(SP, 2026, 11, 23)), "S&P 500, Monday 23 November 2026", None, L(1) + 0.3, L(2) - 0.2, x=-7.0, y=-3.2, ax="LEFT")
    rec = (on(SP, 2026, 12, 3) - LOW[1]) / (PEAK[1] - LOW[1]) * 100
    figure(f"{rec:.0f}%", f"of the fall won back by 3 December (close {num(on(SP, 2026, 12, 3))})", None, L(2) + 0.3, END - 0.3, x=-7.0, y=-3.2, ax="LEFT")


def shot_fed():
    """A calendar strip of the two months on a dark wall, the key days lit; the camera travels to the ninth and tenth of December."""
    LOOK.update(exposure=0.4, bloom=0.45, grain=0.06)
    marks = {PEAK[0]: AMBER, DAY(2026, 11, 5): RED, LOW[0]: RED, DAY(2026, 11, 23): COOL, DAY(2026, 12, 9): WHITE, DAY(2026, 12, 10): RED}
    first = DAY(2026, 10, 1); calendar_strip(first, LAST[0], marks); X = lambda m, d: day_x(DAY(2026, m, d), 0.0, 0.11, first)
    camera((X(11, 14), -3.3, 1.50), (X(12, 4), -2.5, 1.46), (X(11, 22), 0, 1.36), (X(12, 7), 0, 1.36), lens=40, fstop=2.0, shake=0.008, ease=True)
    lower_third("9 December 2026", "The Federal Reserve raises its target range to 4.00 to 4.25%", L(1) + 0.3, W(1, 0.42))
    caption("“Inflation remains elevated.”   Federal Open Market Committee statement, 9 December 2026", W(1, 0.42), W(1, 0.72), y=-3.3, size=0.3)
    caption("Officials' projections: 9 saw two more rises in 2027, 8 saw three (as reported by CNBC, 9 Dec 2026)", W(1, 0.72), L(2) - 0.2, y=-3.3, size=0.26)
    figure(sgn(day_pct(SP, 2026, 12, 10)), "S&P 500, 10 December 2026", "The same day: US consumer prices reported up 3.7% on the year in November (CNBC, 10 Dec)", L(2) + 0.3, END - 0.3)


def shot_india():
    """Two wires from one starting point: the S&P 500 and the Nifty 50, each set to 100 on 6 October."""
    LOOK.update(exposure=0.2, bloom=0.5, grain=0.06)
    dark_room(); d0 = PEAK[0]; s0 = dict(SP)[d0]; n0 = dict(NF50)[d0]; z0 = 1.3; per = 0.09; X = lambda d: day_x(d, -4.3, 0.11)
    zf = lambda r: z0 + (r - 100.0) * per
    sp = [(X(d), 0.0, zf(v / s0 * 100)) for d, v in SP]; nf = [(X(d), 0.06, zf(v / n0 * 100)) for d, v in NF50]
    for nm, ser, base in (("S&P 500", SP, s0), ("Nifty 50", NF50, n0)):
        for d in (ser[0][0], d0, LOW[0], DAY(2026, 11, 30), ser[-1][0]): v = dict(ser)[d]; print(f"CHART {nm} {d} close {v:.2f} -> index {v / base * 100:.2f} -> height {zf(v / base * 100):.4f} m (100 at {z0} m, {per} m per point)")
    a = wire(sp, (0.62, 0.74, 1.0, 1), 4.5, 0.011, name="sp"); b = wire(nf, (1.0, 0.50, 0.10, 1), 10.0, 0.013, name="nifty"); draw_on(a, 0.4, L(1) - 0.2); draw_on(b, 0.4, L(1) - 0.2)
    gink = glow("grid_ink", (0.6, 0.65, 0.72), 1.0)
    for lv in (90, 100, 110):
        wire([(-4.5, 0.02, zf(lv)), (3.6, 0.02, zf(lv))], (0.45, 0.5, 0.6, 1), 0.7 if lv == 100 else 0.4, 0.003, name="grid%d" % lv)
        wtext(str(lv), (-4.6, 0.0, zf(lv) - 0.045), 0.13, gink, "med", "RIGHT", check=True)
    for m_, nm in ((10, "OCTOBER"), (11, "NOVEMBER"), (12, "DECEMBER")): wtext(nm, (X(DAY(2026, m_, 1)) + 0.05, 0.0, 0.06), 0.11, gink, "bold", space=1.5, check=True)
    t = L(1) - 0.2
    for pts, ser, base, nm, col, dz in ((nf, NF50, n0, "NIFTY 50", (1.0, 0.72, 0.45), 0.18), (sp, SP, s0, "S&P 500", (0.75, 0.84, 1.0), -0.21)):
        p = pts[-1]; dot((p[0], -0.01, p[2]), (*col, 1), 14.0, 0.04, t)
        o = wtext(f"{nm}   {sgn(pct(base, ser[-1][1]))}", (p[0] + 0.1, -0.02, p[2] + dz), 0.17, glow("lab" + nm, col, 2.2), "black", "RIGHT", check=True)
        K(o, "scale", 0, (0.001,) * 3); K(o, "scale", t, (0.001,) * 3); K(o, "scale", t + 0.4, (1, 1, 1))
    camera((0.9, -8.6, 1.7), (-0.6, -8.3, 1.6), (-0.35, 0, 1.45), lens=30, fstop=2.8, shake=0.012)
    caption("Both lines: the close on 6 October 2026 = 100. End labels: change from 6 October to 11 December 2026.", 1.2, END - 0.3, x=-7.2, y=3.75, size=0.21, ax="LEFT", col=GREY)
    caption("Sources: Nifty 50, NSE closes via Yahoo Finance; S&P 500, S&P Dow Jones Indices via FRED. Checked 11 December 2026", 1.4, END - 0.3, x=-7.2, y=3.42, size=0.17, ax="LEFT", col=GREY)
    nov = pct(on(NF50, 2026, 10, 30), on(NF50, 2026, 11, 30)); snov = pct(on(SX, 2026, 10, 30), on(SX, 2026, 11, 30))
    figure(sgn(nov), f"Nifty 50 in November 2026 (Sensex {sgn(snov)})", None, L(1) + 0.3, W(1, 0.55), x=-7.0, y=-3.0, ax="LEFT")
    figure("over Rs 1.5 lakh crore", "net foreign buying of Indian shares in November 2026, the most in any month", "NSDL data, as reported by Business Today, 8 Dec 2026", W(1, 0.58), L(2) - 0.2, x=-7.0, y=-3.0, ax="LEFT", size=0.7)
    c1 = caption("“India has long been seen as an anti-AI market.”", L(2) + 0.2, END - 0.3, y=-2.9, size=0.36, font="serif", col=SAND)
    caption("Prateek Agrawal, Motilal Oswal AMC, quoted in Business Today, 8 December 2026", L(2) + 0.4, END - 0.3, y=-3.3, size=0.19, col=GREY)


def shot_close():
    """The same window, later: night, the city lit, where things stand on the last day there is data for, then the title and the credits."""
    LOOK.update(exposure=0.3, bloom=0.4, grain=0.07)
    city_window(dusk=0.22, lights=4.0, seed=9, lit=0.13, rain=0.55)
    camera((0.25, 0.0, 71.55), (0.10, 0.0, 71.5), (-0.3, 60, 66.5), (-0.3, 60, 66.8), lens=40, fstop=2.8, focus=0.56, shake=0.006)
    panel(-7.35, -3.35, 12.6, 5.1, L(0) + 0.1, W(1, 0.2) + 0.1); panel(-7.35, -1.75, 7.6, 2.85, L(1) + 0.1, L(2) - 0.2)
    t1 = W(1, 0.2); f = lambda ser, peak: f"{abs(pct(peak, ser[-1][1])):.1f}% below"
    h = text("AS OF FRIDAY 11 DECEMBER 2026", -7.0, 1.3, 0.24, "bold", col=SAND, space=1.5); show(h, L(0) + 0.2, t1, dur=0.5)
    stat([("S&P 500", num(LAST[1]), f(SP, PEAK[1]) + " its 6 October record"), ("Nasdaq Composite", num(NQ[-1][1]), f(NQ, NQPEAK[1]) + " its 6 October record"),
          ("Dow Jones Industrial Avg", num(DJ[-1][1]), f(DJ, DJPEAK[1]) + f" its {dm(DJPEAK[0])} close, its highest in this period"),
          ("Nifty 50", num(NF50[-1][1]), f"{pct(on(NF50, 2026, 10, 6), NF50[-1][1]):.1f}% above its 6 October close"), ("Sensex", num(SX[-1][1]), f"{pct(on(SX, 2026, 10, 6), SX[-1][1]):.1f}% above its 6 October close")],
         L(0) + 0.4, t1, y=0.55, step=0.66, size=0.4, source="Closes: S&P DJI and Nasdaq via FRED and Yahoo Finance; NSE and BSE via Yahoo Finance. Checked 11 December 2026")
    t2 = L(2) - 0.3; h2 = text("NOT KNOWN", -7.0, 0.6, 0.24, "bold", col=SAND, space=1.5); show(h2, L(1) + 0.2, t2, dur=0.5)
    for i, (body, fr_) in enumerate((("Whether the spending on AI will pay off", 0.12), ("How far interest rates will rise", 0.52), ("Whether the fall is over", 0.78))):
        o = text(body, -7.0, -0.1 - i * 0.6, 0.36, "serif"); show(o, W(1, fr_), t2, dur=0.6)
    title(CFG["title"], CFG["subtitle"], None, L(2), END + 2, y=1.2, size=1.25, dim=0.55)
    big = text(CFG["notice"].upper(), 0, -1.2, 0.34, "bold", col=SAND, ax="CENTER", space=1.4); show(big, L(2) + 0.5, END + 2, dur=0.6)
    credit(CFG["credits"], L(2) + 1.2, y=-2.6, size=0.19)


run(globals(), samples=16)

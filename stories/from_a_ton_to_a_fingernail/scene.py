"""From a Ton to a Fingernail: the history of data storage as a Tech timeline (storyforge/bl/timeline.py).

Seven exhibits along +X: punched card (1928), tape drive (1952), the first hard disk drive (1956), floppy (1971), compact disc (1982),
flash chip (1984) and memory card (2005). Every figure shown here is in research.md with its source. All times come from the line ids.
True size: the 1956 drive, its disks and the figure beside it. Everything small is enlarged, and the labels say so.
"""
import math, random

from storyforge.bl.kit import *
from storyforge.bl import timeline as tm

X = dict(card=0.0, tape=7.0, drive=15.0, floppy=23.0, cd=30.0, flash=37.0, micro=44.0)
DRIVES = 533_333          # 2 TB / 3.75 MB, see research.md


def upright(thing):
    """Turn something built flat in X-Y (facing up) to face the camera side."""
    thing.rotation_euler = (math.radians(90), 0, 0)
    return thing


def build(story):
    tl = tm.Timeline(story, lens=42)
    E = tm.ERA
    cream = mat("Card_Paper", "#ead9ac", 0.0, 0.75); hole = mat("Card_Hole", "#2a2418", 0.0, 0.9); faint = mat("Card_Print", "#b79c66", 0.0, 0.8)
    steel = mat("Steel", "#c3cbd4", 0.85, 0.3); dark = mat("Dark", "#1a1f26", 0.35, 0.4); black = mat("Black", "#0e1115", 0.1, 0.55)
    grey = mat("Cabinet", "#8b96a3", 0.45, 0.4); pale = mat("Pale", "#d5dbe2", 0.3, 0.45); gold = mat("Gold", "#e9b949", 1.0, 0.28)
    brown = mat("Tape_Brown", "#6b4028", 0.25, 0.35); green = mat("Board", "#1d7a56", 0.15, 0.45); white = tm.glow("Ink_White", "#f2f6fa")
    rnd = random.Random(11)

    # ------------------------------------------------------------ 1928: the punched card
    ex_card = tl.exhibit("card", X["card"], E[0], year="1928", plinth=(3.2, 1.4, 0.5))
    W, H = 2.8, 2.8 * 3.25 / 7.375                                    # the shape of the real card, 7 3/8 by 3 1/4 inches
    card = empty("Card", (0, 0, 0.2), ex_card.root)
    outline = [(-W / 2, 0), (W / 2, 0), (W / 2, H), (-W / 2 + 0.17, H), (-W / 2, H - 0.17)]
    upright(tm.prism("Card_Sheet", outline, -0.012, 0.012, cream, card))
    cw, rh = (W - 0.2) / 80, (H - 0.22) / 10
    punched = bmesh.new(); printed = bmesh.new()
    for c in range(80):
        x = -W / 2 + 0.1 + (c + 0.5) * cw; digit = rnd.randrange(10)       # one digit punched in each column
        for r in range(10):
            z = H - 0.13 - (r + 0.5) * rh
            if r == digit: add_box(punched, (x - cw * 0.3, x + cw * 0.3), (-0.0145, -0.012), (z - rh * 0.34, z + rh * 0.34))
            else: add_box(printed, (x - cw * 0.14, x + cw * 0.14), (-0.0132, -0.012), (z - rh * 0.1, z + rh * 0.1))
    obj("Card_Holes", punched, hole, parent=card); obj("Card_Digits", printed, faint, parent=card)
    for sx in (-1.0, 1.0): tm.slab(f"Card_Foot_{sx}", (sx - 0.1, sx + 0.1), (-0.09, 0.09), (0.0, 0.215), dark, ex_card.root)
    for i in range(22):                                                # a stack of more of them
        j = rnd.uniform(-0.012, 0.012)
        box(f"Card_Stack_{i}", (0.62 + j, 1.42 + j), (-0.62, -0.28), (i * 0.007, i * 0.007 + 0.0058), cream, ex_card.root)
    m_top = ex_card.marker("columns", (-0.55, -0.02, 0.2 + H)); m_hole = ex_card.marker("hole", (0.45, -0.02, 0.2 + H * 0.5))

    # ------------------------------------------------------------ 1952: magnetic tape
    ex_tape = tl.exhibit("tape", X["tape"], E[1], year="1952", plinth=(2.4, 1.4, 0.2))
    r = ex_tape.root
    tm.slab("Tape_Case", (-0.68, 0.68), (0.0, 0.55), (0, 2.05), grey, r, bevel=0.05)
    tm.slab("Tape_Front", (-0.6, 0.6), (-0.03, 0.02), (0.1, 1.97), dark, r, bevel=0.015)
    reels = []
    for i, (sx, fill) in enumerate(((-0.31, 0.235), (0.31, 0.15))):
        face = upright(empty(f"Reel_{i}_Face", (sx, -0.07, 1.62), r)); spin = empty(f"Reel_{i}_Spin", parent=face); reels.append(spin)
        tm.ring(f"Reel_{i}_Tape", fill, 0.07, -0.025, 0.025, brown, spin)
        tm.ring(f"Reel_{i}_Rim", 0.27, 0.248, 0.027, 0.045, steel, spin)
        tm.ring(f"Reel_{i}_Hub", 0.08, 0, -0.02, 0.06, steel, spin)
        for k in range(3):
            a = k * 2 * math.pi / 3
            spoke = box(f"Reel_{i}_Spoke_{k}", (0.06, 0.255), (-0.022, 0.022), (0.036, 0.048), steel, spin); spoke.rotation_euler.z = a
    spin_forever(reels[0], story.END, 160, axis=2); spin_forever(reels[1], story.END, 240, axis=2)
    for i, sx in enumerate((-0.31, 0.31)):                             # the two vacuum columns, a loop of tape hanging in each
        box(f"Vacuum_{i}", (sx - 0.15, sx + 0.15), (-0.045, -0.028), (0.22, 1.06), black, r)
        depth = 0.5 if i == 0 else 0.34
        for dx in (-0.1, 0.1): box(f"Loop_{i}_{dx}", (sx + dx - 0.008, sx + dx + 0.008), (-0.07, -0.05), (depth, 1.14), brown, r)
        box(f"Loop_{i}_Low", (sx - 0.108, sx + 0.108), (-0.07, -0.05), (depth - 0.016, depth), brown, r)
        loop = get(f"Loop_{i}_Low")
        for k in range(int(story.END / 0.7)):
            loc(loop, k * 0.7, (0, 0, 0.0 if k % 2 == 0 else 0.05))
    tm.slab("Tape_Head", (-0.11, 0.11), (-0.09, -0.03), (1.12, 1.27), steel, r)
    for i, sx in enumerate((-0.41, 0.41)): box(f"Tape_Run_{i}", (min(sx, 0), max(sx, 0)), (-0.07, -0.05), (1.13, 1.146), brown, r)
    for i in range(5): tm.slab(f"Tape_Key_{i}", (-0.45 + i * 0.2, -0.33 + i * 0.2), (-0.06, -0.02), (0.13, 0.18), pale, r, bevel=0.01)
    m_reel = ex_tape.marker("reel", (0.5, -0.1, 1.78)); m_vac = ex_tape.marker("vacuum", (-0.31, -0.08, 0.72))

    # ------------------------------------------------------------ 1956: the first hard disk drive, at true size
    ex_drive = tl.exhibit("drive", X["drive"], E[2], year="1956", plinth=(4.7, 1.9, 0.12))
    r = ex_drive.root; DW0, DW1 = -0.75, 1.08                          # 6 feet wide, 5 feet high
    tm.slab("Drive_Base", (DW0, DW1), (-0.38, 0.38), (0, 0.15), grey, r, bevel=0.02)
    for px in (DW0 + 0.03, 0.2):
        for py in (-0.35, 0.35): tm.slab(f"Drive_Post_{px}_{py}", (px - 0.022, px + 0.022), (py - 0.022, py + 0.022), (0.15, 1.52), pale, r, bevel=0.008)
    tm.slab("Drive_Top_Back", (DW0, 0.25), (0.31, 0.37), (1.47, 1.52), pale, r, bevel=0.01)
    for px in (DW0 + 0.03, 0.2): tm.slab(f"Drive_Top_{px}", (px - 0.025, px + 0.025), (-0.37, 0.37), (1.47, 1.52), pale, r, bevel=0.008)
    tm.ring("Drive_Spindle", 0.045, 0, 0.15, 1.45, steel, r, loc_=(-0.27, 0, 0))
    tones = (mat("Disk_A", "#c39a6d", 0.7, 0.32), mat("Disk_B", "#8a6a50", 0.7, 0.35))
    disks = [tm.ring(f"Disk_{i:02d}", 0.305, 0.045, 0, 0.0085, tones[i % 2], r, loc_=(-0.27, 0, 0.215 + i * 0.0232)) for i in range(50)]
    tm.slab("Drive_Mast", (0.28, 0.36), (-0.06, 0.06), (0.15, 1.45), steel, r, bevel=0.012)
    carriage = empty("Carriage", (0, 0, 0.9), r)
    tm.slab("Carriage_Block", (0.2, 0.5), (-0.13, 0.13), (-0.09, 0.09), dark, carriage, bevel=0.02)
    for i, dz in enumerate((-0.0075, 0.0157)):                          # the two heads, one each side of a disk
        box(f"Arm_{i}", (-0.22, 0.22), (-0.015, 0.015), (dz - 0.0035, dz + 0.0035), tm.glow("Arm_Light", "#ffd9b0", 0.9), carriage)
    t = story.at("n5-0.2"); k = 0
    while t < story.at("n7.end+0.5"):                                   # seeking, up and down the stack
        slot = (30, 8, 40, 19, 46, 3, 27, 35)[k % 8]; z = 0.215 + slot * 0.0232
        loc(carriage, t, (0, 0, z)); loc(carriage, t + 0.45, (0, 0, z)); t += 0.85; k += 1
    tm.slab("Drive_Cabinet", (0.58, DW1), (-0.36, 0.36), (0.15, 1.52), grey, r, bevel=0.035)
    for i in range(3):
        tm.slab(f"Dial_Plate_{i}", (0.66, 1.0), (-0.375, -0.355), (1.27 - i * 0.2, 1.39 - i * 0.2), dark, r, bevel=0.006)
        for k in range(4): upright(tm.ring(f"Dial_{i}_{k}", 0.022, 0, 0, 0.022, pale, r, loc_=(0.71 + k * 0.08, -0.373, 1.33 - i * 0.2)))
    for i in range(7): box(f"Vent_{i}", (0.68, 0.98), (-0.368, -0.358), (0.28 + i * 0.045, 0.298 + i * 0.045), black, r)
    # the air compressor
    tm.slab("Compressor_Base", (-1.55, -0.93), (-0.1, 0.42), (0, 0.2), dark, r, bevel=0.03)
    tank = tm.ring("Compressor_Tank", 0.17, 0, -0.29, 0.29, mat("Tank_Red", "#a8483f", 0.55, 0.35), r, loc_=(-1.24, 0.16, 0.38)); tank.rotation_euler = (0, math.radians(90), 0)
    tm.slab("Compressor_Motor", (-1.39, -1.09), (0.02, 0.3), (0.55, 0.76), grey, r, bevel=0.05)
    tm.person("Visitor", -1.98, -0.05, 1.7, m=mat("Mannequin_Grey", "#8d97a3", 0.0, 0.75), parent=r)
    # 62,500 punched cards: 31 and a quarter boxes of 2,000
    boxes = []
    for i in range(32):
        col, row = i // 8, i % 8; full = i < 31
        b = tm.slab(f"Card_Box_{i:02d}", (-0.095, 0.095), (-0.185, 0.185 if full else -0.09), (0, 0.086), cream, r, bevel=0.008)
        b.location = (1.28 + col * 0.235, -0.35, row * 0.09); boxes.append(b)
    for i, b in enumerate(boxes): tl.scale_up(b, story.at("n6.end-1.6") + i * 0.045, 0.2)
    # the stack comes a little apart so that the fifty can be seen, then closes again
    tl.explode(disks, [(0, 0, i * 0.012) for i in range(50)], tl.word("n6", "Fifty"), seconds=0.7, stagger=0.014, back="n6.end-0.9")
    m_disks = ex_drive.marker("disks", (-0.5, -0.2, 1.38)); m_arm = ex_drive.marker("arm", (0.35, -0.14, 0.09), carriage)
    m_size = ex_drive.marker("size", (-0.05, -0.28, 1.2)); m_comp = ex_drive.marker("compressor", (-1.24, 0.0, 0.74))
    m_boxes = ex_drive.marker("boxes", (1.75, -0.54, 0.72)); m_man = ex_drive.marker("man", (-1.98, -0.1, 1.7))

    # ------------------------------------------------------------ 1971: the floppy disk
    ex_floppy = tl.exhibit("floppy", X["floppy"], E[3], year="1971", plinth=(2.2, 1.3, 0.5))
    r = ex_floppy.root; S = 1.2
    jacket = empty("Jacket", (0, 0, 0.12), r)
    tm.slab("Jacket_Back", (-S / 2, S / 2), (0.014, 0.03), (0, S), black, jacket, bevel=0.006)
    tm.slab("Jacket_Front", (-S / 2, S / 2), (-0.03, -0.014), (0, S), black, jacket, bevel=0.006)
    cz = S * 0.52
    upright(tm.ring("Jacket_Window", 0.16, 0.12, 0, 0.004, pale, jacket, loc_=(0, -0.031, cz)))
    upright(tm.ring("Jacket_Hub", 0.12, 0, 0, 0.003, brown, jacket, loc_=(0, -0.031, cz)))
    upright(tm.ring("Jacket_Hole", 0.045, 0, 0, 0.006, dark, jacket, loc_=(0, -0.031, cz)))
    upright(tm.ring("Index_Hole", 0.022, 0, 0, 0.006, pale, jacket, loc_=(0.22, -0.031, cz + 0.07)))
    tm.slab("Head_Slot", (-0.035, 0.035), (-0.0325, -0.029), (0.05, 0.3), brown, jacket, bevel=0.001)
    tm.slab("Jacket_Label", (-0.45, 0.2), (-0.033, -0.029), (S - 0.2, S - 0.07), pale, jacket, bevel=0.001)
    tm.text("Jacket_Words", "80 KB", 0.085, mat("Ink_Dark", "#20262e", 0, 0.8), (-0.125, -0.035, S - 0.135), jacket)
    disk = empty("Disk_Out", (0, 0, cz), jacket)
    upright(tm.ring("Floppy_Disk", 0.57, 0.12, -0.003, 0.003, mat("Floppy_Coat", "#8a4f2f", 0.45, 0.28), disk))
    upright(tm.ring("Floppy_Ring", 0.17, 0.12, -0.005, 0.005, pale, disk))
    tl.move(disk, tl.word("n8", "flexible"), 1.4, to=(0, 0, cz + 0.56))
    m_disk = ex_floppy.marker("disk", (0.34, -0.01, 0.4), disk); m_jacket = ex_floppy.marker("jacket", (-0.55, -0.04, 0.35), jacket)

    # ------------------------------------------------------------ 1982: the compact disc
    ex_cd = tl.exhibit("cd", X["cd"], E[4], year="1982", plinth=(2.2, 1.3, 0.45))
    r = ex_cd.root; R = 0.74
    face = upright(empty("CD_Face", (0, 0, 0.92), r)); spin = empty("CD_Spin", parent=face)
    silver = mat("CD_Silver", "#dfe6ee", 0.9, 0.2)
    tm.ring("CD_Rim", R, R - 0.03, -0.012, 0.012, pale, spin)
    hues = ("#b9a6e8", "#9fc4ee", "#a8e4d6", "#d9ecb0", "#f2d9a8", "#eeb4c6")
    for k in range(36):                                                # the sheen: thin sectors of changing colour
        a0, a1 = k * math.pi / 18, (k + 1) * math.pi / 18; m = mat(f"CD_Hue_{k % 6}", hues[k % 6], 0.85, 0.22)
        pts = [((R - 0.03) * math.cos(a0 + (a1 - a0) * j / 4), (R - 0.03) * math.sin(a0 + (a1 - a0) * j / 4)) for j in range(5)]
        pts += [(0.24 * math.cos(a1), 0.24 * math.sin(a1)), (0.24 * math.cos(a0), 0.24 * math.sin(a0))]
        tm.prism(f"CD_Sector_{k:02d}", pts, -0.009, 0.009, m, spin)
    tm.ring("CD_Clamp", 0.24, 0.095, -0.011, 0.011, silver, spin)
    pits = bmesh.new(); a = 0.0; rad = 0.3
    while rad < R - 0.06:                                              # pits along a spiral, drawn hugely magnified
        length = rnd.uniform(0.025, 0.075); step = length / rad
        mid = a + step / 2; c, s = math.cos(mid), math.sin(mid)
        M = Matrix.Translation((rad * c, rad * s, 0.0105)) @ Matrix.Rotation(mid + math.pi / 2, 4, 'Z') @ Matrix.Diagonal((length * 0.8, 0.012, 0.004, 1))
        bmesh.ops.create_cube(pits, size=1, matrix=M)
        a += step + 0.018 / rad; rad += step * 0.048 / (2 * math.pi)
    obj("CD_Pits", pits, mat("CD_Pit", "#3d3566", 0.5, 0.4), parent=spin)
    spin_forever(spin, story.END, -35, axis=2)
    tm.slab("CD_Reader", (0.34, 0.54), (-0.34, -0.18), (0, 0.16), dark, r)
    beam = box("CD_Beam", (-0.006, 0.006), (-0.006, 0.006), (0, 0.55), tm.glow("Laser", "#ff3b30", 2.5), r); beam.location = (0.44, -0.26, 0.16); beam.rotation_euler = (math.radians(-27), 0, 0)
    tm.slab("CD_Stand", (-0.16, 0.16), (0.02, 0.16), (0, 0.2), dark, r)
    m_pits = ex_cd.marker("pits", (-0.4, -0.03, 1.32)); m_edge = ex_cd.marker("edge", (R * 0.92, -0.02, 0.92 + R * 0.38))
    # 182 little copies of the 1956 drive, to count the disc against
    little = tm.join("Mini", [tm.slab("Mini_Case", (-0.045, 0.045), (-0.025, 0.025), (0, 0.075), grey, bevel=0.006),
                              box("Mini_Disks", (-0.032, 0.012), (-0.03, -0.025), (0.012, 0.064), tones[0]),
                              box("Mini_Panel", (0.018, 0.038), (-0.028, -0.025), (0.03, 0.064), dark)])
    spots = [(X["cd"] + 1.45 + c * 0.13, -0.75 + row * 0.19, 0.004) for row in range(14) for c in range(13)]
    little.location = spots[0]
    minis = [little] + tm.copies("Mini_Copy", little, spots[1:])
    for i, o in enumerate(minis): tl.scale_up(o, tl.word("n9", "matches") + (i // 13) * 0.1 + (i % 13) * 0.012, 0.25)
    m_minis = empty("Minis_Mark", (X["cd"] + 2.9, 0.5, 0.12))

    # ------------------------------------------------------------ 1984: flash memory
    ex_flash = tl.exhibit("flash", X["flash"], E[6], year="1984", plinth=(2.2, 1.3, 0.5))
    r = ex_flash.root
    tm.slab("Chip_Body", (-0.62, 0.62), (-0.09, 0.09), (0.34, 1.34), black, r, bevel=0.035)
    for i in range(12):
        z = 0.42 + i * 0.075
        for side in (-1, 1): tm.slab(f"Chip_Leg_{i}_{side}", (min(side * 0.61, side * 0.8), max(side * 0.61, side * 0.8)), (-0.02, 0.02), (z - 0.018, z + 0.018), gold, r, bevel=0.005)
    tm.slab("Chip_Stand", (-0.25, 0.25), (-0.1, 0.1), (0, 0.34), dark, r)
    tm.text("Chip_Name", "FLASH", 0.14, white, (0, -0.095, 1.18), r)
    on = tm.glow("Cell_On", E[6], 1.2); off = mat("Cell_Off", "#2b3440", 0.3, 0.5); cells = []
    wipe = tl.word("n10", "erased")
    for c in range(10):
        for row in range(6):
            x, z = -0.45 + c * 0.1, 0.47 + row * 0.1
            box(f"Cell_Off_{c}_{row}", (x - 0.035, x + 0.035), (-0.093, -0.088), (z - 0.035, z + 0.035), off, r)
            if rnd.random() < 0.55: cells.append(box(f"Cell_{c}_{row}", (x - 0.035, x + 0.035), (-0.097, -0.093), (z - 0.035, z + 0.035), on, r))
    ex_flash.reveal("n10-0.7")
    for o in cells:                                                    # erased all at once, as the name says
        tm._show(o, F(wipe + 0.25), False); tm._show(o, F(wipe + 1.5), True)
    m_cells = ex_flash.marker("cells", (0.35, -0.1, 0.87)); m_leg = ex_flash.marker("legs", (-0.78, -0.02, 0.57))

    # ------------------------------------------------------------ 2005: the memory card, which comes apart
    ex_micro = tl.exhibit("micro", X["micro"], E[5], year="2005", plinth=(2.4, 1.5, 0.45))
    r = ex_micro.root
    holder = empty("Micro_Holder", (0, 0, 0.92), r)
    holder.rotation_euler = (math.radians(90), 0, 0)
    w, h = 0.88, 1.2                                                    # 11 by 15 millimetres, enlarged
    shape = [(-w / 2 + 0.05, -h / 2), (w / 2 - 0.05, -h / 2), (w / 2, -h / 2 + 0.05), (w / 2, -0.02), (w / 2 - 0.07, 0.07), (w / 2 - 0.07, 0.25),
             (w / 2, 0.25), (w / 2, h / 2 - 0.12), (w / 2 - 0.12, h / 2), (-w / 2 + 0.05, h / 2), (-w / 2, h / 2 - 0.05), (-w / 2, -h / 2 + 0.05)]
    shell = mat("Micro_Shell", "#1c222c", 0.25, 0.32)
    bottom = tm.prism("Micro_Bottom", shape, -0.045, -0.025, shell, holder, bevel=0.005)
    for i in range(8): box(f"Pad_{i}", (-0.34 + i * 0.087, -0.34 + i * 0.087 + 0.055), (0.34, 0.54), (-0.049, -0.045), gold, bottom)
    board = tm.prism("Micro_Board", [(x * 0.92, y * 0.94) for x, y in shape], -0.024, -0.012, green, holder)
    for i in range(14): box(f"Trace_{i}", (-0.36 + i * 0.055, -0.36 + i * 0.055 + 0.012), (-0.5, -0.24), (-0.012, -0.0105), gold, board)
    silicon = (mat("Die_A", "#54607f", 0.85, 0.22), mat("Die_B", "#6b5a86", 0.85, 0.22))
    dies = []
    for i in range(16):                                                 # sixteen memory dies, each set back a little, like stairs
        z = -0.0115 + i * 0.0031; step = i * 0.004
        d = box(f"Die_{i:02d}", (-0.31, 0.31), (-0.1, 0.42), (0, 0.0024), silicon[i % 2], holder); d.location = (0, step, z)
        for k in range(10): box(f"Die_{i:02d}_Pad_{k}", (-0.27 + k * 0.058, -0.27 + k * 0.058 + 0.026), (-0.097, -0.07), (0.0024, 0.0031), gold, d)
        box(f"Die_{i:02d}_Edge", (-0.31, 0.31), (-0.104, -0.1), (0, 0.0024), tm.glow("Die_Edge", "#6fd6ff", 1.1), d)
        dies.append(d)
    control = tm.slab("Controller", (-0.14, 0.14), (-0.46, -0.2), (-0.011, 0.028), black, holder, bevel=0.006)
    box("Controller_Mark", (-0.08, 0.08), (-0.39, -0.27), (0.028, 0.0295), steel, control)
    top = tm.prism("Micro_Top", shape, 0.042, 0.066, shell, holder, bevel=0.006)
    tm.text("Micro_Size", "2 TB", 0.25, white, (-0.02, 0.02, 0.0672), top, upright=False, bold=0.02)
    box("Micro_Stripe", (-0.33, 0.3), (-0.26, -0.21), (0.066, 0.0672), tm.glow("Micro_Band", E[5], 1.1), top)
    cradle = tm.slab("Micro_Cradle", (-0.3, 0.3), (-0.12, 0.12), (0, 0.18), dark, r)
    ex_micro.reveal(0.15)
    # the card turns a little while it is the present day
    for sec, z in ((0.0, -22), (story.at("n1.end"), 16), (story.at("n3"), 0), (story.at("n11"), -14), (story.at("n11.end"), 14), (story.at("n14-1.0"), 0)):
        holder.rotation_euler = (math.radians(90), 0, math.radians(z)); holder.keyframe_insert("rotation_euler", frame=F(sec))
    # the teardown: lie it flat, then lift the parts away one after another
    lay = story.at("n14-0.3")
    holder.rotation_euler = (0, 0, 0); holder.keyframe_insert("rotation_euler", frame=F(lay + 0.9))
    loc(holder, lay, (0, 0, 0.92)); loc(holder, lay + 0.9, (0, 0, 0.27))
    parts = [top] + list(reversed(dies)) + [control, board]
    rise = [(0, 0, 1.36)] + [(0, 0, 0.2 + i * 0.058) for i in range(15, -1, -1)] + [(0, 0, 0.62), (0, 0, 0.09)]
    tl.explode(parts, rise, story.at("n14+0.9"), seconds=1.0, stagger=0.085, back="n15-1.3")
    for d in dies:                                                      # drawn thicker once apart, so that all sixteen can be counted
        scl(d, story.at("n14+0.8"), (1, 1, 1)); scl(d, story.at("n14+2.0"), (1, 1, 6.5)); scl(d, story.at("n15-1.4"), (1, 1, 6.5)); scl(d, story.at("n15-0.9"), (1, 1, 1))
    loc(holder, story.at("n15-0.9"), (0, 0, 0.27)); loc(holder, story.at("n15"), (0, 0, 0.92))
    holder.rotation_euler = (0, 0, 0); holder.keyframe_insert("rotation_euler", frame=F(story.at("n15-0.9")))
    holder.rotation_euler = (math.radians(90), 0, 0); holder.keyframe_insert("rotation_euler", frame=F(story.at("n15")))
    tm._show(cradle, 1, True); tm._show(cradle, F(lay), False); tm._show(cradle, F(story.at("n15-0.4")), True)
    m_card = ex_micro.marker("card", (0.36, 0.44, 0.07), holder)
    m_shell = ex_micro.marker("shell", (0.3, 0.45, 0.07), top); m_die = ex_micro.marker("die", (-0.31, -0.08, 0.0012), dies[11])
    m_ctrl = ex_micro.marker("controller", (0.14, -0.38, 0.03), control); m_board = ex_micro.marker("board", (0.36, -0.42, -0.012), board)

    # ------------------------------------------------------------ the scale of it: 1956 drives, in rows to the horizon
    parts_ = [tm.slab("Row_Base", (-0.75, 1.08), (-0.38, 0.38), (0, 0.16), grey, bevel=0.03),
              tm.slab("Row_Cabinet", (0.58, 1.08), (-0.36, 0.36), (0.16, 1.52), grey, bevel=0.04),
              box("Row_Top", (-0.75, 0.58), (-0.36, 0.36), (1.47, 1.52), pale), box("Row_Post", (-0.74, -0.7), (-0.36, -0.32), (0.16, 1.47), pale)]
    parts_ += [tm.ring(f"Row_Disk_{i}", 0.305, 0, 0, 0.045, tones[i % 2], seg=20, loc_=(-0.2, 0, 0.22 + i * 0.12)) for i in range(10)]
    proto = tm.join("Row", parts_)
    places = [(X["micro"] - 15.0 + c * 2.5, 6.0 + row * 1.7, 0.0) for row in range(34) for c in range(13)]
    proto.location = places[0]
    row_drives = [proto] + tm.copies("Row_Copy", proto, places[1:])
    appear = story.at("n12+0.5"); gone = F(story.at("n14-0.5")); back = story.at("n16-1.0")
    for i, o in enumerate(row_drives):
        row = i // 13; tl.scale_up(o, appear + row * 0.085, 0.3)
        tm._show(o, gone, False); tm._show(o, F(back + row * 0.05), True)
    m_row = empty("Row_Mark", (X["micro"] - 2.5, 7.7, 1.55))

    for ex, line in ((ex_card, "n3"), (ex_tape, "n4"), (ex_drive, "n5"), (ex_floppy, "n8"), (ex_cd, "n9")):
        ex.reveal(f"{line}-0.55" if line != "n3" else "n3-0.1")

    # ------------------------------------------------------------ the one camera
    tl.stop(0, "n1.end", (X["micro"], 0, 1.17), dist=4.9, yaw=-12, pitch=9, push=0.08, drift=5)
    tl.stop("n2+0.2", "n2.end-0.3", (39.6, 0, 0.8), dist=14.5, yaw=-55, pitch=15, push=0.06)
    tl.stop("n3+0.4", "n3.end+0.1", (0.1, 0, 0.96), dist=5.9, yaw=14, pitch=11)
    tl.stop("n4-0.1", "n4.end+0.1", (7.1, 0, 1.02), dist=6.3, yaw=17, pitch=10)
    tl.stop("n5-0.1", "n5.end", (15.2, 0, 0.78), dist=7.6, yaw=20, pitch=13)
    tl.stop("n6+0.5", "n7.end+0.1", (15.15, 0, 0.78), dist=7.0, yaw=3, pitch=13, push=0.03)
    tl.stop("n8-0.1", "n8.end+0.1", (23.05, 0, 1.08), dist=6.4, yaw=15, pitch=10)
    tl.stop("n9-0.1", "n9.end+0.1", (31.0, 0, 0.9), dist=7.0, yaw=17, pitch=15)
    tl.stop("n10-0.1", "n10.end+0.1", (37.05, 0, 0.98), dist=5.9, yaw=15, pitch=11)
    tl.stop("n11-0.1", "n11.end", (44.0, 0, 0.86), dist=6.1, yaw=13, pitch=10)
    tl.stop("n12+0.7", "n12.end", (44.0, 7.0, 0.2), dist=16.5, yaw=12, pitch=14, push=0.0)
    tl.stop("n13+0.4", "n13.end", (44.0, 14.0, 0.5), dist=27.0, yaw=8, pitch=18, push=0.05, drift=5)
    tl.stop("n14-0.1", "n14.end+0.2", (44.0, 0, 0.92), dist=6.8, yaw=27, pitch=19, push=0.05, drift=8)
    tl.stop("n15+0.2", "n15.end", (30.0, 0, 0.9), dist=21.0, yaw=-66, pitch=13, push=0.07)
    tl.stop("n16+0.2", "end", (44.0, 2.0, 1.15), dist=8.0, yaw=-9, pitch=9, push=0.1, drift=6)

    # ------------------------------------------------------------ labels (every figure is in research.md)
    tl.label("Memory card", m_card, 1.4, "n1.end", at=(0.16, 0.05), sub="shown enlarged")
    tl.stat("2 TB", tl.word("n1", "two terabytes"), "n1.end+0.2", at=(-0.27, 0.12), sub="2,000,000,000,000 bytes", color=E[5])

    tl.label("80 columns", m_top, tl.word("n3", "eighty"), "n3.end", at=(-0.12, 0.15), sub="IBM punched card, shown enlarged")
    tl.label("One column, one character", m_hole, tl.word("n3", "one for each"), "n3.end", at=(0.2, 0.22), sub="80 characters per card")

    tl.label("Reels of tape", m_reel, tl.word("n4", "tape drive"), "n4.end", at=(0.17, 0.07), sub="coated plastic tape")
    tl.label("Vacuum columns", m_vac, tl.word("n4", "reel stored"), "n4.end", at=(-0.19, 0.02), sub="let the tape start and stop quickly")
    tl.stat("2 million digits a reel", tl.word("n4", "two million"), "n4.end", at=(0.34, -0.06), sub="25,000 full punched cards", color=E[1])

    tl.stat("IBM Model 350", tl.word("n5", "hard disk"), "n5.end", at=(0.0, 0.36), sub="first commercial hard disk drive, shipped June 1956", color=E[2])
    tl.label("Access arm", m_arm, "n5+2.0", "n5.end+0.1", at=(0.22, 0.11), sub="reaches a record in under 1 second")
    tl.label("1.7 m figure", m_man, "n5+0.8", "n5.end", at=(0.03, 0.11), sub="drive shown at true size")
    tl.label("50 disks", m_disks, tl.word("n6", "Fifty"), "n7.end+0.1", at=(-0.08, 0.2), sub="24 inches (61 cm) across")
    tl.label("5 million characters", m_size, tl.word("n6", "five million"), "n7.end+0.1", at=(0.27, 0.22), sub="about 3.75 MB")
    tl.label("62,500 punched cards", m_boxes, "n6.end-0.7", "n7.end+0.1", at=(0.1, -0.2), sub="the same number of characters")
    tl.label("Air compressor", m_comp, tl.word("n7", "compressor"), "n7.end+0.1", at=(-0.1, -0.24))
    tl.stat("Over 1 ton", tl.word("n7", "over a ton"), "n7.end+0.2", at=(0.03, 0.4), color=E[2])

    tl.label("8-inch flexible disk", m_disk, tl.word("n8", "flexible") + 1.0, "n8.end", at=(0.19, 0.04), sub="shown enlarged")
    tl.label("Jacket", m_jacket, tl.word("n8", "floppy"), "n8.end", at=(-0.17, 0.05), sub="IBM 23FD floppy disk")
    tl.stat("80 KB", tl.word("n8", "eighty kilobytes"), "n8.end", at=(0.3, -0.12), sub="about 3,000 punched cards", color=E[3])

    tl.label("Pits on a spiral track", m_pits, "n9+1.0", "n9.end", at=(-0.18, 0.1), sub="drawn hugely magnified")
    tl.label("12 cm disc", m_edge, "n9+1.2", tl.word("n9", "seventy four"), at=(0.14, 0.12), sub="shown enlarged")
    tl.stat("About 682 MB", tl.word("n9", "seventy four"), "n9.end", at=(0.0, 0.37), sub="74 minutes of disc, used for data", color=E[4])
    tl.label("182 drives of 1956", m_minis, tl.word("n9", "hundred and eighty"), "n9.end", at=(0.04, 0.24), sub="3.75 MB each")

    tl.label("Flash memory", m_cells, tl.word("n10", "flash memory"), "n10.end", at=(0.2, 0.17), sub="Fujio Masuoka, Toshiba, 1984")
    tl.label("A chip", m_leg, tl.word("n10", "chips"), "n10.end", at=(-0.15, 0.1), sub="a generic one, shown enlarged")

    tl.label("microSD card", m_card, tl.word("n11", "micro"), "n11.end", at=(0.18, 0.09), sub="standard approved in 2005")
    tl.stat("11 x 15 x 1.0 mm", tl.word("n11", "eleven"), "n11.end", at=(-0.27, 0.08), sub="shown enlarged", color=E[5])

    tl.stat("2 TB = 533,333 drives of 1956", tl.word("n12", "half a million"), "n13+0.2", at=(0.0, 0.37), sub="2 TB / 3.75 MB, comparing bits", color=E[2])
    tl.label("Only a few hundred shown", m_row, tl.word("n12", "half a million") + 0.8, "n12.end", at=(-0.2, 0.09), sub="each one at 1956 size")
    tl.stat("About 975 km side by side", tl.word("n13", "nine hundred"), "n13.end+0.1", at=(0.0, 0.37), sub="533,333 drives, each 6 ft (1.83 m) wide", color=E[2])

    done = "n15-1.3"
    tl.label("Shell", m_shell, tl.word("n14", "Open"), done, at=(0.2, 0.02))
    tl.label("16 memory dies", m_die, tl.word("n14", "sixteen"), done, at=(-0.22, 0.09), sub="1 terabit each")
    tl.label("Controller", m_ctrl, tl.word("n14", "controller"), done, at=(0.22, 0.05), sub="manages the data")
    tl.label("Circuit board", m_board, tl.word("n14", "controller") + 0.8, done, at=(0.19, -0.07))
    tl.stat("16 x 1 terabit = 2 TB", tl.word("n14", "one terabit"), done, at=(-0.24, -0.3), sub="Kioxia prototype, 2022. Layout illustrated.", color=E[5])

    tl.stat("80 characters to 2 TB", tl.word("n15", "two terabytes"), "n15.end+0.3", at=(0.0, 0.34), sub="1928 punched card to memory card", color=E[5])
    tl.stat("From a ton to a fingernail", "n16.end+0.1", "end", at=(0.0, 0.36), sub="a short history of data storage", color=E[0])
    tl.build()

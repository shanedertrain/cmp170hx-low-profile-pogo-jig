#!/usr/bin/env python3
"""Parametric SolidCraft generator for CMP-Pogo v2 ONE-PIECE Level Low-Profile Jig (integrated spacers, FACE-UP Pico 2 W).

One completely level 5.20 mm slab (Z = 3.00..8.20 mm) across both the GPU pogo plate and the NVLink-edge
FACE-UP Pico 2 W cradle, with 4x integrated 3.00 mm bottom corner spacers (Z = 0.00..3.00 mm):
  - No drop wall, no step transition — maximum stiffness across the NVLink bridge!
  - Pre-soldered downward-pointing male headers drop cleanly through 2x cradle floor slots (to Z = -2.7 mm).
  - You solder the 5 wires flat & tight straight onto the top header joints on the face-up Pico 2 W.
  - Everything (plate, screws, tight wires, face-up Pico 2 W, micro-USB plug) clears the 13.0 mm AIO screen!

Installed & Print Z coordinates are IDENTICAL (Z = Z_pcb = Z_print, GPU rear PCB = 0.0 mm):
  - Level continuous slab (Y = -37.0..94.154 mm, X = 0..62.244 mm, Z = 3.00..8.20 mm):
      * 4x INTEGRATED corner screw columns (Ø6.4 mm OD, Ø2.9 mm ID, Z = 0.00..10.20 mm):
          - 3.00 mm bottom spacers (Z = 0.00..3.00 mm)
          - 5.20 mm through deck   (Z = 3.00..8.20 mm)
          - 2.00 mm top M2.5x12 bosses (Z = 8.20..10.20 mm -> M2.5 x 12 mm screw heads at 12.0 mm < 13.0 mm!)
      * Clears all 3 NVLink gold fingers (Y = -8..-2, Z = -1.6..0.0) by 3.0 mm vertically!
      * 5x stepped pogo holes: Ø1.78 mm no-glue press-fit barrel guide (Z = 3.0..6.0), flat flange ledge
        (Z = 6.0 mm -> 1.00 mm nominal compression), Ø2.50 mm flange pocket (Z = 6.0..8.2 mm)
      * 4x X-bracket screw edge scallops (R4.5-5.0 mm) + 2 large sighting windows
  - Integrated FACE-UP Pico 2 W cradle inside the level slab (Y = -37.0..-10.5 mm, Z = 3.00..8.20 mm):
      * Floor: Z = 3.00..5.00 mm (2.00 mm thick) with 2x bottom header through-slots (3.00 x 51.80 mm at
        Y = PICO_CY +/- 8.89 mm) so downward 8.5 mm male headers pass cleanly to Z = -2.7 mm
      * 4x corner standoffs: Z = 5.00..5.80 mm (0.80 mm underside PCB clearance)
      * 4x tightened Ø2.12 mm press-fit pegs (Z = 5.80..7.35 mm + 0.35 mm tapered tip to 7.70 mm, 47.00 x 11.40 mm spacing)
      * Face-up Pico 2 W PCB sits at Z = 5.80..6.80 mm; top solder joints at Z = 6.80..8.30 mm;
        micro-USB port at Z = 6.80..9.60 mm (12.0 mm right-end USB notch dipped to Z = 4.00 mm clears
        up to an 8.4 mm thick USB plug while keeping <= 12.0 mm top clearance under 13.0 mm screen!)
      * 5x raised wire-marker ridges on the level Z = 8.20 mm rim (Z = 8.20..9.20 mm) matched to FACE-UP
        Pico 2 W (component side UP, micro-USB right):
          - Inner +Y (GPU-facing) rim: k=0 GP0 (SDA), k=1 GP1 (SCL), k=2 GND
          - Outer -Y rim:              k=9 GP26 (NVVDD ADC), k=11 GP22 (PEX_RST_BUF*)
"""
import struct
import sys
from pathlib import Path

import numpy as np

import os
if os.environ.get('SCLIB_PATH'): sys.path.insert(0, os.environ['SCLIB_PATH'])
from sclib import Script, evaluate  # noqa: E402

HERE = Path(__file__).resolve().parent
EXPORT = HERE.parent / 'stl'

# --- Exact Base.stl reference geometry (mm) ---
W, L, R_CORNER = 62.244, 94.154, 3.0
SPACER_H = 3.00       # integrated corner spacers Z_pcb = 0.0..3.0 mm (flange ledge at Z_pcb = 6.0 mm -> 1.0 mm compression)
LEDGE_REL = 3.00      # height of flange ledge above plate bottom (Z_pcb = 3.0 + 3.0 = 6.00 mm)
DECK_T = 5.20         # main plate thickness (Z_pcb = 3.0..8.2 mm)

CORNERS = [
    ('BL', 3.013, 3.158),
    ('BR', 59.088, 3.158),
    ('TL', 3.013, 91.117),
    ('TR', 59.088, 91.117),
]
M25_HOLE_D = 2.90
SPACER_OD = 6.40

# 4 CMP 170HX X-bracket screw head scallops
XSCREW_SCALLOPS = [
    ('X_TL', 1.6,  79.1, 5.0),
    ('X_TR', 62.0, 82.7, 4.5),
    ('X_BL', 2.3,  13.2, 5.0),
    ('X_BR', 62.0, 13.3, 5.0),
]

# Exact 5 pogo-pin hole centers copied to 0.001 mm from upstream Base.stl
PINS = [
    ('P1_PEX_RST',  12.463, 85.632),
    ('P2_I2CC_SDA', 20.782, 89.100),
    ('P3_I2CC_SCL', 24.952, 91.508),
    ('P4_NVVDD',    32.477, 50.058),
    ('P5_GND',      57.100, 50.120),
]

PIN_BORE_D = 1.78     # verified no-glue press-fit for Ø1.50 mm barrel in PETG (4th coupon hole from notched corner!)
FLANGE_CB_D = 2.50    # counterbore / flange pocket for Ø2.00 x 0.50 mm flange (optional CA retention)

# Level NVLink-edge FACE-UP Pico 2 W cradle (integrated directly into the level Z = 3.00..8.20 mm slab!)
CRADLE_Z0 = SPACER_H  # 3.00 mm — completely level with main pogo deck (zero step!)
CRADLE_FLOOR_T = 2.0  # floor Z = 3.00..5.00 mm (with 2x bottom through-slots for downward male headers!)
CRADLE_WALL_T = DECK_T # 5.20 mm — top rim Z = 8.20 mm, completely flush with main deck!
CRADLE_Y1 = -10.5     # inner +Y edge of cradle zone (clears NVLink gold fingers at Y = -8.0..-2.0 mm by 2.5 mm!)
WING_Y0 = -37.0       # outer -Y edge of level slab (total Y span = -37.0..94.154 = 131.154 mm)

PICO_CX = W / 2.0     # 31.122 mm
PICO_CY = -23.75      # cavity Y = -34.95..-12.55 mm (symmetric 2.05 mm outer and inner rims!)
PICO_CAV_X = 52.40    # 51.0 mm Pico + 1.4 mm clearance
PICO_CAV_Y = 22.40    # 21.0 mm Pico + 1.4 mm clearance
PICO_PEG_DX = 47.00   # exact official Pico & Case.stl mounting hole X span
PICO_PEG_DY = 11.40   # exact official Pico & Case.stl mounting hole Y span
PICO_STANDOFF_H = 0.80 # underside clearance above Z=5.0 floor -> face-up Pico PCB at Z = 5.80..6.80 mm!
PICO_STANDOFF_D = 3.60 # outer chord trimmed cleanly by 3.00 mm header slot (0.69 mm solid shoulder around Ø2.0 peg)
PICO_PEG_D = 2.12      # tightened press-fit pegs for Ø2.10 mm FR4 Pico mounting holes (+0.12 mm over 2.00 mm!)
PICO_PEG_H = 1.55      # full-diameter shank Z = 5.80..7.35 mm (+ 0.35 mm tapered lead-in tip to Z = 7.70 mm!)
PICO_PEG_TIP_H = 0.35  # tapered lead-in frustum (Ø2.12 -> Ø1.80 mm) for easy start without shearing pegs
PICO_PEG_TIP_D = 1.80
HDR_ROW_DY = 8.89      # official Pico header row offset (+/- 8.89 mm from PICO_CY)
HDR_SLOT_LEN = 51.80   # 50.8 mm 20-pin header + 1.0 mm clearance
HDR_SLOT_W = 3.00      # clears 2.54 mm black header shroud + 0.64 mm downward male pins cleanly
USB_NOTCH_W = 12.0     # open right-end USB slot (leaves 1.39 mm solid bridge to each header slot!)
USB_NOTCH_Z0 = 4.00    # dips 1.0 mm below floor (clears 8.4 mm thick USB plug while keeping 1.0 mm solid tie-bar!)

# Integrated 2.0 mm top bosses on all 4 corners for M2.5 x 12 mm screws (-> 10.2 mm clamp, 12.0 mm head < 13 mm!)
TOP_BOSS_H = 2.00
GAUGE_DIAMS = [1.60, 1.65, 1.72, 1.78, 1.85]


def rounded_rect_y(S, body, w, y0, y1, r, z0, h, first=True, pfx='R'):
    l = y1 - y0
    S.box(body, f'{pfx}_X', [w - 2 * r, l, h], [r, y0, z0], first=first, op='join')
    S.box(body, f'{pfx}_Y', [w, l - 2 * r, h], [0, y0 + r, z0], op='join')
    for cname, cx, cy in [('BL', r, y0 + r), ('BR', w - r, y0 + r), ('TL', r, y1 - r), ('TR', w - r, y1 - r)]:
        S.cyl(body, f'{pfx}_{cname}', r, h, [cx, cy, z0], op='join')


def add_jig(S, body='PogoJig_v2', z_shift=0.0, include_bottom_spacers=True):
    """Build the complete level low-profile jig (Z_pcb = 3.0..8.2 mm slab + 2.0 mm top M2.5x12 bosses).
    - include_bottom_spacers=True (default): integrates the 4x 3.0 mm bottom spacers (Z_pcb = 0.0..10.2 mm).
    - include_bottom_spacers=False: flat underside at Z_pcb = 3.0 mm; pair with z_shift=-SPACER_H so it sits
      dead flat on Z_print = 0.0 mm for 100% support-free printing with 4x separate BottomSpacer_3p0!
    """
    z_cradle = CRADLE_Z0 + z_shift       # 3.0 installed (0.0 for support-free print)
    z_pcb = 0.0 + z_shift                # 0.0 installed (-3.0 for support-free print)
    z_plate0 = SPACER_H + z_shift        # 3.0 installed (0.0 for support-free print)
    z_ledge = z_plate0 + LEDGE_REL       # 6.0 installed (3.0 for support-free print)
    z_plate1 = z_plate0 + DECK_T         # 8.2 installed (5.2 for support-free print)

    # 1. Single completely level continuous 5.20 mm slab (Y = -37.0..94.154 mm, Z = z_plate0..z_plate1!)
    rounded_rect_y(S, body, W, WING_Y0, L, R_CORNER, z_plate0, DECK_T, first=True, pfx='Slab')

    # 2. 4x corner screw columns (integrated 3.0 mm bottom spacer + 5.2 mm slab + 2.0 mm top M2.5x12 boss,
    #    OR flat-bottom 5.2 mm slab + 2.0 mm top boss when include_bottom_spacers=False!)
    col_z0 = z_pcb if include_bottom_spacers else z_plate0
    col_h = (SPACER_H if include_bottom_spacers else 0.0) + DECK_T + TOP_BOSS_H
    for cname, cx, cy in CORNERS:
        S.cyl(body, f'CornerCol_{cname}', SPACER_OD / 2.0, col_h, [cx, cy, col_z0], op='join')

    # 3. Cut 4 edge scallops to clear CMP 170HX X-bracket heatsink screws completely
    for xname, sx, sy, sr in XSCREW_SCALLOPS:
        S.cyl(body, f'Scallop_{xname}', sr, DECK_T + 2.0, [sx, sy, z_plate0 - 1.0], op='cut')

    # 4. Cut 2 generous sighting windows through the GPU-zone plate
    S.box(body, 'WinUpper', [39.0, 22.0, DECK_T + 2.0], [10.5, 58.0, z_plate0 - 1.0], op='cut')
    S.box(body, 'WinLower', [39.0, 28.0, DECK_T + 2.0], [11.5, 16.0, z_plate0 - 1.0], op='cut')

    # 5. Cut recessed Pico 2 W cavity inside the level NVLink wing (floor at Z = 5.00 mm!)
    #    + right-end 12.0 mm open-top USB pass-through dipped to Z = 4.00 mm (clears thick USB plugs!)
    cav_x0 = PICO_CX - PICO_CAV_X / 2.0
    cav_y0 = PICO_CY - PICO_CAV_Y / 2.0
    z_floor = z_cradle + CRADLE_FLOOR_T
    S.box(body, 'CompCavity', [PICO_CAV_X, PICO_CAV_Y, DECK_T + 4.0], [cav_x0, cav_y0, z_floor], op='cut')
    S.box(body, 'UsbRight',   [W - (cav_x0 + PICO_CAV_X) + 2.0, USB_NOTCH_W, DECK_T + 4.0],
          [cav_x0 + PICO_CAV_X - 0.5, PICO_CY - USB_NOTCH_W / 2.0, USB_NOTCH_Z0 + z_shift], op='cut')

    # 6. Add 4x integral Pico 2 W standoffs + tightened Ø2.12 mm press-fit pegs (with tapered lead-in tip!)
    peg_z_top = z_floor + PICO_STANDOFF_H
    for idx, (sx, sy) in enumerate([(-1, -1), (1, -1), (-1, 1), (1, 1)]):
        px = PICO_CX + sx * (PICO_PEG_DX / 2.0)
        py = PICO_CY + sy * (PICO_PEG_DY / 2.0)
        S.cyl(body, f'Standoff_{idx}', PICO_STANDOFF_D / 2.0, PICO_STANDOFF_H + 0.3, [px, py, z_floor - 0.3], op='join')
        S.cyl(body, f'Peg_{idx}',      PICO_PEG_D / 2.0,      PICO_PEG_H + 0.2,      [px, py, peg_z_top - 0.2], op='join')
        S.cone(body, f'PegTip_{idx}',  PICO_PEG_D / 2.0, PICO_PEG_TIP_D / 2.0, PICO_PEG_TIP_H,
               [px, py, peg_z_top + PICO_PEG_H], op='join')

    # 7. Cut 2x bottom through-slots through cradle floor (trimming outer standoff edge cleanly) so the
    #    FACE-UP Pico 2 W's pre-soldered downward-pointing male headers drop straight through to Z = -2.7 mm!
    for sname, sgn in [('HdrSlot_Bot', -1.0), ('HdrSlot_Top', 1.0)]:
        S.box(body, sname, [HDR_SLOT_LEN, HDR_SLOT_W, CRADLE_FLOOR_T + PICO_STANDOFF_H + 2.0],
              [PICO_CX - HDR_SLOT_LEN / 2.0, PICO_CY + sgn * HDR_ROW_DY - HDR_SLOT_W / 2.0, z_cradle - 1.0], op='cut')

    # 8. Add 5 raised wire-marker ridges (1.10 mm wide x 1.00 mm tall) on level rim (Z = 8.20..9.20 mm),
    #    matched to FACE-UP Pico 2 W (component side UP, micro-USB on the RIGHT +X):
    #      Inner +Y (GPU-facing) rim (Pins 1..20, right -> left):  k=0 GP0 (SDA), k=1 GP1 (SCL), k=2 GND
    #      Outer -Y rim              (Pins 40..21, right -> left): k=9 GP26 (NVVDD ADC), k=11 GP22 (PEX_RST_BUF*)
    x_pin0 = PICO_CX + 9.5 * 2.54  # 55.252 mm (Pin 1 on +Y row / Pin 40 on -Y row)
    ridge_w, ridge_h = 1.10, 1.00
    z_rim = z_plate1
    for rname, k, y0, ylen in [
        ('Ridge_GP0_SDA', 0,  cav_y0 + PICO_CAV_Y, CRADLE_Y1 - (cav_y0 + PICO_CAV_Y)),
        ('Ridge_GP1_SCL', 1,  cav_y0 + PICO_CAV_Y, CRADLE_Y1 - (cav_y0 + PICO_CAV_Y)),
        ('Ridge_GND',     2,  cav_y0 + PICO_CAV_Y, CRADLE_Y1 - (cav_y0 + PICO_CAV_Y)),
        ('Ridge_GP26_NV', 9,  WING_Y0 + 0.2,       cav_y0 - (WING_Y0 + 0.2)),
        ('Ridge_GP22_RS', 11, WING_Y0 + 0.2,       cav_y0 - (WING_Y0 + 0.2)),
    ]:
        rx = x_pin0 - k * 2.54
        S.box(body, rname, [ridge_w, ylen, ridge_h], [rx - ridge_w / 2.0, y0, z_rim], op='join')

    # 9. Cut 4 corner M2.5 mounting holes through entire corner screw columns!
    for cname, cx, cy in CORNERS:
        S.cyl(body, f'M25_{cname}', M25_HOLE_D / 2.0, col_h + 2.0, [cx, cy, col_z0 - 1.0], op='cut')

    # 10. Cut 5 stepped pogo-pin holes (widening upward: Ø1.78 bore Z_pcb=3..6, Ø2.50 flange pocket Z_pcb=6..8.2)
    for pname, px, py in PINS:
        S.cyl(body, f'Bore_{pname}', PIN_BORE_D / 2.0, DECK_T + 2.0, [px, py, z_plate0 - 1.0], op='cut')
        S.cyl(body, f'CB_{pname}',   FLANGE_CB_D / 2.0, DECK_T - LEDGE_REL + 1.0, [px, py, z_ledge], op='cut')


def _export_and_verify(S, out_sc, all_bodies):
    for bname in all_bodies:
        S.add('file.export', path=str(EXPORT / f'{bname}.stl'), bodies=[bname], format='stl')

    script_json = HERE / 'build_script.json'
    S.run(script_json, out_sc)
    script_json.unlink(missing_ok=True)

    bodies = evaluate(out_sc)
    print(f"Built {out_sc.name}: {len(bodies)} bodies")
    for bname in all_bodies:
        b = bodies[bname]
        vol = b.get('volume') if b.get('volume') is not None else b.get('volume_mm3')
        closed = b.get('closed')
        bb = b.get('bbox') or b.get('bounding_box')
        vol_s = f"{vol:.2f}" if isinstance(vol, (int, float)) else str(vol)
        print(f"  {bname:24s}: closed={closed} vol={vol_s} mm^3 bbox={bb}")
        assert closed is True, f"Open body {bname}: {b}"

    for bname in all_bodies:
        stl_p = EXPORT / f'{bname}.stl'
        assert stl_p.exists() and stl_p.stat().st_size > 84, f"Missing STL {stl_p}"
        data = stl_p.read_bytes()
        ntri = struct.unpack('<I', data[80:84])[0]
        dt = np.dtype([('n', '<3f4'), ('v0', '<3f4'), ('v1', '<3f4'), ('v2', '<3f4'), ('a', '<u2')])
        arr = np.frombuffer(data[84:84 + 50 * ntri], dtype=dt)
        pts = np.concatenate([arr['v0'], arr['v1'], arr['v2']], axis=0)
        sz = pts.max(axis=0) - pts.min(axis=0)
        print(f"  STL {bname:24s}: {ntri:5d} tris, size=({sz[0]:.3f}, {sz[1]:.3f}, {sz[2]:.3f}) mm")


def build():
    EXPORT.mkdir(parents=True, exist_ok=True)

    # --- Variant A: One-piece jig with integrated 3.0 mm bottom spacers (needs 3 mm build-plate supports) ---
    S = Script()
    add_jig(S, 'PogoJig_v2', z_shift=0.0, include_bottom_spacers=True)

    # PinFitGauge (5 test holes Ø1.60..1.85 mm with flange ledges)
    gx0, gy0 = 80.0, 22.0
    gw, gl, gh = 38.0, 10.0, 4.4
    S.box('PinFitGauge', 'Bar', [gw, gl, gh], [gx0, gy0, 0.0], first=True)
    S.box('PinFitGauge', 'Notch', [2.0, 2.0, gh + 2.0], [gx0 - 0.5, gy0 + gl - 1.5, -1.0], op='cut')
    for i, d in enumerate(GAUGE_DIAMS):
        hx = gx0 + 5.5 + i * 6.75
        hy = gy0 + gl / 2.0
        S.cyl('PinFitGauge', f'Bore_{i}', d / 2.0, gh + 2.0, [hx, hy, -1.0], op='cut')
        S.cyl('PinFitGauge', f'CB_{i}', FLANGE_CB_D / 2.0, 1.80, [hx, hy, gh - 1.60], op='cut')

    _export_and_verify(S, HERE / 'CMP_Pogo_v2.sc', ['PogoJig_v2', 'PinFitGauge'])

    # --- Variant B: 100% Support-Free jig (flat Z=0 bottom) + separate 3.0 mm BottomSpacer_3p0 ---
    S_sf = Script()
    add_jig(S_sf, 'PogoJig_v2_SupportFree', z_shift=-SPACER_H, include_bottom_spacers=False)

    # Separate 3.00 mm bottom corner spacer (print 4x flat on bed, zero supports!)
    S_sf.cyl('BottomSpacer_3p0', 'Body', SPACER_OD / 2.0, SPACER_H, [80.0, 10.0, 0.0], first=True)
    S_sf.cyl('BottomSpacer_3p0', 'Hole', M25_HOLE_D / 2.0, SPACER_H + 2.0, [80.0, 10.0, -1.0], op='cut')

    _export_and_verify(S_sf, HERE / 'CMP_Pogo_v2_SupportFree.sc', ['PogoJig_v2_SupportFree', 'BottomSpacer_3p0'])


if __name__ == '__main__':
    build()

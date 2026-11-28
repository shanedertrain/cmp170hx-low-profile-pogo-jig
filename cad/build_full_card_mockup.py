#!/usr/bin/env python3
"""Build a realistic full-card CMP 170HX mockup with the ONE-PIECE Level Low-Profile CMP-Pogo v2 jig
(one completely level 5.2 mm slab Z = 3.0..8.2 mm + 4x integrated M2.5x12 corner columns Z = 0.0..10.2 mm,
FACE-UP Pico 2 W with downward headers through floor slots and DIRECT taut soldered wires on top,
clearing the 13.0 mm CPU cooler AIO LCD keepout EVERYWHERE!).
"""
import argparse
import math
import sys
from pathlib import Path

import os
if os.environ.get('SCLIB_PATH'): sys.path.insert(0, os.environ['SCLIB_PATH'])
from sclib import Script, evaluate  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build as B  # noqa: E402


def color(S, bodies, hexcol, name, metallic=0.0, roughness=0.55, ior=1.5, opacity=None):
    if opacity is not None and opacity < 1.0:
        S.add('appearance.assign', bodies=bodies, color=hexcol, name=name, opacity=opacity)
    else:
        S.add('appearance.assign', bodies=bodies, color=hexcol, name=name,
              pbr={'metallic': metallic, 'roughness': roughness, 'dielectric_ior': ior})


def add_wire(S, name, pts, radius=0.38):
    """Build a smooth, direct 3D taut wire along arbitrary 3D segments with spherical bend elbows."""
    first = True
    for i in range(len(pts) - 1):
        (x0, y0, z0), (x1, y1, z1) = pts[i], pts[i + 1]
        dx, dy, dz = x1 - x0, y1 - y0, z1 - z0
        seg_len = math.sqrt(dx * dx + dy * dy + dz * dz)
        if seg_len < 1e-4:
            continue
        axis = [dx / seg_len, dy / seg_len, dz / seg_len]
        S.cyl(name, f'Seg{i}', radius, seg_len, [x0, y0, z0], axis=axis, first=first, op='join')
        first = False
        if i < len(pts) - 2:
            S.add('solid.sphere', radius=str(round(radius * 1.05, 4)), center=[str(x1), str(y1), str(z1)],
                  operation='join', targets=[name], name=S.uniq(f'{name}_Bend{i}'))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-ceiling', action='store_true', help='Omit the translucent 13 mm AIO ceiling plane for clean hero renders')
    ap.add_argument('--out', default=str(HERE / 'CMP_Pogo_v2_FullCard_Mockup.sc'))
    args = ap.parse_args()

    S = Script()

    # 1. FULL CMP 170HX GPU PCB (267 mm long x 104 mm body, Z = -1.6..0.0 mm)
    PCB_X0, PCB_X1 = -85.0, 182.0
    PCB_Y0, PCB_Y1 = -2.0, 102.0
    S.box('D_GPU_PCB', 'MainBoard', [PCB_X1 - PCB_X0, PCB_Y1 - PCB_Y0, 1.6], [PCB_X0, PCB_Y0, -1.6], first=True)
    S.box('D_GPU_PCB', 'PCIeTab', [89.0, 9.0, 1.6], [-56.0, PCB_Y1 - 0.5, -1.6], op='join')
    S.box('D_GPU_PCB', 'PCIeKey', [2.2, 7.5, 3.0], [-42.0, PCB_Y1 + 2.0, -2.3], op='cut')
    for i, nx0 in enumerate([-4.0, 18.0, 40.0]):
        S.box('D_GPU_PCB', f'NVLinkTab{i}', [18.0, 6.5, 1.6], [nx0, PCB_Y0 - 6.0, -1.6], op='join')
    color(S, ['D_GPU_PCB'], '#191d1a', 'GPU_PCB_MatteBlack', metallic=0.05, roughness=0.65)

    S.box('D_Gold_PCIe', 'Fingers', [85.0, 6.5, 1.72], [-54.0, PCB_Y1 + 1.5, -1.66], first=True)
    S.box('D_Gold_PCIe', 'KeyCut', [3.0, 8.0, 3.0], [-42.4, PCB_Y1 + 1.0, -2.3], op='cut')
    for i, nx0 in enumerate([-3.0, 19.0, 41.0]):
        S.box('D_Gold_PCIe', f'NVG{i}', [16.0, 4.5, 1.72], [nx0, PCB_Y0 - 5.2, -1.66], op='join')
    color(S, ['D_Gold_PCIe'], '#d4af37', 'Edge_Gold', metallic=0.92, roughness=0.22)

    # 2. DUAL-SLOT SILVER PASSIVE HEATSINK & SHROUD + I/O BRACKET + EPS-12V
    S.box('D_Shroud', 'OuterShell', [265.0, 102.0, 35.4], [PCB_X0 + 1.0, PCB_Y0 + 1.0, -37.0], first=True)
    S.box('D_Shroud', 'RearRecess', [12.0, 86.0, 29.0], [PCB_X1 - 12.0, PCB_Y0 + 9.0, -33.8], op='cut')
    S.box('D_Shroud', 'NVRelief', [66.0, 5.0, 12.0], [-6.0, PCB_Y0, -13.6], op='cut')
    color(S, ['D_Shroud'], '#c5cbd3', 'Aluminum_Shroud', metallic=0.82, roughness=0.30)

    for i in range(12):
        fy = PCB_Y0 + 12.0 + i * 7.0
        S.box('D_HeatsinkFins', f'Fin{i}', [14.0, 1.2, 27.0], [PCB_X1 - 14.5, fy, -32.8], first=(i == 0), op='join')
    color(S, ['D_HeatsinkFins'], '#9aa3ad', 'Heatsink_Fins', metallic=0.88, roughness=0.35)

    S.box('D_IOBracket', 'Faceplate', [1.8, 120.0, 40.0], [PCB_X0 - 1.8, PCB_Y0 - 6.0, -38.0], first=True)
    S.box('D_IOBracket', 'TopTab', [12.0, 20.0, 1.8], [PCB_X0 - 12.0, PCB_Y0 - 6.0, -38.0], op='join')
    for r in range(5):
        for c in range(2):
            S.box('D_IOBracket', f'Vent_{r}_{c}', [4.0, 14.0, 11.0],
                  [PCB_X0 - 3.0, PCB_Y0 + 10.0 + r * 18.0, -32.0 + c * 15.0], op='cut')
    color(S, ['D_IOBracket'], '#aeb6bf', 'Steel_Bracket', metallic=0.90, roughness=0.28)

    S.box('D_EPS12V', 'Housing', [14.0, 20.0, 10.5], [PCB_X1 - 15.0, 52.0, -12.1], first=True)
    color(S, ['D_EPS12V'], '#141619', 'Connector_Black', metallic=0.0, roughness=0.5)

    # 3. BACKSIDE GA100 X-BRACKET + 4 SCREWS + NVVDD CAP BANK + U809/Q808 SMDs
    S.box('D_XBracket', 'CenterPlate', [62.0, 72.0, 2.0], [0.5, 11.5, 0.0], first=True)
    S.box('D_XBracket', 'DieWindow', [36.0, 40.0, 4.0], [13.5, 28.0, -1.0], op='cut')
    S.box('D_XBracket', 'TopNotch', [42.0, 14.0, 4.0], [10.5, 72.0, -1.0], op='cut')
    S.box('D_XBracket', 'BotNotch', [42.0, 12.0, 4.0], [10.5, 9.0, -1.0], op='cut')
    S.box('D_XBracket', 'LeftNotch', [10.0, 46.0, 4.0], [-1.0, 25.0, -1.0], op='cut')
    S.box('D_XBracket', 'RightNotch', [10.0, 46.0, 4.0], [54.0, 25.0, -1.0], op='cut')
    color(S, ['D_XBracket'], '#8c949e', 'Steel_XBracket', metallic=0.85, roughness=0.35)

    x_bodies = []
    for tag, sx, sy, _ in B.XSCREW_SCALLOPS:
        nm = f'D_{tag}'
        S.cyl(nm, 'Collar', 3.4, 2.6, [sx, sy, 0.0], first=True)
        S.cyl(nm, 'Head',   2.6, 2.0, [sx, sy, 2.5], op='join')
        x_bodies.append(nm)
    color(S, x_bodies, '#6e7681', 'XScrew_Steel', metallic=0.90, roughness=0.25)

    first_cap = True
    for r in range(3):
        for c in range(4):
            S.box('D_BacksideSMDs', f'Cap_{r}_{c}', [6.8, 4.2, 1.8],
                  [18.0 + c * 8.2, 34.0 + r * 11.0, 0.0], first=first_cap, op='join')
            first_cap = False
    S.box('D_BacksideSMDs', 'U809', [2.8, 2.0, 1.1], [11.0, 84.5, 0.0], op='join')
    S.box('D_BacksideSMDs', 'Q808', [3.2, 2.2, 1.1], [21.2, 89.2, 0.0], op='join')
    for side_x in [-24.0, -16.0, 72.0, 80.0]:
        for k in range(10):
            S.box('D_BacksideSMDs', f'MLCC_{int(side_x)}_{k}', [3.2, 1.6, 1.1], [side_x, 12.0 + k * 7.8, 0.0], op='join')
    color(S, ['D_BacksideSMDs'], '#2b2d30', 'SMD_Black', metallic=0.1, roughness=0.45)

    # 4. ONE-PIECE LOW-PROFILE FLAT POGOJIG_V2 (integrated 3.0 mm spacers + flat face-up Pico cradle at Z = 0.0!)
    B.add_jig(S, 'PogoJig_v2', z_shift=0.0)
    color(S, ['PogoJig_v2'], '#1e222a', 'PETG_Black', metallic=0.0, roughness=0.38)

    # 4x M2.5 x 12 mm stainless screw heads seated on top of integrated 2.0 mm top bosses (Z_pcb = 10.2..12.0 mm < 13 mm!)
    sc_bodies = []
    for cname, cx, cy in B.CORNERS:
        snm = f'D_M25x12_{cname}'
        S.cyl(snm, 'Head', 2.25, 1.8, [cx, cy, B.SPACER_H + B.DECK_T + B.TOP_BOSS_H], first=True)
        sc_bodies.append(snm)
    color(S, sc_bodies, '#d0d7de', 'Stainless_Screw', metallic=0.92, roughness=0.22)

    # 5x Gold 9.5 mm Pogo Pins
    pin_bodies = []
    pin_pos = {}
    for pname, px, py in B.PINS:
        pin_pos[pname] = (px, py)
        nm = f'D_Pin_{pname}'
        S.cyl(nm, 'Barrel',  0.75, 5.0,  [px, py, 1.0], first=True)
        S.cyl(nm, 'Flange',  1.00, 0.5,  [px, py, 6.0], op='join')
        S.cyl(nm, 'Tail',    0.45, 2.0,  [px, py, 6.5], op='join')
        S.cyl(nm, 'Plunger', 0.45, 1.05, [px, py, 0.0], op='join')
        pin_bodies.append(nm)
    color(S, pin_bodies, '#e0b84c', 'Gold_Brass', metallic=0.92, roughness=0.22)

    # FACE-UP Raspberry Pi Pico 2 W inside the level NVLink-edge slab (PCB at Z_pcb = 5.8..6.8 mm!)
    #   Component side UP (micro-USB on right +X, Wi-Fi shield on left -X), pre-soldered male headers pointing DOWN!
    pz0 = B.CRADLE_Z0 + B.CRADLE_FLOOR_T + B.PICO_STANDOFF_H  # 5.80 mm!
    px0, py0 = B.PICO_CX - 25.5, B.PICO_CY - 10.5
    S.box('D_Pico2W', 'PCB', [51.0, 21.0, 1.0], [px0, py0, pz0], first=True)
    for idx, (sx, sy) in enumerate([(-1, -1), (1, -1), (-1, 1), (1, 1)]):
        S.cyl('D_Pico2W', f'MH_{idx}', 1.05, 3.0, [B.PICO_CX + sx * 23.5, B.PICO_CY + sy * 5.7, pz0 - 1.0], op='cut')
    color(S, ['D_Pico2W'], '#1e7e34', 'Pico_Green', metallic=0.05, roughness=0.45)

    # Components on TOP (+Z) of face-up Pico 2 W (micro-USB Z = 6.8..9.6 mm, Wi-Fi shield Z = 6.8..9.0 mm)
    S.box('D_Pico2W_USB',  'MicroUSB', [5.6, 7.6, 2.8],   [px0 + 46.5, py0 + 6.7, pz0 + 1.0], first=True)
    S.box('D_Pico2W_Wifi', 'Shield',   [10.0, 12.0, 2.2], [px0 + 4.0, py0 + 4.5, pz0 + 1.0], first=True)
    color(S, ['D_Pico2W_USB', 'D_Pico2W_Wifi'], '#c0c5ce', 'Shield_Metal', metallic=0.88, roughness=0.25)

    # Downward-pointing pre-soldered headers on UNDERSIDE (-Z) passing cleanly through cradle floor slots:
    #   Black plastic insulator: Z = 3.3..5.8 mm; gold male pins: Z = -2.7..3.3 mm!
    S.box('D_Pico2W_HdrBot', 'Row40_21', [50.8, 2.54, 2.5], [B.PICO_CX - 25.4, B.PICO_CY - 8.89 - 1.27, pz0 - 2.5], first=True)
    S.box('D_Pico2W_HdrTop', 'Row1_20',  [50.8, 2.54, 2.5], [B.PICO_CX - 25.4, B.PICO_CY + 8.89 - 1.27, pz0 - 2.5], first=True)
    color(S, ['D_Pico2W_HdrBot', 'D_Pico2W_HdrTop'], '#111111', 'Header_Plastic', metallic=0.0, roughness=0.5)

    first_hp = True
    for sgn in (-1.0, 1.0):
        hy = B.PICO_CY + sgn * 8.89
        for k in range(20):
            hx = B.PICO_CX + (9.5 - k) * 2.54
            S.box('D_Pico2W_PinsDown', f'Pin_{int(sgn > 0)}_{k}', [0.64, 0.64, 6.0],
                  [hx - 0.32, hy - 0.32, pz0 - 8.5], first=first_hp, op='join')
            first_hp = False
    color(S, ['D_Pico2W_PinsDown'], '#d4af37', 'Header_GoldPins', metallic=0.92, roughness=0.22)

    # 5 DIRECT, TAUT straight-line wires soldered straight from pogo tails to TOP header joints of face-up Pico 2 W:
    #   Inner +Y row (Pins 1..20, right -> left):  k=0 GP0 (SDA), k=1 GP1 (SCL), k=2 GND
    #   Outer -Y row (Pins 40..21, right -> left): k=9 GP26 (NVVDD), k=11 GP22 (PEX_RST)
    x_pin0 = B.PICO_CX + 9.5 * 2.54
    wire_specs = [
        ('D_Wire_PEX_RST',  'P1_PEX_RST',  11, -8.89, '#f1c40f',  8.90),
        ('D_Wire_NVVDD',    'P4_NVVDD',     9, -8.89, '#2ecc71',  8.90),
        ('D_Wire_GND',      'P5_GND',       2,  8.89, '#8b5a2b',  9.70),
        ('D_Wire_I2CC_SDA', 'P2_I2CC_SDA',  0,  8.89, '#e67e22', 10.55),
        ('D_Wire_I2CC_SCL', 'P3_I2CC_SCL',  1,  8.89, '#e74c3c', 11.40),
    ]
    solder_bodies = []
    for wname, pkey, k, yoff, wcol, run_z in wire_specs:
        sx, sy = pin_pos[pkey]
        tx, ty = x_pin0 - k * 2.54, B.PICO_CY + yoff
        jnm = f'D_Solder_{pkey}'
        # Soldered joint blob on TOP of the face-up header pin (Z_pcb = 6.8..8.3 mm!)
        S.cyl(jnm, 'Fillet', 0.90, 1.5, [tx, ty, pz0 + 1.0], first=True)
        solder_bodies.append(jnm)
        # Direct taut diagonal run straight from pogo tail (sx, sy, 8.5) to top solder joint (tx, ty, 8.0)!
        pts = [(sx, sy, 8.4), (sx, sy, run_z), (tx, ty, run_z), (tx, ty, pz0 + 2.2)]
        add_wire(S, wname, pts, radius=0.38)
        color(S, [wname], wcol, f'Col_{wname}', metallic=0.0, roughness=0.45)
    color(S, solder_bodies, '#c8d0d8', 'Solder_Tin', metallic=0.90, roughness=0.25)

    # 5. VISUAL REFERENCE: Translucent 13.0 mm CPU Cooler AIO LCD Screen Keepout (see-through in SolidCraft!)
    if not args.no_ceiling:
        S.box('D_AIO_13mm_Ceiling', 'ScreenBottom', [86.0, 145.0, 2.0], [-12.0, -41.0, 13.0], first=True)
        color(S, ['D_AIO_13mm_Ceiling'], '#3498db', 'AIO_13mm_Ceiling', opacity=0.14)

    script_json = HERE / 'fullcard_script.json'
    out_sc = Path(args.out)
    S.run(script_json, out_sc)
    script_json.unlink(missing_ok=True)
    bodies = evaluate(out_sc)
    print(f"Built {out_sc.name}: {len(bodies)} bodies")
    for k, b in bodies.items():
        assert b.get('closed') is True, f"Open body {k}"
    print("Full-card taut-wire mockup: all bodies closed OK!")


if __name__ == '__main__':
    main()

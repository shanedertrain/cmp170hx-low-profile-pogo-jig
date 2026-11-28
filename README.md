# CMP 170HX Low-Profile One-Piece Pogo Jig

A single-piece, low-profile (`< 13 mm` total installed height) 3D-printable pogo-pin voltage-fault-injection (VFI) jig for the **NVIDIA CMP 170HX** and **Raspberry Pi Pico / Pico 2 / Pico 2 W**, designed for tight SFF / mini-ITX enclosures where a CPU cooler or AIO pump LCD sits directly above the GPU backplate.

![Assembly Close-Up](docs/assembly_closeup.png)

## Highlights

- **Strict `< 13 mm` vertical clearance everywhere** — one completely level `5.2 mm` slab (`Z = 3.0..8.2 mm`) with integrated `M2.5 × 12 mm` screw bosses (`12.0 mm` installed screw head height), taut direct soldered wires (`≤ 11.8 mm`), and a face-up Pico 2 W cradle extending past the NVLink edge.
- **Two print options — one-piece OR 100% support-free** — the default `PogoJig_v2` integrates all `4×` bottom `3.0 mm` standoffs and `4×` top `2.0 mm` `M2.5 × 12 mm` screw bosses into one single piece (`Z = 0.0..10.2 mm`, zero loose hardware); an included **support-free alternative** (`PogoJig_v2_SupportFree` + `4× BottomSpacer_3p0`) prints flat with zero supports, ~48% faster and ~28% less filament (see [Two Print Variants Included](#two-print-variants-included)).
- **Face-up Raspberry Pi Pico / Pico 2 W snap-peg cradle** — `4×` tightened `Ø2.12 mm` press-fit alignment pegs (with `0.35 mm` tapered lead-in tips) on exact `47.00 × 11.40 mm` Pico mounting centers, `2×` bottom header through-slots (`3.00 × 51.80 mm`) so pre-soldered downward-pointing male headers drop cleanly past the NVLink edge, an open `12.0 mm` right-end micro-USB notch, and `5×` raised wire-marker ridges matched to the face-up pinout.
- **Designed for `9.5 mm` flanged pogo pins (no glue needed in PETG!)** — `Ø1.78 mm` vertical press-fit barrel guide bores (`Z = 3.0..6.0 mm`, verified on Bambu H2D PETG coupon), flat internal flange ledges at `Z = 6.00 mm` (`1.00 mm` nominal spring compression), and `Ø2.50 mm` top counterbore flange pockets (`Z = 6.0..8.2 mm`).
- **Clearance & inspection built in** — `4×` edge scallops (`R4.5–5.0 mm`) clear the CMP 170HX X-bracket heatsink screws, and `2×` large sighting windows let you visually verify every pogo tip on its pad/via before power-on.
- **Included `PinFitGauge.stl`** — quick 5-hole (`Ø1.60, 1.65, 1.72, 1.78, 1.85 mm`) test coupon to check your printer's PETG press-fit tolerance before printing or gluing pins.

![Full-Card Assembly](docs/assembly_hero.png)

![13 mm Cooler Keepout Profile](docs/assembly_clearance.png)

---

## Bill of Materials

| Qty | Item | Notes |
| --- | --- | --- |
| 1 | `PogoJig_v2` *(or `PogoJig_v2_SupportFree` + `4× BottomSpacer_3p0`)* | Print in **PETG** (or ABS/ASA) — mounts directly over a hot GPU PCB; support-free variant saves time & filament |
| 5 | `9.5 mm` flanged spring pogo pins | `Ø0.90 × 2.0 mm` plunger, `Ø1.50 × 5.0 mm` barrel, `Ø2.00 × 0.50 mm` flange, `Ø0.90 × 2.0 mm` solder tail |
| 4 | `M2.5 × 12 mm` machine screws | Clamps the `10.2 mm` integrated corner columns with `1.8 mm` engagement; heads sit at `12.0 mm` |
| 1 | Raspberry Pi Pico / Pico 2 / Pico 2 W | Standard `2×20` pre-soldered straight male headers pointing **down** |
| ~50 cm | `28–30 AWG` hookup wire | Soldered tautly from the pogo tails straight to the top header joints |
| — | Thin CA / superglue *(optional)* | Optional retention drop in each `Ø2.50 mm` flange pocket — `Ø1.78 mm` bores already press-fit tightly in PETG without glue |

---

## Wiring & Raised Marker Ridge Map

Seat the Raspberry Pi Pico / Pico 2 W **face-up** (component side UP, micro-USB port on the **right `+X`**, pre-soldered male headers pointing **down** through the two floor slots). The five `1.10 × 1.00 mm` raised ridges on the cradle rim align directly with the five pins you solder to:

| Pogo Bore | Wire Color (Mockup) | CMP 170HX Test Point | Signal | Pico 2 / 2 W Pin | Marker Ridge Rim |
| --- | --- | --- | --- | --- | --- |
| **P1** (top-left) | Yellow | Via next to `U809` | `PEX_RST_BUF*` | **`GP22`** (Pin 29) | Outer `-Y` rim (`k = 11`) |
| **P2** (top-middle) | Orange | Pad above `Q808` | `I2CC_SDA` | **`GP0`** (Pin 1) | Inner `+Y` (GPU-facing) rim (`k = 0`) |
| **P3** (top-right) | Red | Pad below-left of `Q808` | `I2CC_SCL` | **`GP1`** (Pin 2) | Inner `+Y` (GPU-facing) rim (`k = 1`) |
| **P4** (center) | Green | `NVVDD` 470 µF core cap (`+`) | `NVVDD` ADC sense | **`GP26`** (Pin 31, ADC0) | Outer `-Y` rim (`k = 9`) |
| **P5** (middle-right) | Brown | Ground pad / X-bracket | `GND` | **`GND`** (Pin 3) | Inner `+Y` (GPU-facing) rim (`k = 2`) |

> **Note:** On official RP2350A Pico 2 / Pico 2 W boards, `GP26` is `ADC0` (no series resistor on `PEX_RST_BUF*`). Always verify pad alignment through the sighting windows and check continuity with a multimeter (power OFF, Pico unplugged) before powering the card.

---

## Two Print Variants Included

Both variants produce the **exact same assembled geometry** (`< 13 mm` cooler clearance, `Z = 6.0 mm` pogo flange ledges, `10.2 mm` clamped screw stack for `M2.5 × 12 mm` screws):

| Variant | Parts to Print | Supports | H2D Print Time | PETG Used | Best For |
| --- | --- | --- | ---: | ---: | --- |
| **One-Piece (Integrated Spacers)** | `1× PogoJig_v2` (+ optional `PinFitGauge`) | `3.0 mm` build-plate-only tree supports under flat bottom | `1h 54m` (`51` layers) | `30.3 g` | Zero loose spacers during card installation |
| **Support-Free (Separate Spacers)** | `1× PogoJig_v2_SupportFree` + `4× BottomSpacer_3p0` (+ optional `PinFitGauge`) | **None (`0` supports)** | **`1h 00m`** (`36` layers) | **`22.0 g`** | **~48% faster, ~28% less filament, zero support removal** |

---

## 3D Printing Recommendations

- **Material:** PETG (preferred over PLA for GPU thermal resistance).
- **Settings (verified in both `.3mf` plates for Bambu Lab H2D 0.4 mm nozzle):**
  - `0.20 mm` layer height, **4 wall loops**, **20% gyroid** infill, **Arachne** wall generator.
  - **One-Piece plate ([prints/CMP_Pogo_v2_PETG.3mf](prints/CMP_Pogo_v2_PETG.3mf)):** `tree(auto)` **build-plate only** (`Z = 0.20..2.80 mm` strictly under the `Z = 3.00 mm` slab underside; all top bores, pegs, header slots, and ridges print support-free).
  - **Support-Free plate ([prints/CMP_Pogo_v2_SupportFree_PETG.3mf](prints/CMP_Pogo_v2_SupportFree_PETG.3mf)):** **Supports OFF** — the flat underside of `PogoJig_v2_SupportFree` and all `4× BottomSpacer_3p0` sit dead flat on `Z = 0.0 mm`.

---

## Repository Contents

- [`stl/PogoJig_v2.stl`](stl/PogoJig_v2.stl) — One-piece jig with integrated `3.0 mm` bottom spacers (`62.5 × 131.3 × 10.2 mm`)
- [`stl/PogoJig_v2_SupportFree.stl`](stl/PogoJig_v2_SupportFree.stl) — Support-free flat-bottom jig (`62.5 × 131.3 × 7.2 mm`, keeps integrated `2.0 mm` top `M2.5 × 12` bosses)
- [`stl/BottomSpacer_3p0.stl`](stl/BottomSpacer_3p0.stl) — Separate `Ø6.4 × 3.0 mm` bottom corner spacer (print `4×` for the support-free variant)
- [`stl/PinFitGauge.stl`](stl/PinFitGauge.stl) — 5-hole (`Ø1.60–1.85 mm`) pogo barrel fit test strip
- [`prints/CMP_Pogo_v2_PETG.3mf`](prints/CMP_Pogo_v2_PETG.3mf) — Ready-to-print H2D / OrcaSlicer plate (one-piece integrated-spacer variant)
- [`prints/CMP_Pogo_v2_SupportFree_PETG.3mf`](prints/CMP_Pogo_v2_SupportFree_PETG.3mf) — Ready-to-print H2D / OrcaSlicer plate (**support-free** variant with `4× BottomSpacer_3p0`)
- [`cad/CMP_Pogo_v2.sc`](cad/CMP_Pogo_v2.sc), [`cad/CMP_Pogo_v2_SupportFree.sc`](cad/CMP_Pogo_v2_SupportFree.sc), [`cad/CMP_Pogo_v2_FullCard_Mockup.sc`](cad/CMP_Pogo_v2_FullCard_Mockup.sc) — Native SolidCraft CAD files
- [`cad/build.py`](cad/build.py) & [`cad/build_full_card_mockup.py`](cad/build_full_card_mockup.py) — Parametric SolidCraft Python generators (builds both variants)
- [`docs/`](docs/) — High-resolution assembly and clearance demonstration renders

---

## Acknowledgments & License

Inspired by the CMP 170HX VFI community (`pico-ga100vfi`, `cmp170hx-8gb-vfi-tools`, and `Sacha-FALL/CMP-Pogo`). This CAD model and all scripts/renders in this repository are an independent clean-room parametric design written from scratch and released under the [MIT License](LICENSE).

# 🔧 Volvo V50 1.6D / PSA 1.6 HDi Euro 4 (`D4164T` / `DV6TED4`) — Complete EGR & Cooler Delete CAD Kit (4mm Laser-Cut DXF + PA-CF 3D Print STL)

![Engine](https://img.shields.io/badge/Engine-Volvo%20D4164T%20%7C%20PSA%20DV6TED4%2016V-blue)
![Standard](https://img.shields.io/badge/Emission%20Layout-Euro%204%20(75%20%2F%2090%20%2F%20109%20HP)-orange)
![ExhaustSide](https://img.shields.io/badge/Exhaust%20Port-4mm%20304%20Stainless%20Laser%20DXF-critical)
![IntakeSide](https://img.shields.io/badge/Intake%20Manifold-100%25%20Infill%20PA--CF%20STL%20%2B%20OEM%20Collar-brightgreen)
![Status](https://img.shields.io/badge/Fitment-Real%20Vehicle%20Verified-success)

Complete, caliper-measured, and vehicle-verified **EGR Valve + Water-Cooled EGR Cooler + EGR Crossover Pipe Delete CAD Package (`.DXF` & `.STL`)** for the **Volvo V50 1.6D (`D4164T`)** and shared **PSA 1.6 HDi / Ford 1.6 TDCi / Mazda 1.6 CiTD / MINI R56 Cooper D (`DV6TED4` 16V Euro 4)** common-rail turbodiesel platform.

> **Why Full Hardware Delete?**
> On high-mileage `DV6TED4` / `D4164T` 16V engines, heavy soot accumulation prevents the EGR pintle from seating fully closed, while the intake pipe O-ring and `1628.3J` V-band clamp develop chronic boost/exhaust leaks. A partially stuck-open EGR valve bleeds exhaust turbine drive pressure before the `GT1544V` VNT turbocharger and suffocates low-RPM combustion — causing **dead low-end torque below `2,000–2,200 RPM`**. Removing the entire EGR valve, heat exchanger, and crossover pipe permanently eliminates carbon ingestion, coolant-to-exhaust failure points, and boost leaks.

---

## 📸 Real-World Vehicle Installation Photos

| 1) Intake Manifold Port (`100% Infill PA-CF` Plug + Cut OEM `9646996880` Collar) | 2) Cylinder Head Exhaust Port (`4 mm` Laser-Cut 304 Stainless Plate) | 3) Salvaged OEM EGR Pipe Collar (`PSA 9646996880` Cut from EGR Tube) |
| :---: | :---: | :---: |
| ![Installed Intake Manifold Plug](images/01_installed_intake_manifold_pacf_plug.jpg) | ![Installed Cylinder Head 4mm Stainless Plate](images/02_installed_cylinder_head_4mm_stainless_egr_plate.jpg) | ![Cut OEM 9646996880 Stainless Collar](images/03_oem_9646996880_cut_egr_pipe_collar.jpg) |
| *`PA-CF` monolithic flat-hat plug pressed & sealed with Victor Reinz RTV inside the cut OEM stainless collar on top of the `0361.N3` intake manifold* | *`4 mm` laser-cut stainless steel blanking plate bolted directly to the rear-right cylinder head exhaust port (`2 × M6x16` bolts)* | *Caliper-verified OEM collar: `66.60 × 53.70 mm` outer, `Ø42.5 mm` upper cup, `Ø36.6–36.8 mm` sleeve ID, `~23 mm` axial height* |

---

## 🛠️ System Architecture & Hybrid Engineering Solution

When removing the **EGR Valve** (`Volvo 36001412` / `PSA 1618.NR`), **EGR Cooler** (`Volvo 31259251` / `NRF 48316`), and **EGR Crossover Pipe** (`PSA 1618.61` / `Volvo 30711098`), two gas ports must be sealed and one coolant loop bypassed:

```mermaid
flowchart LR
    HEAD["🔥 Cylinder Head Rear Port\n(Exhaust Gas: 400–650 °C / ~3 bar)"] -->|"Sealed with OEM Metal Gasket\n(PSA 1618.AW / Volvo 30711097)"| P1["🛡️ Part 1: 4 mm 304 Stainless\nLaser-Cut Blanking Plate\n(52.5 mm Pitch | 2 × M6x16 Bolts)"]
    INTAKE["💨 Plastic Intake Manifold\n(PSA 0361.N3 — Clean Boost Only\n40–85 °C / ~1.5 bar)"] -->|"Cut OEM Collar (PSA 9646996880)\n+ Victor Reinz Reinzosil RTV"| P2["🔩 Part 2: 100% Infill PA-CF\n3D-Printed Flat-Hat Plug\n(54.65 mm Pitch, 5.85 mm Offset)"]
    COOL["💧 Thermostat Housing Stub\n(Ø19 mm Coolant Port)"] -->|"Remove 190 mm Jumper (PSA 1317.N7)\nDirect Loop or 22×19 mm Brass Coupler"| HOSE["🔄 Rear Ø19 mm Coolant Hose\n(Zero-Leak Bypass)"]
```

### 1. Cylinder Head Exhaust EGR Port → `4 mm` Laser-Cut Stainless Steel (`.DXF`)
- **Primary File:** [`laser_cut_4mm_dxf/01_Cylinder_Head_EGR_Blanking_Plate_4mm_Stainless_MicroSlot.dxf`](laser_cut_4mm_dxf/01_Cylinder_Head_EGR_Blanking_Plate_4mm_Stainless_MicroSlot.dxf)
- **Why Metal Only:** This port opens directly into the internal exhaust passage of the aluminum cylinder head (`400–650 °C` EGT and `~3 bar` exhaust backpressure), right next to the plastic fuel filter housing and diesel return lines. **Never use 3D-printed polymers here.**
- **Specifications:**
  - **Material:** `4.0 mm` (or `5.0 mm`) `304` / `316` Stainless Steel (`AC1009` R12 `.DXF` with true mathematical `ARC` + `LINE` entities, `1:1 mm`, zero text/annotations).
  - **Dimensions:** `64.53 × 41.73 mm` parallelogram footprint, covering the `Ø26.0 mm` exhaust port with `> 8 mm` continuous sealing land.
  - **Fasteners & Seal:** Nominal **`52.50 mm`** bolt spacing (`7.0 × 9.0 mm` closed micro-slots accommodate `50.5–54.5 mm` tolerances). Reuses the cleaned OEM multi-layer steel gasket (`PSA 1618.AW` / `Volvo 30711097` / `Elring 569.360`) + **`2 × M6x16` hex flange bolts** *(replaces the long `M6x85` OEM valve through-bolts)*.

### 2. Intake Manifold Top Port (`PSA 0361.N3`) → Salvaged OEM Steel Collar + `100% Infill PA-CF` 3D-Printed Plug (`.STL`)
- **Vehicle-Tested File:** [`manifold_3d_print_stl/01_VEHICLE_TESTED_Intake_Manifold_FlatHat_Plug_TightFit_PACF_ABS.stl`](manifold_3d_print_stl/01_VEHICLE_TESTED_Intake_Manifold_FlatHat_Plug_TightFit_PACF_ABS.stl)
- **How It Works:**
  1. Cut the stainless EGR pipe (`PSA 1618.61`) to release its stamped stainless steel mounting collar (**`PSA 9646996880`**). Keeping the factory steel collar preserves exact manifold spigot fitment and steel-under-bolt-head clamping strength.
  2. Print the monolithic flat-hat plug in **`PA-CF` (Carbon-Fiber Reinforced Nylon)** at **`100% infill`** (`8 wall loops`, support-free orientation with the flat top face on the build plate). Once the EGR circuit is removed, zero exhaust gas reaches the intake manifold — only intercooled charge air (`~40–85 °C`, `~1.5 bar` boost), well below `PA-CF`'s `~190 °C` HDT, while `PA-CF` is completely immune to diesel blow-by oil mist.
  3. Degrease both parts with brake cleaner, coat the inner bore of the `9646996880` steel collar, its top mating surface, and the **3 rounded circumferential RTV locking grooves** on the plug barrel with **Victor Reinz `Reinzosil` (`+300 °C` oxim-cure RTV silicone)**, and press the plug firmly through the top of the steel collar.
  4. Apply a thin bead of `Reinzosil` to the underside of the collar assembly, align the asymmetric bolt ears, bolt down with **`2 × M6x25` bolts + washers**, and allow the RTV to cure fully before boosting.
- **Crucial Caliper-Verified Asymmetric Geometry (`PSA 9646996880`):**
  - **Outer Width (Ear-to-Ear):** `66.60 mm` | **Main Circular Body OD:** `Ø53.70 mm`
  - **Bolt Center-to-Center Pitch:** **`54.65 mm`**
  - **Poka-Yoke Asymmetric Offset:** The bolt centerline is offset by **`5.85 mm`** from the center of the `Ø53.70 mm` circle *(symmetric aftermarket drawings will misalign with the bore!)*.
  - **Collar Internal Bore:** `Ø42.50 mm` upper cup stepping down to a **`Ø36.60–36.80 mm`** cylindrical sleeve (`~23.0 mm` total height). The plug features a `7.5 mm` thick solid flat cap + `21.0 mm` monolithic tapered core (`Ø42.15 mm` neck → `Ø37.10–36.70 mm` interference taper).

### 3. EGR Cooler Coolant Hose Bypass
The factory water-cooled EGR cooler (`NRF 48316` / `Volvo 31259251`) uses dual-size water spigots: **`Ø22 mm` inlet** and **`Ø19 mm` outlet**.
- **Method A — Direct OEM Thermostat Loop (Recommended, Zero Extra Joints):** Remove the short `190 mm` rubber jumper hose (`PSA 1317.N7` / `Ford 1487881`, `21 mm ↔ 19 mm`) between the EGR cooler and thermostat housing completely. Route the remaining **`Ø19 mm`** rear coolant hose directly onto the vacated **`Ø19 mm`** stub on the thermostat water outlet housing.
- **Method B — Inline Hose Joiner:** Join the two hoses using a **`22 × 19 mm` stepped reducer** (or **`Ø20 mm` straight**) **brass or aluminum barbed coupler** + 2 stainless hose clamps *(never use plastic joiners in a `95–105 °C` pressurized coolant loop)*.

---

## 📐 Technical Drawings & Photogrammetric Verification

| 3D Plug Print Orientation & Collar Assembly Cross-Section | Perspective-Rectified Caliper Overlay on OEM `9646996880` |
| :---: | :---: |
| ![Manifold Plug Cross Section](images/04_manifold_plug_cross_section.png) | ![Caliper Overlay Verification](images/06_caliper_overlay_verification.png) |

| 4 mm Stainless Laser-Cut Verification Sheet (`.DXF` Parsed) | EGR Cooler Coolant Bypass Routing (`PSA DV6TED4`) |
| :---: | :---: |
| ![Laser Cut Verification Sheet](images/05_laser_cut_dimensions_sheet.png) | ![Coolant Hose Bypass Diagram](images/07_coolant_hose_bypass_diagram.png) |

---

## 🧰 Bill of Materials (BOM)

| Item | Specification / Part Ref | Qty | Notes |
| :--- | :--- | :---: | :--- |
| **Exhaust Blanking Plate** | `4 mm` `304/316` Stainless Steel (`01_Cylinder_Head_...dxf`) | 1 | Laser-cut `1:1 mm`; deburr flat mating side with 100-grit sandpaper |
| **Exhaust Gasket** | OEM `PSA 1618.AW` / `Volvo 30711097` / `Elring 569.360` | 1 | Reuse cleaned OEM MLS steel gasket (do not use silicone on exhaust side) |
| **Exhaust Bolts** | `M6 × 16 mm` Hex Flange Bolts (Class 8.8 or A2-70) + Washers | 2 | Replaces factory `M6 × 85 mm` long EGR valve bolts |
| **Intake Manifold Plug** | `PA-CF` (`100%` infill, `8` walls) (`01_VEHICLE_TESTED_...stl`) | 1 | `~85% Gyroid` + `0.95` flow also works cleanly if avoiding `100%` over-extrusion |
| **OEM Manifold Collar** | Salvaged `PSA 9646996880` Stamped Stainless Collar | 1 | Cut free from the removed `PSA 1618.61` metal EGR tube |
| **Intake Bolts** | `M6 × 25 mm` Hex Bolts + Wide `M6` Washers | 2 | Accounts for `7.5 mm` `PA-CF` cap + steel collar thickness |
| **RTV Silicone Sealant** | **Victor Reinz `Reinzosil`** (`+300 °C` Anthracite RTV) | 1 | Used ONLY on the cool intake manifold collar & plug grooves; cure before driving |
| **Coolant Bypass** | Direct loop onto thermostat stub **or** `22 × 19 mm` / `Ø20 mm` brass coupler | 0–1 | Plus 2 stainless worm-drive clamps (`16–27 mm`) if using inline coupler |

---

## 🚗 Vehicle Compatibility (`DV6TED4` / `D4164T` 16V Euro 4)

Fits **1.6L 16-Valve Euro 4 (`75 / 90 / 109 HP`)** engines equipped with the rear horizontal water-cooled EGR heat exchanger and top-entry `PSA 0361.N3` plastic intake manifold *(does **not** fit later 2010+ Euro 5 8-Valve `DV6C` / `D4162T` engines)*:

- **Volvo:** `C30`, `S40 II`, `V50`, `S80 II`, `V70 III` — **1.6D (`D4164T`, 109 HP / 80 kW, 2005–2010)**
- **Peugeot:** `206`, `207`, `307`, `308 I`, `407`, `1007`, `3008 I`, `5008 I`, `Partner` — **1.6 HDi 16V (`9HZ` / `9HY` / `9HX`, `DV6TED4`)**
- **Citroën:** `C2`, `C3 I`, `C3 Picasso`, `C4 I`, `C4 Picasso`, `C5 II/III`, `Xsara Picasso`, `Berlingo` — **1.6 HDi 16V (`DV6TED4`)**
- **Ford:** `Focus II`, `C-Max`, `Fiesta V/VI`, `Fusion` — **1.6 TDCi (`G8DA` / `G8DB` / `HHDA`)**
- **Mazda:** `Mazda 3 (BK / BL)` — **1.6 MZ-CD / CiTD (`Y6`)**
- **MINI:** `Cooper D / One D (R55 / R56)` — **1.6D (`W16D16`, 2006–2010)**

> **⚠️ ECU Remap / Off-Road Notice:** For off-road / motorsport / track use where permitted. On Euro 4 `Bosch EDC16C34` ECUs, blocking EGR flow increases fresh air mass measured by the MAF sensor and may log `P0401`/`P0402` or trigger limp mode unless **EGR OFF** is programmed in the ECU calibration.

---

## 📂 Repository Structure

```text
├── images/                                  # Real installation photos, cross-sections & verification sheets
├── laser_cut_4mm_dxf/                       # 1:1 mm AutoCAD R12 DXF files (true ARC/LINE/CIRCLE primitives, layer '0')
│   ├── 01_Cylinder_Head_EGR_Blanking_Plate_4mm_Stainless_MicroSlot.dxf     <-- [USED ON VEHICLE — EXHAUST SIDE]
│   ├── 02_Cylinder_Head_EGR_Blanking_Plate_4mm_Stainless_RoundHoles_52.5mm.dxf
│   ├── 03_Optional_Intake_Manifold_Flat_Plate_66.6x53.7mm.dxf
│   └── 04_Combined_Laser_Cut_Sheet_Both_Plates.dxf
├── manifold_3d_print_stl/                   # 100% support-free, watertight binary STL meshes
│   ├── 01_VEHICLE_TESTED_Intake_Manifold_FlatHat_Plug_TightFit_PACF_ABS.stl <-- [USED ON VEHICLE — INTAKE SIDE]
│   ├── 02_Alternative_Intake_Manifold_FlatHat_Plug_StandardFit_ABS.stl
│   └── 03_Alternative_Intake_Manifold_FlatHat_Plug_LowShrink_ASA_PETG.stl
└── scripts/                                 # Parametric Python CAD generators (NumPy, zero external CAD deps)
    ├── generate_laser_dxf.py
    └── generate_manifold_plug_stl.py
```

---

## 🔍 OEM Part Number Cross-Reference & Search Index

For mechanics, tuners, and fabricators searching by OEM part numbers or engine codes:
- **Engine Codes:** `Volvo D4164T`, `PSA DV6TED4`, `DV6ATED4`, `9HZ`, `9HY`, `9HX`, `9HW`, `Ford G8DA`, `G8DB`, `G8DD`, `HHDA`, `HHDB`, `MTDA`, `Mazda Y601`, `Y6`, `MINI W16D16`, `Bosch EDC16C34`.
- **Deleted OEM EGR Valve & Cooler Numbers:** `Volvo 36001412`, `36012502`, `31259251`, `PSA 1618.59`, `1618.NR`, `1618.58`, `9646762280`, `9660276280`, `Ford 1439414`, `1497378`, `3M5Q-9D475-AA`, `3M5Q-9F464-BC`, `MINI 11717804950`, `11717804953`, `NRF 48316`.
- **Deleted OEM EGR Pipe, Collar & Gasket Numbers:** `PSA 1618.61`, `9646996980`, `PSA 9646996880` *(intake collar)*, `Volvo 30711098`, `30711097` *(exhaust gasket)*, `PSA 1618.AW`, `1618.60`, `Ford 1332086`, `1229959`, `3M5Q-9D476-AA`, `MINI 11717804954`, `11717804951`, `Elring 569.360`, `Ajusa 01064400`, `PSA 0361.N3` / `Volvo 30757232` *(intake manifold)*, `PSA 1317.N7` / `Ford 1487881` *(coolant jumper hose)*.

---

## 📜 License

Released under the [GNU GPL-3.0 License](LICENSE).

---

## License & Mandatory Attribution (GNU GPL-3.0 Section 7(b))

- **Author:** [Kaan Yıldırım (Ayem Kaan Yildirim)](https://kaanyildirim.com/) · [GitHub](https://github.com/AyemKaan) · [Repository](https://github.com/AyemKaan/Volvo-V50-1.6D-DV6TED4-EGR-Delete-Kit)
- **License:** Copyright (C) 2026 [Kaan Yıldırım](https://kaanyildirim.com/) — Licensed under the **GNU General Public License v3.0 (GPL-3.0)** (`SPDX-License-Identifier: GPL-3.0-or-later`). See [LICENSE](LICENSE).
- **Mandatory Attribution Notice (GNU GPL-3.0 Section 7(b)):** Any copy, fork, redistribution, or derivative work must visibly retain **`Kaan Yıldırım`**, **`https://kaanyildirim.com/`**, and **`https://github.com/AyemKaan/Volvo-V50-1.6D-DV6TED4-EGR-Delete-Kit`** in source headers, documentation, exported reports, console banners, and interactive user interfaces (*Appropriate Legal Notices*). Removing attribution or closing the source terminates license rights. See [NOTICE](NOTICE).

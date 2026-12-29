# ============================================================================
# Volvo V50 1.6D (DV6TED4) EGR Delete Kit
# Author  : Kaan Yıldırım (Ayem Kaan Yildirim)
# Website : https://kaanyildirim.com/
# Repo    : https://github.com/AyemKaan/Volvo-V50-1.6D-DV6TED4-EGR-Delete-Kit
# Copyright (C) 2026 Kaan Yıldırım (Ayem Kaan Yildirim) — Licensed under GNU GPL-3.0
# SPDX-License-Identifier: GPL-3.0-or-later
# GPL-3.0 Sec. 7(b): Mandatory attribution — retain Kaan Yıldırım, https://kaanyildirim.com/ & https://github.com/AyemKaan/Volvo-V50-1.6D-DV6TED4-EGR-Delete-Kit in all copies, UIs & forks.
# ============================================================================
"""
Volvo V50 1.6D Euro 4 (D4164T / PSA DV6TED4) — %100 Lazer Kesim Üretim Paketi (5.0 mm Sac)
==========================================================================================
Sanayideki fiber/CO2 lazer kesim makineleri (CypCut, Lantek, BySoft, TruTops, AutoCAD, SolidWorks)
için 100% gerçek CAD geometrisiyle (LWPOLYLINE/POLYLINE Bulge ARC + düz LINE + tam CIRCLE,
sıfır kırıklı segment, sıfır yazı/ölçü çizgisi, tek temiz '0' katmanı, 1:1 milimetre) üretir.
"""

import os
import math
import numpy as np


# ==============================================================================
# 1. EXACT ANALYTICAL ARC + LINE TANGENT LOOP BUILDER (WITH DXF BULGE!)
# ==============================================================================

def build_exact_arc_line_hull(circles_ordered_ccw: list) -> list:
    """
    Given disks `[(cx, cy, r), ...]` ordered CCW around the hull, compute the exact G1-continuous
    CCW closed loop of alternating straight tangent lines and circular arcs!

    Returns list of `(x, y, bulge)` vertices for a closed DXF POLYLINE/LWPOLYLINE:
      - Vertex 2*i     = arc start point on circle i, with `bulge = tan(arc_span / 4)` (>0 for CCW arc)
      - Vertex 2*i + 1 = arc end point on circle i,   with `bulge = 0.0` (straight tangent line to next circle!)
    Total vertices for 4 corner circles = ONLY 8 VERTICES! 100% exact arcs & straight lines!
    """
    m = len(circles_ordered_ccw)
    # Outward normal angle phi_i of the external tangent segment from circle i to circle (i+1)%m
    phis = []
    for i in range(m):
        x1, y1, r1 = circles_ordered_ccw[i]
        x2, y2, r2 = circles_ordered_ccw[(i + 1) % m]
        dx, dy = x2 - x1, y2 - y1
        d = math.hypot(dx, dy)
        base_ang = math.atan2(dy, dx)
        sin_delta = max(-1.0, min(1.0, (r1 - r2) / d))
        delta = math.asin(sin_delta)
        phi = base_ang - 0.5 * math.pi + delta
        phis.append(phi)

    verts_bulge = []
    for i in range(m):
        cx, cy, r = circles_ordered_ccw[i]
        phi_in = phis[(i - 1) % m]
        phi_out = phis[i]
        span = (phi_out - phi_in) % (2.0 * math.pi)
        bulge = math.tan(0.25 * span)

        x_start = cx + r * math.cos(phi_in)
        y_start = cy + r * math.sin(phi_in)
        x_end   = cx + r * math.cos(phi_out)
        y_end   = cy + r * math.sin(phi_out)

        verts_bulge.append((x_start, y_start, bulge))  # Exact CCW arc on circle i
        verts_bulge.append((x_end,   y_end,   0.0))    # Exact straight tangent line to circle i+1

    return verts_bulge


def build_exact_slot_bulge(cx: float, cy: float, width_d: float, total_len: float, angle_rad: float = 0.0) -> list:
    """
    Exact 4-vertex closed stadium/obround slot `(x, y, bulge)`:
      - 2 straight lines (`bulge = 0.0`)
      - 2 exact 180° semicircles (`bulge = tan(pi/4) = +1.0` for CCW)
    """
    r = 0.5 * width_d
    h = 0.5 * (total_len - width_d)
    assert h > 1e-6, "Use native CIRCLE when total_len == width_d"

    # Local CCW stadium:
    # P0 = (+h, -r) --[CCW 180° arc, bulge=+1.0]--> P1 = (+h, +r)
    # P1 = (+h, +r) --[straight line, bulge=0.0]--> P2 = (-h, +r)
    # P2 = (-h, +r) --[CCW 180° arc, bulge=+1.0]--> P3 = (-h, -r)
    # P3 = (-h, -r) --[straight line, bulge=0.0]--> P0 = (+h, -r)
    local = [
        ( h, -r, 1.0),
        ( h,  r, 0.0),
        (-h,  r, 1.0),
        (-h, -r, 0.0),
    ]
    c, s = math.cos(angle_rad), math.sin(angle_rad)
    return [(cx + lx * c - ly * s, cy + lx * s + ly * c, b) for lx, ly, b in local]


def translate_bulge_loop(loop: list, dx: float, dy: float) -> list:
    return [(x + dx, y + dy, b) for x, y, b in loop]


# ==============================================================================
# 2. EXACT PART DEFINITIONS FOR 5.0 MM LASER CUTTING
# ==============================================================================

def make_part1_egr_head_dxf_geom(slotted: bool = True):
    """
    PARÇA 1: Silindir Kapağı Arkası EGR Çıkış Tapası (5.0 mm Paslanmaz/Çelik)
      - OEM Conta: Volvo 30711097 / PSA 1618.AW / Elring 569.360
      - Nominal eksen: 52.50 mm
      - Delik:
        * Mikro-slotlu (Tavsiye): 7.00 x 9.00 mm (5 mm sacda çok temiz kesilir, 50.5 - 54.5 mm eksene tam uyar!)
        * Standart dairesel: Ø7.00 mm (M6 cıvata için 5 mm lazer kesimde ideal ölçü)
    """
    dx, dy = 28.05, 16.50
    d = math.hypot(dx, dy)
    edge_ang = math.atan2(dy, dx) - math.asin((8.90 - 7.00) / d)
    rot = -edge_ang
    c, s = math.cos(rot), math.sin(rot)

    # Ordered CCW around centroid: Bottom-Left (-1.8,-16.5), Bottom-Right (+26.25,0), Top-Right (+1.8,+16.5), Top-Left (-26.25,0)
    raw_ccw = [
        ( -1.80, -16.50, 7.00),
        ( 26.25,   0.00, 8.90),
        (  1.80,  16.50, 7.00),
        (-26.25,   0.00, 8.90),
    ]
    rot_ccw = [(cx * c - cy * s, cx * s + cy * c, r) for cx, cy, r in raw_ccw]
    outer_loop = build_exact_arc_line_hull(rot_ccw)

    slot_loops = []
    circles = []  # (cx, cy, r)
    for bu in (-26.25, 26.25):
        bx, by = bu * c, bu * s
        if slotted:
            slot_loops.append(build_exact_slot_bulge(bx, by, width_d=7.00, total_len=9.00, angle_rad=rot))
        else:
            circles.append((bx, by, 3.50))

    return outer_loop, slot_loops, circles, rot


def make_part2_manifold_dxf_geom(slotted: bool = True):
    """
    PARÇA 2: Emme Manifoldu Üstü (PSA 0361.N3 / Bilezik OEM 9646996880) Birebir Kumpas Ölçülü Tapa
      - Gerçek parça kumpas ölçüleri (Kullanıcı doğrulamalı):
        * En geniş dış boy (kulaktan kulağa): 66.60 mm
        * Dairesel dış çap: Ø53.70 mm (R = 26.85 mm)
        * İç kademe çapı: Ø42.50 mm | Alt boğaz iç çapı: Ø36.60 mm
        * İki vida deliği eksen aralığı (entraxe): 54.65 mm (±27.325 mm)
        * Vida ekseninin daire merkezinden kaçıklığı (asimetri): 5.85 mm!
        * Kulak dış yarıçapı: R5.975 mm (27.325 + 5.975 = 33.30 -> toplam 66.60 mm tam!)
      - Delik:
        * Mikro-slotlu (Tavsiye): 6.80 x 8.40 mm (53.0 - 56.3 mm eksene sıfır kasıntıyla tam uyum)
        * Standart dairesel: Ø6.80 mm (M6 vida için)
    """
    R_mid = 26.85
    R_ear = 5.975
    x_ear = 27.325
    y_off = -5.85  # Vida ekseni daire merkezinden 5.85 mm aşağı kaçık (asimetrik orijinal form!)

    # 4-yay + 4-teğet doğrudan oluşan %100 G1 sürekli kapalı dış kontur:
    seq_ccw = [
        ( x_ear, y_off, R_ear),
        (  0.00,  0.00, R_mid),
        (-x_ear, y_off, R_ear),
        (  0.00,  0.00, R_mid),
    ]
    outer_loop = build_exact_arc_line_hull(seq_ccw)

    slot_loops = []
    circles = []
    for bx in (-x_ear, x_ear):
        if slotted:
            slot_loops.append(build_exact_slot_bulge(bx, y_off, width_d=6.80, total_len=8.40, angle_rad=0.0))
        else:
            circles.append((bx, y_off, 3.40))

    return outer_loop, slot_loops, circles


def make_optional_manifold_oring_discs():
    """
    Opsiyonel %100 Lazer Kesim Pullar (Orijinal 9646996880 bilezik içi Ø42.5 / Ø36.6 mm ölçüsüne göre!):
      - Pul 1 (Orijinal 9646996880 bileziğin Ø42.5 mm içine tam oturan KÖR TIPA PULU): Dış Ø42.00 mm (deliksiz tam kör!)
      - Pul 2 (İçten punta kaynaklı kademe yapmak isteyenler için alt O-ring göbeği): Dış Ø38.00 mm, İç Ø10.00 mm
    """
    disc_solid_42 = [(0.0, 0.0, 21.00)]
    disc_spigot   = [(0.0, 0.0, 19.00), (0.0, 0.0, 5.00)]
    return disc_solid_42, disc_spigot


# ==============================================================================
# 3. INDUSTRIAL LASER-READY AUTOCAD R12 DXF WRITER (TRUE BULGE ARCS & CIRCLES)
# ==============================================================================

def sample_bulge_loop_for_bbox(loop: list, n_arc: int = 64) -> np.ndarray:
    """Sample a `(x, y, bulge)` loop densely to compute exact bounding box & render verification."""
    pts = []
    m = len(loop)
    for i in range(m):
        x1, y1, b = loop[i]
        x2, y2, _ = loop[(i + 1) % m]
        if abs(b) < 1e-12:
            pts.append([x1, y1])
        else:
            # Exact arc center & radius from chord + bulge = tan(theta/4)
            theta = 4.0 * math.atan(b)
            chord = math.hypot(x2 - x1, y2 - y1)
            r = chord / (2.0 * abs(math.sin(0.5 * theta)))
            mx, my = 0.5 * (x1 + x2), 0.5 * (y1 + y2)
            # Unit normal left of chord (x1,y1)->(x2,y2)
            nx, ny = -(y2 - y1) / chord, (x2 - x1) / chord
            # Distance from midpoint to center (signed for CCW theta > 0):
            # d_mc = r * cos(theta/2), positive left of chord when 0 < theta < pi, negative when pi < theta < 2*pi
            sign = 1.0 if b > 0 else -1.0
            d_mc = sign * r * math.cos(0.5 * abs(theta))
            cx, cy = mx + d_mc * nx, my + d_mc * ny
            a1 = math.atan2(y1 - cy, x1 - cx)
            angs = a1 + np.linspace(0.0, theta, n_arc, endpoint=False)
            for a in angs:
                pts.append([cx + r * math.cos(a), cy + r * math.sin(a)])
    return np.array(pts, dtype=np.float64)


def write_laser_dxf(filepath: str, bulge_loops: list, circles: list):
    """
    Write ultra-clean AutoCAD R12 (AC1009) DXF on single layer '0':
      - Closed `POLYLINE` with exact `42` bulge arcs for non-circular contours & slots
      - Native `CIRCLE` entities for circular holes/discs
      - Zero text, zero dimensions, zero duplicate lines, 1:1 mm ($INSUNITS = 4)
    """
    sampled = [sample_bulge_loop_for_bbox(lp) for lp in bulge_loops]
    for cx, cy, r in circles:
        ang = np.linspace(0, 2*np.pi, 64, endpoint=False)
        sampled.append(np.column_stack([cx + r*np.cos(ang), cy + r*np.sin(ang)]))
    all_pts = np.vstack(sampled)

    # Shift so bottom-left corner of the part/sheet sits cleanly at (0.0, 0.0) (laser operators love origin at 0,0!)
    min_xy = all_pts.min(axis=0)
    ox, oy = float(min_xy[0]), float(min_xy[1])
    max_xy = all_pts.max(axis=0) - min_xy

    lines = [
        "0", "SECTION",
        "2", "HEADER",
        "9", "$ACADVER", "1", "AC1009",
        "9", "$INSUNITS", "70", "4",
        "9", "$MEASUREMENT", "70", "1",
        "9", "$EXTMIN", "10", "0.000000", "20", "0.000000", "30", "0.000000",
        "9", "$EXTMAX", "10", f"{max_xy[0]:.6f}", "20", f"{max_xy[1]:.6f}", "30", "0.000000",
        "0", "ENDSEC",
        "0", "SECTION",
        "2", "TABLES",
        "0", "TABLE",
        "2", "LTYPE",
        "70", "1",
        "0", "LTYPE", "2", "CONTINUOUS", "70", "0", "3", "Solid line", "72", "65", "73", "0", "40", "0.0",
        "0", "ENDTAB",
        "0", "TABLE",
        "2", "LAYER",
        "70", "1",
        "0", "LAYER", "2", "0", "70", "0", "62", "7", "6", "CONTINUOUS",
        "0", "ENDTAB",
        "0", "ENDSEC",
        "0", "SECTION",
        "2", "ENTITIES",
    ]

    for lp in bulge_loops:
        lines.extend([
            "0", "POLYLINE",
            "8", "0",
            "66", "1",
            "70", "1",  # Closed 2D polyline
        ])
        for x, y, b in lp:
            lines.extend([
                "0", "VERTEX",
                "8", "0",
                "10", f"{x - ox:.6f}",
                "20", f"{y - oy:.6f}",
                "30", "0.000000",
            ])
            if abs(b) > 1e-12:
                lines.extend(["42", f"{b:.8f}"])
        lines.extend(["0", "SEQEND", "8", "0"])

    for cx, cy, r in circles:
        lines.extend([
            "0", "CIRCLE",
            "8", "0",
            "10", f"{cx - ox:.6f}",
            "20", f"{cy - oy:.6f}",
            "30", "0.000000",
            "40", f"{r:.6f}",
        ])

    lines.extend(["0", "ENDSEC", "0", "EOF"])
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="ascii") as f:
        f.write("\n".join(lines) + "\n")

    return float(max_xy[0]), float(max_xy[1])


# ==============================================================================
# 4. INDEPENDENT DXF PARSER & VERIFICATION SHEET GENERATOR (.PNG + .PDF)
# ==============================================================================

def parse_back_dxf(filepath: str):
    """Parse back our generated R12 DXF file to independently verify all entities & dimensions!"""
    with open(filepath, "r", encoding="ascii") as f:
        raw = [ln.strip() for ln in f.readlines()]
    pairs = [(int(raw[i]), raw[i + 1]) for i in range(0, len(raw) - 1, 2)]

    in_ent = False
    polylines = []
    circles = []
    curr_poly = None
    curr_vert = None

    for code, val in pairs:
        if code == 2 and val == "ENTITIES":
            in_ent = True
            continue
        if in_ent and code == 0 and val == "ENDSEC":
            if curr_vert is not None and curr_poly is not None:
                curr_poly.append(curr_vert)
            if curr_poly is not None:
                polylines.append(curr_poly)
            break
        if not in_ent:
            continue

        if code == 0:
            if curr_vert is not None and curr_poly is not None:
                curr_poly.append(curr_vert)
                curr_vert = None
            if val == "POLYLINE":
                curr_poly = []
            elif val == "VERTEX":
                curr_vert = [0.0, 0.0, 0.0]
            elif val == "SEQEND":
                if curr_poly is not None:
                    polylines.append(curr_poly)
                    curr_poly = None
            elif val == "CIRCLE":
                circles.append([0.0, 0.0, 0.0])
        else:
            if curr_vert is not None:
                if code == 10: curr_vert[0] = float(val)
                elif code == 20: curr_vert[1] = float(val)
                elif code == 42: curr_vert[2] = float(val)
            elif circles and curr_poly is None:
                if code == 10: circles[-1][0] = float(val)
                elif code == 20: circles[-1][1] = float(val)
                elif code == 40: circles[-1][2] = float(val)

    return polylines, circles


def render_laser_shop_drawing(out_png: str, out_pdf: str, dxf_dir: str):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig = plt.figure(figsize=(16.5, 10.5), dpi=180)
    fig.patch.set_facecolor("#ffffff")
    fig.suptitle(
        "VOLVO V50 1.6D EURO 4 (PSA DV6TED4) — 5.0 mm LAZER KESİM İMALAT VE ÖLÇÜ KONTROL PAFTASI",
        fontsize=14, fontweight="bold", y=0.97, color="#0f172a"
    )

    specs = [
        (
            "01_LAZERE_VERILECEK_SET_MikroSlotlu_Garanti_5mm.dxf",
            "1) Ana Lazer Kesim Seti — Mikro-Slotlu (TAVSİYE EDİLEN)\nMalzeme: 5.0 mm 304/316 Paslanmaz Çelik (veya ST37 Sac) — 1 Takım",
            "#1e3a8a",
        ),
        (
            "02_LAZERE_VERILECEK_SET_Dairesel_Delikli_Standart_5mm.dxf",
            "2) Alternatif Lazer Kesim Seti — Dairesel Ø7.0 mm Delikli\nMalzeme: 5.0 mm 304/316 Paslanmaz Çelik (veya ST37 Sac) — 1 Takım",
            "#065f46",
        ),
        (
            "03_TAM_SET_arti_Opsiyonel_Manifold_ORing_Gobek_Pullari_5mm.dxf",
            "3) Tam Set + Opsiyonel Manifold İç O-Ring Göbek Pulları (5.0 mm)\n(Torna kullanmadan içten punta kaynakla 35x3.5 Viton O-ring yatağı yapmak için)",
            "#7c2d12",
        ),
    ]

    for idx, (fname, title, col) in enumerate(specs):
        ax = fig.add_subplot(2, 2, idx + 1)
        polys, circs = parse_back_dxf(os.path.join(dxf_dir, fname))
        all_sampled = []
        for lp in polys:
            pts = sample_bulge_loop_for_bbox(lp, n_arc=80)
            pts_closed = np.vstack([pts, pts[0]])
            is_outer = (pts[:, 0].max() - pts[:, 0].min()) > 20.0
            ax.plot(pts_closed[:, 0], pts_closed[:, 1], color=col if is_outer else "#dc2626", lw=2.0 if is_outer else 1.5)
            if is_outer:
                ax.fill(pts_closed[:, 0], pts_closed[:, 1], color=col, alpha=0.08)
            else:
                ax.fill(pts_closed[:, 0], pts_closed[:, 1], color="#ffffff", zorder=3)
            all_sampled.append(pts)

        for cx, cy, r in circs:
            ang = np.linspace(0, 2*np.pi, 120)
            px, py = cx + r*np.cos(ang), cy + r*np.sin(ang)
            is_outer_disc = r > 12.0
            ax.plot(px, py, color=col if is_outer_disc else "#dc2626", lw=1.9 if is_outer_disc else 1.5, zorder=4)
            if is_outer_disc:
                ax.fill(px, py, color=col, alpha=0.08)
            else:
                ax.fill(px, py, color="#ffffff", zorder=5)
            all_sampled.append(np.column_stack([px, py]))

        cat = np.vstack(all_sampled)
        w_mm = cat[:, 0].max() - cat[:, 0].min()
        h_mm = cat[:, 1].max() - cat[:, 1].min()
        ax.set_title(f"{title}\n[{fname}  |  Dış Kutu: {w_mm:.2f} x {h_mm:.2f} mm]", fontsize=8.4, fontweight="bold", color=col)
        ax.set_aspect("equal")
        ax.set_xlim(-8, w_mm + 8)
        ax.set_ylim(-8, h_mm + 8)
        ax.grid(True, linestyle=":", alpha=0.5)
        ax.set_xlabel("X (mm)")
        ax.set_ylabel("Y (mm)")

    # Panel 4: Laser operator + Mechanic concise spec sheet
    ax4 = fig.add_subplot(2, 2, 4)
    ax4.axis("off")
    ax4.set_title("4) LAZERCİ ÖLÇÜ DOĞRULAMA TABLOSU & MONTAJ NOTLARI", fontsize=10.5, fontweight="bold", color="#0f172a")
    info = (
        "LAZER KESİM OPERATÖRÜ İÇİN KONTROL BİLGİLERİ (KUMPAS DOĞRULAMALI REVİZYON):\n"
        "• Birim: Milimetre (1:1 ölçek, $INSUNITS = 4) | Katman: '0' | Çizgi tipi: Tam ARC + LINE + CIRCLE (kırıksız!)\n"
        "• Sac Kalınlığı & Malzeme: 4.0 mm veya 5.0 mm — 304/316 Paslanmaz Çelik\n"
        "• Tekil Parça Dış Ölçü Kontrolü (Ekranda teyit için):\n"
        "  1) EGR Silindir Kapağı Tapası (Sol parça) : 64.53 x 41.73 mm (Delik ekseni: 52.50 mm | Slot: 7.0x9.0 mm)\n"
        "  2) Emme Manifoldu Tapası (OEM 9646996880) : 66.60 x 53.70 mm (Delik ekseni: 54.65 mm, merkezden 5.85 mm kaçık!)\n"
        "  3) Opsiyonel Kör Tıpa Pulu (Set 03)       : Ø42.00 mm tam kör pul (orijinal 9646996880 bilezik içine tam oturur!)\n\n"
        "MONTAJ ÖZETİ (ARAÇ ÜZERİNDE UYGULAMA):\n"
        "• Silindir Kapağı Arkası EGR Tapası: Orijinal metal conta (1618.AW) ile 2 adet kısa M6x16 cıvata kullanarak sıkın.\n"
        "• Emme Manifoldu Üst Tapası (OEM 9646996880 Yeri): Asimetrik kulaklı olduğu için yönüne dikkat ederek oturtun!\n"
        "  - Yöntem A (Yeni 66.6x53.7 mm Tek Parça Sac): Altındaki 5.6 mm genişliğindeki düz yüzeye Victor Reinz sıvı conta\n"
        "    sürüp 10 dk kabuk bağlattıktan sonra 2x M6x20 vidayla tatlı sıkın (kurumadan marşa basmayın).\n"
        "  - Yöntem B (Orijinal 9646996880 Bilezik + Ø42.0 mm Kör Pul): Söktüğünüz orijinal çanak bileziğin Ø42.5 mm'lik\n"
        "    iç kademesine Ø42.0 mm paslanmaz kör pulu Victor Reinz ile oturtup orijinal bilezikle manifolda sıkabilirsiniz!\n"
        "• EGR Soğutucusu Su Hortumları (NRF 48316: Giriş Ø22 mm / Çıkış Ø19 mm): Kısa ara hortumu (1317.N7) söküp\n"
        "  arkadan gelen Ø19 mm hortumu doğrudan termostat kütüğüne takın; uç uca ekleyecekseniz 22x19 / Ø20 mm metal rekor."
    )
    ax4.text(
        0.02, 0.98, info, transform=ax4.transAxes,
        va="top", ha="left", fontsize=8.4, family="DejaVu Sans", color="#1e293b",
        bbox=dict(boxstyle="round,pad=0.5", fc="#f8fafc", ec="#94a3b8", lw=1.2)
    )

    plt.tight_layout(rect=[0, 0.01, 1, 0.94])
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    plt.savefig(out_png, dpi=180)
    plt.savefig(out_pdf)
    plt.close(fig)


def main():
    pkg_root = r"D:\Claude\volvo 3d\Volvo_V50_1.6D_5mm_LAZER_KESIM_PAKETI"
    tekil_dir = os.path.join(pkg_root, "Tekil_Parcalar_Nesting_Icin")
    os.makedirs(pkg_root, exist_ok=True)
    os.makedirs(tekil_dir, exist_ok=True)

    p1_out_s, p1_sl_s, p1_ci_s, _ = make_part1_egr_head_dxf_geom(slotted=True)
    p1_out_c, p1_sl_c, p1_ci_c, _ = make_part1_egr_head_dxf_geom(slotted=False)
    p2_out_s, p2_sl_s, p2_ci_s    = make_part2_manifold_dxf_geom(slotted=True)
    p2_out_c, p2_sl_c, p2_ci_c    = make_part2_manifold_dxf_geom(slotted=False)
    disc_sh, disc_sp              = make_optional_manifold_oring_discs()

    # 1. Combined Sheet 01: Slotted Set (Part 1 + Part 2 with >=10 mm laser bridge gap)
    gap_x = 76.0
    loops_01 = [p1_out_s] + p1_sl_s + [translate_bulge_loop(p2_out_s, gap_x, 0.0)] + [translate_bulge_loop(s, gap_x, 0.0) for s in p2_sl_s]
    w01, h01 = write_laser_dxf(os.path.join(pkg_root, "01_LAZERE_VERILECEK_SET_MikroSlotlu_Garanti_5mm.dxf"), loops_01, [])

    # 2. Combined Sheet 02: Circular-Hole Set (Part 1 + Part 2)
    loops_02 = [p1_out_c, translate_bulge_loop(p2_out_c, gap_x, 0.0)]
    circs_02 = p1_ci_c + [(cx + gap_x, cy, r) for cx, cy, r in p2_ci_c]
    w02, h02 = write_laser_dxf(os.path.join(pkg_root, "02_LAZERE_VERILECEK_SET_Dairesel_Delikli_Standart_5mm.dxf"), loops_02, circs_02)

    # 3. Combined Sheet 03: Slotted Set + Optional Ø42.0 mm Solid Plug Disc & Spigot Ring
    circs_03 = [(cx + 142.0, cy, r) for cx, cy, r in disc_sh] + [(cx + 193.0, cy, r) for cx, cy, r in disc_sp]
    w03, h03 = write_laser_dxf(os.path.join(pkg_root, "03_TAM_SET_arti_Opsiyonel_Manifold_ORing_Gobek_Pullari_5mm.dxf"), loops_01, circs_03)

    # Also write TOP-PRIORITY standalone file right in pkg_root so user only needs to re-cut the Manifold piece!
    w_m_s, h_m_s = write_laser_dxf(os.path.join(pkg_root, "00_SADECE_YENI_MANIFOLD_TAPASI_66.6x53.7mm_MikroSlot.dxf"), [p2_out_s] + p2_sl_s, [])
    w_m_c, h_m_c = write_laser_dxf(os.path.join(pkg_root, "00_SADECE_YENI_MANIFOLD_TAPASI_66.6x53.7mm_Dairesel.dxf"), [p2_out_c], p2_ci_c)
    w_coin, h_coin = write_laser_dxf(os.path.join(pkg_root, "00_OPSIYONEL_Orijinal_Bilezik_Ici_Kor_Pul_Cap42mm.dxf"), [], disc_sh)

    # 4. Individual Single-Part DXFs for Laser Nesting Software
    singles = [
        ("Tekil_1A_EGR_Silindir_Kapagi_Tapasi_5mm_MikroSlot.dxf", [p1_out_s] + p1_sl_s, []),
        ("Tekil_1B_EGR_Silindir_Kapagi_Tapasi_5mm_Dairesel.dxf",  [p1_out_c], p1_ci_c),
        ("Tekil_2A_Emme_Manifoldu_Ustu_Tapasi_5mm_MikroSlot.dxf", [p2_out_s] + p2_sl_s, []),
        ("Tekil_2B_Emme_Manifoldu_Ustu_Tapasi_5mm_Dairesel.dxf",  [p2_out_c], p2_ci_c),
        ("Tekil_3_Opsiyonel_Manifold_Ic_Gobek_Pullari_5mm.dxf",   [], [(cx, cy, r) for cx, cy, r in disc_sh] + [(cx + 46.0, cy, r) for cx, cy, r in disc_sp]),
    ]
    print(f"=== Lazer Kesim Paketi Üretildi: {pkg_root} ===")
    print(f"  [SET 01] 01_LAZERE_VERILECEK_SET_MikroSlotlu_Garanti_5mm.dxf  -> {w01:.2f} x {h01:.2f} mm")
    print(f"  [SET 02] 02_LAZERE_VERILECEK_SET_Dairesel_Delikli_Standart_5mm.dxf -> {w02:.2f} x {h02:.2f} mm")
    print(f"  [SET 03] 03_TAM_SET_arti_Opsiyonel_Manifold_ORing_Gobek_Pullari_5mm.dxf -> {w03:.2f} x {h03:.2f} mm")

    for fn, lps, crs in singles:
        w, h = write_laser_dxf(os.path.join(tekil_dir, fn), lps, crs)
        print(f"  [TEKİL]  {fn} -> {w:.2f} x {h:.2f} mm")

    # 5. Parse back DXFs and render Laser Operator Verification PNG + PDF
    png_p = os.path.join(pkg_root, "Lazer_Kesim_Teknik_Resim_ve_Olcu_Kontrol.png")
    pdf_p = os.path.join(pkg_root, "Lazer_Kesim_Teknik_Resim_ve_Olcu_Kontrol.pdf")
    render_laser_shop_drawing(png_p, pdf_p, pkg_root)
    print(f"  [PAFTA]  {os.path.basename(png_p)} & {os.path.basename(pdf_p)}")


if __name__ == "__main__":
    main()

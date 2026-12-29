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
Volvo V50 1.6D Euro 4 — Orijinal Çelik Parça (9646996880) Üstüne Birebir Geçen
DÜMDÜZ ŞAPKALI (7.5 mm Masif) & Kırılmaz 3D Baskı Tıpa Üretici
==============================================================================
Montaj Mantığı (Kullanıcının Birebir Tarifi):
  - Fotoğraftaki orijinal çelik parça (PSA 9646996880) AYNEN KULLANILACAK.
  - Çelik parçanın üstüne ve iç deliğine Victor Reinz sıvı conta sürülecek.
  - Bu 3D baskı plastik parça çelik parçanın ÜSTÜNDEN geçirilecek:
      1) Alt uzantısı çelik parçanın iç deliğine (üst ağız Ø42.5 mm, alt boru Ø36.6–36.8 mm,
         toplam çelik boy ~23 mm) 21.0 mm boyunca tam girecek,
      2) 7.5 mm kalınlığındaki %100 DÜMDÜZ şapkası (66.60 x 53.70 mm) çelik parçanın üstünde
         dümdüz duracak,
      3) İki vida deliğinden (54.65 mm eksen, 5.85 mm kaçık) vidalar takılıp sıkılacak ve bitecek!

Kritik Geçme Garantisi Detayları:
  - Şapkanın altından başlayan kök çapı tam **Ø42.00 mm** yapıldı (çelik parçanın Ø42.5 mm üst ağzına
    takılmadan direkt içeri girer, şapka havada kalmaz!).
  - Üst kademe 2.0 mm sonra yumuşak R-kavisle daralarak 4.2 mm derinlikte **Ø36.6–36.8 mm** konik sıkı
    gövdeye geçer (içerideki basamağa erken çarpmaz, şapka çelik yüzeye sonuna kadar öpüşür!).
  - Gövde ucu Ø36.45 mm'den başlayıp yukarı doğru Ø36.88 mm'ye tatlı konikleşir (36.6 mm oval delikte
    yarı yolda sıkışıp kalmaz, sonuna kadar girip en üstte tatlı-sıkı kamalanır) + üzerinde 3 adet
    yuvarlak tabanlı sıvı conta kanalı vardır.
"""

import os
import math
import numpy as np

from volvo_v50_egr_iptal_tapalari_uretici import (
    write_binary_stl,
    verify_watertight_and_volume,
    make_circle_2d,
    triangulate_polygon_with_holes,
    get_port2_manifold_2d,
)


def build_collar_insert_profile(
    insert_depth: float = 21.0,
    d_barrel_top: float = 36.88,
    d_barrel_bot: float = 36.45,
    d_upper_cup: float = 42.00,
    with_silicone_waves: bool = True,
) -> list:
    """
    Exact `(r, z_from_flat_flange)` profile guaranteed to drop all the way inside `9646996880`
    (`Ø42.5 mm` upper mouth -> `Ø36.6..36.8 mm` bore, `23 mm` total steel length):
      - z = 0.0 .. 1.8 mm : `Ø42.00 mm` (`r = 21.00 mm` < `21.25 mm` steel mouth -> zero hang-up on rim!)
      - z = 1.8 .. 4.3 mm : Smooth S-curve fillet (`<= 45°` print slope, zero sharp corner) to `r_top`
      - z = 4.3 .. 18.8 mm: Solid heavy-duty core tapering gently `d_barrel_top -> d_barrel_bot` with
        3 smooth rounded cosine channels (`0.55 mm` deep) for Victor Reinz liquid gasket!
      - z = 18.8 .. 21.0 mm: Rounded lead-in nose (`2.2 mm` smooth bevel) — stays `2.0 mm` safely inside the `23 mm` steel tube!
    """
    r_cup = 0.5 * d_upper_cup
    r_top = 0.5 * d_barrel_top
    r_bot = 0.5 * d_barrel_bot

    rz = [(r_cup, 0.0), (r_cup, 1.8)]

    # Smooth S-curve fillet from (r_cup, 1.8) to (r_top, 4.4)
    for k in range(1, 9):
        t = k / 8.0
        s = 0.5 * (1.0 - math.cos(math.pi * t))
        rz.append((r_cup * (1.0 - s) + r_top * s, 1.8 + 2.6 * t))

    # Main solid barrel z = 4.4 .. 18.8 mm with 3 smooth rounded Victor Reinz channels
    n_seg = 54
    for k in range(1, n_seg + 1):
        t = k / n_seg
        z = 4.4 + (18.8 - 4.4) * t
        r_base = r_top * (1.0 - t) + r_bot * t
        groove_offset = 0.0
        if with_silicone_waves:
            for g_c in (7.8, 11.8, 15.8):
                dz = abs(z - g_c)
                if dz < 1.35:
                    groove_offset = max(groove_offset, 0.55 * 0.5 * (1.0 + math.cos(math.pi * dz / 1.35)))
        rz.append((r_base - groove_offset, z))

    # Smooth rounded entry nose z = 18.8 .. insert_depth (21.0 mm)
    dz_tip = insert_depth - 18.8
    for k in range(1, 7):
        t = k / 6.0
        dr = dz_tip * (0.65 * t + 0.35 * t * t)
        rz.append((r_bot - dr, 18.8 + dz_tip * t))

    rz.append((0.0, insert_depth))
    return rz


def build_flat_heavy_plug_stl(
    flange_thickness: float = 7.5,
    insert_depth: float = 21.0,
    d_barrel_top: float = 36.88,
    d_barrel_bot: float = 36.45,
    d_upper_cup: float = 42.00,
    with_silicone_waves: bool = True,
) -> np.ndarray:
    hat_outer, bolt_holes = get_port2_manifold_2d(slotted=True)

    n_plug = 144
    rz_prof = build_collar_insert_profile(
        insert_depth=insert_depth,
        d_barrel_top=d_barrel_top,
        d_barrel_bot=d_barrel_bot,
        d_upper_cup=d_upper_cup,
        with_silicone_waves=with_silicone_waves,
    )
    plug_base_ccw = make_circle_2d(0.0, 0.0, r=rz_prof[0][0], n=n_plug, ccw=True)
    plug_base_cw  = plug_base_ccw[::-1].copy()

    V_bot, T_bot, _ = triangulate_polygon_with_holes(hat_outer, bolt_holes)
    V_top, T_top, _ = triangulate_polygon_with_holes(hat_outer, bolt_holes + [plug_base_cw])

    tris_3d = []
    for ia, ib, ic in T_bot:
        tris_3d.append([[V_bot[ia,0], V_bot[ia,1], 0.0], [V_bot[ic,0], V_bot[ic,1], 0.0], [V_bot[ib,0], V_bot[ib,1], 0.0]])

    zf = flange_thickness
    for ia, ib, ic in T_top:
        tris_3d.append([[V_top[ia,0], V_top[ia,1], zf], [V_top[ib,0], V_top[ib,1], zf], [V_top[ic,0], V_top[ic,1], zf]])

    for ring in [hat_outer] + bolt_holes:
        nr = len(ring)
        for i in range(nr):
            p0, p1 = ring[i], ring[(i + 1) % nr]
            tris_3d.append([[p0[0], p0[1], 0.0], [p1[0], p1[1], 0.0], [p1[0], p1[1], zf]])
            tris_3d.append([[p0[0], p0[1], 0.0], [p1[0], p1[1], zf], [p0[0], p0[1], zf]])

    angs = np.arctan2(plug_base_ccw[:, 1], plug_base_ccw[:, 0])
    ca, sa = np.cos(angs), np.sin(angs)
    prev_ring = np.column_stack([plug_base_ccw[:, 0], plug_base_ccw[:, 1], np.full(n_plug, zf)])
    for r_next, z_local in rz_prof[1:]:
        z_abs = zf + z_local
        if r_next <= 1e-9:
            apex = [0.0, 0.0, z_abs]
            for i in range(n_plug):
                tris_3d.append([prev_ring[i].tolist(), prev_ring[(i + 1) % n_plug].tolist(), apex])
            break
        curr_ring = np.column_stack([r_next * ca, r_next * sa, np.full(n_plug, z_abs)])
        for i in range(n_plug):
            tris_3d.append([prev_ring[i].tolist(), prev_ring[(i + 1) % n_plug].tolist(), curr_ring[(i + 1) % n_plug].tolist()])
            tris_3d.append([prev_ring[i].tolist(), curr_ring[(i + 1) % n_plug].tolist(), curr_ring[i].tolist()])
        prev_ring = curr_ring

    return np.array(tris_3d, dtype=np.float64)


def render_assembly_preview(out_png: str, mesh_main: np.ndarray):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as MplPoly, Circle as MplCircle, Rectangle as MplRect
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    fig = plt.figure(figsize=(16.5, 7.6), dpi=180)
    fig.patch.set_facecolor("#ffffff")
    fig.suptitle(
        "Orijinal Çelik Parça (9646996880) Üstüne Geçen DÜMDÜZ Şapkalı Tıpa (66.6 x 53.7 mm)",
        fontsize=13.5, fontweight="bold", y=0.97, color="#0f172a"
    )

    # Panel 1: 3D Slicer View
    ax1 = fig.add_subplot(1, 2, 1, projection="3d")
    v0, v1, v2 = mesh_main[:, 0, :], mesh_main[:, 1, :], mesh_main[:, 2, :]
    norms = np.cross(v1 - v0, v2 - v0)
    norms /= (np.linalg.norm(norms, axis=1, keepdims=True) + 1e-12)
    light = np.array([-0.45, -0.60, 0.66])
    light /= np.linalg.norm(light)
    intensity = np.clip(0.32 + 0.65 * np.maximum(0.0, norms @ light), 0.15, 1.0)
    colors = np.column_stack([0.22 * intensity, 0.45 * intensity, 0.78 * intensity, np.ones(len(mesh_main))])
    ax1.add_collection3d(Poly3DCollection(mesh_main, facecolors=colors, edgecolors="none"))
    ax1.set_xlim(-35, 35); ax1.set_ylim(-35, 35); ax1.set_zlim(0, 31)
    ax1.set_box_aspect((70, 70, 31))
    ax1.view_init(elev=24, azim=-58)
    ax1.set_title("1) 3D Baskı Görünümü (%100 Desteksiz)\nŞapka Yüzeyi Tamamen DÜMDÜZ, Çıkıntı Yok!", fontsize=10.2, fontweight="bold", color="#1e3a8a")
    ax1.set_xlabel("X (mm)"); ax1.set_ylabel("Y (mm)"); ax1.set_zlabel("Z (mm)")

    # Panel 2: Exact Assembly Cross-Section inside user's 9646996880 steel piece!
    ax2 = fig.add_subplot(1, 2, 2)
    ax2.set_title("2) Sizin Çelik Parçanın (9646996880) Üstüne Geçmiş Kesit Görünümü\n(Ø42.0 Kök -> Ø42.5 Çelik Ağza Takılmaz, 36.6-36.8 Deliğe Tam Oturur!)", fontsize=10.0, fontweight="bold", color="#065f46")

    # Steel collar (23 mm tall, Ø42.5 top mouth, Ø36.7 inner bore)
    steel_L = [(-33.3, -0.6), (-21.25, -0.6), (-21.25, -4.2), (-18.35, -5.8), (-18.35, -23.0), (-19.75, -23.0), (-19.75, -2.5), (-33.3, -2.5)]
    steel_R = [(-x, z) for x, z in steel_L]
    ax2.add_patch(MplPoly(steel_L, closed=True, facecolor="#94a3b8", edgecolor="#1e293b", lw=1.6, label="Sizin Orijinal Çelik Parça (9646996880)"))
    ax2.add_patch(MplPoly(steel_R, closed=True, facecolor="#94a3b8", edgecolor="#1e293b", lw=1.6))

    # Victor Reinz layer between flat flange and steel collar + inside grooves
    ax2.add_patch(MplRect((-33.3, -0.6), 12.3, 0.6, facecolor="#f97316", label="Victor Reinz Sıvı Conta"))
    ax2.add_patch(MplRect(( 21.0, -0.6), 12.3, 0.6, facecolor="#f97316"))
    for gc in (-7.8, -11.8, -15.8):
        ax2.add_patch(MplCircle((-18.2, gc), 0.65, facecolor="#f97316"))
        ax2.add_patch(MplCircle(( 18.2, gc), 0.65, facecolor="#f97316"))

    rz = build_collar_insert_profile(insert_depth=21.0, d_barrel_top=36.88, d_barrel_bot=36.45, d_upper_cup=42.00, with_silicone_waves=True)
    rz_body = rz[:-1]
    cap_poly = (
        [(-33.3, 7.5), (33.3, 7.5), (33.3, 0.0)]
        + [(r, -z) for r, z in rz_body]
        + [(-r, -z) for r, z in rz_body[::-1]]
        + [(-33.3, 0.0)]
    )
    ax2.add_patch(MplPoly(cap_poly, closed=True, facecolor="#bfdbfe", edgecolor="#1d4ed8", lw=2.0, label="3D Baskı Tıpa (7.5 mm Düz Şapka + 21 mm İç Kütük)"))

    for bx in (-27.325, 27.325):
        ax2.add_patch(MplRect((bx - 3.4, -2.6), 6.8, 10.1, facecolor="#ffffff", edgecolor="#dc2626", lw=1.4, ls="--"))

    ax2.text(0, 3.8, "7.5 mm DÜMDÜZ ŞAPKA\n(Çelik Parçanın Üstüne Oturur)", ha="center", va="center", fontsize=8.7, fontweight="bold", color="#1e3a8a")
    ax2.text(0, -11.8, "Ø42.0 -> Ø36.8 mm DOLU KÜTÜK\n(Deliğin İçine Girer + 3 Sıvı Conta Kanalı)", ha="center", va="center", fontsize=8.3, fontweight="bold", color="#1e3a8a")

    ax2.set_xlim(-38, 38); ax2.set_ylim(-25.0, 10.5)
    ax2.set_aspect("equal"); ax2.grid(True, ls=":", alpha=0.5)
    ax2.legend(loc="lower right", fontsize=7.9)
    ax2.set_xlabel("Radyal Genişlik (mm)"); ax2.set_ylabel("Yükseklik Z (mm)")

    plt.tight_layout(rect=[0, 0.01, 1, 0.93])
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    plt.savefig(out_png, dpi=180)
    plt.close(fig)


def main():
    out_dir = r"D:\Claude\volvo 3d\Volvo_V50_Manifold_3D_Baski_Sapkali_Tipa"
    os.makedirs(out_dir, exist_ok=True)

    for old_f in os.listdir(out_dir):
        if old_f.endswith(".stl"):
            os.remove(os.path.join(out_dir, old_f))

    # 1. MAIN RECOMMENDED (ABS shrinkage compensated for 36.6 - 36.8 mm steel bore, Ø42.00 mm upper root clears Ø42.50 mm mouth!)
    m_main_abs = build_flat_heavy_plug_stl(
        flange_thickness=7.5, insert_depth=21.0, d_barrel_top=36.88, d_barrel_bot=36.45, d_upper_cup=42.00, with_silicone_waves=True
    )

    # 2. EXTRA-TIGHT ABS (if bore is 36.8 - 37.0 mm)
    m_tight_abs = build_flat_heavy_plug_stl(
        flange_thickness=7.5, insert_depth=21.0, d_barrel_top=37.10, d_barrel_bot=36.70, d_upper_cup=42.15, with_silicone_waves=True
    )

    # 3. PETG / ASA LOW-SHRINKAGE VERSION
    m_low_shrink = build_flat_heavy_plug_stl(
        flange_thickness=7.5, insert_depth=21.0, d_barrel_top=36.70, d_barrel_bot=36.35, d_upper_cup=41.90, with_silicone_waves=True
    )

    jobs = [
        ("01_TAVSIYE_DumduzSapkali_SiviContaKanalli_7.5mmKalin_ABS.stl", m_main_abs),
        ("02_DumduzSapkali_SiviContaKanalli_EkstraSiki_ABS.stl", m_tight_abs),
        ("03_DumduzSapkali_SiviContaKanalli_PETG_ASA_AzCeken.stl", m_low_shrink),
    ]

    print(f"=== Çelik Parça Üstüne Birebir Oturan Tıpa Modelleri Hazır ({out_dir}) ===")
    for fname, mesh in jobs:
        fp = os.path.join(out_dir, fname)
        nt = write_binary_stl(fp, mesh, header_text="Volvo V50 Flat-Top Collar Plug")
        oe, nm, vol = verify_watertight_and_volume(mesh)
        mn = mesh.reshape(-1, 3).min(axis=0)
        mx = mesh.reshape(-1, 3).max(axis=0)
        sz = mx - mn
        print(
            f"  [STL OK] {fname}\n"
            f"           Tris={nt:5d} | OpenEdges={oe} | NonManifold={nm} | "
            f"Vol={vol:8.1f} mm3 | Boyut={sz[0]:.2f}x{sz[1]:.2f}x{sz[2]:.2f} mm"
        )
        assert oe == 0 and nm == 0 and vol > 0.0, f"MANIFOLD HATASI: {fname}"

    png_p = os.path.join(out_dir, "Sapkali_Tipa_Kesit_ve_Montaj_Semasi.png")
    render_assembly_preview(png_p, m_main_abs)
    print(f"  [ŞEMA OK] {os.path.basename(png_p)}")


if __name__ == "__main__":
    main()

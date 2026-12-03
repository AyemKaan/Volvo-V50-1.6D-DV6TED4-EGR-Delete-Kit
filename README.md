# 🔧 Volvo V50 1.6D / PSA 1.6 HDi Euro 4 (`D4164T` / `DV6TED4`) — Komple EGR & EGR Soğutucusu İptal Kiti (4mm Lazer Kesim + PA-CF 3D Baskı)

![Engine](https://img.shields.io/badge/Engine-Volvo%20D4164T%20%7C%20PSA%20DV6TED4%2016V-blue)
![Standard](https://img.shields.io/badge/Emission%20Layout-Euro%204%20(109%20HP%20%2F%2080%20kW)-orange)
![LaserCut](https://img.shields.io/badge/Exhaust%20Side-4mm%20304%20Stainless%20DXF-critical)
![3DPrint](https://img.shields.io/badge/Intake%20Side-PA--CF%20100%25%20Infill%20STL%20%2B%20OEM%20Collar-brightgreen)
![Status](https://img.shields.io/badge/Tested-Real%20Vehicle%20Verified-success)

**Volvo V50 1.6D (`D4164T`)** ve ortak platform **PSA 1.6 HDi / Ford 1.6 TDCi (`DV6TED4` 16V Euro 4)** motorlarda kronik kurum bağlama, açık kalan EGR kaynaklı **alt devir ölülüğü** ve EGR borusu basınç kaçaklarını kalıcı olarak çözmek için gerçek araç üzerinde kumpasla ölçülüp doğrulanmış **komple EGR valfi + EGR soğutucusu + EGR borusu iptal (delete) CAD paketi** (`.DXF` & `.STL`).

---

## 📸 Araç Üzerinde Gerçek Uygulama Fotoğrafları (Real-World Installation)

| 1) Emme Manifoldu Üstü (`PA-CF` %100 Dolgu + Orijinal `9646996880` Çelik Bilezik) | 2) Silindir Kapağı Arkası EGR Çıkışı (`4 mm` Paslanmaz Lazer Kesim Tapa) | 3) EGR Borusundan Kesilip Kullanılan Orijinal Çelik Bilezik (`PSA 9646996880`) |
| :---: | :---: | :---: |
| ![Emme Manifoldu Montajı](images/01_installed_intake_manifold_pacf_plug.jpg) | ![Silindir Kapağı 4mm Lazer Kesim Tapa](images/02_installed_cylinder_head_4mm_stainless_egr_plate.jpg) | ![Orijinal 9646996880 Çelik Bilezik](images/03_oem_9646996880_cut_egr_pipe_collar.jpg) |
| *Kesilen EGR borusunun orijinal çelik bileziği içine Victor Reinz sıvı conta ile sıkı geçirilen `%100 dolgu PA-CF` tıpa* | *EGR valfi söküldükten sonra silindir kapağına 2x kısa M6 cıvata ile bağlanan `4 mm` paslanmaz çelik lazer kesim tapa* | *Kumpas ölçüleri: Dış `66.6 x 53.7 mm`, üst çanak içi `Ø42.5 mm`, boru içi `Ø36.6–36.8 mm`, yükseklik `~23 mm`* |

---

## 🛠️ Uygulanan Hibrit Mühendislik Çözümü (Nasıl Yapıldı?)

EGR valfi (`Volvo 36001412` / `PSA 1618.NR`), su soğutmalı EGR soğutucusu (`Volvo 31259251` / `NRF 48316`) ve emme manifolduna giden çelik EGR borusu (`PSA 1618.61`) tamamen söküldüğünde motorda kapatılması gereken **2 gaz portu** ve birleştirilmesi gereken **1 su hattı** kalır:

### 1. Silindir Kapağı Arkası Egzoz Çıkışı → `4 mm` Paslanmaz Çelik Lazer Kesim
- **Dosya:** [`laser_cut_4mm_dxf/01_EGR_Silindir_Kapagi_Tapasi_4mm_Paslanmaz_MikroSlot.dxf`](laser_cut_4mm_dxf/01_EGR_Silindir_Kapagi_Tapasi_4mm_Paslanmaz_MikroSlot.dxf)
- **Neden 4 mm Paslanmaz?** Bu port doğrudan silindir kapağı içindeki egzoz kanalına açılır (`400–650 °C` sıcaklık ve `~3 bar` egzoz geri basıncı). `4 mm` `304/316` paslanmaz çelik sacdan lazerde kesilip orijinal metal EGR contası (`PSA 1618.AW` / `Volvo 30711097` / `Elring 569.360`) ve **2 adet `M6x16` çelik cıvata** ile kapatılır.
- **Ölçüler:** Dış paralelkenar `64.53 x 41.73 mm`, cıvata ekseni **`52.50 mm`** (`7.0 x 9.0 mm` kapalı mikro-slot ile `50.5–54.5 mm` tam uyum), kapatılan port `Ø26.0 mm`.

### 2. Emme Manifoldu Üstü (`PSA 0361.N3`) → Kesilen Orijinal Çelik Bilezik + `%100` Dolgu `PA-CF` Şapkalı Tıpa
- **Araçta Kullanılan Tam STL Modeli:** [`manifold_3d_print_stl/01_ARACTA_KULLANILAN_DumduzSapkali_SiviContaKanalli_SikiGecme_PACF_ABS.stl`](manifold_3d_print_stl/01_ARACTA_KULLANILAN_DumduzSapkali_SiviContaKanalli_SikiGecme_PACF_ABS.stl) *(Ekstra sıkı geçme toleranslı dümdüz şapkalı model)*
- **Uygulama Yöntemi:**
  1. Sökülen çelik EGR borusunun (`PSA 1618.61`) emme manifolduna giren ucundaki **orijinal paslanmaz baskı bileziği (`PSA 9646996880`)** borudan kesilerek ayrılır.
  2. Şapkalı kör tıpa **`PA-CF` (Karbon Fiber Takviyeli Naylon)** filamenti ile **`%100` dolgu (`100% infill`)** olarak desteksiz basılır. *(EGR ve soğutucu tamamen iptal edildiği için buraya sıcak egzoz gazı gelmez; sadece intercooler'dan gelen `~1.5 bar` temiz turbo havası geçer, `PA-CF` ise `~190 °C` ısı ve tam yağ/mazot direncine sahiptir.)*
  3. Orijinal çelik bileziğin (`9646996880`) iç deliğine (`Ø36.6–36.8 mm`), üst yüzeyine ve 3D baskı gövde üzerindeki **3 adet çevresel sıvı conta kanalına** **Victor Reinz (`Reinzosil +300 °C`)** sıvı conta sürülüp plastik tıpa çelik bileziğin üstünden sıkıca içine çakılır.
  4. Bileziğin manifolda basan alt yüzeyine de Victor Reinz sürülerek **2 adet `M6x25` cıvata + pul** ile doğrudan emme manifolduna vidalanır.
- **Kumpasla Doğrulanan Asimetrik Ölçüler:** Dış boy **`66.60 x 53.70 mm`**, vida delik ekseni **`54.65 mm`** *(ters takılmayı önleyen fabrika tasarımı nedeniyle vida ekseni daire merkezinden **`5.85 mm` kaçıktır**)*, üst çanak içi **`Ø42.5 mm`**, alt boru içi **`Ø36.6–36.8 mm`**, bilezik yüksekliği **`~23.0 mm`** (`7.5 mm` dümdüz masif şapka + `21.0 mm` içe giren kütük gövde).

### 3. EGR Soğutucusu Su Hortumları Bypass (Soğutma Devresi)
- EGR soğutucusunun (`NRF 48316` / `Volvo 31259251`) su giriş ağzı **`Ø22 mm`**, çıkış ağzı **`Ø19 mm`**'dir.
- **Yöntem A (Ek Parçasız Fabrika Yöntemi):** Soğutucu ile termostat kütüğü arasındaki `19 cm`'lik kısa ara hortum (`PSA 1317.N7`, `21 mm ↔ 19 mm`) tamamen çıkarılır; arkadan soğutucuya gelen **`Ø19 mm`** su hortumu doğrudan termostat kütüğündeki boşa çıkan **`Ø19 mm`** ağza takılır.
- **Yöntem B (Ara Rekor ile Birleştirme):** İki hortum uç uca eklenecekse **`22 mm x 19 mm` redüksiyonlu** (veya **`Ø20 mm` düz**) **pirinç / alüminyum** ara rekor ve 2 kelepçe kullanılır *(sıcak antifriz hattında plastik rekor kullanılmamalıdır)*.

---

## 📐 Teknik Kesit ve Ölçü Doğrulama Şemaları

### Emme Manifoldu Şapkalı Tıpa Kesiti & Kumpas Kontur Doğrulaması
| Çelik Bilezik (`9646996880`) Üstüne Geçen Şapkalı Tıpa Kesiti | Gerçek Fotoğraf Üzerinde Birebir CAD Kontur Çakıştırması |
| :---: | :---: |
| ![Şapkalı Tıpa Kesit Şeması](images/04_manifold_plug_cross_section.png) | ![Fotoğraf Üzeri Ölçü Doğrulaması](images/06_caliper_overlay_verification.png) |

### Lazer Kesim Ölçü Kontrol Paftası & Su Hortumu Bypass Şeması
| 4 mm / 5 mm Lazer Kesim Kontrol Paftası | EGR Soğutucusu Su Hattı Bypass Şeması |
| :---: | :---: |
| ![Lazer Kesim Paftası](images/05_laser_cut_dimensions_sheet.png) | ![Su Hortumu Bypass Şeması](images/07_coolant_hose_bypass_diagram.png) |

---

## 🚗 Uyumlu Araçlar ve Motorlar (Compatible Vehicles — `DV6TED4` / `D4164T` 16V Euro 4)

Bu kit, arkada su soğutmalı yatay EGR soğutucusu ve üstten plastik emme manifolduna (`PSA 0361.N3`) giren çelik EGR borusu bulunan **1.6L 16V Euro 4 (`75 / 90 / 109 HP`)** ortak PSA-Ford-Volvo dizel motorlarla uyumludur *(2010+ Euro 5 8V `DV6C` / `D4162T` motorlarla uyumlu değildir)*:

- **Volvo:** `C30`, `S40 II`, `V50`, `S80 II`, `V70 III` — **1.6D (`D4164T`, 109 HP / 80 kW, ~2005–2010)**
- **Peugeot:** `206`, `207`, `307`, `308 I`, `407`, `1007`, `3008 I`, `5008 I`, `Partner` — **1.6 HDi 16V (`9HZ` / `9HY` / `9HX`, `DV6TED4`)**
- **Citroën:** `C2`, `C3 I`, `C3 Picasso`, `C4 I`, `C4 Picasso`, `C5 II/III`, `Xsara Picasso`, `Berlingo` — **1.6 HDi 16V (`DV6TED4`)**
- **Ford:** `Focus II`, `C-Max`, `Fiesta V/VI`, `Fusion` — **1.6 TDCi (`G8DA` / `G8DB` / `HHDA`, 90 & 109 HP)**
- **Mazda:** `Mazda 3 (BK/BL)` — **1.6 MZ-CD / CiTD (`Y6`, 109 HP)**
- **MINI:** `Cooper D / One D (R55 / R56)` — **1.6D (`W16D16`, 2006–2010)**

> **ECU Yazılım Notu:** Euro 4 `Bosch EDC16C34` motor beyni MAF sensörü üzerinden temiz hava kütlesi artışını izlediği için, mekanik iptal sonrasında arıza lambası (`P0401` / `P0402` vb.) veya koruma modu oluşmaması adına ECU yazılımından **EGR OFF** yapılması önerilir.

---

## 📂 Depo Klasör Yapısı (Repository Structure)

```text
├── images/                                  # Gerçek araç montaj fotoğrafları ve teknik kesit şemaları
├── laser_cut_4mm_dxf/                       # 1:1 mm AutoCAD R12 (gerçek ARC/LINE/CIRCLE) lazer kesim dosyaları
│   ├── 01_EGR_Silindir_Kapagi_Tapasi_4mm_Paslanmaz_MikroSlot.dxf     <-- [ARAÇTA KULLANILAN 4mm PASLANMAZ PARÇA]
│   ├── 02_EGR_Silindir_Kapagi_Tapasi_4mm_Paslanmaz_Dairesel_52.5mm.dxf
│   ├── 03_Opsiyonel_Manifold_Ustu_Duz_Sac_Kapak_66.6x53.7mm.dxf
│   └── 04_Ikili_Tam_Set_Lazer_Kesim.dxf
├── manifold_3d_print_stl/                   # %100 desteksiz (support-free), watertight 3D baskı modelleri
│   ├── 01_ARACTA_KULLANILAN_DumduzSapkali_SiviContaKanalli_SikiGecme_PACF_ABS.stl  <-- [ARAÇTA KULLANILAN PA-CF MODELİ]
│   ├── 02_Alternatif_StandartSiki_DumduzSapkali_Tipa_ABS.stl
│   └── 03_Alternatif_AzCekenFilament_ASA_PETG.stl
└── scripts/                                 # Parametrik Python CAD (DXF + STL) üretici kaynak kodları
    ├── generate_laser_dxf.py
    └── generate_manifold_plug_stl.py
```

---

## 🇬🇧 English Summary

Complete, vehicle-verified **EGR Valve + EGR Cooler + EGR Pipe Delete CAD Kit** for the **Volvo V50 1.6D (`D4164T`) / PSA 1.6 HDi 16V Euro 4 (`DV6TED4`)** engine:
1. **Cylinder Head Exhaust EGR Port (`laser_cut_4mm_dxf/01_...dxf`):** Cut from **`4 mm` 304 stainless steel** (`64.53 x 41.73 mm`, `52.50 mm` bolt spacing with `7.0 x 9.0 mm` micro-slots), bolted directly to the cylinder head using the OEM metal gasket (`1618.AW` / `Volvo 30711097`) and two `M6x16` hex bolts.
2. **Intake Manifold Top Port (`manifold_3d_print_stl/01_...stl`):** Reuses the cut stainless flange collar (`PSA 9646996880` — caliper-verified `66.60 x 53.70 mm`, `54.65 mm` bolt centers with `5.85 mm` asymmetric offset, `Ø42.5 mm` upper cup, `Ø36.6–36.8 mm` sleeve bore, `23 mm` height) from the removed EGR pipe, plugged from the top with a **`100% infill PA-CF` (Carbon-Fiber Nylon)** monolithic flat-hat plug featuring 3 rounded **Victor Reinz (`Reinzosil`)** RTV locking grooves, and secured with two `M6x25` bolts.
3. **EGR Cooler Coolant Bypass:** Either remove the short `190 mm` jumper hose (`PSA 1317.N7`) and connect the `Ø19 mm` rear coolant hose directly to the `Ø19 mm` thermostat housing stub, or join the two hoses with a `22x19 mm` (or `Ø20 mm`) brass/aluminum barbed coupler.

---

## 📜 Lisans (License)

MIT License — Açık kaynak olarak kişisel ve atölye projelerinde serbestçe kullanılabilir.

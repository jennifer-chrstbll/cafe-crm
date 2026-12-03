# Evaluasi uji lab 28 November 2026

Sumber: 16 rekaman layar (D:\UjiTA\rame-rame dan D:\UjiTA\Hari1_2026-11-28\video), log UNO Q
(`decisions.csv`), log Pi (`events.csv`, `metrics.csv`), dan ekspor database (D:\UjiTA\Hari1_2026-11-28\db,
kumulatif sejak pagi). Suara rekaman **tidak** dipakai. Jam = jam perangkat (sama dengan jam di nama
file rekaman dan di pojok tampilan kamera).

Peserta: P1 = bapak berbaju putih, P2 = berkacamata, P3 = bertopi merah, P4 = berbaju oranye/gelap,
K = peneliti (baju merah; tidak terdaftar sampai 21.18, lalu "p5 Jenny").

## 1. Peta rekaman

| Rekaman | Isi |
|---|---|
| 11.01–11.06 | Modul A: pendaftaran P1–P4 |
| 11.08–11.29 | Modul R: 20 transaksi (R1–R5 × P1–P4) |
| 11.30–11.38 | Pindah kamera dengan area 2 berisi (P1 duduk, P2 bolak-balik), lalu ramai berempat |
| 11.39–11.49 | B1: P1→P2→P3→P4 bergiliran |
| 20.09–20.22 | J3 (2×) lalu B2 (K sebagai orang asing) |
| 20.23–20.41 | P1 + P2 (+ K tanpa nama): B6, E2/E3, E9, berpapasan, cahaya belakang/redup |
| 20.41–21.18 | **tidak ada rekaman** |
| 21.19–21.42 | Modul B: cahaya (lux di HP), jarak, masker, kacamata hitam, topi, ekspresi (K + P2) |
| 21.46–22.21 | B5 kombinasi aksesori, B6a, D1/D2 (P2 lalu K), D4 ganti jaket |
| 22.22–22.52 | Modul F: keluar–masuk lewat pintu (K, lalu P2) |
| 22.54–22.55 | dua rekaman pendek (K di kasir) |

## 2. Hasil per skenario

Status: ✅ lulus · 🟡 lulus sebagian / ada catatan · ❌ gagal · ⬜ belum dikerjakan · ❓ perlu konfirmasi.
"Dipinjam" = bukti diambil dari modul lain.

### A · Pendaftaran
| Kode | Status | Bukti | Catatan |
|---|---|---|---|
| A1 | ✅ | DB enrollment: 7 pendaftaran (P1 4,7 dtk; P2 3,3; P3 13,7; P4 3,7; K 3,8 / 3,3 / 3,6) | semua ≤ 20 dtk |
| A2 | ✅ | 11.05.21 (P3) dan 11.06.24 (P4): persetujuan belum dicentang → tombol nonaktif | |
| A3 | ✅ | 11.03.31–11.03.40: P2 mulai dari ±2 m (lebar wajah 8,5 %), maju, terdaftar 11.03.55 | |
| A4 | ✅ | 11.05 (pendaftaran P3): dua orang berdampingan, satu mundur, lalu berhasil | dikonfirmasi peneliti |
| E0 | ✅ | `IKAT_OTOMATIS` tepat setelah tiap pendaftaran (11.02 P1, 11.03 P2, 11.05 P3, 11.06 P4, 21.18 K) | |
| — | 🟡 temuan | 11.05.30: tombol "Lanjut ambil wajah" terklik beberapa kali → 2 pelanggan duplikat (kemudian dihapus) | **sudah diperbaiki** di `EnrollDialog.tsx` (tombol dikunci selama proses) |

### R · Kasir & rekomendasi (G1–G5)
| Kode | Status | Bukti |
|---|---|---|
| Pesanan | ✅ | 20/20 transaksi persis sama dengan tabel (orang, urutan, menu) |
| G2 terlaris | ✅ | panel R1 P1 (11.09.28): Americano, Cafe Latte, Cappuccino; R2 P1 (11.16.00): Matcha Latte, Cheesecake, Chicken Sandwich |
| G3 CF | ✅ | R4 P1 (11.22.55): Tiramisu, Americano, Chocolate, "Berdasarkan pelanggan dengan selera serupa" |
| G4 coba yang baru | ✅ | R4 P1: Cheesecake, Cafe Latte di "Coba yang baru" |
| G5 sapaan | ✅ | "Selamat datang, Kak p1" → "mau Cappuccino yang biasa" → "Selamat datang kembali… Biasanya Cappuccino" |
| G1 ≤ 3 dtk | ✅ | 20 transaksi, 20 `IKAT_OTOMATIS`, 1 tanya kasir, 1 koreksi wajah |

### B · Pengenalan wajah
| Kode | Status | Bukti | Catatan |
|---|---|---|---|
| B1 P1–P4 | ✅ | 11.39–11.49: ±14 percobaan per orang, urutan nama selalu P1→P2→P3→P4, **0 salah orang**; waktu keputusan median 0,5 dtk, maks 2,6 dtk | dicek visual di 11.41–11.43 |
| B1 K | ⬜ | tidak ada blok B1 khusus untuk K | pelengkap: semua kemunculan K 21.18–22.56 dikenali sebagai K, 0 salah orang |
| B2 | ✅ | 20.11–20.14 dan 20.20–20.22: ±36 percobaan K setelah dihapus, **semuanya "tidak dikenal"**, 0 salah terima | sekaligus bukti J3 |
| B3a gelap | ✅ | 21.19–21.24, K dan P2 memegang lux meter (±19–32 lux): "Terlalu gelap/terang", lalu dikenali | |
| B3b terang | 🟡 | 21.25–21.26 lampu dekat kamera | lux tidak terbaca di rekaman |
| B3c cahaya belakang | ✅ | 20.40–20.41: "Suram", "Terlalu gelap/terang", "Belum yakin"; tidak ada salah orang | |
| B3d samping | ✅ | 21.26.50–21.27.47 P2 lalu K: dikenali, tidak ada salah orang | |
| B4a jarak | ✅ | 21.33–21.34: "Terlalu jauh", lalu dikenali pada lebar wajah 7,6 % | |
| B4b sudut | 🟡 | 21.29 (menunduk lihat HP), banyak "Tampak samping" | sudut 15/30/45° tidak bisa dipastikan dari rekaman |
| B5 | ✅ | masker K (21.35, skor 0,62) dan P2 (21.36, 0,44/"Belum yakin"); kacamata hitam P2 (21.38) dan K (21.40); topi P2 (21.38) dan K (21.42); kombinasi 21.46–21.56 | semua nama benar; masker tetap dikenali (lebih baik dari perkiraan) |
| B6a berdampingan | ✅ | 20.24.12, 20.26.12, 21.58.35: "Beberapa wajah sama dekat" | |
| B6b satu di belakang | ✅ | 20.24.24–20.25.50: yang depan dikenali | |
| B6c terdaftar + asing | ✅ | 20.24: P1 + K (saat itu tidak terdaftar) | K tidak pernah diberi nama |
| B7 lewat saja | ✅ | 21.59.01–22.00.37 P2 melintas: hanya nama P2 yang muncul, tidak ada salah orang | |
| B8 foto HP | 🟡 keterbatasan | 21.56.17–21.56.25 foto wajah K di HP **dikenali sebagai K (0,66)**; 21.57.32 foto P2 dikenali sebagai P2 (0,48) | sesuai perkiraan: tidak ada deteksi wajah palsu (batasan masalah) |
| B10 ekspresi | ✅ | 21.38.47 P2 tersenyum, 20.29.19 P1 menguap: tetap dikenali | |

### J3 · Hak dihapus
| Kode | Status | Bukti |
|---|---|---|
| J3 | ✅ | 20.10.10 daftar "p5 Jenny" → dikenali 20.10.32–20.11.10 → 20.10.55 "Data pelanggan dihapus" → mulai 20.11.12 panel "Pelanggan ini belum terdaftar". Diulang 20.17 dengan hasil sama. UNO Q lupa wajah ±20 dtk setelah dihapus. |

### C · Pelacakan
| Kode | Status | Bukti | Catatan |
|---|---|---|---|
| C1/C2 | 🟡 | 20.38–20.39 P1 & P2 berpapasan di area kasir | label sempat "p1 bing?" / "p2 daniel?" (ragu), tidak bisa dipastikan ada yang tertukar |
| C3 sekat | ✅ | 22.03–22.07 (P2) dan 22.12–22.17 (K) bersembunyi di balik tembok area 2, ±3–26 dtk: ID baru setelah muncul, tetapi **nama selalu dipulihkan** (26/26 jalur area 2 bernama benar) | |
| C4 duduk lama | ✅ dipinjam | pagi P1 duduk di area 2 ±8 mnt (11.30–11.38), satu kunjungan, tidak ditutup | dari rekaman 11.30 |
| C5 ramai | 🟡 | 11.36–11.38, 4 orang: hitungan CAM_1 2 + CAM_2 2 = 4 (benar) | nama P1/P2 tetap benar; P3/P4 sempat "?" (nama hilang, **tidak** pindah ke orang lain). K tidak ikut (belum terdaftar) |
| C6 redup | 🟡 | 20.40.33 lampu area 2 dimatikan | |
| C7 staf | ⬜ | belum (sesuai info) | |
| C8 pakaian mirip | 🟡 dipinjam | malam P1 & P2 sama-sama kaos putih: nama di badan sempat tertukar, dikoreksi wajah (20.25.00, 20.34.10) | sesuai keterbatasan yang diperkirakan |

### D · Pindah kamera
| Kode | Status | Bukti | Catatan |
|---|---|---|---|
| D1 | 🟡 | pagi: P2 ke area 2 tiba tanpa nama / tertukar (11.31–11.33) ❌. Malam (database jalur kamera): area 2 8/8 jalur bernama benar, kembali ke area 1 10/12 (2 jalur K tanpa nama, 22.15.29 dan 22.16.39) → ±90 % | label "?" di layar sering hanya sesaat sebelum nama dipulihkan |
| D2 cepat | 🟡 | 22.14–22.17 K bolak-balik: banyak "?" | |
| D3 berempat | 🟡 | 11.36–11.38 | lihat C5 |
| D4 ganti jaket | ✅ | 22.18–22.21 K pakai jaket hitam di area 2: nama tetap, ikut kembali ke area 1 (22.20.35) | lebih baik dari perkiraan |
| D5 langsung ke area 2 | ⬜ | belum | |
| D6 area 2 berisi | 🟡 | 11.30–11.34 P1 duduk, P2 datang: 11.33.00 nama P1 sempat menempel di P2, benar lagi 11.33.30 | |

### E · Asosiasi wajah → badan
| Kode | Status | Bukti | Catatan |
|---|---|---|---|
| E2/E3a/E3b | ✅ | lihat Revisi 2: orang di titik kasir 82/83 nama otomatis di badan yang benar | angka awal (12 otomatis / 7 tanya) salah hitung, jangan dipakai |
| E4 kaitkan manual | 🟡 dipinjam | 11.34.24 `IKAT_MANUAL`: P2 dipasang manual ("p2 daniel (manual)") | lewat halaman Kamera, bukan dari skenario E3d |
| E3d | ⬜ | belum (sesuai info) | |
| E5/E6 | ⬜ | belum (ketuk-ketuk) | |
| E7 nama tetap | ✅ dipinjam | K 22.08–22.13: nama sama di kedua kamera | dari D1 |
| E8 koreksi wajah | ✅ | 20.25.00, 20.34.10, 21.48.25, 22.08.10: wajah membetulkan nama di badan yang salah | |
| E9 asing di kasir | ✅ | 20.26.36 "Belum terdaftar" (dan seluruh B2) | |

### F · Kunjungan
| Kode | Status | Bukti | Catatan |
|---|---|---|---|
| F1 | 🟡 | lihat Revisi 2: alasan benar 17/22 (77 %), jam keluar ≤ ±1 dtk | |
| F2 | ✅ dipinjam | dari C3: K bersembunyi 17–26 dtk (mis. 22.12.35→22.12.52): kunjungan ditutup LOST setelah 15 dtk, lalu **kunjungan yang sama** dilanjutkan (database: satu kunjungan 22.08–22.22) | durasi sama dengan F2 (≥ 15 dtk, keluar pandangan kedua kamera bukan lewat pintu) |
| F3 | ✅ dipinjam | dari C3: bersembunyi < 15 dtk (mis. 22.14.51→22.15.04, 13 dtk): kunjungan tidak ditutup | |
| F4a | ✅ dipinjam | dari F1: K keluar lewat pintu 22.26.32, 22.27.29, 22.28.31, 22.30.00, 22.31.02 dan kembali < 1 mnt → tetap satu kunjungan (22.23–22.31) | |
| F4b | ✅ dipinjam | K keluar 22.31.45, dikenali lagi 22.33.16 (91 dtk) → kunjungan baru; keluar 22.37.59, dikenali 22.39.05 (66 dtk) → kunjungan baru | batas mode uji = 1 menit, dihitung sampai wajah dikenali lagi (bukan saat masuk pintu) |

### Belum terlihat di rekaman 28-11
C7, D5, E3d/E4, E5, E6, G6, H1–H7, I1–I4, F6, J1, B1 untuk K, SUS (Pi/UNO Q tidak pernah restart 19.56–23.02 menurut metrics).

## 3. Temuan untuk bab hasil / saran
1. **Pengenalan wajah sangat andal**: 0 salah orang di B1, B3–B5; 0 salah terima di B2 (±36 percobaan).
   Masker dan kacamata hitam tetap dikenali.
2. ~~Tanya kasir karena posisi~~ → dikoreksi di Revisi 2: tanya kasir hanya pada situasi ambigu (benar).
3. **Bergiliran tanpa jeda** (B1, R) membuat nama dari pelacakan sempat menempel ke orang berikutnya
   (14 `KOREKSI_WAJAH` di B1 pagi); wajah selalu membetulkannya. Ini alasan modul E memakai jeda ≥ 70 dtk.
4. **Pindah kamera**: arah area 1 → area 2 cukup baik, arah kembali ke area 1 sering kehilangan nama.
   Ganti jaket justru tidak masalah.
5. **FPS tampilan kamera wajah** turun ke 0,5–2,5 fps (21.27–21.42) walau keputusan tetap ±1,6/dtk:
   gejala koneksi hotspot ke UNO Q.
6. **Bug pendaftaran ganda** (klik berulang) ditemukan dan diperbaiki.
7. **Kembali < 2 menit tapi tidak dikenali**: di mode uji batasnya 1 menit (bukan 2), dan dihitung sampai
   orang itu dikenali lagi. Tanpa wajah, nama hanya dipulihkan bila badan muncul **di area pintu** dan rupanya
   ≥ 0,60 mirip. Contoh 22.39.24 keluar, masuk lagi 22.39.51, tetapi baru dikenali 22.40.29 (65 dtk) → kunjungan baru.
8. **EXIT_ZONE butuh titik kaki terakhir di area pintu**: pintu yang hanya sedikit terbuka membuat orang hilang
   di luar area itu → LOST. Saran: perbesar area pintu di Tata Letak sampai tepi gambar.

---

## 4. Revisi 2 — verifikasi visual per kejadian (menggantikan angka asosiasi, F1, dan temuan 2–4 di atas)

Cara: setiap kejadian wajah dikenali di kasir (log UNO Q) **hanya di dalam jendela skenario yang terekam**
dicocokkan dengan cuplikan Area kasir pada detik yang sama (kotak hijau = badan bernama, biru = tanpa
nama). Alat: `D:\UjiTA\alat_evaluasi\episodes.py`, `epsheet.py`, `koreksi.py`, `keluar.py`.
Peta jam per skenario + klip video: `D:\UjiTA\Klip_per_skenario\` (PETA_SKENARIO.csv).

### Asosiasi wajah → badan (orang berdiri di titik kasir)
| Jendela | Kejadian dinilai | Nama otomatis di badan yang benar | Salah | Catatan |
|---|---|---|---|---|
| A (11.01–11.06) | 4 | 4 | 0 | E0 |
| R (11.08–11.29) | 20 | 20 | 0 | 1× nama orang sebelumnya terlihat ±3 dtk sebelum dibetulkan wajah (11.17.29) |
| E/B6/E9 (20.23–20.41) | 21 | 20 | 1 | 20.33.25–20.33.38: P1 dan P2 bertukar tempat, badan P1 membawa nama P2 ±13 dtk |
| B5/B6/B7/B8/D (21.46–22.18) | 27 | 27 | 0 | 2× nama sempat salah 3–8 dtk lalu dibetulkan (21.48, 22.08) |
| F (22.22–22.52) | 10 | 10 | 0 | |
| akhir (22.55) | 1 | 1 | 0 | |
| **Total** | **83** | **82 (98,8 %)** | **1** | kasir tidak perlu mengetuk; tidak ada `IKAT_OTOMATIS` ke badan yang salah |

- "Tanya kasir" muncul hanya pada situasi yang memang ambigu: dua orang berdampingan (B6a), orang tidak
  berdiri di titik kasir (wajah tertangkap dari samping/pintu), dan **foto HP tanpa badan di kasir**
  (21.56.17 — sistem tidak menempelkan nama ke badan sembarang). Ini perilaku yang benar (E3b: ditunda).
- B1 dan modul B tidak dihitung sebagai uji asosiasi: orang hanya berdiri ±3 dtk lalu bergiliran.

### Nama sempat menempel ke orang lain lalu dibetulkan wajah (21 kejadian, diperiksa satu per satu)
| Penyebab | Kejadian | Lama terlihat salah |
|---|---|---|
| Pergantian orang ±1 dtk di titik kasir (orang keluar & masuk di tempat yang sama) | B1 14×, R 1× (11.17), A 1× (11.03, ditandai "?"), 21.48 1× | ±2–10 dtk |
| Pakaian mirip (P1 & P2 kaos putih) → pemulihan rupa salah | 20.25.00, 20.25.21, 20.34.10, 22.08.10 | ±3–13 dtk |
Semua 21 dibetulkan otomatis oleh wajah; panel kasir dan transaksi selalu benar. Di luar B1 (giliran
buatan tanpa jeda): 7 kejadian dalam ±2 jam uji. Pagi juga ada satu pertukaran di area 2 (11.32.45–11.33.30)
yang tidak bisa dibetulkan wajah karena di area 2 tidak ada kamera wajah.

### F1 · alasan keluar (22 kepergian, dicek di video)
| Kenyataan | EXIT_ZONE | LOST |
|---|---|---|
| keluar lewat pintu (20) | **15** | 5 (22.22.51, 22.25.30, 22.31.45, 22.36.27, 22.42.57) |
| keluar lewat sisi kiri gambar (2) | 0 | **2** ✓ |
Alasan benar **17/22 = 77 %**; pintu terdeteksi 15/20 = 75 %. Kelima LOST: kaki berada **di depan** kotak
"Pintu keluar" saat membuka/menutup pintu, lalu tertutup daun pintu → titik kaki terakhir di luar area pintu.
Saat pintu dibuka lebar dan dilewati: selalu EXIT_ZONE. Perbaikan: perpanjang area pintu ke bawah.
Jam keluar = saat terakhir terlihat, ≤ ±1 dtk dari video (target ≤ 20 dtk ✓).

### F4 · kembali sebelum batas (mode uji 1 menit)
Nama dipulihkan **di pintu dari rupa** pada ±10 dari 15 kali kembali → kunjungan disambung (F4a ✓, mis.
22.26–22.31). Bila gagal (kotak biru "?", mis. 22.38.39), nama baru kembali saat wajah dikenali di kasir;
UNO Q lalu membuka kunjungan dengan jam pengenalan, dan fungsi `get_or_create_visit` membandingkan
`NOW()` (bukan jam masuk kembali) dengan batas → kunjungan baru walau kembali hanya 21 dtk
(22.37.44 keluar → 22.38.05 masuk → 22.39.05 dikenali). Kelemahan logika, perlu perbaikan.

---

## 5. Sesi lanjutan 29–30 November 2026 (modul yang belum)

Sumber: `D:\UjiTA\Akhir_2026-11-30\video` (29/11 23.22–30/11 00.15) dan `D:\UjiTA\HI_2026-11-30` (30/11
00.34–01.45; log perangkat kumulatif). Klip: `D:\UjiTA\Klip_per_skenario\39 …` s.d. `51 …`.

| Kode | Status | Bukti | Catatan |
|---|---|---|---|
| B1 (K) | ✅ | 23.22.55–23.25.15: 11 percobaan, semua "p5 Jenny", keputusan 0,44–0,81 dtk | B1 total 5 subjek, 69 percobaan, 0 salah orang |
| E4 + E5 | ✅ | 23.29.54 halaman Kamera → Pasang pelanggan p2 daniel (`IKAT_MANUAL` 23.30.09) → "Lepas nama" (`LEPAS` 23.30.19) | |
| C7 | ✅ | 23.58.15 P2 masuk Area staf (sudut area 2) → 23.58.19 "Staf · GT-0014" (±4 dtk) | percobaan 23.37 gagal karena bug (di bawah) |
| E6 | ✅ | 23.58.56 "Bukan staf" → "Tanda staf dicabut, dihitung sebagai pelanggan"; label kembali "?" | |
| — | 🟡 bug | 23.37–23.38: badan GT-0012 (bekas pasang manual + lepas di E5) tidak pernah jadi staf | penyebab: pasang manual memberi pengecualian staf yang tidak dicabut saat nama dilepas; **sudah diperbaiki** (`associator.py`, +2 tes) |
| E3d | ✅ | titik kamera wajah dihapus (garis ungu hilang mulai 00.02.32); 00.02–00.05 K + P2 di kasir: satu orang di lingkaran → nama otomatis (1 calon); keduanya dekat → **kasir ditanya** 00.04.00 dan 00.04.02 | sempat label "p2 daniel?" (bertanda tanya) di badan K ±5 dtk (00.04.50) |
| G6 | ✅ | 00.14.48–00.15.08: P2 berhijab + masker (tidak terdaftar bagi sistem) → "Pelanggan ini belum terdaftar" → Tamu → bayar Rp 74.000; transaksi "Tamu (walk-in)" 00.15.04 | tidak ada orang asing sungguhan; P2 dibuat tidak dikenali. Sebelum masker terpasang penuh (00.13.28) wajahnya dikenali benar sebagai P2 (skor 0,41) |
| H1 | ✅ | 00.34.56 / 01.00.21 "Langsung · 11–12 fps" | |
| H3 | ✅ | 00.52–00.59 "Hemat data" → "Langsung · 6 fps"; kembali 12 fps | |
| H6 | ✅ | pindah halaman ±30 dtk lalu kembali (00.53.52 → 00.54.47): gambar muncul lagi | |
| H4 | 🟡 | 01.03.19 `pkill cloudflared` → **Cadangan · 1–3 fps** (gambar tetap ada); Pi membuat jalur baru dalam 13 dtk (01.03.32) | **website tidak kembali ke "Langsung"** selama ±3 mnt (s.d. 01.06.31) |
| H5 | ✅ | 00.59–01.00 laptop (Kamera, "Langsung · 6 fps") dan HP (video `hp buka website juga 12 59`, "Langsung · 5–6 fps") menonton bersamaan; HP lagi 01.01 (`HP buka website 1 01`, 7–12 fps); UNO Q "2 penonton" 01.43.16 | |
| H7 | ✅ dipinjam | aliran yang sama dengan tampilan lokal (klip 17, 33, 35) | |
| H2 | ⬜ | akan diulang | |
| F6 | ✅ | Pi dihentikan 01.16.04 / 01.19.27 / 01.30.19: CRM "Offline", kamera wajah tetap jalan; K dikenali UNO Q 01.31.13 dan 01.33.10; kedua kunjungan ditutup **TIMEOUT** (terlihat 01.35–01.37) | |
| I1 | ❌ belum terbukti | video HP `matiin data seluler 1 32`: data seluler mati ±9 dtk sekitar 01.32.5x; `decisions.csv` UNO Q (lokal, tidak bergantung internet): **tidak ada wajah 01.31.30–01.33.10** → tidak ada pengenalan saat offline | perlu diulang. Catatan: tampilan lokal kamera wajah di laptop putus 01.32.43–01.32.59 ("Terputus"), kemungkinan hotspot HP sempat restart saat data seluler dimatikan; UNO Q tetap jalan (12,5 fps) |
| I2 | ✅ | Pi dijalankan 01.18.33, 01.21.32, 01.36.59 → Online, kamera terbuka ≤ 5 dtk | |
| I3 | ✅ | UNO Q mulai ulang ±01.38.50 dan 01.43.16 → Online, uptime "0 mnt" | |
| I4 | ✅ | 01.39.59 gambar kamera wajah membeku (kamera area tetap jalan), FPS UNO Q 0 (01.39–01.41) = kabel dicabut; 01.41.47 kamera wajah jalan lagi 10,6 fps **tanpa restart** (uptime UNO Q tetap bertambah) | saat pasti tersambung tidak terekam (≤ 1 mnt 48 dtk) |
| J1 | ✅ | 01.19.42 login Kasir: menu hanya Kasir/Tagihan/Pelanggan/Transaksi/Kamera; 01.45.04 halaman pemilik → "Khusus pemilik kafe" | |
| D5 | ✅ | 23.29.02–23.29.32: P2 masuk lewat pintu, melewati kasir tanpa berhenti (tidak dikenali), duduk di area 2 → terlacak tanpa nama "? GT-0012" | |

Temuan baru:
1. **Jalur cadangan bekerja, tetapi kembalinya ke "Langsung" tidak otomatis dalam 3 menit** walau Pi sudah
   siap dalam 13 dtk. Dugaan: alamat tunnel acak baru (`*.trycloudflare.com`) belum terdaftar di DNS saat
   browser mencoba, lalu kegagalannya diingat. Saran: tunnel bernama (alamat tetap) atau muat ulang otomatis.
2. **Bug staf setelah pasang/lepas manual** (sudah diperbaiki).
3. Kamera wajah tetap bekerja dan membuka kunjungan saat Pi mati; website menutup kunjungan itu (TIMEOUT).

## 6. Uji ulang 2 Desember 2026 (H2, I1) dan angka yang dihitung ulang dari data

Data: `D:\UjiTA\Ulang_2026-12-02\` (video OBS 00.53.22–00.57.15 + kamera wajah, rekaman layar HP
`Screen_Recording_20261202_005708_Clock.mp4` 00.53.35–00.57.08, foto `gambar 1.jpeg` dan `gambar 2.jpeg`,
pi/unoq/db). Ekspor db kumulatif sejak 28/11.

| Kode | Status | Bukti | Catatan |
|---|---|---|---|
| H2 | ✅ (tampilan lokal) | 2 foto stopwatch HP di depan ketiga kamera + layar laptop (`10.125.56.166:8770`, tampilan lokal Pi). Foto 1: HP 25,05 dtk, kamera 24,79 / 24,79 / 24,79 → **jeda ±0,26 dtk**. Foto 2: HP 34,64, kamera 34,38–34,44 → **±0,20–0,26 dtk** | target ±0,2–1 dtk ✓. Rencana 3 foto, yang ada 2. Diukur di tampilan lokal (jaringan lokal), **bukan halaman Kamera website lewat tunnel**; jeda lewat internet belum diukur (opsional: 1 foto lagi di halaman Kamera website) |
| I1 | ✅ | Data seluler HP **mati 00.53.44 → hidup 00.54.54** (±70 dtk; ubin "Mobile data" di video HP, hotspot tetap menyala). Selama mati, UNO Q mengenali K **00.54.09–00.54.45** (48 keputusan, skor 0,75–0,79); tampilan lokal menampilkan "p5 Jenny (0,76)". Koneksi DB putus terdeteksi saat data hidup lagi: Pi 00.54.56 → tersambung 00.54.59; UNO Q 00.55.01 → tersambung 00.55.04. Panel Kasir website menampilkan p5 Jenny **00.55.05** (±1 dtk setelah UNO Q tersambung). Database: `recognition_logs` 00.54.09.298 dan 00.54.39.424 (**jam asli**, bukan jam terkirim), kunjungan p5 Jenny masuk 00.54.09 (TIMEOUT 00.54.39) | tidak ada data hilang (2 baris log = sesuai aturan 1 log / pelanggan / 30 dtk). Durasi mati ±70 dtk (rencana 2 mnt) cukup untuk membuktikan antrean |

Temuan baru:
4. **Setelah uji (±00.58) UNO Q tidak terlihat lagi di hotspot.** Program tetap jalan (metrics.csv terisi
   sampai 01.06.50), tetapi perangkat tidak ditemukan dari laptop/App Lab sampai daya dicabut-colok (boot
   01.06.56). Menurut penulis, UNO Q menyimpan Wi-Fi rumah yang tidak bisa dihapus, jadi kemungkinan besar
   ia **berpindah ke Wi-Fi rumah** (laptop tetap di hotspot sehingga tidak melihatnya). Log aplikasi
   menit-menit terakhir sebelum daya dicabut tidak tersimpan, jadi tidak bisa dipastikan. Ini **masalah
   lingkungan uji**, bukan kelemahan sistem. Saran pemasangan: di kafe hanya simpan satu jaringan (atau beri
   prioritas tertinggi pada jaringan kafe).
   **I1 sendiri tidak terpengaruh**: selama data seluler mati UNO Q tetap di hotspot. Buktinya, Pi (hanya
   di hotspot) menerima event wajah 00.54.09–00.54.45, tampilan lokal di laptop (hotspot) tetap jalan, dan
   panel Kasir baru menampilkan K 00.55.05, setelah data seluler hidup. Bila UNO Q pindah ke Wi-Fi rumah
   yang berinternet, data akan langsung terkirim ±00.54.10.

### Angka yang dihitung ulang dari data (sebelumnya `[menyusul]`)

- **Ganti ID per orang per 5 menit** (`pelacakan.csv` × `kunjungan.csv`, ID global berbeda yang membawa nama
  pelanggan yang sama dalam satu kunjungan):
  - kunjungan normal putaran R (28/11 11.00–11.30): **22 kunjungan, 0 ganti ID**;
  - sesi ramai + pindah kamera + berpapasan (11.30–11.39): 4 kunjungan, 12 ganti ID dalam 21 menit-orang
    (**2,8 / orang / 5 mnt**);
  - semua kunjungan bernama: 68 kunjungan, 116 ganti dalam 205 menit-orang (2,8 / 5 mnt), median per
    kunjungan 0; 36/68 kunjungan ≤ 1 / 5 mnt. Sesi malam 28/11 berisi uji sengaja (balik tembok C3, B
    berulang, keluar-masuk F), jadi tidak mewakili kunjungan biasa.
  - Batasan: ID baru yang tidak pernah mendapat nama kembali tidak terhitung (C3: nama dipulihkan 26/26).
- **Jeda kunjungan** (`gaps.csv`, `gap_threshold.py`): 177 hilang-lalu-kembali dalam kunjungan: median
  4,7 dtk, persentil 95 = **12,3 dtk** (batas 15 dtk menampung 95 % gangguan singkat). Rumus Catledge &
  Pitkow (182,5 dtk) dan persentil 95 seluruh data (246,6 dtk) **tidak dipakai** karena data lab terpotong
  oleh batas 15 dtk dan sebagian besar kepergian disengaja.
- **Latensi ujung ke ujung** (wajah pertama layak di kamera kasir → nama tampil di panel Kasir), 18 kunjungan
  putaran R 28/11 (11.09–11.28), video OBS dicocokkan dengan `decisions.csv` (resolusi 0,5 dtk; jam video
  dikoreksi +0,36 dtk dari overlay jam perangkat): **median ±1,9 dtk, rata-rata ±2,3 dtk, maks ±4,4 dtk;
  15/18 (83 %) ≤ 3 dtk**. Dari keputusan wajah ke panel: median ±1,1 dtk (sesuai polling 1,5 dtk).
  Lama sesi keputusan UNO Q (semua 4.403 keputusan "known"): rata-rata 0,51 dtk, median 0,45, p95 1,05,
  maks 2,55 dtk; 87 % memakai keputusan dini (≤ 0,5 dtk).
- **Stabilitas perangkat**: jalan terus terpanjang **28/11 19.56–23.04 (±3 jam 8 mnt)**, bukan ±3,5 jam
  (ada celah metrics 19.28–19.56). Pi: 3,7 fps per kamera (kedua kamera sama karena diproses bergantian),
  suhu rata-rata 71,3 °C, maks 74,3 °C (maks semua sesi 74,9 °C), memori 8,8–10 %, load 3,3.
  UNO Q: 11,0 fps rata-rata (±12 tanpa wajah, ±6–7 saat ada wajah: 36 dari 37 menit ber-FPS < 9 berisi
  keputusan wajah), deteksi 50,5 ms, embedding 87,3 ms, suhu maks 60 °C; dua kali program dimulai ulang
  (±21.30, ±21.42). Grafik: `D:\Projects\cafe_facerec\docs\gambar_skripsi\grafik_stabilitas_perangkat.png`.
- **Rekomendasi offline** (fungsi yang sama dengan `evaluate_recommender.py`, dari ekspor transaksi
  `Akhir_2026-11-30\db\(2)`, katalog 10 menu, K = 3, leave-last-out): 4 pelanggan dievaluasi.
  HitRate@3 CF **0/4**, terlaris **1/4**; "Coba yang baru": novelty 3,88 bit, keragaman kategori 0,83.
  Transaksi terakhir setiap peserta (putaran 5) **memang dipesan dari daftar "Coba yang baru"**, jadi
  CF tidak bisa "menebak"-nya; angka ini hanya membuktikan metode evaluasi berjalan (n = 4, data dirancang).
  Untuk angka resmi jalankan skrip dengan `DATABASE_URL` (hasilnya harus sama bila menu aktif sama).
  Pemeriksaan silang: daftar CF dan "Coba yang baru" yang dihitung dari transaksi sungguhan **sama persis**
  dengan hitungan tangan (`rekomendasi_uji_empat.json`, putaran 5 keempat peserta), jadi skrip evaluasi,
  website, dan hitungan tangan memakai model yang sama.
- **Uji otomatis dijalankan ulang 2/12**: Pi **253 lulus + 1 dilewati**, UNO Q **14**, website **19**.

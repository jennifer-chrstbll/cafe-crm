"""Visual test guide v4: the lab test split into independent MODULES (no rounds with the whole group),
in ONE day with two sessions: Session 1 = the crowd (you as cashier + P1-P4), Session 2 = after P3 and P4 go
home (you + P1, P2).

    python build4.py out.html     -> print with Edge to ../SKENARIO_PENGUJIAN_VISUAL_v4.pdf

The coordinator ("kamu") is the cashier in R and stays unenrolled until R is over (so she never stands at the
cashier point as a named customer). Then she enrols (A5) and joins the crowd and the accuracy test B1 (5 subjects).
Session 2 opens with J3, which deletes her face; from then on she is the stranger (B2, B6c, D5, E9, G6) and the
unnamed second person in the association tests (E). B2 right after J3 also proves the deletion worked.
Expected recommendation lists come from frontend/src/__tests__/fixtures/rekomendasi_uji_empat.json, which the
website's own code is tested against (recommendation_uji.test.ts). Appendix: ../SKENARIO_PENGUJIAN_lampiran_v4.md.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib  # noqa: E402
from lib import C, CSS, band, card, chips, face, flow, md_section, room, top  # noqa: E402

lib.V2 = os.path.join(HERE, "..", "SKENARIO_PENGUJIAN_lampiran_v4.md")
OUT = sys.argv[1]
PI, UQ = "$PI", "$UQ"          # PowerShell variables set once in the preparation page
FIX = json.load(open(os.path.join(HERE, "..", "..", "frontend", "src", "__tests__", "fixtures", "rekomendasi_uji_empat.json"),
                     encoding="utf-8"))["steps"]
S1, S2 = "SESI 1 · ramai", "SESI 2 · kamu + P1, P2"


def cmd(*lines):
    out = []
    for l in lines:
        out.append(f'<span class="c">{l}</span>' if l.startswith("#") else l.replace("<", "&lt;"))
    return '<div class="cmd">' + "\n".join(out) + "</div>"


def after(*items, title="⏭️ Selesai modul ini (centang satu per satu)"):
    rows = "".join(f'<div style="margin:2px 0">☐ {x}</div>' for x in items)
    return f'<div class="after"><div class="h">{title}</div>' + rows + "</div>"


def reset(text):
    return f'<div class="reset">🔄 <b>Pindah ke percobaan berikutnya:</b> {text}</div>'


def tally(rows, n, head="Percobaan", legend="✓ benar · ✗ salah orang · – tidak dikenali / ditunda"):
    th = "".join(f"<th style='text-align:center'>{i}</th>" for i in range(1, n + 1))
    body = "".join(f"<tr><td><b>{r}</b></td>" + "<td style='text-align:center;font-size:14px'>☐</td>" * n +
                   "<td>__ / " + str(n) + "</td></tr>" for r in rows)
    return (f"<table class='rt' style='margin-top:4px'><tr><th>{head}</th>{th}<th>Benar</th></tr>{body}</table>"
            f"<div class='small'>Isi kotak: {legend}. Boleh dikosongkan: semuanya juga terekam (rekaman + log).</div>")


OBS_STOP = "OBS <b>Stop Recording</b>."
OUT_ALL = "Semua peserta keluar lewat <b>pintu</b> ke <b>area tunggu</b> (di luar pandangan semua kamera)."
KAMU = "<b>kamu</b> (tidak terdaftar)"


def module(code, title, color, day, who, need="", dur="", rec=None):
    return (f'<section class="page">{band(code, title, color, day)}'
            + chips(siapa=who, **({"siapkan": need} if need else {}), rekam=f"“{rec or code}”", lama=dur))


def _num(x):
    return f"{x:.2f}".replace(".", ",")


def _rec_cell(st):
    out = []
    for k, (name, score, why) in enumerate(st["rec"], 1):
        if why.startswith("Sering dibeli bersama"):
            out.append(f"{k}. <b>{name}</b> <span class='small'>{_num(score)} · {why}</span>")
        else:
            out.append(f"{k}. <b>{name}</b> <span class='small'>· Terlaris</span>")
    return "<br>".join(out)


def _disc_cell(st):
    lst, maybe = (st["discover"], False) if st["discover"] else (st.get("discover_if_loyal") or [], True)
    if not lst:
        return "—"
    return (("<span class='small'>(bila muncul)</span><br>" if maybe else "") +
            "<br>".join(f"{k}. {name}" + (" <span class='small'>· kategori baru</span>" if "kategori baru" in why else "")
                        for k, (name, _, why) in enumerate(lst, 1)))


GROUP = {"P1": "kopi", "P2": "kopi", "P3": "non-kopi", "P4": "non-kopi"}


def r_table(rounds):
    with_disc = any(r >= 4 for r in rounds)
    head = ("<tr><th>Transaksi</th><th>Peserta</th><th>✅ Panel “Rekomendasi” harus (urutan 1→3)</th>"
            + ("<th>“Coba yang baru”</th>" if with_disc else "") + "<th>Lalu pesan (persis)</th><th>Cocok?</th></tr>")
    rows = ""
    for st in [x for x in FIX if x["round"] in rounds]:
        disc = f"<td>{_disc_cell(st)}</td>" if with_disc else ""
        rows += (f"<tr><td><b>R{st['round']}</b></td><td><b>{st['who']}</b> <span class='small'>{GROUP[st['who']]}</span></td>"
                 f"<td>{_rec_cell(st)}</td>{disc}"
                 f"<td style='font-weight:700'>{' + '.join(m for m, _ in st['order'])}</td><td style='font-size:14px'>☐</td></tr>")
    return f'<table class="rt" style="margin-top:4px">{head}{rows}</table>'


R_STEPS = [("Masuk", "Lewat <b>pintu</b>. Yang berikutnya menunggu di garis tunggu (1,2 m)."),
           ("Titik kasir", "Berdiri di <b>T</b>, hadap kamera wajah ±3 dtk."),
           ("Kasir", "Panel muncul (≤ 3 dtk). Ucapkan sapaan, <b>cocokkan Rekomendasi</b> dengan tabel, pesan <b>persis</b>, <b>bayar</b>."),
           ("Keluar", "Keluar lewat <b>pintu</b> ke area tunggu. Orang berikutnya maju."),
           ("Giliran", "Urutan selalu <b>P1 → P2 → P3 → P4</b>, lalu P1 lagi untuk transaksi berikutnya.")]
R_CHECK = ('<div class="dec" style="display:flex;margin-top:4px">'
           '<div class="q" style="flex:1">❓ Nama muncul di panel ≤ 3 dtk? <span style="color:#b91c1c">Tidak → 🗣️ “gagal kenal Pn”, kasir pilih manual</span></div>'
           '<div class="q" style="flex:1">❓ Rekomendasi = tabel (nama & urutan)? <span style="color:#b91c1c">Tidak → 🗣️ “rekomendasi beda”, foto panel, tetap pesan sesuai tabel</span></div>'
           '<div class="q" style="flex:1">❓ Sapaan berganti (baru → kembali → setia)? <span style="color:#b91c1c">catat bunyinya</span></div></div>')


def build():
    H = []
    # ── cover ───────────────────────────────────────────────────────────────
    H.append('<section class="page"><h1>Skenario Pengujian Sistem · per modul</h1>'
             '<div class="sub">Pengenalan wajah (Arduino UNO Q) · pelacakan orang multi-kamera (Raspberry Pi 5) · CRM · versi 4: tanpa putaran, 1 hari</div>'
             '<div class="tiles">'
             f'<div class="tile" style="background:{C["R"]}"><div class="big">👥 Sesi 1 · ramai</div><b>kamu (kasir) + P1–P4</b>: pendaftaran, <b>rekomendasi</b>, keramaian, <b>akurasi 5 orang</b>, SUS P3–P4 · ±1,5 jam</div>'
             f'<div class="tile" style="background:{C["B"]}"><div class="big">👥 Sesi 2 · sedikit</div>P3 & P4 pulang. <b>kamu + P1, P2</b>: hapus wajahmu (J3), orang asing, kondisi sulit, pelacakan, pindah kamera, asosiasi, kunjungan, website, gangguan, SUS · ±3 jam</div>'
             f'<div class="tile" style="background:{C["C"]}"><div class="big">🕵️ kamu</div>kasir & koordinator. <b>Didaftarkan setelah R</b> (ikut keramaian & akurasi), <b>dihapus di awal Sesi 2</b> (J3): lalu jadi orang asing dan “orang kedua tanpa nama”</div>'
             f'<div class="tile" style="background:{C["E"]}"><div class="big">🎥 otomatis</div>rekaman layar + log perangkat + database</div></div>'
             '<div class="grid g3">'
             '<div class="note"><b>Kenapa modul?</b> Di v3, satu putaran menguji banyak hal sekaligus; satu kegagalan merusak semuanya. '
             'Di v4 tiap fungsi diuji <b>terpisah, berulang, dengan hitungan sendiri</b> (pengujian berbasis skenario). Isi ujinya sama dengan v1–v3.</div>'
             '<div class="note"><b>Kenapa ramai dulu?</b> Hanya <b>rekomendasi (R)</b> dan <b>keramaian</b> yang butuh banyak orang. Selagi berlima, kerjakan semua yang '
             'butuh P3 & P4 (termasuk <b>akurasi semua 5 orang</b> & SUS mereka), baru mereka pulang. Sisanya cukup 2 peserta + kamu.</div>'
             '<div class="note"><b>Skripsi</b>: dasar, rumus, kriteria, referensi di <b>Lampiran</b>. Tulis juga dengan jujur bila sesuatu berhasil saat diuji terpisah '
             'tetapi gagal saat digabung (bahan saran pengembangan).</div></div>'
             '<h3>Arti tanda</h3><div class="grid g4">'
             '<div class="person"><div class="dot" style="background:#2563eb">P</div>Peserta terdaftar (P1, P2 sepanjang hari; P3, P4 hanya Sesi 1)</div>'
             '<div class="person"><div class="dot" style="background:#dc2626">S</div>Orang asing = kamu (Sesi 1 sebelum A5, dan Sesi 2 setelah J3)</div>'
             '<div class="person"><div class="dot" style="background:#f59e0b">A</div>Kasir = kamu (Sesi 2: P1/P2 menekan tombol saat kamu sedang diuji)</div>'
             '<div class="person"><div class="dot" style="background:#7c3aed">▣</div>Kamera wajah (UNO Q)</div>'
             '<div class="ok">✅ yang harus terjadi</div><div class="bad">⚠️ kalau tidak terjadi: lakukan ini</div>'
             '<div class="reset" style="margin:0">🔄 cara pindah ke percobaan berikutnya</div><div class="note" style="margin:0">🗣️ <i>“…”</i> = ucapkan untuk rekaman</div></div>'
             '<div class="warn" style="margin-top:10px"><b>Mode uji (sepanjang hari):</b> Pengaturan → “kembali dalam” = <b>1 menit</b> (normal 30), cadangan = <b>2 menit</b> (normal 15). '
             'Yang diuji adalah <b>logika batasnya</b>, bukan angkanya (Lampiran 9.1). Dikembalikan di Penutup.</div></section>')

    # ── people + equipment ──────────────────────────────────────────────────
    people = [("K", "#f59e0b", "Kamu · kasir & koordinator", "Laptop, OBS, penanda suara, kasir di R. <b>Didaftarkan setelah R</b> (A5) → ikut keramaian & B1. <b>Dihapus di J3</b> (awal Sesi 2) → orang asing. Tidak mengisi SUS."),
              ("P1", "#2563eb", "Peserta · kopi · sepanjang hari", "Atasan warna sama dengan P2 (C8). Berkacamata bila bisa (B5)."),
              ("P2", "#2563eb", "Peserta · kopi · sepanjang hari", "Bawa jaket mencolok (D4)."),
              ("P3", "#2563eb", "Peserta · non-kopi · Sesi 1", "Pulang setelah SUS di Sesi 1."),
              ("P4", "#2563eb", "Peserta · non-kopi · Sesi 1", "Pulang setelah SUS di Sesi 1."),
              ("Px", "#0d9488", "Bila ada orang ke-6", "Ikut keramaian (C5) dan menjadi orang asing tambahan (B2). Tidak wajib.")]
    cards = "".join(f'<div class="person"><div class="dot" style="background:{c}">{k}</div><div><b>{t}</b><br>'
                    f'<span class="small">{d}</span></div></div>' for k, c, t, d in people)
    equip = ["Raspberry Pi 5 + 2 webcam area", "UNO Q + webcam wajah", "Charger 5 V 3 A untuk UNO Q, adaptor Pi, stop kontak",
             "2 tempat kamera ±2–3 m + lakban kuat", "Laptop + charger + mouse", "HP hotspot (dicas, nama tanpa tanda baca) + HP stopwatch",
             "Lakban warna + meteran 3 m", "Aplikasi lux meter (HP Android)", "Lampu tambahan / senter HP",
             "Topi, masker, kacamata hitam, jaket", "Meja kasir, 1 meja + 2 kursi, 1 sekat", "Formulir persetujuan (5), KUESIONER_SUS.pdf (4 × 2 lembar)"]
    H.append(f'<section class="page"><h2>👥 Siapa saja · 🧰 Alat · 🚪 Area tunggu</h2><div class="grid g3">{cards}</div>'
             '<div class="grid g2"><div class="note">Nama di CRM pakai kode: <b>“P1 Andi”</b>. Kelompok kopi/non-kopi hanya untuk kartu pesanan Modul R. '
             '<b>P1 & P2 = yang tinggal sampai sore</b>; P3 & P4 = yang pulang lebih dulu.</div>'
             '<div class="note">🚪 <b>Area tunggu</b> = tempat di luar pandangan <b>semua</b> kamera. Peserta yang tidak sedang diuji selalu menunggu di sini, supaya tidak ikut terhitung.</div></div>'
             '<h3>Alat</h3><table class="check">' + "".join(
                 f"<tr><td>☐</td><td>{e}</td><td>☐</td><td>{equip[i + 6]}</td></tr>" for i, e in enumerate(equip[:6])) +
             "</table></section>")

    # ── lab layout ──────────────────────────────────────────────────────────
    big_room = room(people=[(70, 85, "P"), (60, 115, "P"), (215, 80, "P"), (66, 40, "A")], caption="tampak atas ruang lab", w=300, h=170)
    cashier = top(people=[(0, -0.68, "A"), (0, 0.9, "P1", "#16a34a"), (0.4, 2.3, "P2")], queue=True, staff=True,
                  dist=True, caption="tampak atas meja kasir", h=170)
    H.append('<section class="page"><h2>🗺️ Tata letak dan penempatan kamera</h2><div class="grid g2"><div>' + big_room +
             '</div><div>' + cashier + '</div></div><div class="grid g3">'
             '<div class="note"><b>📷 Kamera wajah (UNO Q)</b><br>• Di sisi <b>kasir</b> pada meja, dekat layar kasir<br>'
             '• Lensa setinggi wajah ±1,3–1,5 m, sedikit menunduk<br>• Pelanggan berdiri <b>±0,8 m</b> dari lensa<br>'
             '• Jangan membelakangi jendela/lampu terang</div>'
             '<div class="note"><b>🎥 Dua kamera area (Pi)</b><br>• Tinggi ±2–3 m, menunduk ±25–40°, badan utuh terlihat di titik kasir & area duduk<br>'
             '• Dari <b>sudut</b> ruangan, memandang menyerong; kamera & kabel dilakban<br>'
             '• Titik kasir sebaiknya di <b>tengah</b> gambar kamera 1, bukan di tepi<br>• <b>Tumpang tindih ±1 m</b> (pita hijau)</div>'
             '<div class="note"><b>Tanda lantai (lakban)</b><br>• Titik kasir <b>K · T · N</b> (±30 cm), ±0,8 m dari kamera wajah<br>'
             '• <b>Garis tunggu</b> 1,2 m di belakangnya<br>• Garis antre <b>0,6 m</b> dan <b>1,0 m</b> (modul E)<br>'
             '• Tanda <b>0,5 · 1,0 · 1,5 · 2,0 m</b> (modul B4a)</div></div>'
             '<div class="small">Dasar penempatan: Lampiran 9.2.</div></section>')

    # ── recording ───────────────────────────────────────────────────────────
    screen = ('<svg viewBox="0 0 420 240" width="100%"><rect x="2" y="2" width="416" height="236" rx="12" fill="#0f172a"/>'
              '<rect x="12" y="12" width="262" height="216" rx="6" fill="#f8fafc"/><text x="143" y="110" font-size="15" text-anchor="middle" font-weight="700">CRM: halaman KASIR</text>'
              '<text x="143" y="130" font-size="10" text-anchor="middle" fill="#475569">(ganti ke halaman KAMERA hanya saat perlu memilih orang)</text>'
              '<rect x="282" y="12" width="126" height="68" rx="6" fill="#1e3a8a"/><text x="345" y="50" font-size="10" fill="#fff" text-anchor="middle">Lokal: Area kasir</text>'
              '<rect x="282" y="86" width="126" height="68" rx="6" fill="#4c1d95"/><text x="345" y="124" font-size="10" fill="#fff" text-anchor="middle">Lokal: Area duduk</text>'
              '<rect x="282" y="160" width="126" height="68" rx="6" fill="#065f46"/><text x="345" y="198" font-size="10" fill="#fff" text-anchor="middle">Lokal: Kamera wajah</text></svg>')
    H.append('<section class="page"><h2>🎥 Merekam bukti</h2><div class="grid g2"><div>' + screen + '<div class="small">'
             'Kolom kanan: <b>CRM → Perangkat → Semua kamera dalam 1 jendela → Salin perintah</b>, tempel di PowerShell. '
             'Buka ulang setelah perangkat dimulai ulang (token baru). Isinya kotak, nama, tata letak, FPS, dan <b>jam perangkat</b>.</div></div><div>'
             + flow([("Awal modul", "OBS <b>Start Recording</b>"), ("Penanda", "🗣️ ucapkan kode + nama + nomor percobaan"),
                     ("Akhir modul", "OBS <b>Stop</b>")], C["X"]) +
             '<div class="ok">✅ Semua tercatat otomatis; tabel hitung di halaman modul hanya membantu.</div><table>'
             '<tr><th>Bukti</th><th>Isi</th></tr>'
             '<tr><td>🎥 Rekaman layar + suara</td><td>kejadian sebenarnya dan penanda</td></tr>'
             '<tr><td>📄 UNO Q <code>decisions.csv</code></td><td>setiap keputusan wajah: siapa, skor, lama sesi</td></tr>'
             '<tr><td>📄 Pi <code>events.csv</code></td><td>asosiasi, ragu, tanya kasir, pindah kamera, kunjungan</td></tr>'
             '<tr><td>📄 <code>metrics.csv</code> (keduanya)</td><td>FPS, suhu, jumlah orang per menit</td></tr>'
             '<tr><td>🗄️ Database (7 file)</td><td>kunjungan, pengenalan, transaksi, pelacakan, okupansi, pendaftaran, ringkasan</td></tr></table>'
             '<div class="note">Ekspor database <b>sekali di akhir hari</b>, bukan per modul: semua baris punya jam, jadi bisa dipisah per modul dari jam rekamannya. '
             '<b>Jangan reset database setelah uji dimulai.</b></div></div></div></section>')

    # ── preparation with commands ───────────────────────────────────────────
    H.append('<section class="page">' + band("Persiapan", "Sebelum peserta datang (±1 jam): arsip, reset, perangkat", C["prep"]) +
             '<h3>1 · Alamat perangkat (setiap membuka PowerShell baru)</h3>'
             '<div class="small">IP terlihat di CRM → Perangkat (tautan tampilan lokal <code>http://IP:8770</code> = Pi, <code>:8771</code> = UNO Q). '
             'Nama <code>raspberrypi.local</code> sering tidak bekerja lewat hotspot HP.</div>' +
             cmd('$PI = "gkikarawaci@IP_PI"      # mis. gkikarawaci@10.125.56.166',
                 '$UQ = "arduino@IP_UNOQ"         # mis. arduino@10.125.56.138') +
             '<div class="grid g2"><div><h3>2 · Perbarui program Pi (bila ada perubahan)</h3>' +
             cmd(f"scp D:\\Projects\\DEPLOY\\RaspberryPi5\\identity\\associator.py D:\\Projects\\DEPLOY\\RaspberryPi5\\identity\\face_binding.py D:\\Projects\\DEPLOY\\RaspberryPi5\\identity\\face_receiver.py {PI}:~/cafe-pi/identity/",
                 f"scp D:\\Projects\\DEPLOY\\RaspberryPi5\\cafe_pi.py D:\\Projects\\DEPLOY\\RaspberryPi5\\config.py D:\\Projects\\DEPLOY\\RaspberryPi5\\livecast.py {PI}:~/cafe-pi/",
                 f"ssh -t {PI} sudo systemctl restart cafe-pi") +
             '<h3>3 · Pengaturan website</h3>• Kafe & kunjungan: jeda <b>15 dtk</b>, maks <b>6 jam</b>; <b>mode uji</b>: kembali dalam <b>1</b>, cadangan <b>2</b><br>'
             '• Menu aktif <b>tepat 10</b>: Americano, Cafe Latte, Cappuccino, Mocha, Matcha Latte, Chocolate, Croissant, Chicken Sandwich, Cheesecake, Tiramisu. '
             'Menu lain (mis. Jasmine Tea) <b>disembunyikan</b>: tabel modul R dihitung dari 10 menu ini<br>'
             '• Tata Letak: titik kasir, <b>kamera wajah</b>, area staf, pintu, area pindah (kedua kamera)<br>'
             '• Perangkat: kamera area 1 & 2 terpilih; Pi & UNO Q <b>Online</b>'
             '<h3>4 · OBS & laptop</h3>D:\\UjiTA\\Rekaman · QSV · 15 fps · mikrofon · Display Capture + Source Record. Sleep Never, tunda Windows Update.</div><div>'
             '<h3>5 · Arsip data lama, lalu reset</h3>'
             '<div class="small">Arsip dulu: pindahkan video lama, salin CSV perangkat, ekspor database (7 kueri) ke D:\\UjiTA\\Arsip_tanggal. Baru setelah itu:</div>' +
             cmd("# Supabase SQL Editor: database/reset_data_uji.sql -> BAGIAN 1, 2, 3 (pelanggan = 1)",
                 f"ssh -t {PI} 'sudo systemctl stop cafe-pi; mkdir -p ~/cafe-pi/data/lama; mv ~/cafe-pi/data/*.csv ~/cafe-pi/data/outbox.db ~/cafe-pi/data/lama/; sudo systemctl start cafe-pi'",
                 "# outbox.db = antrean kunjungan lama; kalau ikut tersisa, Pi mengirim kunjungan pelanggan yang sudah dihapus",
                 f"ssh -t {UQ} 'mkdir -p ~/facerec/data/lama; mv ~/facerec/data/*.csv ~/facerec/data/lama/'",
                 "# lalu CRM -> Perangkat -> Mulai ulang (UNO Q); refresh CRM (F5); buka ulang jendela kamera") +
             '<div class="dec"><div class="q">❓ Pelanggan = 1 (Tamu), wajah terdaftar = 0, Pi & UNO Q Online?</div>'
             '<div class="y">✅ Ya → lanjut</div><div class="no">⚠️ Tidak → ulangi langkah 5</div></div>'
             '<h3>6 · Sebelum mulai</h3>Pi & UNO Q hijau (≤ 2 mnt) → <b>mode uji ON</b> → jendela kamera → ukur lux normal di titik kasir ___ dan area duduk ___ → '
             'OBS rekam 10 dtk & putar ulang → cetak formulir & lembar SUS.'
             '<h3>7 · Koneksi UNO Q</h3>Bila tampilan Kamera wajah patah-patah (FPS tampilan jauh di bawah FPS di CRM): dekatkan HP hotspot ke UNO Q.</div></div></section>')

    # ── emergency card ──────────────────────────────────────────────────────
    sos = [("🔴 Perangkat merah di CRM", "Cek daya & hotspot, tunggu 1 menit. Masih → CRM → Perangkat → Mulai ulang, atau <code>ssh -t $PI sudo systemctl restart cafe-pi</code>."),
           ("⬛ Tampilan lokal hitam", "Tunggu 5 dtk. Masih → buka lagi dari Perangkat (token baru setelah restart)."),
           ("❔ Nama tidak muncul", "Maju ke ±0,8 m, hadap lurus, tunggu 5 dtk. Masih → kasir pilih manual, catat."),
           ("🔀 Nama ke orang salah", "Kamera → ketuk orang itu → <b>Bukan dia</b> → pasang ke yang benar. Catat."),
           ("🙋 Kasir ditanya “siapa?”", "Di luar modul E: ketuk orang yang benar. Itu data, bukan error."),
           ("🎥 OBS berhenti", "Mulai rekam lagi, ucapkan jam & kode modul."),
           ("📶 Internet putus", "Lanjutkan. Perangkat tetap mencatat; data masuk saat internet kembali."),
           ("⚡ Listrik mati", "Hotspot dulu, lalu Pi & UNO Q. Ulangi percobaan yang terpotong."),
           ("⏰ Sesi 1 molor", "Prioritas sebelum P3 & P4 pulang: <b>A → R → B1 P3/P4 → SUS P3/P4 → C5</b>. D3/D6 boleh dilewati. B1 P1/P2/kamu boleh pindah ke Sesi 2, <b>asal sebelum J3</b>.")]
    H.append(f'<section class="page">{band("bila perlu", "Kartu darurat", C["I"])}<div class="grid g3">' +
             "".join(f'<div class="card"><div class="body"><div class="ttl">{a}</div><div>{b}</div></div></div>' for a, b in sos) +
             '</div><div class="note">Setiap masalah: 🗣️ ucapkan jam & kode, tulis satu baris di Catatan masalah (Lampiran), lanjutkan. '
             'Modul yang terganggu diulang dari awal; percobaan yang sudah benar tetap dihitung.</div></section>')

    # ── schedule ────────────────────────────────────────────────────────────
    segs = [("13.00", "13.05", "Buka", C["open"]), ("13.05", "13.20", "A", C["A"]), ("13.20", "13.50", "R", C["R"]),
            ("13.50", "13.55", "A5", C["A"]), ("13.55", "14.07", "Ramai", C["C"]), ("14.07", "14.19", "B1", C["B"]),
            ("14.19", "14.34", "SUS", C["S"]), ("14.34", "14.46", "J3·B2", C["I"]), ("14.46", "15.09", "B", C["B"]),
            ("15.09", "15.21", "C", C["C"]), ("15.21", "15.33", "D", C["D"]), ("15.33", "15.55", "E", C["E"]),
            ("15.55", "16.07", "F", C["D"]), ("16.07", "16.17", "G6·H", C["H"]), ("16.17", "16.29", "I", C["I"]),
            ("16.29", "16.41", "SUS", C["S"]), ("16.41", "16.53", "Tutup", C["end"])]
    mods = [("1", "13.00", "Buka", "Penjelasan & persetujuan", "–", "kamu + P1–P4", "5"),
            ("1", "13.05", "A", "Pendaftaran wajah", "A1–A4, E0", "P1–P4", "15"),
            ("1", "13.20", "R", "Kasir & rekomendasi", "G1–G5", "P1–P4 · kamu kasir", "30"),
            ("1", "13.50", "A5", "Daftarkan wajahmu", "A1", "kamu · P1 di laptop", "5"),
            ("1", "13.55", "Ramai", "Keramaian · pindah kamera berlima", "C5, D3, D6", "P1–P4 + kamu", "12"),
            ("1", "14.07", "B1", "Akurasi wajah <b>5 orang</b>", "B1", "P1–P4 + kamu", "12"),
            ("1", "14.19", "SUS", "Kuesioner P3, P4 → <b>P3 & P4 pulang</b>", "G9", "P3, P4 (P1, P2 pelanggan)", "15"),
            ("2", "14.34", "J3 · B2", "Hapus wajahmu · orang asing", "J3, B2", "kamu, P1", "12"),
            ("2", "14.46", "B", "Kondisi sulit", "B3–B10, B6", "P1, P2, kamu", "23"),
            ("2", "15.09", "C", "Pelacakan", "C1–C4, C6–C8", "P1, P2, kamu", "12"),
            ("2", "15.21", "D", "Pindah kamera", "D1, D2, D4, D5", "P1, P2, kamu", "12"),
            ("2", "15.33", "E", "Asosiasi wajah → badan", "E2–E9, E3d/E4", "P1, P2, kamu", "22"),
            ("2", "15.55", "F", "Kunjungan", "F1–F4", "P1, P2", "12"),
            ("2", "16.07", "G6 · H", "Tamu · kamera di website", "G6, H1–H7", "kamu, P1", "10"),
            ("2", "16.17", "I", "Gangguan & hak akses", "F6, I1–I4, J1", "P1, P2", "12"),
            ("2", "16.29", "SUS", "Kuesioner P1, P2", "G9", "P1, P2", "12"),
            ("2", "16.41", "Tutup", "Mode uji OFF, ekspor, matikan", "–", "kamu", "12"),
            ("–", "lain hari", "BB", "Black-box website", "BB-01–38", "kamu", "60")]
    H.append('<section class="page">' + band("Jadwal", "Satu hari · Sesi 1 ramai, Sesi 2 sedikit", C["open"]) +
             lib.timeline(segs, start=13 * 60, end=17 * 60) +
             '<table class="rt"><tr><th>Sesi</th><th>Jam</th><th>Modul</th><th>Isi</th><th>Kode skenario</th><th>Yang diuji</th><th>Menit</th><th>Selesai</th></tr>' +
             "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td><b>{c}</b></td><td>{d}</td><td>{e}</td><td>{f}</td><td>{g}</td><td style='font-size:14px'>☐</td></tr>"
                     for a, b, c, d, e, f, g in mods) + '</table>'
             '<div class="grid g3"><div class="note"><b>Sesi 1 wajib berurutan</b>: <b>A → R</b> tanpa pesanan lain di antaranya (rekomendasi dihitung dari semua pesanan). '
             '<b>Wajahmu baru didaftarkan setelah R</b> (A5), supaya kamu tidak pernah bernama saat berdiri sebagai kasir.</div>'
             '<div class="note"><b>Sesi 2 dibuka dengan J3 → B2</b> (setelah wajahmu dihapus, kamu orang asing lagi; B2 sekaligus bukti J3). Modul sesudahnya boleh bertukar urutan. '
             'Jam di atas perkiraan; jeda istirahat boleh di antara modul.</div>'
             '<div class="note"><b>Pengganti putaran</b>: rekomendasi → R; akurasi & waktu wajah → B1; nama ikut pindah kamera → D1; '
             'kunjungan masuk/keluar → F1; tamu → G6; bahan SUS → SUS.</div></div></section>')

    # ═══════════════════════════ SESI 1 ═════════════════════════════════════
    H.append(module("Modul A", "Pendaftaran wajah", C["A"], S1, "P1, P2, P3, P4 · kamu = kasir", "formulir persetujuan", "±15 menit", "Modul A") +
             '<div class="note"><b>Pembukaan (5 menit)</b>: jelaskan tujuan, kamera merekam, data hanya untuk skripsi; semua tanda tangan persetujuan; tunjukkan pintu, area tunggu, titik K/T/N, area duduk.</div>'
             '<b>Satu pendaftaran:</b>' +
             flow([("Buat pelanggan", "Kasir: <b>Pelanggan baru</b>, nama “P1 Nama”."), ("Persetujuan", "Centang persetujuan."),
                   ("Daftarkan wajah", "Peserta di <b>T</b>, hadap kamera, sedikit menoleh kiri-kanan.",
                    ("“Wajah tersimpan” ≤ 20 dtk?", "langkah 4", "baca pesan (gelap/jauh/samping), perbaiki, ulangi")),
                   ("Lihat Area kasir", "Nama langsung menempel di badan (E0).", ("Menempel tanpa kasir menekan apa-apa?", "peserta berikutnya", "🗣️ “E0 gagal”, catat"))], C["A"]) +
             '<div class="grid g3">'
             + card("A2", "Tanpa persetujuan (pertama, pada P1)", "P1", "Coba daftarkan P1 <b>tanpa</b> centang persetujuan, lalu centang dan daftarkan.", "Ditolak (tombol tidak aktif).", "Diterima → catat (temuan privasi).",
                    top(people=[(0, 0.9, "P1", "#16a34a")], staff=True), C["A"])
             + card("A3", "Terlalu jauh", "P2", "P2 mulai dari tanda 2,0 m, lalu maju.", "“Terlalu jauh / Mendekat sedikit”, setelah maju berhasil.", "",
                    top(people=[(0, 2.0, "P2")], dist=True, wait=False), C["A"])
             + card("A4", "Dua wajah", "P3 + P4", "P4 berdiri tepat di samping P3 saat P3 mendaftar, lalu mundur. Setelah itu P4 didaftarkan biasa.",
                    "“Beberapa wajah sama dekat”; setelah P4 mundur, berhasil.", "", top(people=[(-0.2, 0.9, "P3"), (0.2, 0.9, "P4")]), C["A"])
             + '</div><div class="note">A1 = semua pendaftaran normal (P1–P4): berhasil ≤ 20 dtk. <b>Selesai A</b>: semua keluar lewat pintu ke area tunggu, '
             'tunggu <b>≥ 70 detik</b> sebelum Modul R (kunjungan baru), OBS Stop.</div></section>')

    intro = ('<div class="note">Yang diuji: strategi panel kasir sesuai riwayat (G2–G4), daftar rekomendasi <b>persis</b> seperti hitungan (Lampiran 9.3), '
             'panel ≤ 3 dtk (G1), sapaan berganti (G5). <b>Hanya kasir</b>, tidak perlu ke area duduk. 4 orang × 5 transaksi = R1…R5. '
             'Dua kelompok selera: <b>P1, P2 kopi</b> · <b>P3, P4 non-kopi</b>. Satu giliran P1→P4 ±4–5 menit, jadi setiap orang sudah > 1 menit di luar saat gilirannya lagi: '
             '<b>tidak perlu menunggu khusus</b>, cukup selalu keluar lewat pintu. Kasir = kamu (di belakang meja, tidak ikut memesan).</div>')
    H.append(module("Modul R", "Kasir & rekomendasi (1/2): R1–R3 terlaris", C["R"], S1, "P1, P2, P3, P4 · kamu = kasir", "menu 10 aktif, mode uji ON", "±18 menit", "Modul R") +
             intro + flow(R_STEPS, C["R"]) + R_CHECK + r_table((1, 2, 3)) +
             '<div class="ok" style="margin-top:4px">✅ R1–R3: <b>“Terlaris 30 hari terakhir”</b> (kurang dari 3 transaksi; menu yang pernah dibeli sendiri tidak ditawarkan). '
             '<span style="color:#475569">Lihat panel ±10 dtk setelah orang sebelumnya membayar. Salah input → perbaiki sebelum bayar; bila sudah terbayar, catat dan hitung ulang '
             '(<code>scripts/simulasi_rekomendasi_uji.py</code>).</span></div></section>')
    H.append(module("Modul R", "Kasir & rekomendasi (2/2): R4 CF · R5 coba yang baru", C["R"], S1, "P1, P2, P3, P4 · kamu = kasir", "", "±12 menit", "Modul R") +
             r_table((4, 5)) +
             '<div class="ok" style="margin-top:4px">✅ <b>R4</b>: keterangan <b>“Berdasarkan pelanggan dengan selera serupa”</b>. Rekomendasi nomor 1 setiap orang datang dari '
             '<b>teman sekelompoknya</b> (P1 ← P2: Tiramisu, P2 ← P1: Croissant, P3 ← P4: Chicken Sandwich, P4 ← P3: Cheesecake); menu “jembatan” (Americano, Chocolate) di urutan lebih rendah. '
             'Pesan rekomendasi <b>nomor 1</b>.<br>'
             '✅ <b>R5</b>: daftar CF <b>berubah</b> mengikuti pesanan R4 + <b>“Coba yang baru”</b> (≥ 5 kunjungan) + <b>sapaan pelanggan setia</b>. Pesan “Coba yang baru” <b>nomor 1</b>.</div>'
             '<div class="note">“Coba yang baru” muncul bila panel menunjukkan ≥ 5 kunjungan (kunjungan Modul A ikut dihitung, jadi bisa sudah tampil di R4: isinya kolom “bila muncul”). '
             'Belum muncul di R5 → 🗣️ “belum setia”, cek jumlah kunjungan di panel, catat. Hitung tangan: Lampiran 9.3. '
             '<b>Selesai R</b>: semua keluar lewat pintu, OBS Stop.</div></section>')

    # crowd module: C5 + D3/D6 (+ D1 for P3/P4)
    H.append(module("Modul Ramai", "A5 · Keramaian · pindah kamera berlima", C["C"], S1, "P1–P4 + kamu (sudah terdaftar)", "formulir persetujuan kamu", "±17 menit", "Modul A5-Ramai") +
             '<div class="note"><b>A5 · Daftarkan wajahmu (±5 mnt, setelah R selesai)</b>: P1 di laptop → <b>Pelanggan baru</b> “K Namamu” → centang persetujuan → '
             'kamu di T, hadap kamera → “Wajah tersimpan” ≤ 20 dtk → nama menempel di badanmu (E0). Mulai sekarang kamu <b>pelanggan bernama</b> sampai J3.</div>'
             '<div class="note">Keramaian: setiap orang <b>dikenali dulu di kasir</b> (T, 3 dtk) supaya bernama. Kelimanya bernama, jadi yang diuji: '
             'jumlah orang benar <b>dan</b> lima nama tidak tertukar.</div><div class="grid g3">'
             + card("C5", "Ramai", "P1–P4 + kamu · 2 × 2 mnt", "Semua berjalan acak di kedua area 2 menit, lalu diam. 🗣️ jumlah orang per kamera. Ulangi sekali dengan semua di area 1.",
                    "Jumlah benar (± 1); kelima nama tidak berpindah ke orang lain (boleh “Nama?” sesaat).", "",
                    room(people=[(40, 95, "P"), (100, 110, "P"), (200, 80, "P"), (240, 115, "P"), (150, 100, "K")]), C["C"])
             + card("D3", "Berlima lewat pita", "P1–P4 + kamu · 2×", "Kelimanya berjalan bersama dari area kasir ke area 2, duduk 20 dtk, kembali bersama.",
                    "Nama kelimanya tidak tertukar setelah berpisah.", "Nama tertukar → 🗣️, catat.",
                    room(people=[(60, 90, "P"), (75, 105, "P"), (90, 90, "P"), (105, 105, "P"), (45, 105, "K")], arrows=[[(110, 98), (200, 90)]]), C["D"])
             + card("D6", "Area 2 sudah berisi", "P3 & P4 duduk di area 2 · P1, P2, kamu datang", "P3 & P4 duduk di area 2. P1 lewat pita, duduk di dekat mereka 20 dtk, kembali. Lalu P2, lalu kamu.",
                    "Nama yang datang tetap benar; nama yang duduk tidak berpindah.", "", room(people=[(70, 95, "P1"), (210, 80, "P3"), (240, 110, "P4")], arrows=[[(85, 95), (195, 90)]]), C["D"])
             + '</div>' + tally(["P3", "P4"], 3, head="D1 (opsional, bila ada waktu): P3 & P4 lewat pita sendirian, 3×",
                                 legend="✓ nama sama di kedua arah · ✗ nama hilang/berganti")
             + after(OUT_ALL, OBS_STOP) + "</section>")

    H.append(module("Modul B1 · SUS (P3, P4)", "Akurasi 5 orang, lalu kuesioner P3 & P4 · sebelum mereka pulang", C["S"], S1, "P1–P4 + kamu",
                    "KUESIONER_SUS.pdf (P3, P4)", "±27 menit", "Modul B1-SUS P3P4") +
             '<h3>B1 · Akurasi pengenalan wajah · 5 orang × 10 percobaan = 50 (±12 menit)</h3>' +
             flow([("Ucapkan", "🗣️ <i>“B1, P3, percobaan 4”</i>"), ("Maju ke T", "hadap kamera ±3 dtk (posisi bergantian K/T/N)"),
                   ("Lihat", "nama di panel Kasir & label di Area kasir"), ("Mundur", "ke garis tunggu ±3 dtk")], C["B"]) +
             reset("<b>back-to-back</b>, bergiliran <b>P3, P4, P1, P2, kamu</b>, P3, … (P3 & P4 di depan supaya mereka selesai duluan bila waktu sempit). "
                   "Tanpa memesan. Yang tidak sedang maju memperhatikan panel.") +
             tally(["P3", "P4", "P1", "P2", "kamu"], 10) +
             '<div class="ok">✅ Benar ≥ 95 %, salah orang 0, panel ≤ 3 dtk. Waktu: dari rekaman (melangkah ke T → panel muncul) dan <code>lama_sesi_s</code> di decisions.csv.</div>'
             '<h3>SUS · P3 & P4 (±15 menit)</h3>' +
             flow([("P3 jadi kasir", "Tugas lembar <b>Kasir</b>; P1 & P2 jadi pelanggan. Lalu P3 isi lembar Kasir."),
                   ("P4 jadi kasir", "Sama, P1 & P2 jadi pelanggan. Lalu P4 isi lembar Kasir."),
                   ("Pemilik", "P3 di laptop, P4 di HP (akun Pemilik): tugas lembar <b>Pemilik</b>, lalu isi lembar Pemilik.")], C["S"]) +
             '<div class="note">Kamu hanya mengamati, tidak mengarahkan; catat di mana mereka bingung. Pesanan di sini setelah R, jadi aman.</div>'
             + after("Lembar SUS P3 & P4 terkumpul.", "<b>P3 & P4 pulang</b> (terima kasih!).", OUT_ALL, OBS_STOP, title="⏭️ Akhir Sesi 1") + "</section>")

    # ═══════════════════════════ SESI 2 ═════════════════════════════════════
    H.append(module("Modul J3 · B2", "Hapus wajahmu · lalu kamu jadi orang asing", C["I"], S2, "kamu · P1 di laptop (akun Pemilik)", "cahaya normal", "±12 menit", "Modul J3-B2") +
             '<h3>J3 · Hak dihapus (UU PDP)</h3>' +
             flow([("Cek dulu", "Kamu di T ±3 dtk.", ("Panel menunjukkan “K Namamu”?", "lanjut", "catat, tetap lanjut")),
                   ("Hapus", "P1: CRM → Pelanggan → “K Namamu” → <b>Hapus</b> → konfirmasi."),
                   ("Cek data", "Nama jadi <b>“Pelanggan dihapus”</b>; kunjunganmu dari Sesi 1 tetap ada; wajah terdaftar berkurang 1."),
                   ("Cek wajah", "Kamu keluar lewat pintu ≥ 70 dtk, kembali ke T.", ("“Belum terdaftar”?", "J3 lulus", "🗣️ “J3 gagal”, catat"))], C["I"]) +
             '<h3>B2 · Orang asing = kamu (20×, langsung setelah J3)</h3>' +
             flow([("Ucapkan", "🗣️ <i>“B2, asing, 7”</i>"), ("Maju ke T", "hadap kamera ±3 dtk (K/T/N bergantian)"),
                   ("Lihat", "P1 memperhatikan panel Kasir & label"), ("Mundur", "ke garis tunggu ±3 dtk, langsung ulangi")], C["B"]) +
             tally(["kamu 1–10", "kamu 11–20"], 10, legend="✓ tidak dikenal (benar) · ✗ diberi nama (salah terima)") +
             '<div class="grid g2"><div class="ok">✅ Selalu <b>tidak dikenal</b>. Karena wajahmu baru dihapus, 20× ini juga bukti bahwa J3 benar-benar menghapus data wajah.</div>'
             '<div class="bad">⚠️ Diberi nama (siapa pun, termasuk namamu yang lama) → 🗣️ “salah terima”, catat (penting).</div></div>'
             + after(OUT_ALL, OBS_STOP) + "</section>")

    H.append(module("Modul B", "Pengenalan wajah dalam kondisi sulit", C["B"], S2, "P1, P2 · kamu",
                    "lux meter, lampu/senter HP, topi, masker, kacamata hitam, HP berisi foto P2", "±23 menit") +
             '<b>Satu percobaan:</b>' + flow([("Ucapkan", "🗣️ <i>“B3a, P1, gelap 40 lux, percobaan 1”</i>"), ("Maju ke T", "hadap kamera ±3 dtk"),
                                             ("Mundur", "ke garis tunggu ±3 dtk"), ("Ulangi", "")], C["B"]) +
             reset("langsung back-to-back, tidak perlu keluar pintu.") +
             '<div class="grid g4">'
             + card("B3a", "Gelap 20–50 lux", "P1, P2 · 2×", "Matikan sebagian lampu. 🗣️ ucapkan lux.", "Dikenali, atau “Terlalu gelap/terang”.", "Nama orang lain → 🗣️ “salah orang”, catat.", face("dark", label="gelap"), C["B"])
             + card("B3b", "Terang", "P1, P2 · 2×", "Lampu/senter HP ke wajah 30–50 cm. 🗣️ ucapkan lux tertinggi yang bisa dicapai.", "Dikenali atau ditolak, tidak salah orang.", "", face("bright", label="terang"), C["B"])
             + card("B3c", "Cahaya belakang", "P1, P2 · 2×", "Membelakangi lampu/jendela.", "Boleh gagal; tidak salah orang.", "", face("back", label="silau"), C["B"])
             + card("B3d", "Cahaya samping", "P1, P2 · 2×", "Satu lampu dari samping.", "Dikenali atau ditolak.", "", face("side", label="samping"), C["B"])
             + card("B4a", "Jarak", "P2 · 1× per tanda", "Tanda 0,5 / 1,0 / 1,5 / 2,0 m.", "Dikenali sampai ±1,6 m.", "", top(people=[(0, 1.5, "P2")], dist=True, wait=False), C["B"])
             + card("B4b", "Sudut kepala", "P1 · 1× per sudut", "Menoleh 15°, 30°, 45°; menunduk lihat HP.", "15° dikenali; 45° “Tampak samping”.", "", face("t45", label="menoleh"), C["B"])
             + card("B5", "Aksesoris", "P1 kacamata (dengan & tanpa), kacamata hitam · P2 topi, masker · 2× masing-masing", "Pakai, lalu percobaan biasa.",
                    "Kacamata & topi umumnya dikenali; masker & kacamata hitam <b>boleh tidak dikenali</b>, tidak salah orang.", "", face("mask", label="masker"), C["B"])
             + card("B8 · B10", "Foto HP · ekspresi", "P1 memegang foto P2 · P2 senyum · 2×", "Tunjukkan foto wajah P2 di HP ke kamera; lalu P2 senyum lebar sambil bicara.", "Foto: <b>mungkin dikenali</b> → keterbatasan. Ekspresi: dikenali.", "", face("phone", label="foto HP"), C["B"])
             + card("B6a", "Berdampingan", "P1 + P2 · 2×", "Berdiri sejajar di T, jarak sama.", "Ditunda: “Beberapa wajah sama dekat”.", "", top(people=[(-0.2, 0.9, "P1"), (0.2, 0.9, "P2")]), C["B"])
             + card("B6b", "Satu di belakang", "P1 di T + P2 di 1,0 m · 2×", "", "Yang depan (P1) dikenali.", "", top(people=[(0, 0.9, "P1"), (0, 1.9, "P2")], queue=True), C["B"])
             + card("B6c", "Terdaftar + asing", "P2 + kamu · 2×", "Berdampingan, lalu kamu di belakang.", "P2 dikenali; kamu tidak pernah diberi nama.", "", top(people=[(-0.2, 0.9, "P2"), (0.2, 0.9, "S")]), C["B"])
             + card("B7 · B9", "Lewat saja · wajah mirip", "P1, P2 · 1× · B9 hanya bila ada pasangan mirip", "Melintas depan kasir tanpa berhenti. B9: yang tidak terdaftar berdiri di T.",
                    "Tidak salah orang.", "", top(people=[(-1.1, 1.2, "P1")], arrows=[[(-0.9, 1.2), (1.2, 1.2)]]), C["B"])
             + '</div>' + after("Kembalikan cahaya normal.", OUT_ALL, OBS_STOP) + "</section>")

    occl = lambda who="P2": top(people=[(0.55, 1.2, who)], obstacle=(0.3, 0.95, 0.15, 0.6), spots=False, wait=False, arrows=[[(-0.8, 1.2), (0.3, 1.2)]])
    H.append(module("Modul C", "Pelacakan orang", C["C"], S2, "P1, P2 · kamu (staf)", "sekat (atau tembok/lemari)", "±12 menit") +
             '<div class="note">Lihat label di tampilan Area kasir & Area duduk: nomor ID orang (mis. “? · GT-0012”). 🗣️ ucapkan kode sebelum mulai. Durasi di balik sekat diukur dari <b>jam perangkat</b> di rekaman. '
             'C5 (ramai) sudah di Sesi 1.</div>' +
             reset("percobaan C boleh langsung berurutan.") +
             '<div class="grid g4">'
             + card("C1", "Satu orang", "P1 · 1 mnt", "Berjalan keliling area kamera 1.", "ID tidak berganti.", "Berganti → 🗣️, catat.",
                    room(people=[(70, 95, "P1")], arrows=[[(80, 95), (120, 80), (95, 75), (50, 85), (62, 100)]]), C["C"])
             + card("C2", "Berpapasan", "P1 + P2 · 3×", "Berlawanan arah, berpapasan dekat.", "ID & nama tidak tertukar (boleh “Nama?” sesaat).", "",
                    room(people=[(30, 95, "P1"), (120, 95, "P2")], arrows=[[(42, 95), (115, 91)], [(108, 100), (35, 104)]]), C["C"])
             + card("C3a", "Tertutup 3 dtk", "P2 · 2×", "Lewat di belakang sekat.", "ID sama.", "", occl(), C["C"])
             + card("C3b", "Tertutup 10 dtk", "P2 · 2×", "Diam di belakang sekat ±10 dtk.", "ID sama, atau ID baru dengan nama dipulihkan.", "", occl(), C["C"])
             + card("C3c", "Tertutup 20 dtk", "P2 · 2×", "Diam ±20 dtk.", "Nama dipulihkan (≤ 30 dtk).", "", occl(), C["C"])
             + card("C6", "Redup / terang", "P1 + P2 · 1 mnt per kondisi", "Ulangi C2 dengan lampu redup, lalu terang.", "Tetap terlacak.", "", face("dark", label="redup"), C["C"])
             + card("C7", "Staf", "kamu · sepanjang modul", "Kamu bekerja di area staf (belakang meja).", "Kamu berlabel <b>Staf</b> (oranye), tidak dihitung pelanggan.", "",
                    top(people=[(0, -0.68, "A")], staff=True, spots=False, wait=False), C["C"])
             + card("C8", "Pakaian sama", "P1 + P2 (atasan sama) · 2×", "Berpapasan dekat.", "Boleh tertukar → keterbatasan.", "", "", C["C"])
             + '</div><div class="note"><b>C4 Duduk lama</b>: P1 duduk di area duduk 10 menit sambil P2 mengerjakan C3 (lalu lanjut ke C6). ✅ Tetap terlacak, kunjungan tidak ditutup.</div>'
             + after(OUT_ALL, OBS_STOP) + "</section>")

    H.append(module("Modul D", "Pindah kamera (nama ikut dari area 1 ke area 2)", C["D"], S2, "P1, P2 · kamu", "jaket P2", "±12 menit") +
             '<div class="note">Pengganti “nama ikut ke kamera 2” di putaran. Setiap peserta <b>dikenali dulu di kasir</b> (T, 3 dtk), lalu berjalan. D3 (berempat) & D6 (area 2 berisi) sudah di Sesi 1.</div>'
             '<div class="grid g2"><div>'
             + card("D1", "Satu orang lewat pita (berulang)", "P1, P2 · 5× per orang, bergantian", "Dari titik kasir → lewat <b>pita</b> → duduk 20 dtk di area 2 → kembali lewat pita ke area 1. 🗣️ <i>“D1, P1, percobaan 2”</i>.",
                    "Nama sama di kedua kamera (pergi <b>dan</b> kembali).", "Nama hilang/berganti → 🗣️ “gagal pindah”, catat.",
                    room(people=[(70, 95, "P1"), (215, 80, "P1")], arrows=[[(85, 95), (200, 82)]]), C["D"]) +
             tally(["P1", "P2"], 5, legend="✓ nama sama di kedua arah · ✗ nama hilang/berganti") +
             '</div><div class="vt">'
             '<div class="row"><span class="when">D2</span><b>Bolak-balik cepat</b> · P1 3× area 1 ↔ area 2 tanpa berhenti. ✅ ID & nama sama.</div>'
             '<div class="row"><span class="when">D3b</span><b>Bertiga dengan orang tanpa nama</b> · P1, P2 (bernama) + kamu berjalan bersama ke area 2 dan kembali. ✅ Nama P1/P2 tidak tertukar dan tidak pindah ke kamu.</div>'
             '<div class="row"><span class="when">D4</span><b>Ganti jaket</b> · P2 pakai jaket di area 2, kembali ke area 1. ✅ Boleh tidak tersambung (keterbatasan).</div>'
             '<div class="row"><span class="when">D5</span><b>Langsung ke area 2</b> · kamu masuk langsung ke area 2 tanpa ke kasir. ✅ Terlacak tanpa nama.</div>'
             '</div></div>' + after(OUT_ALL, OBS_STOP) + "</section>")

    rot = lambda rows: ('<table><tr><th>Percobaan</th><th>Depan (di T, hadap kamera)</th><th>Orang kedua (tanpa nama)</th><th>Setelahnya</th><th>Hasil</th></tr>' +
                        "".join(f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d}</td><td>☐ otomatis ☐ ditanya ☐ salah</td></tr>" for a, b, c, d in rows) + "</table>")
    H.append(module("Modul E", "Asosiasi wajah → badan", C["E"], S2, "P1, P2 · kamu = orang kedua tanpa nama", "", "±22 menit") +
             '<div class="note">Yang dinilai: setelah wajah orang <b>depan</b> dikenali, namanya menempel ke <b>badan yang benar</b> di Area kasir, tanpa kasir menekan apa-apa. '
             '<b>Kamu jadi orang kedua</b>: wajahmu sudah dihapus (J3), jadi badanmu tidak pernah punya nama, dan salah pasang langsung terlihat. Jangan menatap kamera wajah.</div>' +
             reset("orang depan keluar lewat <b>pintu</b> dan menunggu <b>≥ 70 detik</b> (kalau kembali lebih cepat, ia dikenali lagi dari penampilannya, bukan asosiasi baru). "
                   "P1 dan P2 bergantian di depan, jadi waktu tunggu terpakai oleh percobaan yang lain.") +
             '<div class="grid g2"><div>'
             + '<b>E2 · Antre 1 m</b>' + rot([("1", "P1", "kamu di 1,0 m", "P1 keluar"), ("2", "P2", "kamu di 1,0 m", "P2 keluar"), ("3", "P1", "kamu di 1,0 m", "P1 keluar")])
             + '<b>E3a · Antre 0,6 m</b>' + rot([("1", "P2", "kamu di 0,6 m", "P2 keluar"), ("2", "P1", "kamu di 0,6 m", "P1 keluar"), ("3", "P2", "kamu di 0,6 m", "P2 keluar")])
             + '<b>E3b · Berdampingan</b> (±40 cm di samping, di lingkaran) · <b>E3c</b> = posisi ditukar'
             + rot([("1", "P1", "kamu di kanan", "P1 keluar"), ("2", "P2", "kamu di kiri", "P2 keluar"), ("3 (E3c)", "P1", "kamu di kiri", "P1 keluar"), ("4 (E3c)", "P2", "kamu di kanan", "P2 tetap")])
             + '<div class="ok">✅ Nama <b>otomatis</b> ke orang <b>depan</b>; badanmu tetap tanpa nama; tidak ada salah pasang.</div>'
             + '<div class="bad">⚠️ Nama ke badanmu → 🗣️ “salah pasang”. Kasir ditanya → 🗣️ “ditanya” (itu data).</div></div><div><div class="rfig">'
             + top(people=[(0, 0.9, "P1", "#16a34a"), (0, 1.5, "S")], queue=True, caption="E3a: P1 di T, kamu di 0,6 m")
             + '</div><div class="rfig" style="margin-top:6px">'
             + top(people=[(-0.05, 0.88, "P1", "#16a34a"), (0.38, 0.95, "S")], caption="E3b: berdampingan")
             + '</div><div class="note"><b>E8 (kasus lab 23-11)</b>: P1 di T bernama; P2 lewat dekat di depan kamera area 1 lalu keluar dari bawah gambar. '
             '✅ Nama P1 tidak lompat ke P2. Lalu P2 ke T: ✅ wajah P2 mengoreksi nama badan P2 ≤ ±5 dtk.</div></div></div>'
             + '<h3>Lanjutan (berurutan)</h3><div class="grid g3">'
             + card("E9", "Orang asing di kasir", "kamu · 2×", "Kamu di T (P1 memperhatikan panel).", "Tidak ada nama terpasang.", "", "", C["E"])
             + card("E5", "Lepas pasangan salah", "P1 (bernama) + kamu · P2 di laptop", "Halaman <b>Kamera</b>: ketuk badanmu → <b>Pasang pelanggan</b> → pilih P1 → konfirmasi (salah sengaja) → ketuk badanmu → <b>Bukan dia</b>.",
                    "Nama lepas dari badanmu; kunjungan P1 tidak ditutup.", "", "", C["E"])
             + card("E6", "Bukan staf", "P2 · kamu di laptop", "P2 berdiri di area staf ±1 mnt sampai berlabel Staf → Kamera → ketuk P2 → <b>Bukan staf</b>.", "Label staf hilang.", "", "", C["E"])
             + card("E7", "Nama tetap menempel", "P1 (keluar ≥70 dtk dulu)", "P1 dikenali di T → area duduk 1 mnt → kembali.", "Nama sama di kedua kamera.", "", "", C["E"])
             + card("E3d", "Tanpa titik kamera wajah", "P1 + kamu · P2 di laptop", "Tata Letak → hapus <b>Kamera wajah</b> → Simpan. P1 di T, kamu di 0,6 m.", "Kasir <b>ditanya</b> dalam ±5 dtk (pembanding).", "", "", C["E"])
             + card("E4", "Kaitkan manual", "dari E3d · P2 di laptop", "Buka pertanyaan di Kasir/Kamera → ketuk P1.", "Nama menempel, tanda ✓ (manual).", "", "", C["E"])
             + '</div>' + after("Tata Letak → <b>pasang lagi titik Kamera wajah</b> → Simpan.", OUT_ALL, OBS_STOP) + "</section>")

    H.append(module("Modul F", "Kunjungan: masuk, keluar, kembali", C["D"], S2, "P1, P2", "stopwatch HP, mode uji ON", "±12 menit") +
             '<div class="note">Pengganti “kunjungan di putaran”. Setiap percobaan: dikenali di T (3 dtk) supaya kunjungan terbuka. Hasil dibaca di <b>CRM → Kunjungan</b> '
             '(jam masuk/keluar, durasi, alasan) dan dicocokkan dengan jam di rekaman.</div><div class="grid g2"><div>'
             + card("F1", "Masuk → keluar lewat pintu (berulang)", "P1, P2 · 3× per orang, bergantian",
                    "Masuk lewat pintu → dikenali di T → (boleh duduk sebentar) → keluar lewat <b>pintu</b> → area tunggu ≥ 70 dtk. 🗣️ ucapkan saat melewati pintu.",
                    "Kunjungan ditutup <b>EXIT_ZONE</b>; jam keluar di CRM ≈ jam di rekaman (≤ 20 dtk).", "Tidak ditutup / alasan lain → catat.",
                    room(people=[(70, 95, "P1")], arrows=[[(70, 100), (25, 120)]]), C["D"]) +
             tally(["P1", "P2"], 3, legend="✓ EXIT_ZONE & jam cocok · ✗ tidak") +
             '</div><div class="vt">'
             '<div class="row"><span class="when">F2</span><b>Hilang 20 dtk</b> · P2 keluar pandangan kedua kamera <b>bukan</b> lewat pintu, 20 dtk, kembali. ✅ LOST setelah 15 dtk, lalu kunjungan yang sama dibuka lagi.</div>'
             '<div class="row"><span class="when">F3</span><b>Hilang 8 dtk</b> · P1 seperti F2, 8 dtk. ✅ Kunjungan <b>tidak</b> ditutup.</div>'
             '<div class="row"><span class="when">F4a</span><b>Sisi dalam batas</b> · P2 keluar lewat pintu (⏱) → tunggu <b>30 dtk</b> → kembali ke T. ✅ <b>Kunjungan yang sama</b>.</div>'
             '<div class="row"><span class="when">F4b</span><b>Sisi luar batas</b> · P2 keluar lewat pintu (⏱) → tunggu <b>2 menit</b> → kembali ke T. ✅ <b>Kunjungan baru</b>.</div>'
             '</div></div>' + after(OUT_ALL, OBS_STOP) + "</section>")

    H.append(module("Modul G6 · H", "Tamu · kamera di halaman website", C["H"], S2, "G6: kamu (P1 kasir) · H: kamu + P2", "HP stopwatch milidetik", "±10 menit", "Modul G6-H") +
             '<div class="grid g2"><div>'
             + card("G6", "Tamu tanpa nama", "kamu · P1 di halaman Kasir", "Kamu berdiri di T → panel “Belum terdaftar” → P1 melayani sebagai <b>Tamu</b>, pesan 1 menu, bayar.",
                    "Transaksi tercatat tanpa nama (transaksi.csv); tidak ada rekomendasi.", "", top(people=[(0, 0.9, "S")]), C["H"])
             + '<div class="note">Setelah Modul R, jadi tidak mengubah tabel rekomendasi.</div></div><div class="vt">'
             '<div class="row"><span class="when">H1</span>CRM → Kamera → Semua kamera area. ✅ “Langsung · ±12–15 fps”.</div>'
             '<div class="row"><span class="when">H2</span><b>Jeda gambar</b> · HP stopwatch di depan kamera 1, foto layar laptop & HP bersamaan, 3×. ✅ selisih ±0,2–1 dtk.</div>'
             '<div class="row"><span class="when">H3</span>klik “Hemat data”. ✅ ±6 fps. · <b>H6</b> pindah tab 30 dtk, kembali. ✅ gambar muncul lagi.</div>'
             '<div class="row"><span class="when">H4</span><b>Jalur cadangan</b> · perintah di bawah. ✅ “Cadangan” beberapa detik, lalu “Langsung” lagi ±1 mnt.</div>'
             '<div class="row"><span class="when">H5</span>buka halaman Kamera juga di HP. ✅ keduanya lancar. · <b>H7</b> P2 berjalan cepat. ✅ kotak tidak tertinggal jauh.</div></div></div>'
             + cmd("# H4", f"ssh -t {PI} pkill cloudflared")
             + after("Tutup halaman Kamera di website (hemat kuota).", OBS_STOP) + "</section>")

    H.append(module("Modul I", "Gangguan dan hak akses (F6, I1–I4, J1)", C["I"], S2, "kamu (laptop), P1, P2", "HP untuk akun Kasir, mode uji ON", "±12 menit", "Modul I") +
             '<div class="grid g2"><div class="vt">'
             '<div class="row"><span class="when">+0</span><b>F6 Pi mati</b> · perintah ①. <b>Halaman Kasir tetap terbuka.</b></div>'
             '<div class="row"><span class="when">+1</span>P2 dikenali di kasir (tanpa memesan), lalu keluar lewat pintu. ⏳ cadangan uji 2 menit.</div>'
             '<div class="row"><span class="when">+2</span><b>I1 Internet putus</b> · matikan <b>data seluler</b> HP 2 mnt (hotspot tetap ON); P1 dikenali di kasir. ✅ Nama tampil di tampilan lokal; setelah data ON, catatan masuk dengan <b>jam aslinya</b>.</div>'
             '<div class="row"><span class="when">+5</span><b>F6 cek</b> · CRM → Kunjungan: kunjungan P2 <b>ditutup TIMEOUT</b> ±2 mnt setelah tanda terakhir.</div>'
             '<div class="row"><span class="when">+6</span><b>I2</b> · perintah ② (Pi jalan lagi). ✅ Online ≤ 1 mnt.</div>'
             '<div class="row"><span class="when">+7</span><b>I4 Kabel kamera</b> · cabut webcam wajah 10 dtk, colok lagi. ✅ Tersambung sendiri ±5 dtk.</div>'
             '<div class="row"><span class="when">+8</span><b>I3</b> · CRM → Perangkat → Mulai ulang UNO Q. ✅ Online ≤ 1 mnt.</div>'
             '<div class="row"><span class="when">+10</span><b>J1 Hak akses</b> · di HP, P2 login akun Kasir. ✅ Perangkat, Kunjungan, Menu, Tata Letak tidak bisa dibuka.</div></div><div>'
             + cmd("# ① F6: hentikan program Pi", f"ssh -t {PI} sudo systemctl stop cafe-pi",
                   "# ② I2: jalankan lagi", f"ssh -t {PI} sudo systemctl start cafe-pi")
             + '<div class="note">Setelah I2 & I3: <b>buka ulang jendela kamera</b> (token baru) dan cek sumber OBS.</div></div></div>'
             + after(OBS_STOP) + "</section>")

    sus_flow = flow([("P1 jadi kasir", "Tugas lembar <b>Kasir</b>; P2 & kamu jadi pelanggan. Lalu P1 isi lembar Kasir."),
                     ("P2 jadi kasir", "Sama, P1 & kamu jadi pelanggan. Lalu P2 isi lembar Kasir."),
                     ("Pemilik", "P1 di laptop, P2 di HP (akun Pemilik): tugas lembar <b>Pemilik</b>, lalu isi lembar Pemilik."),
                     ("Selesai", "Masukkan jawaban keempat peserta (P1–P4) ke <b>HASIL_SUS.xlsx</b> (skor otomatis).")], C["S"])
    H.append(module("Modul SUS", "Kuesioner P1 & P2 · kasir dan pemilik", C["S"], S2, "P1, P2 (kamu tidak mengisi)", "KUESIONER_SUS.pdf", "±12 menit", "Modul SUS P1P2") +
             sus_flow + '<div class="note">Jangan mengarahkan saat mereka mencoba; catat di mana mereka bingung. Menu uji yang dibuat di tugas pemilik langsung disembunyikan (tugas 2).</div>'
             + after(OBS_STOP) + "</section>")

    H.append('<section class="page">' + band("Penutup", "Kembalikan pengaturan & simpan bukti", C["end"], S2) +
             flow([("⚠️ Pengaturan", "Kafe & kunjungan: <b>kembali dalam = 30</b>, <b>cadangan = 15</b> → Simpan."),
                   ("OBS", "Stop Recording."),
                   ("Database", "Kueri 1–7 <code>export_hasil_uji.sql</code> → Download CSV ke <b>D:\\UjiTA\\HariUji\\db</b>."),
                   ("Log & video", "Perintah di bawah. Salin folder HariUji ke flashdisk/Drive.",
                    ("Ada video, CSV perangkat, 7 CSV database?", "matikan", "ulangi yang kurang"))], C["end"]) +
             cmd("New-Item -ItemType Directory -Force -Path D:\\UjiTA\\HariUji\\pi, D:\\UjiTA\\HariUji\\unoq, D:\\UjiTA\\HariUji\\db, D:\\UjiTA\\HariUji\\video",
                 "Move-Item D:\\UjiTA\\Rekaman\\* D:\\UjiTA\\HariUji\\video\\",
                 f"scp {PI}:~/cafe-pi/data/*.csv D:\\UjiTA\\HariUji\\pi\\", f"scp {UQ}:/home/arduino/facerec/data/*.csv D:\\UjiTA\\HariUji\\unoq\\",
                 f"ssh -t {PI} sudo poweroff", f"ssh -t {UQ} sudo poweroff") +
             '<div class="grid g2"><div class="note"><b>Ada modul gagal?</b> Modul Sesi 2 bisa diulang hari lain dengan 2 orang (tanpa reset). '
             'Modul yang butuh kamu sebagai orang asing tetap bisa diulang (wajahmu sudah dihapus). Modul R gagal di tengah: salah input → hitung ulang tabel dengan <code>scripts/simulasi_rekomendasi_uji.py</code>; gagal total → hari lain: arsip, reset, A → R.</div>'
             '<div class="note"><b>Waktu sisa?</b> Simulasi bebas 10–30 menit tanpa naskah (bahan video sidang, dan menguji semua fungsi <b>bersamaan</b>).</div></div></section>')

    # ── appendix (v4 lampiran) ──────────────────────────────────────────────
    H.append('<section class="page app"><h1>Lampiran · untuk menulis skripsi</h1><div class="sub">Tidak perlu dibuka saat pelaksanaan.</div>'
             + md_section("### 8.1", "## 9.") + "</section>")
    H.append('<section class="page app">' + md_section("## 9.", "### 9.3") + "</section>")
    H.append('<section class="page app">' + md_section("### 9.3", "## 10.") + "</section>")
    H.append('<section class="page app">' + md_section("## 10.", "## 13.") + "</section>")
    H.append('<section class="page app">' + md_section("### 13.2", "### 13.3") + "</section>")
    H.append('<section class="page app">' + md_section("## Referensi", None).replace("<ul>", "<ol>").replace("</ul>", "</ol>") + "</section>")

    doc = (f'<!doctype html><html lang="id"><head><meta charset="utf-8"><title>Skenario Pengujian per Modul</title>'
           f'<style>{CSS}</style></head><body>{"".join(H)}</body></html>')
    open(OUT, "w", encoding="utf-8").write(doc)
    print("ok", OUT)


build()

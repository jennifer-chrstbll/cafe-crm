"""Black-box test sheet: PENGUJIAN_BLACKBOX.md -> printable HTML (Edge prints it to PDF).

    python build_blackbox.py ..\\PENGUJIAN_BLACKBOX.html
    msedge --headless=new --no-pdf-header-footer --print-to-pdf=..\\PENGUJIAN_BLACKBOX.pdf file:///.../PENGUJIAN_BLACKBOX.html

The cases come from the Markdown table, so edit the .md and rebuild; this file only adds the
layout, the tester fields, the preparation notes and the summary table.
"""
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "PENGUJIAN_BLACKBOX.md")

# what each case needs besides a browser (shown as small tags, so cases can be grouped by session)
NEEDS_DEVICE = {"BB-09", "BB-10", "BB-11", "BB-12", "BB-27", "BB-28", "BB-29", "BB-31", "BB-32", "BB-33", "BB-35"}
NEEDS_HISTORY = {"BB-18": "pelanggan dengan ≥ 3 transaksi", "BB-19": "pelanggan dengan ≥ 5 kunjungan",
                 "BB-20": "uji di 2 hari berbeda", "BB-26": "ada kunjungan tercatat"}
KASIR_ACCOUNT = {"BB-04"}
PAGE_OF = {"Login": "Login", "Hak akses": "Login", "Pelanggan": "Pelanggan", "Daftar wajah": "Pelanggan",
           "Hapus data": "Pelanggan", "Kasir": "Kasir", "Rekomendasi": "Kasir", "Sapaan": "Kasir",
           "Menu": "Menu", "Kunjungan": "Kunjungan", "Kamera": "Kamera", "Tata Letak": "Tata Letak",
           "Perangkat": "Perangkat", "Pengaturan": "Pengaturan", "PWA": "Aplikasi & koneksi",
           "Koneksi": "Aplikasi & koneksi"}
COLORS = {"Login": "#475569", "Pelanggan": "#0f766e", "Kasir": "#b45309", "Menu": "#7c3aed",
          "Kunjungan": "#0369a1", "Kamera": "#be123c", "Tata Letak": "#be123c", "Perangkat": "#4d7c0f",
          "Pengaturan": "#4d7c0f", "Aplikasi & koneksi": "#334155"}

CSS = """
@page { size: A4 landscape; margin: 9mm 10mm 11mm 10mm;
  @bottom-right { content: "Halaman " counter(page) " / " counter(pages); font: 9px 'Segoe UI'; color: #6b7280; }
  @bottom-left { content: "Pengujian black-box website Kafe CRM"; font: 9px 'Segoe UI'; color: #9ca3af; } }
* { box-sizing: border-box; }
body { font-family: 'Segoe UI', Calibri, Arial, sans-serif; color: #1f2937; font-size: 11px; margin: 0; }
h1 { font-size: 26px; margin: 0 0 2px; color: #0f766e; }
h2 { font-size: 15px; margin: 12px 0 6px; padding: 5px 10px; border-radius: 8px; color: #fff; break-after: avoid; }
.sub { color: #6b7280; font-size: 12px; margin-bottom: 10px; }
.grid { display: grid; gap: 10px; }
.g2 { grid-template-columns: 1.1fr 1fr; }
.box { border: 1px solid #e2e8f0; border-radius: 10px; padding: 6px 11px; }
.box h3 { margin: 0 0 5px; font-size: 12.5px; color: #0f766e; }
.box ul { margin: 0; padding-left: 16px; } .box li { margin: 2px 0; }
.fields { width: 100%; border-collapse: collapse; }
.fields td { border: none; padding: 3px 4px; font-size: 12px; height: 22px; }
.fields td.l { width: 130px; color: #475569; }
.fields td.v { border-bottom: 1px solid #94a3b8; }
table.cases { border-collapse: collapse; width: 100%; margin: 0 0 6px; }
table.cases th { background: #f1f5f9; color: #334155; text-align: left; padding: 4px 5px; font-size: 10px;
  border-bottom: 2px solid #cbd5e1; }
table.cases td { border-bottom: 1px solid #e5e7eb; padding: 5px 5px; vertical-align: top; font-size: 10.5px; line-height: 1.35; }
table.cases tr { break-inside: avoid; }
td.id { font-weight: 800; white-space: nowrap; width: 46px; }
td.sk { width: 120px; font-weight: 600; }
td.in { width: 190px; }
td.ex { width: 205px; }
td.res { width: auto; min-width: 170px; }
td.st { width: 82px; white-space: nowrap; font-size: 10.5px; }
.res .line { border-bottom: 1px dotted #94a3b8; height: 15px; }
.tag { display: inline-block; font-size: 9px; padding: 0 5px; border-radius: 999px; margin: 2px 3px 0 0; font-weight: 600; }
.t-dev { background: #fee2e2; color: #991b1b; } .t-his { background: #fef3c7; color: #92400e; } .t-acc { background: #e0e7ff; color: #3730a3; }
.bukti { font-size: 9px; color: #6b7280; margin-top: 3px; }
.sum th { background: #0f766e; color: #fff; padding: 4px 8px; text-align: left; font-size: 11px; }
.sum td { border-bottom: 1px solid #e5e7eb; padding: 2px 8px; font-size: 10.5px; }
.sum td.blank { width: 80px; }
.page { break-before: page; }
.small { font-size: 9.5px; color: #6b7280; }
"""


def load_cases():
    rows = []
    for line in open(SRC, encoding="utf-8"):
        m = re.match(r"\|\s*(BB-\d+)\s*\|(.*)", line)
        if m:
            cells = [c.strip() for c in m.group(2).split("|")]
            rows.append({"id": m.group(1), "fitur": cells[0], "skenario": cells[1], "langkah": cells[2],
                         "harapan": cells[3]})
    return rows


def md(s: str) -> str:
    """the little Markdown the table uses: **bold**, *italic*, `code`"""
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", s)


def tags(c):
    t = []
    if c["id"] in KASIR_ACCOUNT:
        t.append('<span class="tag t-acc">akun Kasir</span>')
    if c["id"] in NEEDS_DEVICE:
        t.append('<span class="tag t-dev">perangkat menyala</span>')
    if c["id"] in NEEDS_HISTORY:
        t.append(f'<span class="tag t-his">butuh data: {html.escape(NEEDS_HISTORY[c["id"]])}</span>')
    return "".join(t)


def build(out):
    cases = load_cases()
    groups: dict[str, list] = {}
    for c in cases:
        groups.setdefault(PAGE_OF.get(c["fitur"], c["fitur"]), []).append(c)

    h = [f"<!DOCTYPE html><html lang='id'><head><meta charset='utf-8'><title>Pengujian black-box website</title>"
         f"<style>{CSS}</style></head><body>"]
    # ── cover: method, tester fields, preparation, legend ──
    h.append("<h1>Pengujian Black-Box Website Kafe CRM</h1>")
    h.append(f"<div class='sub'>{len(cases)} kasus uji fungsional · partisi ekuivalen dan nilai batas "
             "(Myers, Sandler &amp; Badgett, 2011, <i>The Art of Software Testing</i>, 3rd ed.)</div>")
    h.append("<div class='grid g2'><div class='box'><h3>Identitas pengujian</h3><table class='fields'>")
    for label in ("Penguji", "Tanggal", "Alamat website", "Perangkat & browser", "Versi (commit)"):
        h.append(f"<tr><td class='l'>{label}</td><td class='v'>&nbsp;</td></tr>")
    h.append("</table></div><div class='box'><h3>Cara mengisi</h3><ul>"
             "<li>Uji dari antarmuka saja, tanpa melihat kode. Ikuti kolom <b>Langkah</b>, lalu bandingkan dengan "
             "<b>Hasil yang diharapkan</b>.</li>"
             "<li>Tulis yang benar-benar terlihat di kolom <b>Hasil aktual</b> (boleh singkat: \"sesuai\"). "
             "Bila berbeda, tulis apa yang muncul.</li>"
             "<li>Centang <b>Lulus</b> bila hasil sama dengan harapan, <b>Gagal</b> bila tidak.</li>"
             "<li>Ambil <b>screenshot</b> tiap kasus, beri nama sesuai ID (mis. <code>BB-07.png</code>) sebagai bukti.</li>"
             "<li>Login memakai akun <b>Pemilik</b> kecuali ada tanda <span class='tag t-acc'>akun Kasir</span>.</li>"
             "</ul></div></div>")
    h.append("<div class='grid g2' style='margin-top:10px'><div class='box'><h3>Tanda pada kasus</h3><ul>"
             "<li><span class='tag t-dev'>perangkat menyala</span> UNO Q dan/atau Raspberry Pi harus online "
             "(kerjakan saat di lab).</li>"
             "<li><span class='tag t-his'>butuh data</span> perlu riwayat transaksi/kunjungan; kerjakan setelah "
             "uji lab, atau pakai pelanggan yang sudah punya riwayat.</li>"
             "<li>Tanpa tanda: cukup laptop + internet, bisa dikerjakan di mana saja.</li></ul></div>"
             "<div class='box'><h3>Persiapan</h3><ul>"
             "<li>Pelanggan uji bernama <b>\"P9 Uji\"</b> (dibuat di BB-05) dan <b>\"Uji Hapus\"</b>; "
             "hapus keduanya setelah selesai.</li>"
             "<li>Foto JPG ±3 MB untuk BB-23.</li>"
             "<li>Menu uji (BB-21) disembunyikan kembali setelah selesai supaya tidak mengubah rekomendasi uji lab.</li>"
             "</ul></div></div>")

    # summary table on the cover
    h.append("<h3 style='margin:12px 0 4px;font-size:12.5px;color:#0f766e'>Ringkasan hasil</h3>"
             "<table class='sum' style='border-collapse:collapse;width:100%'><tr><th>Halaman / fitur</th>"
             "<th>Kasus</th><th>Jumlah kasus</th><th>Lulus</th><th>Gagal</th></tr>")
    for g, cs in groups.items():
        h.append(f"<tr><td><b>{html.escape(g)}</b></td><td>{cs[0]['id']} – {cs[-1]['id']}</td><td>{len(cs)}</td>"
                 "<td class='blank'></td><td class='blank'></td></tr>")
    h.append(f"<tr><td><b>Total</b></td><td></td><td><b>{len(cases)}</b></td><td class='blank'></td>"
             "<td class='blank'></td></tr></table>")
    h.append("<div class='small'>Persentase keberhasilan = lulus ÷ jumlah kasus × 100 %.</div>")

    # ── cases, one section per page of the website ──
    h.append("<div class='page'></div>")
    for g, cs in groups.items():
        h.append(f"<h2 style='background:{COLORS.get(g, '#334155')}'>{html.escape(g)}</h2>")
        h.append("<table class='cases'><tr><th>ID</th><th>Skenario</th><th>Langkah / masukan</th>"
                 "<th>Hasil yang diharapkan</th><th>Hasil aktual</th><th>Status</th></tr>")
        for c in cs:
            sk = md(c["skenario"]) + (f"<div class='small'>{md(c['fitur'])}</div>" if c["fitur"] != g else "")
            h.append(f"<tr><td class='id'>{c['id']}</td><td class='sk'>{sk}{tags(c)}</td>"
                     f"<td class='in'>{md(c['langkah'])}</td><td class='ex'>{md(c['harapan'])}</td>"
                     "<td class='res'><div class='line'></div><div class='line'></div>"
                     f"<div class='bukti'>Bukti: {c['id']}.png</div></td>"
                     "<td class='st'>☐ Lulus<br>☐ Gagal</td></tr>")
        h.append("</table>")
    h.append("</body></html>")
    open(out, "w", encoding="utf-8").write("".join(h))
    print(f"{len(cases)} kasus, {len(groups)} kelompok -> {out}")


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "PENGUJIAN_BLACKBOX.html"))

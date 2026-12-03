"""SUS questionnaire (paper, PDF) and the SUS result workbook (Excel, formulas).

    python build_sus.py html ..\\KUESIONER_SUS.html     -> print with Edge to KUESIONER_SUS.pdf
    python build_sus.py xlsx ..\\HASIL_SUS.xlsx

Two forms, scored separately because the users and tasks differ: Halaman Kasir and Halaman
Pemilik. Items = the 10 SUS statements of SKENARIO_PENGUJIAN_v2.md 13.3 (Brooke 1996; Indonesian
adaptation after Sharfina & Santoso 2016). Score = (sum(odd - 1) + sum(5 - even)) x 2.5.
"""
import html
import os
import sys

ITEMS = [
    "Saya rasa saya akan sering memakai sistem ini",
    "Sistem ini terlalu rumit",
    "Sistem ini mudah dipakai",
    "Saya butuh bantuan orang teknis untuk memakai sistem ini",
    "Fitur-fitur sistem ini menyatu dengan baik",
    "Ada terlalu banyak hal yang tidak konsisten di sistem ini",
    "Kebanyakan orang akan cepat belajar memakai sistem ini",
    "Sistem ini merepotkan untuk dipakai",
    "Saya percaya diri memakai sistem ini",
    "Saya perlu belajar banyak hal sebelum bisa memakai sistem ini",
]
FORMS = {
    "Kasir": {
        "color": "#b45309",
        "intro": "Anda berperan sebagai kasir. Kerjakan tugas di bawah dengan halaman Kasir, lalu isi kuesioner.",
        "tasks": [
            "Pelanggan berdiri di depan kamera wajah: periksa panel pelanggan yang muncul (nama, sapaan, rekomendasi).",
            "Tambahkan 2 menu ke keranjang (salah satunya dari rekomendasi), lalu ubah jumlah salah satu menu.",
            "Selesaikan pembayaran tunai.",
            "Layani pelanggan Tamu (tanpa nama) dan simpan pesanannya sebagai \"bayar nanti\".",
            "Cari menu lewat kotak pencarian, lalu lunasi tagihan \"bayar nanti\" tadi.",
        ],
    },
    "Pemilik": {
        "color": "#0f766e",
        "intro": "Anda berperan sebagai pemilik kafe. Kerjakan tugas di bawah dengan akun Pemilik, lalu isi kuesioner.",
        "tasks": [
            "Tambahkan menu baru (nama, kategori, harga) beserta gambarnya.",
            "Sembunyikan menu yang baru dibuat supaya tidak tampil di Kasir.",
            "Buka halaman Kunjungan: temukan berapa lama kunjungan terakhir seorang pelanggan.",
            "Buka halaman Pelanggan: temukan menu favorit seorang pelanggan.",
            "Buka halaman Perangkat: periksa apakah semua perangkat dan kamera online.",
            "Buka halaman Kamera: lihat semua kamera area dan temukan pelanggan yang sedang terlihat.",
        ],
    },
}


# ── paper form (HTML -> PDF) ──────────────────────────────────────────────────
CSS = """
@page { size: A4 portrait; margin: 12mm 14mm 12mm 14mm; }
* { box-sizing: border-box; }
body { font-family: 'Segoe UI', Calibri, Arial, sans-serif; color: #1f2937; font-size: 11.5px; margin: 0; }
.form { break-after: page; }
.form:last-child { break-after: auto; }
.band { color: #fff; border-radius: 10px; padding: 9px 14px; display: flex; align-items: baseline; gap: 10px; }
.band h1 { font-size: 20px; margin: 0; }
.band span { margin-left: auto; font-size: 11px; opacity: .9; }
.ids { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 14px; margin: 10px 0 6px; }
.ids div { border-bottom: 1px solid #94a3b8; padding: 14px 0 2px; font-size: 11px; color: #475569; }
h2 { font-size: 13px; margin: 12px 0 5px; }
.intro { color: #475569; margin: 2px 0 6px; }
table { border-collapse: collapse; width: 100%; }
.tasks td { border-bottom: 1px solid #e5e7eb; padding: 5px 6px; vertical-align: top; }
.tasks td.n { width: 22px; font-weight: 700; }
.tasks td.c { width: 150px; white-space: nowrap; font-size: 10.5px; color: #334155; }
.sus th { background: #f1f5f9; padding: 5px; font-size: 10.5px; border-bottom: 2px solid #cbd5e1; }
.sus td { border-bottom: 1px solid #e5e7eb; padding: 7px 6px; }
.sus td.n { width: 24px; font-weight: 700; text-align: center; }
.sus td.b { width: 44px; text-align: center; font-size: 17px; color: #475569; }
.scale { display: flex; justify-content: space-between; font-size: 10px; color: #6b7280; margin: 2px 0 0; }
.comment { border: 1px solid #cbd5e1; border-radius: 8px; height: 70px; margin-top: 4px; }
.foot { font-size: 9.5px; color: #9ca3af; margin-top: 8px; }
"""


def build_html(out):
    h = [f"<!DOCTYPE html><html lang='id'><head><meta charset='utf-8'><title>Kuesioner SUS</title>"
         f"<style>{CSS}</style></head><body>"]
    for role, f in FORMS.items():
        h.append(f"<div class='form'><div class='band' style='background:{f['color']}'>"
                 f"<h1>Kuesioner Kegunaan · Halaman {role}</h1><span>System Usability Scale (SUS)</span></div>")
        h.append("<div class='ids'><div>Kode responden:</div><div>Tanggal:</div><div>Pernah jadi kasir/pemilik kafe? Ya / Tidak</div></div>")
        h.append(f"<h2>A. Tugas (dikerjakan dulu)</h2><div class='intro'>{html.escape(f['intro'])} "
                 "Peneliti hanya mengamati; tanya bila benar-benar buntu.</div>")
        h.append("<table class='tasks'>")
        for i, t in enumerate(f["tasks"], 1):
            h.append(f"<tr><td class='n'>{i}</td><td>{html.escape(t)}</td>"
                     "<td class='c'>☐ Selesai sendiri ☐ Dibantu</td></tr>")
        h.append("</table>")
        h.append("<h2>B. Kuesioner</h2><div class='intro'>Beri tanda ✓ pada satu kotak per pernyataan, sesuai pengalaman "
                 "Anda barusan. Jawab cepat, jangan terlalu lama berpikir. Bila ragu, pilih 3.</div>")
        h.append("<table class='sus'><tr><th>No</th><th style='text-align:left'>Pernyataan</th>"
                 + "".join(f"<th>{k}</th>" for k in range(1, 6)) + "</tr>")
        for i, it in enumerate(ITEMS, 1):
            h.append(f"<tr><td class='n'>{i}</td><td>{html.escape(it)}</td>" + "<td class='b'>☐</td>" * 5 + "</tr>")
        h.append("</table><div class='scale'><span>1 = Sangat tidak setuju</span><span>2 = Tidak setuju</span>"
                 "<span>3 = Netral</span><span>4 = Setuju</span><span>5 = Sangat setuju</span></div>")
        h.append("<h2>C. Saran atau kesulitan (boleh kosong)</h2><div class='comment'></div>")
        h.append("<div class='foot'>SUS: Brooke (1996); adaptasi bahasa Indonesia mengikuti Sharfina &amp; Santoso (2016). "
                 "Jawaban hanya untuk penelitian; nama tidak dicatat.</div></div>")
    h.append("</body></html>")
    open(out, "w", encoding="utf-8").write("".join(h))
    print(f"{len(FORMS)} formulir -> {out}")


# ── result workbook (Excel) ───────────────────────────────────────────────────
def build_xlsx(path, rows=20):
    from openpyxl import Workbook
    from openpyxl.formatting.rule import CellIsRule
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    from openpyxl.worksheet.datavalidation import DataValidation

    F, TEAL = "Arial", "0F766E"
    font = lambda **k: Font(name=F, size=k.pop("size", 10), **k)  # noqa: E731
    INPUT = PatternFill("solid", fgColor="FFF9DB")
    GREY = PatternFill("solid", fgColor="E2E8F0")
    thin = Side(style="thin", color="D1D5DB")
    BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
    C = Alignment(horizontal="center", vertical="center", wrap_text=True)
    W = Alignment(wrap_text=True, vertical="top")

    wb = Workbook()
    ws = wb.active
    ws.title = "Petunjuk"
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 3
    ws.column_dimensions["B"].width = 24
    ws.column_dimensions["C"].width = 80
    ws["B2"] = "Hasil Kuesioner SUS · Website Kafe CRM"
    ws["B2"].font = font(size=18, bold=True, color=TEAL)
    ws["B3"] = "System Usability Scale (Brooke, 1996); adaptasi bahasa Indonesia mengikuti Sharfina & Santoso (2016)."
    ws["B3"].font = font(italic=True, color="6B7280")
    info = [
        ("Cara mengisi", "Salin jawaban tiap lembar kertas ke sheet SUS Kasir atau SUS Pemilik: satu baris per "
                         "responden, isi sel kuning (kode, tanggal, P1–P10 dengan angka 1–5, tugas dibantu)."),
        ("Skor", "Kolom Skor SUS dihitung otomatis setelah ke-10 jawaban terisi: "
                 "(Σ(P ganjil − 1) + Σ(5 − P genap)) × 2,5, rentang 0–100 (Brooke, 1996)."),
        ("Pembanding", "Rata-rata SUS dari ±500 studi = 68 (Sauro, 2011). Skor ≥ 68 = di atas rata-rata."),
        ("Penerimaan", "< 50 tidak dapat diterima, 50–70 marginal, ≥ 70 dapat diterima "
                       "(Bangor, Kortum & Miller, 2008)."),
        ("Ringkasan", "Sheet Ringkasan terisi otomatis: jumlah responden, rata-rata, simpangan baku, minimum, "
                      "maksimum, persentase responden ≥ 68, dan rata-rata tiap pernyataan."),
        ("Penting", "Kasir dan Pemilik dinilai terpisah (pengguna dan tugasnya berbeda). Peneliti tidak ikut "
                    "mengisi. Pakai kode responden (P1, A, …), bukan nama."),
    ]
    r = 5
    for k, v in info:
        ws.cell(r, 2, k).font = font(bold=True, color=TEAL)
        ws.cell(r, 2).alignment = W
        ws.cell(r, 3, v).font = font()
        ws.cell(r, 3).alignment = W
        ws.row_dimensions[r].height = 30
        r += 1
    r += 1
    ws.cell(r, 2, "Contoh pengisian (bukan data uji)").font = font(size=12, bold=True, color=TEAL)
    ex = [4, 2, 5, 1, 4, 2, 5, 1, 4, 2]
    ws.cell(r + 1, 2, "Kode / jawaban").font = font(bold=True)
    ws.cell(r + 1, 3, "P1 · " + " ".join(f"P{i}={v}" for i, v in enumerate(ex, 1))).font = font(italic=True, color="475569")
    sc = (sum(v - 1 for v in ex[0::2]) + sum(5 - v for v in ex[1::2])) * 2.5
    ws.cell(r + 2, 2, "Skor SUS").font = font(bold=True)
    ws.cell(r + 2, 3, f"({' + '.join(str(v - 1) for v in ex[0::2])}) + ({' + '.join(str(5 - v) for v in ex[1::2])}) "
                      f"= {sc / 2.5:.0f} × 2,5 = {sc:.1f}").font = font(italic=True, color="475569")
    r += 4
    ws.cell(r, 2, "Pernyataan").font = font(size=12, bold=True, color=TEAL)
    for i, it in enumerate(ITEMS, 1):
        ws.cell(r + i, 2, f"P{i} ({'positif' if i % 2 else 'negatif'})").font = font(bold=True)
        ws.cell(r + i, 3, it).font = font()
    for sh in (ws,):
        sh.page_setup.paperSize, sh.page_setup.orientation = sh.PAPERSIZE_A4, "portrait"
        sh.page_setup.fitToWidth, sh.page_setup.fitToHeight = 1, 0
        sh.sheet_properties.pageSetUpPr.fitToPage = True

    first, last = 3, 3 + rows - 1
    sheets = {}
    for role, f in FORMS.items():
        s = wb.create_sheet(f"SUS {role}")
        sheets[role] = s
        color = f["color"].lstrip("#")
        s["A1"] = f"Jawaban SUS · Halaman {role}"
        s["A1"].font = font(size=13, bold=True, color=color)
        heads = ["No", "Kode responden", "Tanggal"] + [f"P{i}" for i in range(1, 11)] + \
                ["Skor SUS", "≥ 68?", "Penerimaan", "Tugas dibantu", "Catatan / saran"]
        widths = [5, 15, 12] + [6] * 10 + [10, 9, 14, 11, 36]
        for j, (hd, w) in enumerate(zip(heads, widths), 1):
            c = s.cell(2, j, hd)
            c.font, c.alignment, c.border = font(bold=True, color="FFFFFF"), C, BOX
            c.fill = PatternFill("solid", fgColor=color)
            s.column_dimensions[get_column_letter(j)].width = w
        s.row_dimensions[2].height = 30
        for i in range(first, last + 1):
            s.cell(i, 1, i - first + 1)
            q = [f"{get_column_letter(4 + k)}{i}" for k in range(10)]       # D..M
            odd = "+".join(f"({x}-1)" for x in q[0::2])
            even = "+".join(f"(5-{x})" for x in q[1::2])
            s.cell(i, 14, f'=IF(COUNT(D{i}:M{i})<10,"",({odd}+{even})*2.5)')
            s.cell(i, 15, f'=IF(N{i}="","",IF(N{i}>=68,"Ya","Tidak"))')
            s.cell(i, 16, f'=IF(N{i}="","",IF(N{i}<50,"Tidak diterima",IF(N{i}<70,"Marginal","Diterima")))')
            for j in range(1, 19):
                c = s.cell(i, j)
                c.border, c.font = BOX, font()
                c.alignment = C if j < 18 else W
                if j in (2, 3, 17, 18) or 4 <= j <= 13:
                    c.fill = INPUT
            s.cell(i, 3).number_format = "DD-MM-YYYY"
            s.cell(i, 14).number_format = "0.0"
            s.cell(i, 14).font = font(bold=True)
        avg = last + 1
        s.cell(avg, 2, "Rata-rata").font = font(bold=True)
        for j in range(4, 15):
            col = get_column_letter(j)
            s.cell(avg, j, f'=IF(COUNT({col}{first}:{col}{last})=0,"-",AVERAGE({col}{first}:{col}{last}))')
            s.cell(avg, j).number_format = "0.0" if j == 14 else "0.00"
        for j in range(1, 19):
            c = s.cell(avg, j)
            c.fill, c.border = GREY, BOX
            c.font, c.alignment = font(bold=True), C
        dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True,
                            showErrorMessage=True, errorTitle="Jawaban SUS", error="Isi angka 1 sampai 5")
        s.add_data_validation(dv)
        dv.add(f"D{first}:M{last}")
        dv2 = DataValidation(type="whole", operator="between", formula1="0", formula2=str(len(f["tasks"])),
                             allow_blank=True, showErrorMessage=True, errorTitle="Tugas dibantu",
                             error=f"Jumlah tugas yang dibantu: 0 sampai {len(f['tasks'])}")
        s.add_data_validation(dv2)
        dv2.add(f"Q{first}:Q{last}")
        s.cell(avg + 2, 2, f"Tugas dibantu = berapa dari {len(f['tasks'])} tugas di lembar kertas yang dicentang "
                           "\"Dibantu\".").font = font(italic=True, color="6B7280")
        s.conditional_formatting.add(f"N{first}:N{last}", CellIsRule(operator="greaterThanOrEqual", formula=["68"],
                                                                     fill=PatternFill(bgColor="DCFCE7")))
        s.conditional_formatting.add(f"N{first}:N{last}", CellIsRule(operator="lessThan", formula=["68"],
                                                                     fill=PatternFill(bgColor="FEE2E2")))
        s.freeze_panes = "D3"
        s.print_title_rows = "2:2"
        s.page_setup.paperSize, s.page_setup.orientation = s.PAPERSIZE_A4, "landscape"
        s.page_setup.fitToWidth, s.page_setup.fitToHeight = 1, 0
        s.sheet_properties.pageSetUpPr.fitToPage = True

    # ── Ringkasan ──
    rs = wb.create_sheet("Ringkasan")
    rs.sheet_view.showGridLines = False
    rs.column_dimensions["A"].width = 3
    rs.column_dimensions["B"].width = 44
    rs.column_dimensions["C"].width = 16
    rs.column_dimensions["D"].width = 16
    rs["B2"] = "Ringkasan hasil SUS"
    rs["B2"].font = font(size=14, bold=True, color=TEAL)
    rs["B3"] = "Terisi otomatis dari sheet SUS Kasir dan SUS Pemilik."
    rs["B3"].font = font(italic=True, color="6B7280")
    for j, hd in enumerate(["Ukuran", "Halaman Kasir", "Halaman Pemilik"], 2):
        c = rs.cell(5, j, hd)
        c.font, c.fill, c.alignment, c.border = font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor=TEAL), C, BOX
    rng = {role: f"'SUS {role}'!$N${first}:$N${last}" for role in FORMS}
    stats = [
        ("Jumlah responden", lambda r_: f"=COUNT({r_})", "0"),
        ("Rata-rata skor SUS", lambda r_: f'=IF(COUNT({r_})=0,"-",AVERAGE({r_}))', "0.0"),
        ("Simpangan baku", lambda r_: f'=IF(COUNT({r_})<2,"-",STDEV({r_}))', "0.0"),
        ("Skor terendah", lambda r_: f'=IF(COUNT({r_})=0,"-",MIN({r_}))', "0.0"),
        ("Skor tertinggi", lambda r_: f'=IF(COUNT({r_})=0,"-",MAX({r_}))', "0.0"),
        ("Responden dengan skor ≥ 68", lambda r_: f'=IF(COUNT({r_})=0,"-",COUNTIF({r_},">=68")/COUNT({r_}))', "0%"),
    ]
    row = 6
    for label, fn, fmt in stats:
        rs.cell(row, 2, label).font = font(bold=True)
        for j, role in enumerate(FORMS, 3):
            c = rs.cell(row, j, fn(rng[role]))
            c.number_format, c.alignment, c.font = fmt, C, font(bold=(label.startswith("Rata")))
        for j in range(2, 5):
            rs.cell(row, j).border = BOX
        row += 1
    rs.cell(row, 2, "Dibandingkan rata-rata 68 (Sauro, 2011)").font = font(bold=True)
    rs.cell(row + 1, 2, "Penerimaan (Bangor, Kortum & Miller, 2008)").font = font(bold=True)
    for j, role in enumerate(FORMS, 3):
        m = f"{get_column_letter(j)}7"
        rs.cell(row, j, f'=IF({m}="-","-",IF({m}>=68,"Di atas rata-rata","Di bawah rata-rata"))')
        rs.cell(row + 1, j, f'=IF({m}="-","-",IF({m}<50,"Tidak diterima",IF({m}<70,"Marginal","Diterima")))')
        for rr in (row, row + 1):
            rs.cell(rr, j).alignment, rs.cell(rr, j).font = C, font(bold=True)
    for rr in (row, row + 1):
        for j in range(2, 5):
            rs.cell(rr, j).border, rs.cell(rr, j).fill = BOX, GREY
    row += 3
    for j, hd in enumerate(["Rata-rata per pernyataan (1–5)", "Kasir", "Pemilik"], 2):
        c = rs.cell(row, j, hd)
        c.font, c.fill, c.alignment, c.border = font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor=TEAL), C, BOX
    for i, it in enumerate(ITEMS, 1):
        rr = row + i
        rs.cell(rr, 2, f"P{i}. {it}").font = font()
        rs.cell(rr, 2).alignment = W
        col = get_column_letter(3 + i)          # P1 = D
        for j, role in enumerate(FORMS, 3):
            rs.cell(rr, j, f"='SUS {role}'!{col}{avg}").number_format = "0.00"
            rs.cell(rr, j).alignment = C
        for j in range(2, 5):
            rs.cell(rr, j).border = BOX
    rs.cell(row + 11, 2, "P ganjil = pernyataan positif (makin tinggi makin baik); P genap = negatif "
                         "(makin rendah makin baik).").font = font(italic=True, color="6B7280")
    rs.page_setup.paperSize, rs.page_setup.orientation = rs.PAPERSIZE_A4, "portrait"
    rs.page_setup.fitToWidth, rs.page_setup.fitToHeight = 1, 0
    rs.sheet_properties.pageSetUpPr.fitToPage = True

    wb.active = 1
    wb.save(path)
    print(f"{rows} baris responden per halaman -> {path}")


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    kind = sys.argv[1] if len(sys.argv) > 1 else "xlsx"
    if kind == "html":
        build_html(sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, "..", "KUESIONER_SUS.html"))
    else:
        build_xlsx(sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, "..", "HASIL_SUS.xlsx"))

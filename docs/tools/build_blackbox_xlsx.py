"""Black-box test sheet as an Excel workbook (to fill in, and to attach to the thesis).

    python build_blackbox_xlsx.py ..\\PENGUJIAN_BLACKBOX.xlsx

Cases come from ../PENGUJIAN_BLACKBOX.md (same source as the PDF, see build_blackbox.py).
Sheets: Petunjuk (tester data, how to fill in, example), Black-Box (the cases; fill the yellow
columns), Ringkasan (formulas: passed / failed / not yet tested per page, success rate).
"""
import os
import sys

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_blackbox import COLORS, KASIR_ACCOUNT, NEEDS_DEVICE, NEEDS_HISTORY, PAGE_OF, load_cases  # noqa: E402

F = "Arial"
TEAL = "0F766E"
INPUT = PatternFill("solid", fgColor="FFF9DB")       # cells the tester fills in
HEAD = PatternFill("solid", fgColor=TEAL)
ZEBRA = PatternFill("solid", fgColor="F8FAFC")
thin = Side(style="thin", color="D1D5DB")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="top", wrap_text=True)


def font(**k):
    return Font(name=F, size=k.pop("size", 10), **k)


def needs(c):
    out = []
    if c["id"] in KASIR_ACCOUNT:
        out.append("Akun Kasir")
    if c["id"] in NEEDS_DEVICE:
        out.append("Perangkat menyala (lab)")
    if c["id"] in NEEDS_HISTORY:
        out.append("Butuh data: " + NEEDS_HISTORY[c["id"]])
    return "; ".join(out) or "Laptop + internet"


def build(path):
    cases = load_cases()
    wb = Workbook()

    # ── 1. Petunjuk ───────────────────────────────────────────────────────────
    ws = wb.active
    ws.title = "Petunjuk"
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 3
    ws.column_dimensions["B"].width = 26
    ws.column_dimensions["C"].width = 70
    ws["B2"] = "Pengujian Black-Box Website Kafe CRM"
    ws["B2"].font = font(size=18, bold=True, color=TEAL)
    ws["B3"] = (f"{len(cases)} kasus uji fungsional · partisi ekuivalen dan nilai batas "
                "(Myers, Sandler & Badgett, 2011, The Art of Software Testing, 3rd ed.)")
    ws["B3"].font = font(italic=True, color="6B7280")

    ws["B5"] = "Identitas pengujian"
    ws["B5"].font = font(size=12, bold=True, color=TEAL)
    for i, label in enumerate(("Penguji", "Tanggal pengujian", "Alamat website", "Perangkat & browser",
                               "Versi (commit)"), start=6):
        ws.cell(i, 2, label).font = font(bold=True)
        c = ws.cell(i, 3)
        c.fill, c.border, c.font = INPUT, BOX, font()
    ws["C7"].number_format = "DD-MM-YYYY"

    ws["B12"] = "Cara mengisi"
    ws["B12"].font = font(size=12, bold=True, color=TEAL)
    steps = [
        ("1", "Buka sheet Black-Box. Isi hanya sel berwarna kuning: Hasil aktual, Status, Bukti, Catatan."),
        ("2", "Uji dari antarmuka saja, tanpa melihat kode. Ikuti kolom Langkah / masukan, lalu bandingkan "
              "dengan Hasil yang diharapkan."),
        ("3", "Status: pilih Lulus atau Gagal dari daftar (baris berubah hijau / merah). Kosong = belum diuji."),
        ("4", "Ambil screenshot tiap kasus, beri nama sesuai ID (mis. BB-07.png), tulis nama filenya di kolom Bukti."),
        ("5", "Login memakai akun Pemilik, kecuali kolom Kebutuhan menyebut \"Akun Kasir\"."),
        ("6", "Kebutuhan \"Perangkat menyala\" dikerjakan di lab; \"Butuh data\" setelah ada riwayat transaksi / "
              "kunjungan. Filter kolom Kebutuhan untuk mengelompokkan sesi."),
        ("7", "Sheet Ringkasan terisi otomatis (jumlah lulus, gagal, belum diuji, persentase keberhasilan)."),
    ]
    for i, (n, t) in enumerate(steps, start=13):
        ws.cell(i, 2, n).font = font(bold=True, color=TEAL)
        ws.cell(i, 2).alignment = Alignment(horizontal="right", vertical="top")
        ws.cell(i, 3, t).font = font()
        ws.cell(i, 3).alignment = WRAP
        ws.row_dimensions[i].height = 28

    r = 13 + len(steps) + 1
    ws.cell(r, 2, "Contoh pengisian (bukan data uji)").font = font(size=12, bold=True, color=TEAL)
    example = [("ID", "BB-07"), ("Hasil aktual", "Muncul pesan \"Nomor HP sudah dipakai pelanggan lain\", data tidak tersimpan"),
               ("Status", "Lulus"), ("Bukti", "BB-07.png"), ("Catatan", "-")]
    for i, (k, v) in enumerate(example, start=r + 1):
        ws.cell(i, 2, k).font = font(bold=True)
        c = ws.cell(i, 3, v)
        c.font, c.border = font(italic=True, color="475569"), BOX
    r += len(example) + 2
    ws.cell(r, 2, "Persiapan").font = font(size=12, bold=True, color=TEAL)
    prep = ["Pelanggan uji \"P9 Uji\" (dibuat di BB-05) dan \"Uji Hapus\"; hapus keduanya setelah selesai.",
            "Foto JPG ±3 MB untuk BB-23.",
            "Menu uji (BB-21) disembunyikan kembali setelah selesai supaya tidak mengubah rekomendasi uji lab."]
    for i, t in enumerate(prep, start=r + 1):
        ws.cell(i, 2, "•").alignment = Alignment(horizontal="right", vertical="top")
        ws.cell(i, 3, t).font = font()
        ws.cell(i, 3).alignment = WRAP

    # ── 2. Black-Box ──────────────────────────────────────────────────────────
    bb = wb.create_sheet("Black-Box")
    cols = [("ID", 8), ("Halaman", 13), ("Fitur", 13), ("Skenario", 22), ("Langkah / masukan", 34),
            ("Hasil yang diharapkan", 36), ("Kebutuhan", 20), ("Hasil aktual", 40), ("Status", 10),
            ("Bukti", 13), ("Catatan", 24)]
    for j, (name, w) in enumerate(cols, start=1):
        c = bb.cell(1, j, name)
        c.font, c.fill, c.alignment, c.border = font(bold=True, color="FFFFFF"), HEAD, CENTER, BOX
        bb.column_dimensions[get_column_letter(j)].width = w
    bb.row_dimensions[1].height = 22
    for i, cs in enumerate(cases, start=2):
        page = PAGE_OF.get(cs["fitur"], cs["fitur"])
        vals = [cs["id"], page, cs["fitur"], cs["skenario"], cs["langkah"], cs["harapan"], needs(cs),
                None, None, None, None]
        for j, v in enumerate(vals, start=1):
            c = bb.cell(i, j, v)
            c.font, c.border, c.alignment = font(bold=(j == 1)), BOX, (CENTER if j in (1, 9) else WRAP)
            if j >= 8:
                c.fill = INPUT
            elif i % 2:
                c.fill = ZEBRA
        bb.cell(i, 2).font = font(bold=True, color=COLORS.get(page, "334155").lstrip("#"))
        bb.row_dimensions[i].height = 42
    last = len(cases) + 1
    dv = DataValidation(type="list", formula1='"Lulus,Gagal"', allow_blank=True,
                        error="Pilih Lulus atau Gagal", errorTitle="Status", showErrorMessage=True)
    bb.add_data_validation(dv)
    dv.add(f"I2:I{last}")
    # conditional-format fills use bgColor (Excel differential style), not fgColor
    green, red = PatternFill(bgColor="DCFCE7"), PatternFill(bgColor="FEE2E2")
    bb.conditional_formatting.add(f"A2:K{last}", FormulaRule(formula=[f'$I2="Lulus"'], fill=green))
    bb.conditional_formatting.add(f"A2:K{last}", FormulaRule(formula=[f'$I2="Gagal"'], fill=red))
    bb.freeze_panes = "B2"
    bb.auto_filter.ref = f"A1:K{last}"
    bb.print_title_rows = "1:1"
    bb.page_setup.orientation = "landscape"
    bb.page_setup.paperSize = bb.PAPERSIZE_A4
    bb.page_setup.fitToWidth, bb.page_setup.fitToHeight = 1, 0
    bb.sheet_properties.pageSetUpPr.fitToPage = True
    bb.oddFooter.left.text, bb.oddFooter.right.text = "Pengujian black-box website Kafe CRM", "Halaman &P / &N"

    # ── 3. Ringkasan (formulas only) ──────────────────────────────────────────
    rs = wb.create_sheet("Ringkasan")
    rs.sheet_view.showGridLines = False
    rs["B2"] = "Ringkasan hasil pengujian black-box"
    rs["B2"].font = font(size=14, bold=True, color=TEAL)
    rs["B3"] = "Terisi otomatis dari sheet Black-Box (kolom Status)."
    rs["B3"].font = font(italic=True, color="6B7280")
    heads = ["Halaman", "Jumlah kasus", "Lulus", "Gagal", "Belum diuji", "Keberhasilan"]
    widths = [22, 14, 10, 10, 13, 14]
    for j, (h, w) in enumerate(zip(heads, widths), start=2):
        c = rs.cell(5, j, h)
        c.font, c.fill, c.alignment, c.border = font(bold=True, color="FFFFFF"), HEAD, CENTER, BOX
        rs.column_dimensions[get_column_letter(j)].width = w
    rs.column_dimensions["A"].width = 3
    pages = list(dict.fromkeys(PAGE_OF.get(c["fitur"], c["fitur"]) for c in cases))
    rng = f"'Black-Box'!$B$2:$B${last}"
    st = f"'Black-Box'!$I$2:$I${last}"
    for i, p in enumerate(pages, start=6):
        rs.cell(i, 2, p).font = font(bold=True)
        rs.cell(i, 3, f'=COUNTIF({rng},B{i})')
        rs.cell(i, 4, f'=COUNTIFS({rng},B{i},{st},"Lulus")')
        rs.cell(i, 5, f'=COUNTIFS({rng},B{i},{st},"Gagal")')
        rs.cell(i, 6, f"=C{i}-D{i}-E{i}")
        rs.cell(i, 7, f'=IF(D{i}+E{i}=0,"-",D{i}/(D{i}+E{i}))')
        for j in range(2, 8):
            c = rs.cell(i, j)
            c.border = BOX
            if j > 2:
                c.font, c.alignment = font(), Alignment(horizontal="center")
        rs.cell(i, 7).number_format = "0.0%"
    t = 6 + len(pages)
    rs.cell(t, 2, "Total").font = font(bold=True)
    for j, col in zip(range(3, 7), "CDEF"):
        rs.cell(t, j, f"=SUM({col}6:{col}{t - 1})")
    rs.cell(t, 7, f'=IF(D{t}+E{t}=0,"-",D{t}/(D{t}+E{t}))')
    rs.cell(t, 7).number_format = "0.0%"
    for j in range(2, 8):
        c = rs.cell(t, j)
        c.border, c.fill = BOX, PatternFill("solid", fgColor="E2E8F0")
        c.font = font(bold=True)
        if j > 2:
            c.alignment = Alignment(horizontal="center")
    rs.cell(t + 2, 2, "Keberhasilan = Lulus ÷ (Lulus + Gagal), dari kasus yang sudah diuji. "
            "Pengujian dianggap selesai bila Belum diuji = 0.").font = font(italic=True, color="6B7280")
    rs.merge_cells(start_row=t + 2, start_column=2, end_row=t + 2, end_column=7)
    rs.cell(t + 2, 2).alignment = WRAP
    rs.row_dimensions[t + 2].height = 28
    rs.cell(t + 3, 2, "Penguji:").font = font(bold=True)
    rs.cell(t + 3, 3, "=IF(Petunjuk!C6=\"\",\"-\",Petunjuk!C6)").font = font()
    rs.cell(t + 4, 2, "Tanggal:").font = font(bold=True)
    rs.cell(t + 4, 3, "=IF(Petunjuk!C7=\"\",\"-\",Petunjuk!C7)").font = font()
    rs.cell(t + 4, 3).number_format = "DD-MM-YYYY"
    rs.cell(t + 4, 3).alignment = Alignment(horizontal="left")

    for sh in (ws, rs):                     # print each on one page width (A4 portrait)
        sh.page_setup.paperSize = sh.PAPERSIZE_A4
        sh.page_setup.orientation = "portrait"
        sh.page_setup.fitToWidth, sh.page_setup.fitToHeight = 1, 0
        sh.sheet_properties.pageSetUpPr.fitToPage = True
    ws.column_dimensions["B"].width = 22

    wb.active = 1
    wb.save(path)
    print(f"{len(cases)} kasus, {len(pages)} halaman -> {path}")


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                             "..", "PENGUJIAN_BLACKBOX.xlsx"))

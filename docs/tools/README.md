# Pembuat PDF skenario pengujian

`build3.py` menghasilkan HTML (isi + gambar), lalu Microsoft Edge mencetaknya ke PDF.

```
python build3.py out.html
"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless=new --no-pdf-header-footer --print-to-pdf=D:\out.pdf file:///D:/.../out.html
```

- Isi halaman hari uji: `build3.py`; gambar denah/wajah: `figs.py`; gaya & komponen: `lib.py`.
- Lampiran dibaca dari `../SKENARIO_PENGUJIAN_lampiran.md`.

## Lembar pengujian black-box

`build_blackbox.py` membaca tabel di `../PENGUJIAN_BLACKBOX.md` (sumbernya; ubah kasus di sana) lalu
menghasilkan lembar isian: identitas penguji, ringkasan per halaman, kolom hasil aktual, Lulus/Gagal, bukti.

```
python build_blackbox.py out.html
"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless=new --no-pdf-header-footer --print-to-pdf=D:\Projects\cafe-crm\docs\PENGUJIAN_BLACKBOX.pdf file:///D:/.../out.html
```

Versi Excel (sheet Petunjuk, Black-Box, Ringkasan dengan rumus): `python build_blackbox_xlsx.py ..\PENGUJIAN_BLACKBOX.xlsx`.
Buat ulang hanya sebelum mulai mengisi: file baru menimpa isian.

## SUS

`build_sus.py html out.html` (cetak ke `../KUESIONER_SUS.pdf` dengan Edge seperti di atas): lembar kertas Kasir dan Pemilik.
`build_sus.py xlsx ..\HASIL_SUS.xlsx`: tempat memasukkan jawaban, skor otomatis, ringkasan. Buat ulang hanya sebelum mengisi.

## Panduan v4 (per modul, tanpa putaran)

`build4.py out.html` lalu cetak dengan Edge ke `../SKENARIO_PENGUJIAN_VISUAL_v4.pdf`. Lampiran dibaca dari `../SKENARIO_PENGUJIAN_lampiran_v4.md`;
tabel modul R dari `frontend/src/__tests__/fixtures/rekomendasi_uji_dua.json` (diuji terhadap kode website).

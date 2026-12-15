# Paper Dinamika Presesi Gasing — MDPI-style package

Paket ini merupakan hasil penataan ulang paper sumber IEEE Conference menjadi naskah satu kolom dengan struktur dan urutan bagian yang mengikuti PDF `MDPI_Article_Template__1_` yang diberikan.

## Berkas utama

- `main.tex` — naskah LaTeX yang telah disusun ulang.
- `main.pdf` — hasil kompilasi naskah, 13 halaman A4.
- `references.bib` — basis data pustaka untuk pemeliharaan referensi.
- `simulation.py` — simulasi numerik Python; hanya memakai standard library.
- `generate_figures.py` — pembuatan grafik PDF/PNG dari data CSV menggunakan Matplotlib.
- `plot_all.gp`, `plot_precession.gp`, `plot_torque.gp`, `plot_energy.gp` — skrip Gnuplot untuk membaca CSV dan mengekspor grafik PDF.
- `data/` — keluaran CSV dari simulasi Python.
- `figures/` — diagram, grafik, dan file PDF/PNG yang dipakai langsung oleh `main.tex`.
- `requirements.txt` — dependensi Matplotlib untuk membuat ulang grafik Python.

## Perubahan struktur naskah

Susunan IEEE (Pendahuluan, Pekerjaan Terkait, Model Fisis dan Metode, Simulasi dan Hasil, Pembahasan, Kesimpulan) dirapikan menjadi:

1. Pendahuluan
2. Bahan dan Metode
3. Hasil
4. Pembahasan
5. Kesimpulan
6. Author Contributions
7. Funding
8. Institutional Review Board Statement
9. Informed Consent Statement
10. Data Availability Statement
11. Acknowledgments
12. Conflicts of Interest
13. Abbreviations
14. References

Isi teknis, parameter, hasil numerik, persamaan, lima referensi, diagram, serta keterbatasan model dipertahankan. Materi penelitian terkait digabungkan ke Pendahuluan. Bagian pernyataan akhir ditambahkan mengikuti struktur contoh MDPI.

## Menggunakan PDF dan LaTeX

**Overleaf:** pilih `New Project -> Upload Project`, unggah ZIP paket ini, lalu pastikan `main.tex` menjadi Main document. Naskah memakai daftar pustaka `thebibliography` yang tertanam di `main.tex`, sehingga tidak membutuhkan BibTeX untuk kompilasi.

**Kompilasi lokal:** jalankan dua kali dari direktori paket:

```bash
pdflatex main.tex
pdflatex main.tex
```

PDF yang sudah jadi disertakan sebagai `main.pdf`.

## Menjalankan ulang simulasi Python

Python 3.9 atau lebih baru:

```bash
python simulation.py
```

Program menghasilkan atau memperbarui:

- `data/precession_vs_spin.csv`
- `data/torque_vs_tilt.csv`
- `data/energy_vs_time.csv`
- `data/verification.csv`
- `data/parameters.csv`

Untuk menghasilkan ulang grafik Python:

```bash
python -m pip install -r requirements.txt
python generate_figures.py
```

PDF/PNG grafik yang sudah ada di dalam paket telah dihasilkan dari data CSV menggunakan `generate_figures.py`, sehingga naskah dapat langsung dikompilasi tanpa menjalankan ulang simulasi.

## Skrip Gnuplot

Pada komputer yang memiliki Gnuplot terpasang, jalankan dari direktori utama:

```bash
gnuplot plot_all.gp
```

Skrip akan membaca berkas CSV dan mengekspor `precession_vs_spin.pdf`, `torque_vs_tilt.pdf`, dan `energy_vs_time.pdf` ke folder `figures/`.

**Transparansi pembuatan grafik:** executable Gnuplot tidak tersedia di lingkungan saat paket ini disusun dan instalasinya tidak berhasil. Oleh karena itu, PDF/PNG grafik yang saat ini disertakan adalah hasil visualisasi Matplotlib dari data simulasi Python, bukan hasil ekspor Gnuplot. Skrip Gnuplot disertakan dan siap dijalankan, tetapi tidak diklaim telah dieksekusi. Jika penilaian secara eksplisit mensyaratkan bukti bahwa grafik diekspor oleh Gnuplot, skrip tersebut tetap perlu dijalankan pada komputer dengan Gnuplot.

## Ringkasan hasil simulasi

Pada parameter acuan (massa 0,200 kg, radius rotor 0,060 m, jarak pivot ke pusat massa 0,040 m, kecepatan spin 1200 RPM, dan sudut 30 derajat):

- `I3 = 3,60 x 10^-4 kg m^2`
- `I1 = 1,80 x 10^-4 kg m^2`
- laju presesi pendekatan putaran cepat = `1,734789 rad/s`
- torsi gravitasi = `0,039240 N m`
- energi mekanik model = `2,910479 J`
- residual relatif pada `dt = 0,001 s` = `5,01582 x 10^-7`

Semua parameter massa dan geometri adalah asumsi ilustratif, bukan hasil pengukuran fisik. Energi konstan karena spin dan sudut dijaga konstan serta disipasi diabaikan. Residual beda hingga menguji konsistensi numerik, bukan validasi eksperimen.

## Hal yang harus dilengkapi sebelum dikumpulkan

1. Ganti `[NRP]` dan `[alamat email]` di `main.tex`.
2. Periksa kembali nama penulis, afiliasi, dan kontribusi penulis.
3. Pastikan pengungkapan penggunaan AI pada bagian Acknowledgments sesuai dengan kebijakan dosen dan institusi.
4. Jangan menyebut grafik atau hasil sebagai eksperimen fisik. Naskah ini melaporkan simulasi model ideal.

## Catatan kesesuaian template

Berkas template yang diberikan berupa PDF, bukan paket sumber LaTeX MDPI. Karena itu `main.tex` adalah dokumen mandiri berbasis kelas `article` yang mengikuti struktur, susunan end-matter, format satu kolom, penomoran baris, dan tampilan umum pada PDF contoh; berkas ini bukan kompilasi dengan kelas resmi `Definitions/mdpi`. Untuk penggunaan dengan kelas resmi MDPI, unduh paket sumber LaTeX MDPI dari [halaman resmi MDPI](https://www.mdpi.com/authors/latex), lalu pindahkan konten naskah ke `template.tex` pada paket tersebut. Paket resmi menyediakan `template.tex` beserta folder `Definitions` yang berisi class dan berkas pendukung.

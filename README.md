
# Simulasi Dinamika Presesi Gasing

## 1. Deskripsi Proyek

Repository ini berisi naskah ilmiah dan berkas pendukung untuk kajian **pengaruh kecepatan putar dan sudut kemiringan terhadap presesi serta kekekalan energi pada gasing simetris**.

Kajian dilakukan melalui penurunan model analitik dan simulasi numerik. Model digunakan untuk menghitung laju presesi, torsi gravitasi, energi mekanik, serta residual verifikasi numerik berdasarkan hubungan antara torsi dan perubahan momentum sudut.

Python digunakan untuk melakukan perhitungan numerik dan menghasilkan data simulasi dalam format CSV. Gnuplot disediakan untuk memvisualisasikan data CSV menjadi grafik. Berkas PDF dan PNG pada folder `figures/` memuat diagram dan grafik yang mendukung naskah.

## 2. Identitas Penulis

1. **Saskara Athalla Rasendriya**
2. **M. Diaz Altair**

Program Studi Teknologi Rekayasa Instrumentasi  
Institut Teknologi Sepuluh Nopember  
Surabaya, Indonesia

## 3. Struktur Repository

```text
.
├── README.md
├── main.tex
├── main.pdf
├── references.bib
├── simulation.py
├── generate_figures.py
├── requirements.txt
├── data/
│   ├── energy_vs_time.csv
│   ├── parameters.csv
│   ├── precession_vs_spin.csv
│   ├── torque_vs_tilt.csv
│   └── verification.csv
├── figures/
│   ├── energy_vs_time.pdf
│   ├── energy_vs_time.png
│   ├── measurement_chain.pdf
│   ├── measurement_chain.png
│   ├── precession_vs_spin.pdf
│   ├── precession_vs_spin.png
│   ├── top_model.pdf
│   ├── top_model.png
│   ├── torque_vs_tilt.pdf
│   └── torque_vs_tilt.png
├── plot_all.gp
├── plot_energy.gp
├── plot_precession.gp
└── plot_torque.gp
```

## 4. Metode dan Asumsi Model

Gasing dimodelkan sebagai benda tegar simetris dengan rotor berbentuk cakram pejal. Model menggunakan asumsi berikut:

- Titik tumpu gasing dianggap tetap.
- Kecepatan sudut spin dan sudut kemiringan dianggap konstan.
- Gerak yang dianalisis adalah presesi teratur.
- Gesekan dan hambatan udara diabaikan.
- Gerak nutasi tidak dimasukkan ke dalam model.

Parameter massa dan geometri yang digunakan merupakan nilai asumsi untuk simulasi, bukan hasil pengukuran langsung pada gasing fisik. Karena itu, hasil yang disajikan merupakan hasil model numerik ideal dan bukan hasil eksperimen.

## 5. Menjalankan Simulasi Python

Simulasi menggunakan Python 3.9 atau versi yang lebih baru. Perhitungan pada `simulation.py` hanya menggunakan pustaka standar Python.

Jalankan perintah berikut dari direktori utama repository:

```bash
python simulation.py
```

Program akan membuat atau memperbarui berkas CSV berikut pada folder `data/`:

- `precession_vs_spin.csv` — hubungan kecepatan putar dengan laju presesi.
- `torque_vs_tilt.csv` — hubungan sudut kemiringan dengan torsi gravitasi.
- `energy_vs_time.csv` — komponen energi terhadap waktu.
- `verification.csv` — residual verifikasi numerik untuk beberapa ukuran langkah waktu.
- `parameters.csv` — parameter dan status nilai yang digunakan dalam model.

## 6. Visualisasi Menggunakan Gnuplot

Skrip Gnuplot membaca data CSV pada folder `data/` dan menghasilkan grafik dalam format PDF pada folder `figures/`.

Pastikan Gnuplot sudah tersedia pada komputer, kemudian jalankan perintah berikut dari direktori utama repository:

```bash
gnuplot plot_all.gp
```

Skrip utama tersebut memanggil tiga skrip visualisasi:

- `plot_precession.gp` — grafik laju presesi terhadap kecepatan putar.
- `plot_torque.gp` — grafik torsi gravitasi terhadap sudut kemiringan.
- `plot_energy.gp` — grafik komponen energi terhadap waktu.

Setiap grafik juga dapat dibuat secara terpisah dengan menjalankan skrip yang sesuai. Contoh:

```bash
gnuplot plot_precession.gp
gnuplot plot_torque.gp
gnuplot plot_energy.gp
```

## 7. Membuat Ulang Grafik Menggunakan Python

Selain Gnuplot, repository menyediakan `generate_figures.py` untuk membuat grafik PDF dan PNG menggunakan Matplotlib. Pasang dependensi terlebih dahulu:

```bash
python -m pip install -r requirements.txt
```

Kemudian jalankan:

```bash
python generate_figures.py
```

## 8. Ringkasan Hasil Simulasi

Untuk parameter acuan berikut:

| Parameter | Nilai |
|---|---:|
| Massa gasing | 0,200 kg |
| Jari-jari rotor | 0,060 m |
| Jarak pivot ke pusat massa | 0,040 m |
| Kecepatan putar | 1200 RPM |
| Sudut kemiringan | 30° |
| Laju presesi pendekatan | 1,734789 rad/s |
| Torsi gravitasi | 0,039240 N m |
| Energi mekanik total | 2,910479 J |

Hasil simulasi menunjukkan bahwa peningkatan kecepatan putar menurunkan laju presesi pada pendekatan putaran cepat. Peningkatan sudut kemiringan meningkatkan torsi gravitasi sesuai hubungan sinus sudut. Energi mekanik tetap pada model ini karena kecepatan spin dan sudut kemiringan dipertahankan konstan serta efek disipasi diabaikan.

## 9. Kompilasi Naskah LaTeX

Berkas utama naskah adalah `main.tex`, sedangkan hasil kompilasinya tersedia pada `main.pdf`. Untuk mengompilasi naskah secara lokal, gunakan distribusi LaTeX yang telah dilengkapi paket-paket yang diperlukan, lalu jalankan:

```bash
pdflatex main.tex
pdflatex main.tex
```

Folder `figures/` harus tetap berada pada direktori yang sama dengan `main.tex` agar seluruh diagram dan grafik dapat ditemukan saat kompilasi.

## 10. Batasan Penelitian

Penelitian ini menggunakan model ideal dengan titik tumpu tetap, kecepatan spin konstan, sudut kemiringan konstan, serta mengabaikan gesekan, hambatan udara, dan nutasi. Oleh sebab itu, hasil simulasi digunakan untuk menganalisis kecenderungan teoritis dan konsistensi numerik model. Hasil tersebut tidak dimaksudkan sebagai pengganti pengukuran eksperimental pada gasing nyata.

## 11. Tujuan Repository

Repository ini disusun untuk mendokumentasikan naskah, model matematis, kode simulasi, data numerik, dan berkas visualisasi dalam satu tempat agar proses peninjauan dan reproduksi perhitungan dapat dilakukan secara terstruktur.

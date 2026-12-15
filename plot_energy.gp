# Run from the project root: gnuplot plot_energy.gp
set datafile separator comma
set terminal pdfcairo enhanced color font 'Times,10' size 3.35in,2.35in
set output 'figures/energy_vs_time.pdf'
set border linewidth 1
set grid xtics ytics
set key right center
set xlabel 'Waktu, t (s)'
set ylabel 'Energi (J)'
set title 'Energi mekanik terhadap waktu'
plot 'data/energy_vs_time.csv' using 1:2 with lines lw 1.4 title 'Kinetik spin', \
     '' using 1:3 with lines lw 1.4 title 'Kinetik presesi', \
     '' using 1:4 with lines lw 1.4 title 'Potensial', \
     '' using 1:5 with lines lw 1.8 title 'Total mekanik'
set output

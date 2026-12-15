# Run from the project root: gnuplot plot_precession.gp
set datafile separator comma
set terminal pdfcairo enhanced color font 'Times,10' size 3.35in,2.35in
set output 'figures/precession_vs_spin.pdf'
set border linewidth 1
set grid xtics ytics
set key top right
set xlabel 'Kecepatan putar, n (RPM)'
set ylabel 'Laju presesi, {/Symbol W}_p (rad/s)'
set title 'Pengaruh kecepatan putar terhadap presesi'
plot 'data/precession_vs_spin.csv' using 1:3 with linespoints lw 1.6 pt 7 title 'Pendekatan putaran cepat', \
     '' using 1:4 with linespoints lw 1.6 pt 5 title 'Akar lambat analitik'
set output

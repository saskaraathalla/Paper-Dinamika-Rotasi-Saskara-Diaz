# Run from the project root: gnuplot plot_torque.gp
set datafile separator comma
set terminal pdfcairo enhanced color font 'Times,10' size 3.35in,2.35in
set output 'figures/torque_vs_tilt.pdf'
set border linewidth 1
set grid xtics ytics
set xlabel 'Sudut kemiringan, {/Symbol q} (derajat)'
set ylabel 'Torsi gravitasi, {/Symbol t} (N m)'
set title 'Pengaruh sudut kemiringan terhadap torsi'
plot 'data/torque_vs_tilt.csv' using 1:2 with linespoints lw 1.6 pt 7 title 'Torsi gravitasi'
set output

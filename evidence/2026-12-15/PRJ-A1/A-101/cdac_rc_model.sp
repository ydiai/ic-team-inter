* Simplified RC model of C‑DAC post‑layout
VDD vdd 0 DC 0.9
Vin in 0 PULSE(0 0.5 0 1p 1p 5n 10n)
Rtop in node 1k
Cpar node out 0.8p
Rload out 0 50
.tran 0.1n 20n
.meas tran sndr FIND -20*log10(rms(V(out))/V(in))
.end

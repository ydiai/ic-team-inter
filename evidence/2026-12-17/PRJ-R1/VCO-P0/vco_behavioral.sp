* Simple VCO behavioral netlist\nVdd vdd 0 DC 1.0\nIbias vbias vdd DC 5mA\nLtank out vdd 5nH\nCtank out 0 0.5pF\n* Phase noise extraction\n.tran 0 10u 0 1n\n.meas TRAN pn FIND V(out) AT=5u\n.end

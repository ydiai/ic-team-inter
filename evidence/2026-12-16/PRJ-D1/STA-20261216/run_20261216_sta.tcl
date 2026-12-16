# PrimeTime STA batch script
set_corner SS -temp -40 -voltage 0.75
read_verilog /proj/PRJ-D1/digital/rtl/vpu_core.v
read_sdc /proj/PRJ-D1/digital/constraints/vpu_core.sdc
report_timing -delay_type max -max_paths 100 -output /proj/PRJ-D1/digital/sta/logs/run_20261216_sta_SS.log
set_corner TT -temp 25 -voltage 0.75
# ... repeat for TT and FF

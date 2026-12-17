set_analysis_mode -hold
read_verilog top.v
read_sdc top.sdc
update_timing
report_timing -delay_type max -max_paths 10 -sort_by slack -output hold_report.txt

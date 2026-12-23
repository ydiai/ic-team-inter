set_clock_latency -source [get_clocks clk_a] 0.12
set_clock_latency -source [get_clocks clk_b] 0.15
set_clock_groups -asynchronous -group [get_clocks clk_a] -group [get_clocks clk_b]
# added synchronizer constraints for reset_n

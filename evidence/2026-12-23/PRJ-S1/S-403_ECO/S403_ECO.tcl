set_add_delay -from [get_ports clk] -to [get_cells X1] -delay 8ps
place_cell -cell X1 -location {x 12345 y 67890}

import math
current = 5e-3  # A current used in current VCO design
pn_current = -117.85  # dBc/Hz current PN
pn_target = -121.38
improvement_db = pn_target - pn_current  # negative value
# required improvement magnitude
imp_db = abs(improvement_db)
factor = 10**(imp_db/10)
new_current = current * factor
print('improvement_db =', improvement_db)
print('factor =', factor)
print('new_current_A =', new_current)

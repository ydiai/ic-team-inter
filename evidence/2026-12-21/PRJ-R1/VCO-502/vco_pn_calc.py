import math\ncurrent=5e-3\npn_current=-117.85\npn_target=-121.38\nimprovement=pn_target-pn_current\nfactor=10**(abs(improvement)/10)\nnew_current=current*factor\nprint(new_current)

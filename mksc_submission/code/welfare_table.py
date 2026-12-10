import sys; sys.path.insert(0,'.')
from model_and_calibration import eq
import numpy as np
gs=0.38/(np.exp(0.38)-1)
for F in (1e-3,1e-7,1e-11): print(F,["%+.1e"%float(eq(F,0.38,g)[1]) for g in (0.59,0.80,gs,0.95)])

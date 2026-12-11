# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import numpy as np
d = np.load('/home/jupiter/Lvl3Quant/data/processed/orderflow_features/20250714_orderflow.npz'i
print('OF12 keys:', list(d.keys()))
print('first array shapes:', {(k: d[k].shape for k in list(d.keys())[:10]}))

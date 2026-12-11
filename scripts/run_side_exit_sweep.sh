#!/bin/bash
# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
cd /home/nick/Lvl3Quant
export PYTHONUNBUFFERED=1
python3 scripts/side_exit_sweep.py > output/side_exit_sweep/sweep.log 2>&1

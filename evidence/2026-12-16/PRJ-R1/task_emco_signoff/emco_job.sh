#!/bin/bash
# LSF job for post‑layout EM‑co‑simulation
# Corners: SS -40C, TT 27C, HT 125C
# Monte Carlo 1000 runs per corner
module load cadence/2024.2
export EMX_DIR=$HOME/emx_libs
cd $SCRATCH/emco/run_20261216
cadence_emco -design LNA_VCO_PLL -corners SS TT HT \
  -mc 1000 -out logs/

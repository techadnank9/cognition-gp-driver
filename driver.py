"""Entry point: camera road planner with mandatory pit stop (fast fallback)."""

import os

for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_var, "1")

from driver_cv import Drive  # noqa: E402

drive = Drive()

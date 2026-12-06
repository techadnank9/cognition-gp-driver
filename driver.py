"""Default official entry point for the lightweight contestant starter."""

import os

# The judged worker runs in a CPU-capped container: keep numeric libraries single-threaded.
for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_var, "1")

from participants.worker_policy import Driver  # noqa: E402

Drive = Driver
drive = Drive()

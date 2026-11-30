# llama.cpp: CUDA vs CPU baseline on Kaggle T4

Date: 2026-12-01. Upstream commit `779b413a673d8c05b3be7c7108bf5d5e45841f9b`.

## What was run
Kaggle private notebook, 2x Tesla T4 (sm_75), driver 580 / CUDA 13.0.
Script: `kaggle-baseline-run.py` (clone, CUDA build, `test-backend-ops -b CUDA0`).

Build notes for Kaggle (useful to reproduce):
- `-DCMAKE_CUDA_ARCHITECTURES=75` for the T4.
- Kaggle's image has no `libcuda.so` where CMake's `FindCUDAToolkit` looks, so linking
  `CUDA::cuda_driver` fails. `-DGGML_CUDA_NO_VMM=ON` skips that link (VMM is only a memory-pool
  optimisation; results are unchanged).
- `test-backend-ops` has no `-o all`; leave out `-o` to run every op.
- Phone verification is needed, or Kaggle silently runs without GPU and internet.

## Result
**22267 / 22267 tests passed** on CUDA0. Ops CUDA doesn't support are skipped (7371 "not supported").

So the stock test suite finds no CPU/CUDA mismatch on the T4 at this commit. A PR has to come
from something the suite does not cover (new edge-case shapes, or reading the kernels), not from
re-running it. No PR was opened from this run.

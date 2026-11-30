import subprocess, sys
def sh(c):
    print("+", c, flush=True)
    r = subprocess.run(c, shell=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(r.stdout[-20000:], flush=True)
    return r.returncode
sh("nvidia-smi; nvcc --version || ls /usr/local/cuda*/bin/nvcc")
sh("git clone --depth 1 https://github.com/ggml-org/llama.cpp /kaggle/working/llama.cpp && cd /kaggle/working/llama.cpp && git log -1 --format=%H")
sh("cd /kaggle/working/llama.cpp && export PATH=/usr/local/cuda/bin:$PATH && cmake -B build -DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=75 -DLLAMA_CURL=OFF -DCMAKE_BUILD_TYPE=Release -DGGML_CUDA_NO_VMM=ON > /kaggle/working/cmake.log 2>&1; tail -5 /kaggle/working/cmake.log; cmake --build build -j8 --target test-backend-ops > /kaggle/working/build.log 2>&1; echo build=$?; tail -20 /kaggle/working/build.log")
sh("cd /kaggle/working/llama.cpp && timeout 6000 ./build/bin/test-backend-ops -b CUDA0 > /kaggle/working/tbo.log 2>&1; echo rc=$?; grep -E 'FAIL|not supported \\[CUDA' /kaggle/working/tbo.log | grep -v 'not supported' | head -200; tail -15 /kaggle/working/tbo.log")
sh("cd /kaggle/working/llama.cpp && git log -1 --format=%H > /kaggle/working/commit.txt; grep -c OK /kaggle/working/tbo.log; grep FAIL /kaggle/working/tbo.log > /kaggle/working/fails.txt; wc -l /kaggle/working/fails.txt; rm -rf /kaggle/working/llama.cpp")

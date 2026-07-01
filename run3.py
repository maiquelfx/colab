# 1. Remove versões conflitantes (incluindo fastapi/starlette que ficaram "soltos")
!pip uninstall -y numpy cupy-cuda12x fastapi starlette

# 2. Numpy, CuPy, PyGit2 + fastapi/starlette numa combinação que REALMENTE resolve
# (starlette 0.32.x está dentro do range que fastapi 0.108.0 aceita: <0.33, >=0.29)
!pip install "numpy<2.0.0" cupy-cuda12x pygit2==1.15.1 "fastapi==0.108.0" "starlette==0.32.0.post1"

# 3. Baixa e inicia o Fooocus
%cd /content
!git clone https://github.com/lllyasviel/Fooocus.git
%cd /content/Fooocus
!python entry_with_update.py --share --always-high-vram

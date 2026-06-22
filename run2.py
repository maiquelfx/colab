# 1. Remove as versões conflitantes
!pip uninstall -y numpy cupy-cuda12x

# 2. Instala a versão correta do Numpy e reinstala o CuPy para sincronizar com ele
!pip install "numpy<2.0.0" cupy-cuda12x pygit2==1.15.1

# 3. Baixa e inicia o Fooocus
%cd /content
!git clone https://github.com/lllyasviel/Fooocus.git
%cd /content/Fooocus
!python entry_with_update.py --share --always-high-vram

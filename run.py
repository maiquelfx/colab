!pip uninstall -y cupy cupy-cuda11x cupy-cuda12x numpy pymatting rembg

!pip install pygit2==1.15.1
%cd /content
!git clone https://github.com/lllyasviel/Fooocus.git
%cd /content/Fooocus
!python entry_with_update.py --share --always-high-vram

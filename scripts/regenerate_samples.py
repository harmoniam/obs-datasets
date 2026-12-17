from pathlib import Path
import subprocess,sys
root=Path(__file__).resolve().parents[1]
for d in sorted((root/'datasets').iterdir()):
    if (d/'generate.py').is_file():
        subprocess.run([sys.executable,str(d/'generate.py'),'--seed','12345','--out',str(d/'sample')],check=True)
        print('generated',d.name,flush=True)

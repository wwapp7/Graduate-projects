import runpy
import sys
from pathlib import Path

projekt = Path(__file__).resolve().parent.parent / "Advanced Python programming" / "Projekt zaliczeniowy"
sys.path.insert(0, str(projekt))
runpy.run_path(str(projekt / "app.py"), run_name="__main__")

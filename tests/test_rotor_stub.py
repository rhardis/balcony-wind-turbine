from pathlib import Path
import subprocess
import sys


def test_hub_exports_stl():
    result = subprocess.run([sys.executable, "cad/src/rotor_stub.py"], check=True)
    assert result.returncode == 0
    stl = Path("cad/exports/hub_stub.stl")
    assert stl.exists() and stl.stat().st_size > 100

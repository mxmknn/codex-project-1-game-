import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_module_entrypoint_help_exact() -> None:
    env = dict(os.environ, PYTHONPATH=str(ROOT / "src"))
    run = subprocess.run([sys.executable, "-m", "operation_skyshield", "--help"], env=env, capture_output=True, check=False)
    expected = (ROOT / "src/operation_skyshield/resources/fixtures/cli/help.txt").read_bytes()
    assert run.returncode == 0 and run.stdout == expected and run.stderr == b""

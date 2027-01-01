import subprocess
import sys


def test_importing_says_to_use_cocat_rs():
    result = subprocess.run(
        [sys.executable, "-c", "import cocat"],
        capture_output=True,
        check=True,
        text=True,
    )
    assert "Use cocat-rs instead" in result.stderr

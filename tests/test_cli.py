import json
import subprocess
import sys


def run_loglab(*args):
    return subprocess.run(
        [sys.executable, "app", *args],
        check=False,
        capture_output=True,
        text=True,
        timeout=15
    )
    
def test_sample_log():
    result = run_loglab("sample.log")

    assert result.returncode == 0
    assert json.loads(result.stdout) == {
        "requests": 5,
        "2xx": 2,
        "3xx": 1,
        "4xx": 1,
        "5xx": 1,
        "invalid": 1
    }


def test_empty_file(tmp_path):
    file = tmp_path / "empty.log"
    file.write_text("")

    result = run_loglab(str(file))

    assert result.returncode == 0
    assert json.loads(result.stdout) == {}


def test_missing_file(tmp_path):
    file = tmp_path / "missing.log"

    result = run_loglab(str(file))

    assert result.returncode == 2


def test_missing_argument():
    result = run_loglab()

    assert result.returncode == 2
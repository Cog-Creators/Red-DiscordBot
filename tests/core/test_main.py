import json
import os
import subprocess
import sys
from pathlib import Path

from redbot.core.bot import ExitCodes


def test_storage_initialization_failure_exits_with_configuration_error(tmp_path):
    env = {**os.environ, "HOME": str(tmp_path), "XDG_CONFIG_HOME": str(tmp_path / "config")}
    config_file = Path(
        subprocess.run(
            [
                sys.executable,
                "-c",
                "from redbot.core import data_manager as d; print(d.config_file)",
            ],
            env=env,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    )
    config_file.parent.mkdir(parents=True)
    config_file.write_text(
        json.dumps(
            {
                "test_instance": {
                    "DATA_PATH": str(tmp_path / "data"),
                    "COG_PATH_APPEND": "cogs",
                    "CORE_PATH_APPEND": "core",
                    "STORAGE_TYPE": "Postgres",
                    # nothing listens on port 1, so connecting fails right away
                    "STORAGE_DETAILS": {"host": "127.0.0.1", "port": 1},
                }
            }
        ),
        encoding="utf-8",
    )

    result = subprocess.run(
        [sys.executable, "-m", "redbot", "test_instance", "--no-prompt"],
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )

    assert result.returncode == ExitCodes.CONFIGURATION_ERROR, result.stderr
    assert "Traceback" not in result.stderr
    assert "Postgres" in result.stderr

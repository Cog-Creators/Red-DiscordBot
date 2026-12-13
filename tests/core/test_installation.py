import os
import subprocess
import secrets
import sys

import pytest


async def test_can_init_bot(red):
    assert red is not None


def test_dry_run(tmp_path):
    env = os.environ.copy()
    env["RED_DATA_MANAGER_CONFIG_DIR"] = str(tmp_path / "config")
    env["RED_TOKEN"] = secrets.token_hex(30)
    data_path = tmp_path / "data"
    instance_name = "example"
    subprocess.check_call(
        (
            sys.executable,
            "-m",
            "redbot.setup",
            "--no-prompt",
            "--instance-name",
            instance_name,
            "--data-path",
            data_path,
            "--backend",
            os.getenv("RED_STORAGE_TYPE") or "json",
            "--use-defaults-for-missing-backend-options",
        ),
        env=env,
    )
    subprocess.check_call(
        (sys.executable, "-m", "redbot", "--dry-run", instance_name, "--prefix", "!"),
        env=env,
    )

"""What a writer gets beside its row: a scratch folder, the encoder path and a way to run a tool."""

import importlib
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType

# ~keep A fixed time for every time stamp that a writer can be told to use, so that two runs write the same bytes.
FIXED_TIME = (2026, 1, 1, 0, 0, 0)
FIXED_ISO = "2026-01-01T00:00:00Z"
# ~keep Templates and libraries put a person or the login in the author fields, so each writer sets this value.
AUTHOR = "sample generator"


@dataclass(frozen=True)
class Context:
    """The scratch folder of one row and the path of the libheif encoder."""

    work: Path
    heif_enc: str

    def run(self, *command: str, **extra: str) -> str:
        """Run a tool in the scratch folder, return its standard output and fail when it fails."""
        env = dict(os.environ, **extra)
        done = subprocess.run(command, capture_output=True, text=True, check=False, cwd=self.work, env=env, timeout=300)
        if done.returncode != 0:
            raise RuntimeError(f"{command[0]} exited {done.returncode}: {done.stderr[-400:]}")
        return done.stdout


def load(name: str) -> ModuleType:
    """Import a third-party package only when a row needs it, so that `--help` needs none."""
    return importlib.import_module(name)


def version(distribution: str) -> str:
    return f"{distribution} {load('importlib.metadata').version(distribution)}"


def tool_version(*command: str) -> str:
    done = subprocess.run(command, capture_output=True, text=True, check=False, timeout=120)
    lines = (done.stdout or done.stderr).strip().splitlines()
    return lines[0].strip() if lines else command[0]

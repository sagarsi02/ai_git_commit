from __future__ import annotations

import subprocess


class DiffReadError(RuntimeError):
    """Raised when staged diff cannot be read from git."""


def get_staged_diff() -> str:
    """Return staged git diff text, or an empty string if nothing is staged."""
    try:
        result = subprocess.run(
            ["git", "diff", "--staged"],
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except OSError as exc:
        raise DiffReadError(f"Failed to execute git: {exc}") from exc

    if result.returncode != 0:
        error_text = result.stderr.decode("utf-8", errors="replace").strip()
        if not error_text:
            error_text = "Unknown git error while reading staged diff."
        raise DiffReadError(error_text)

    diff_text = result.stdout.decode("utf-8", errors="replace")
    return diff_text.strip()


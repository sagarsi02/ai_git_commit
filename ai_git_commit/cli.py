from __future__ import annotations

from ai_git_commit.git import DiffReadError, get_staged_diff


def main() -> int:
    """Phase 2: Read staged git diff."""
    try:
        staged_diff = get_staged_diff()
    except DiffReadError as exc:
        print(f"Error: {exc}")
        return 1

    if not staged_diff:
        print("No staged changes found.")
        return 0

    print(staged_diff)
    return 0


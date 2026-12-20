"""Script to generate a draft towncrier changelog for the next release.

This script is intended to be ran by Zensical to generate a markdown output
that will be included in the changelog page of the documentation.
"""

import importlib.metadata
import subprocess  # ruff: ignore[suspicious-subprocess-import]

PACKAGE_NAME = "canedns"
INDENT_PREFIX = "    "  # we use 4 spaces for single indent


def get_changelog(version: str) -> str:
    """Generate draft changelog for the given project version."""
    proc = subprocess.run(  # ruff: ignore[subprocess-without-shell-equals-true]
        ["towncrier", "build", "--draft", "--version", version],  # ruff: ignore[start-process-with-partial-path]
        capture_output=True,
        check=True,
    )
    proc.check_returncode()

    changes = proc.stdout.decode().strip()
    if changes == "":
        raise ValueError("Could not generate changelog")

    header, changes = changes.split("\n", maxsplit=1)
    changes = changes.lstrip()

    if changes.startswith("No significant changes"):
        return ""

    # Wrap the changes output into an admonition block
    admonition_header = '???+ example "Unreleased Changes"'

    # Prefix each line with a tab to make it part of the admonition block
    header = f"{INDENT_PREFIX}{header}"
    changes = "\n".join(f"{INDENT_PREFIX}{line}" for line in changes.split("\n"))

    return admonition_header + "\n" + header + "\n\n" + changes


print(get_changelog(importlib.metadata.version(PACKAGE_NAME)))

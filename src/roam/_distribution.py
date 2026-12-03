"""Installed-distribution name resolution.

This repository ships upstream's codebase as the ``mulle-roam-code``
distribution, while upstream publishes the very same code as ``roam-code``.
Metadata lookups must therefore tolerate both names: the fork stays
merge-friendly and a clean install of either distribution resolves its own
version instead of reporting ``unknown``.
"""

from __future__ import annotations

# @mulle-roam-code@ - distribution name resolution >
DISTRIBUTION_NAMES: tuple[str, ...] = ("mulle-roam-code", "roam-code")


def distribution_version() -> str | None:
    """Return the installed version of either known distribution name."""
    from importlib.metadata import PackageNotFoundError, version

    for name in DISTRIBUTION_NAMES:
        try:
            return version(name)
        except PackageNotFoundError:
            continue
    return None
# @mulle-roam-code@ - distribution name resolution <
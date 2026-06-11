#!/usr/bin/env python3
"""Validate BalanceBot-X Zephyr app skeletons before real board builds exist."""

from __future__ import annotations

import sys
from pathlib import Path


EXPECTED_APPS = ["balance_app", "shell_app", "factory_test_app"]


def fail(message: str) -> None:
    print(f"firmware skeleton validation failed: {message}", file=sys.stderr)
    raise SystemExit(1)


def require_text(path: Path, needle: str) -> None:
    if needle not in path.read_text(encoding="utf-8"):
        fail(f"{path} must contain {needle!r}")


def validate(app_root: Path) -> None:
    for app_name in EXPECTED_APPS:
        app_dir = app_root / app_name
        if not app_dir.is_dir():
            fail(f"missing app directory {app_dir}")

        cmake = app_dir / "CMakeLists.txt"
        prj = app_dir / "prj.conf"
        main = app_dir / "src" / "main.c"
        readme = app_dir / "README.md"

        for path in (cmake, prj, main, readme):
            if not path.is_file():
                fail(f"missing required file {path}")

        require_text(cmake, "find_package(Zephyr REQUIRED")
        require_text(cmake, "target_sources(app PRIVATE src/main.c)")
        require_text(main, "#include <zephyr/kernel.h>")

    print(f"validated {len(EXPECTED_APPS)} Zephyr app skeletons under {app_root}")


def main() -> None:
    if len(sys.argv) != 2:
        fail("usage: validate_zephyr_apps.py <firmware/app>")
    validate(Path(sys.argv[1]))


if __name__ == "__main__":
    main()

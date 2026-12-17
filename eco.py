#!/usr/bin/env python3
"""Run ECO directly from a source checkout.

Examples:
    python eco.py -title "Irene Iddesleigh" -author "Amanda McKittrick Ros"
    python eco.py -title "Eveline" -author "James Joyce" -language en
    python eco.py analyze examples/sample --config examples/sample/eco.toml

This file intentionally lives next to the ``src/`` checkout.  Because its name
matches the ``eco`` package, importing from the repository root is delegated to
the real package under ``src/eco`` so commands like ``PYTHONPATH=src python -m
eco`` keep working while this script exists.
"""

from __future__ import annotations

import sys
from pathlib import Path

_SRC = Path(__file__).resolve().parent / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

if __name__ == "__main__":
    from eco.cli import main

    raise SystemExit(main())

# Package shim for ``import eco`` / ``python -m eco`` from the repository root.
__path__ = [str(_SRC / "eco")]
__package__ = "eco"
_init_file = _SRC / "eco" / "__init__.py"
exec(compile(_init_file.read_text(encoding="utf-8"), str(_init_file), "exec"), globals())

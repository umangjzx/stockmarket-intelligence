"""Every module under app/ must import cleanly (catches dead modules that import names that do not exist)."""

import importlib
import pkgutil

import app


def test_every_module_imports():
    failures = []
    for mod in pkgutil.walk_packages(app.__path__, prefix="app."):
        if mod.name.startswith("app.db.migrations"):  # only importable by alembic itself
            continue
        try:
            importlib.import_module(mod.name)
        except Exception as exc:  # noqa: BLE001
            failures.append(f"{mod.name}: {type(exc).__name__}: {exc}")
    assert not failures, "\n".join(failures)

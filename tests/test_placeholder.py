"""Placeholder tests — replace with real tests as modules are implemented."""

import pytest


@pytest.mark.unit
def test_project_imports() -> None:
    import src  # noqa: F401


@pytest.mark.unit
def test_conftest_fixtures(minimal_schema: list[dict[str, object]]) -> None:
    assert len(minimal_schema) == 2
    assert minimal_schema[0]["name"] == "invoice_number"

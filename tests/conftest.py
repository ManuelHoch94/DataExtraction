"""Shared pytest fixtures."""

from __future__ import annotations

from pathlib import Path

import pytest


@pytest.fixture
def sample_pdf_dir(tmp_path: Path) -> Path:
    """Return a temporary directory that tests can populate with PDFs."""
    return tmp_path / "pdfs"


@pytest.fixture
def minimal_schema() -> list[dict[str, object]]:
    """Minimal field schema for unit tests — no I/O required."""
    return [
        {"name": "invoice_number", "description": "Invoice reference", "required": True},
        {"name": "total_amount", "description": "Total amount due", "required": False},
    ]

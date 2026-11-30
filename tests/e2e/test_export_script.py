"""scripts/export.sh (I-17): execute a notebook in place, then export it to HTML next to it.

These run the script on a two-cell notebook in a temporary folder, never on workbook.ipynb.
"""

import json
import subprocess
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "export.sh"


def write_notebook(path: Path, code: str) -> Path:
    nb = nbformat.v4.new_notebook()
    nb.cells = [nbformat.v4.new_markdown_cell("# Title"), nbformat.v4.new_code_cell(code)]
    nbformat.write(nb, path)
    return path


def run_export(notebook: Path) -> subprocess.CompletedProcess:
    return subprocess.run(["bash", str(SCRIPT), str(notebook)], capture_output=True, text=True)


def test_export_executes_in_place_and_writes_html(tmp_path):
    notebook = write_notebook(tmp_path / "workbook.ipynb", "print(6 * 7)")
    result = run_export(notebook)
    assert result.returncode == 0, result.stderr
    code = json.loads(notebook.read_text(encoding="utf-8"))["cells"][1]
    assert code["execution_count"] == 1
    assert "42" in "".join(code["outputs"][0]["text"])
    html = (tmp_path / "workbook.html").read_text(encoding="utf-8")
    assert html.startswith("<!DOCTYPE html>")
    assert "42" in html


def test_export_fails_and_writes_no_html_when_a_cell_errors(tmp_path):
    notebook = write_notebook(tmp_path / "workbook.ipynb", "raise ValueError('boom')")
    result = run_export(notebook)
    assert result.returncode != 0
    assert not (tmp_path / "workbook.html").exists()

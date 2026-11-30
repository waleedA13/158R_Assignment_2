"""Structure checks on the committed workbook.ipynb (I-16), the source of the graded workbook.html.

These read the notebook as JSON and never execute it. tests/e2e executes it on the fixture and checks
the exported HTML.
"""

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NOTEBOOK = ROOT / "workbook.ipynb"
SECTIONS = [
    "1 Predictive Task",
    "2 Exploratory Analysis and Preprocessing",
    "3 Modeling",
    "4 Evaluation",
    "5 Related Work",
]
# The src/ code graders need to see, shown in the workbook as cell output.
SHOWN_SOURCE = [
    "def load(",
    "def split(",
    "def parse(",
    "def preprocess(",
    "class MajorityClass(",
    "class LogisticRegression(",
    "class LatentFactorFit(",
    "def average_auc(",
    "def macro_f1(",
    "def bootstrap_ci(",
]


def load_cells() -> list[dict]:
    assert NOTEBOOK.exists(), "workbook.ipynb is missing (I-16)"
    return json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"]


def text(cell) -> str:
    return "".join(cell["source"])


def h1(cell) -> list[str]:
    if cell["cell_type"] != "markdown":
        return []
    return [line[2:].strip() for line in text(cell).splitlines() if line.startswith("# ")]


def output_text(cell) -> str:
    """All text a cell shows, with HTML tags removed (highlighted code puts every token in a span)."""
    parts = []
    for out in cell.get("outputs", []):
        parts.append("".join(out.get("text", "")))
        for value in out.get("data", {}).values():
            if isinstance(value, list | str):
                parts.append(html.unescape(re.sub(r"<[^>]+>", "", "".join(value))))
    return "\n".join(parts)


def test_top_level_headings_are_the_five_sections_in_order():
    cells = load_cells()
    assert [h for cell in cells for h in h1(cell)] == SECTIONS


def test_starts_with_an_intro_before_section_1():
    cells = load_cells()
    first = cells[0]
    assert first["cell_type"] == "markdown" and not h1(first)
    intro = text(first)
    assert "Rent the Runway" in intro
    assert re.search(r"\b0\.\d{3}\b", intro), "the intro should state the headline result"


def test_every_code_cell_has_markdown_before_and_after():
    cells = load_cells()
    for i, cell in enumerate(cells):
        if cell["cell_type"] != "code":
            continue
        assert i > 0 and cells[i - 1]["cell_type"] == "markdown", f"code cell {i} has no markdown before it"
        assert i + 1 < len(cells) and cells[i + 1]["cell_type"] == "markdown", (
            f"code cell {i} has no markdown after it"
        )


def test_committed_with_outputs_from_one_top_to_bottom_run():
    cells = load_cells()
    code = [c for c in cells if c["cell_type"] == "code"]
    counts = [c["execution_count"] for c in code]
    assert None not in counts, "every code cell must be executed in the committed copy"
    assert counts == list(range(1, len(code) + 1)), "cells must run once, top to bottom, on a fresh kernel"


def test_no_errors_or_warnings_in_outputs():
    cells = load_cells()
    for i, cell in enumerate(cells):
        for out in cell.get("outputs", []):
            assert out["output_type"] != "error", f"cell {i} shows an error"
            assert not (out["output_type"] == "stream" and out["name"] == "stderr"), (
                f"cell {i} writes to stderr (warnings or logs)"
            )


def test_shows_the_src_implementation():
    cells = load_cells()
    shown = "\n".join(output_text(c) for c in cells if c["cell_type"] == "code")
    for signature in SHOWN_SOURCE:
        assert signature in shown, f"workbook does not show the source of {signature}"


def test_related_work_has_the_comparison_with_reported_results():
    cells = load_cells()
    start = next(i for i, c in enumerate(cells) if "5 Related Work" in h1(c))
    section = "\n".join(text(c) for c in cells[start:])
    assert "Comparison with reported results" in section
    assert "Misra" in section and "0.719" in section


def section(cells, heading: str) -> str:
    """Text of the markdown cell that holds `heading` (each subsection opens its own cell)."""
    return next(text(c) for c in cells if c["cell_type"] == "markdown" and heading in text(c))


def test_no_printed_check_reads_as_failed():
    cells = load_cells()
    for i, cell in enumerate(cells):
        for out in cell.get("outputs", []):
            printed = "".join(out.get("text", ""))
            assert not re.search(r"match\w*[^\n]*:\s*False", printed), f"cell {i} prints a failed match check"


def test_sanity_check_does_not_claim_the_main_model_is_inside_the_published_range():
    cells = load_cells()
    assert "Both hold" not in section(cells, "## 1.4")


def test_solver_difference_cites_our_own_runs():
    cells = load_cells()
    chosen = section(cells, "## 3.6")
    assert "0.2874" in chosen and "0.2880" in chosen


def test_preprocessing_table_counts_post_rental_fields_from_src():
    cells = load_cells()
    steps = next(c for c in cells if c["cell_type"] == "code" and "Drop rating and review fields" in text(c))
    assert "len(data.POST_RENTAL)" in text(steps)

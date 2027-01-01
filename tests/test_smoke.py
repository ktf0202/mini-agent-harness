import ast
import sys
from pathlib import Path

import harness

REPO_ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN_FRAMEWORKS = {"langchain", "langchain_core", "langgraph", "crewai", "autogen"}


def test_environment_and_package_import() -> None:
    assert sys.version_info >= (3, 12)
    assert harness.__name__ == "harness"


def test_file_line_limit_under_300() -> None:
    """Enforce AGENTS.md rule: Keep every Python file under 300 lines."""
    for folder in ("src", "tests", "experiments"):
        target = REPO_ROOT / folder
        if not target.exists():
            continue
        for py_file in target.rglob("*.py"):
            line_count = len(py_file.read_text(encoding="utf-8").splitlines())
            rel = py_file.relative_to(REPO_ROOT)
            assert line_count < 300, f"{rel} has {line_count} lines (>= 300)"


def test_port_adapter_separation_and_no_frameworks() -> None:
    """Enforce AGENTS.md: no agent frameworks; core/ and tools/ never import adapters/."""
    for py_file in (REPO_ROOT / "src").rglob("*.py"):
        tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        rel = py_file.relative_to(REPO_ROOT)
        is_inner_layer = rel.parts[:3] in {
            ("src", "harness", "core"),
            ("src", "harness", "tools"),
            ("src", "harness", "ports"),
        }
        for node in ast.walk(tree):
            modules: list[str] = []
            if isinstance(node, ast.Import):
                modules = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                modules = [node.module]

            for mod in modules:
                top_pkg = mod.split(".")[0]
                assert top_pkg not in FORBIDDEN_FRAMEWORKS, f"{rel} imports forbidden {mod}"
                if is_inner_layer:
                    assert not mod.startswith("harness.adapters") and "adapters" not in mod.split(
                        "."
                    ), f"{rel} violates Port/Adapter boundary by importing {mod}"

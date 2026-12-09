"""Prepare a clean, portable NeuralScope notebook.

Preserve the original experimental notebook while
removing duplicate code cells and Kaggle-specific paths.
"""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

SOURCE = (
    ROOT / "notebooks"
    / "NeuralScope_v0.1_COMPLETE"
    / "NeuralScope_01_02.ipynb"
)

DESTINATION = (
    ROOT / "notebooks"
    / "NeuralScope_portable.ipynb"
)


def prepare_notebook():
    """Generate a portable experimental notebook."""

    notebook = json.loads(
        SOURCE.read_text(encoding="utf-8")
    )

    seen = set()
    clean_cells = []
    duplicates = 0

    for cell in notebook["cells"]:

        if cell["cell_type"] == "code":

            source = "".join(cell["source"])

            # Remove identical code cells.
            if source in seen:
                duplicates += 1
                continue

            seen.add(source)

            # Replace Kaggle-specific output paths.
            source = source.replace(
                "/kaggle/working",
                "neuralscope_outputs"
            )

            cell["source"] = source.splitlines(
                keepends=True
            )

            cell["outputs"] = []
            cell["execution_count"] = None

        clean_cells.append(cell)

    # Create a platform-independent output directory.
    setup_cell = {
        "cell_type": "code",
        "id": "portable-setup",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "from pathlib import Path\n",
            "Path('neuralscope_outputs').mkdir("
            "exist_ok=True)\n"
        ]
    }

    notebook["cells"] = [
        setup_cell
    ] + clean_cells

    notebook["metadata"]["kernelspec"] = {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3"
    }

    DESTINATION.write_text(
        json.dumps(
            notebook,
            indent=2,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    print("Portable notebook created.")
    print("Duplicate cells removed:", duplicates)
    print("Final cell count:", len(notebook["cells"]))
    print("Saved to:", DESTINATION)

    return DESTINATION


if __name__ == "__main__":
    prepare_notebook()

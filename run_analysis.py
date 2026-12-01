from pathlib import Path
import nbformat
from nbclient import NotebookClient

root = Path(__file__).resolve().parent
nb = nbformat.read(root / "notebooks/Reproducible_Analysis.ipynb", as_version=4)
NotebookClient(nb, timeout=600, kernel_name="python3", resources={"metadata": {"path": str(root)}}).execute()
(root / "outputs").mkdir(exist_ok=True)
nbformat.write(nb, root / "outputs/Executed_Analysis.ipynb")
print("Analysis completed: outputs/Executed_Analysis.ipynb")

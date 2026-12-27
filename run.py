from pathlib import Path
import runpy

root = Path(__file__).resolve().parent
for script in ['analysis.py', 'charts.py', 'tests/test_results.py']:
    print(script, flush=True)
    runpy.run_path(str(root / script), run_name="__main__")

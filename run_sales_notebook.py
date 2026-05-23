import json
from pathlib import Path

path = Path('sales_analysis.ipynb')
with path.open(encoding='utf-8') as f:
    nb = json.load(f)

env = {}
for idx, cell in enumerate(nb['cells'], 1):
    if cell.get('cell_type') != 'code':
        continue
    code = ''.join(cell['source'])
    print(f'--- executing code cell {idx} ---')
    try:
        exec(code, env)
    except Exception:
        import traceback
        traceback.print_exc()
        raise
print('all code cells executed successfully')

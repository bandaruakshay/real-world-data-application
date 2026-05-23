import json
from pathlib import Path

path = Path('sales_analysis.ipynb')
nb = json.loads(path.read_text(encoding='utf-8'))
changed = False
for cell in nb['cells']:
    if cell.get('cell_type') == 'code' and cell.get('source'):
        if cell['source'][0].startswith('print("Shape:",'):
            cell['source'] = [
                'print("Shape:", sales_df.shape)\n',
                'print("\\nColumn types:")\n',
                'print(sales_df.dtypes)\n',
                'print("\\nMissing values by column:")\n',
                'print(sales_df.isna().sum())\n',
                'sales_df.describe(include="all").T\n',
            ]
            changed = True
if changed:
    path.write_text(json.dumps(nb, indent=1), encoding='utf-8')
    print('fixed broken print cell')
else:
    print('no changes')

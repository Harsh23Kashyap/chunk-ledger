from pathlib import Path
import json,hashlib,subprocess
ROOT=Path(__file__).resolve().parents[1]
subprocess.run(['node','--check',str(ROOT/'site/app.js')],check=True)
for source in (ROOT/'results/cases').glob('*.json'):assert source.read_bytes()==(ROOT/'site/data/cases'/source.name).read_bytes()
for n in ['boundaries.json','summary.json']:assert (ROOT/'results'/n).read_bytes()==(ROOT/'site/data'/n).read_bytes()
index=json.loads((ROOT/'site/data/index.json').read_text());assert len(index)==1764
assert {r['id'] for r in index}==set(range(1,1765))
assert sum(r['difference']<0 for r in index)==20
assert sum(r['difference']==0 for r in index)==1616
assert sum(r['difference']>0 for r in index)==128
assert sum(r['original_status']!='valid' for r in index)==288
html=(ROOT/'site/index.html').read_text();assert '</option value' not in html
print('Saved site data and filters verified; JavaScript syntax passed.')

from pathlib import Path
import json,shutil
ROOT=Path(__file__).resolve().parents[1];site=ROOT/'site';data=site/'data';data.mkdir(exist_ok=True)
for name in ['boundaries.json','summary.json']:shutil.copyfile(ROOT/'results'/name,data/name)
index=[]
for file in sorted((ROOT/'results/cases').glob('*.json')):
 r=json.loads(file.read_text());i=r['input'];ms=r['methods'];index.append({k:i[k] for k in ['id','n','requested','k','profile','length_profile']}|{'difference':ms['balanced']['coordinate_work']-ms['safe-ceiling']['coordinate_work'],'original_status':ms['original']['status']})
(data/'index.json').write_text(json.dumps(index,separators=(',',':'))+'\n');shutil.copytree(ROOT/'results/cases',data/'cases',dirs_exist_ok=True)
for doc in ['FINDINGS.md','PROTOCOL.md','SOURCE_LEDGER.md','SEAL.json']:shutil.copyfile(ROOT/doc,site/doc)
(site/'.nojekyll').touch()
(site/'404.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Page not found · Chunk Ledger</title><body style="font:18px system-ui;max-width:40rem;margin:12vh auto;padding:24px;background:#f5f3ed;color:#152e44"><h1>Page not found</h1><p>This address does not identify a saved case.</p><a href="/chunk-ledger/">Return to Chunk Ledger</a></body></html>')
print('Built',len(index),'saved replays')

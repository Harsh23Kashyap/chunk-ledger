"""Independent integer schedule model; no upstream imports or device execution."""
from pathlib import Path
import argparse, hashlib, json, platform, time
from fractions import Fraction
ROOT = Path(__file__).resolve().parents[1]
METHODS = ['original', 'balanced', 'safe-ceiling', 'serial']
def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, sort_keys=True, separators=(',', ':'))+'\n')
def spans(n, requested, method):
    if type(n) is not int or type(requested) is not int or n < 1 or requested < 1:
        raise ValueError('Candidate and chunk counts must be positive integers')
    c = min(n, requested)
    if method == 'serial': return [[0,n]]
    if method == 'balanced': return [[i*n//c,(i+1)*n//c] for i in range(c)]
    if method not in ['original','safe-ceiling']: raise ValueError('Unknown method')
    w = (n+c-1)//c
    result = [[i*w,min((i+1)*w,n)] for i in range(c)]
    return result if method == 'original' else [s for s in result if s[0] < s[1]]
def status(n, ss):
    if any(a < 0 or b > n or a > n or b < a for a,b in ss): return 'out-of-range'
    if any(a==b for a,b in ss): return 'empty'
    if [i for a,b in ss for i in range(a,b)] != list(range(n)): return 'coverage'
    return 'valid'
def replay(row, method):
    n,k = row['n'],row['k']
    if not 1 <= k <= n: raise ValueError('Invalid full-bit budget')
    for field in ['coarse','full','tokens']:
        if len(row[field])!=n or any(type(x) is not int for x in row[field]): raise ValueError('Invalid score table')
    if len(set(row['coarse']))!=n or len(set(row['full']))!=n or min(row['tokens'])<1: raise ValueError('Ties or invalid lengths')
    ss=spans(n,row['requested'],method); state=status(n,ss)
    if state!='valid':return dict(status=state,spans=ss,steps=[],selected=None,returned=None,documents=None,coordinate_work=None)
    seen=set(); steps=[]
    for j,(a,b) in enumerate(ss,1):
        quota=min(k*j//len(ss),b)
        top=sorted(range(b),key=lambda i:-row['coarse'][i])[:quota]
        new=[i for i in top if i not in seen];seen.update(new)
        steps.append(dict(chunk=j,start=a,end=b,quota=quota,top=top,new=new,selected=sorted(seen),documents=len(seen),coordinate_work=sum(row['tokens'][i] for i in seen)*32*128))
    returned=sorted(seen,key=lambda i:-row['full'][i])[:min(3,k)]
    return dict(status=state,spans=ss,steps=steps,selected=sorted(seen),returned=returned,documents=len(seen),coordinate_work=sum(row['tokens'][i] for i in seen)*32*128)
def main(out):
    started=time.perf_counter()
    seal=json.loads((ROOT/'SEAL.json').read_text())
    for name,digest in seal['files'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    bc=json.loads((ROOT/'inputs/boundary-cohort.json').read_text());boundaries=[]
    for n in range(bc['n_min'],bc['n_max']+1):
        for c in range(bc['requested_min'],bc['requested_max']+1):
            ms={m:{'spans':spans(n,c,m)} for m in METHODS}
            for value in ms.values():value['status']=status(n,value['spans'])
            boundaries.append(dict(n=n,requested=c,methods=ms))
    save(out/'boundaries.json',boundaries)
    rows=json.loads((ROOT/'inputs/replays.json').read_text());records=[]
    for row in rows:
        record=dict(input=row,methods={m:replay(row,m) for m in METHODS})
        ref=set(record['methods']['serial']['returned'])
        for m,result in record['methods'].items():
            result['serial_overlap']=None if result['returned'] is None else len(set(result['returned'])&ref)
        save(out/'cases'/f"{row['id']:04d}.json",record);records.append(record)
    counts={m:{s:sum(r['methods'][m]['status']==s for r in boundaries) for s in ['valid','empty','out-of-range','coverage']} for m in METHODS}
    comparisons={}
    for control in ['safe-ceiling','original']:
        paired=[r for r in records if r['methods'][control]['status']=='valid']
        diffs=[r['methods']['balanced']['coordinate_work']-r['methods'][control]['coordinate_work'] for r in paired]
        comparisons[control]=dict(rows=len(paired),less=sum(x<0 for x in diffs),equal=sum(x==0 for x in diffs),more=sum(x>0 for x in diffs),mean_coordinate_work_difference=str(Fraction(sum(diffs),len(diffs))),min_difference=min(diffs),max_difference=max(diffs),returned_sets_changed=sum(set(r['methods']['balanced']['returned'])!=set(r['methods'][control]['returned']) for r in paired))
    summary=dict(boundary_requests=len(boundaries),boundary_status=counts,replay_rows=len(records),comparisons=comparisons,source_commit='f6c3a7925924283fc0bc4da64ce78f9cf129bca6',protocol_sha256=seal['files']['PROTOCOL.md'])
    save(out/'summary.json',summary)
    analysis=ROOT/'analysis';analysis.mkdir(exist_ok=True)
    save(analysis/(out.name+'-environment.json'),dict(python=platform.python_version(),platform=platform.platform(),elapsed_seconds=time.perf_counter()-started))
    print(json.dumps(summary,indent=2))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,default=ROOT/'results');args=parser.parse_args();main(args.out)

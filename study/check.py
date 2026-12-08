"""Independent membership/rank checker. Does not import the study producer."""
from pathlib import Path
from fractions import Fraction
import copy, json, sys
ROOT=Path(__file__).resolve().parents[1]
def expected_spans(n, request, method):
    groups=min(n,request)
    if method=='serial':return [[0,n]]
    if method=='balanced':
        edges=[0]
        for i in range(1,groups+1):edges.append(divmod(i*n,groups)[0])
        return [edges[i:i+2] for i in range(groups)]
    width=next(w for w in range(1,n+1) if w*groups>=n)
    pairs=[];left=0
    for _ in range(groups):pairs.append([left,min(n,left+width)]);left+=width
    return pairs if method=='original' else [x for x in pairs if x[1]>x[0]]
def independent_status(n, pairs):
    if any(a not in range(n+1) or b not in range(n+1) or b<a for a,b in pairs):return 'out-of-range'
    if any(a==b for a,b in pairs):return 'empty'
    if any(sum(a<=i<b for a,b in pairs)!=1 for i in range(n)):return 'coverage'
    return 'valid'
def rank_members(scores, end, count):
    return {i for i in range(end) if sum(scores[h]>scores[i] for h in range(end))<count}
def validate_boundary(record):
    n,c=record['n'],record['requested']
    assert set(record['methods'])=={'original','balanced','safe-ceiling','serial'}
    for method,data in record['methods'].items():
        assert data['spans']==expected_spans(n,c,method)
        assert data['status']==independent_status(n,data['spans'])
def validate_case(record):
    inp=record['input'];n,k=inp['n'],inp['k']
    returned={}
    for method,data in record['methods'].items():
        pairs=expected_spans(n,inp['requested'],method);state=independent_status(n,pairs)
        assert data['spans']==pairs and data['status']==state
        if state!='valid':
            assert data['steps']==[] and all(data[x] is None for x in ['selected','returned','documents','coordinate_work','serial_overlap']);continue
        seen=set();assert len(data['steps'])==len(pairs)
        for i,((a,b),step) in enumerate(zip(pairs,data['steps']),1):
            budget=min(divmod(k*i,len(pairs))[0],b);members=rank_members(inp['coarse'],b,budget);new=members-seen;seen|=members
            assert (step['chunk'],step['start'],step['end'],step['quota'])==(i,a,b,budget)
            assert set(step['top'])==members and len(step['top'])==len(members)
            assert set(step['new'])==new and len(step['new'])==len(new)
            assert step['selected']==sorted(seen) and step['documents']==len(seen)
            assert step['coordinate_work']==4096*sum(t for j,t in enumerate(inp['tokens']) if j in seen)
        best={j for j in seen if sum(inp['full'][h]>inp['full'][j] for h in seen)<min(3,k)}
        assert data['selected']==sorted(seen) and set(data['returned'])==best and len(data['returned'])==len(best)
        assert all(inp['full'][a]>inp['full'][b] for a,b in zip(data['returned'],data['returned'][1:]))
        assert data['documents']==len(seen) and data['coordinate_work']==4096*sum(inp['tokens'][j] for j in seen)
        returned[method]=best
    for method,best in returned.items():assert record['methods'][method]['serial_overlap']==len(best & returned['serial'])
def main(folder):
    boundaries=json.loads((folder/'boundaries.json').read_text());assert len(boundaries)==8192
    assert {(r['n'],r['requested']) for r in boundaries}=={(n,c) for n in range(1,257) for c in range(1,33)}
    for r in boundaries:validate_boundary(r)
    inputs=json.loads((ROOT/'inputs/replays.json').read_text());records=[]
    for inp in inputs:
        rec=json.loads((folder/'cases'/f"{inp['id']:04d}.json").read_text());assert rec['input']==inp;validate_case(rec);records.append(rec)
    summary=json.loads((folder/'summary.json').read_text());assert summary['boundary_requests']==len(boundaries) and summary['replay_rows']==len(records)
    for method,statuses in summary['boundary_status'].items():
        for state,count in statuses.items():assert count==sum(r['methods'][method]['status']==state for r in boundaries)
    for control,stats in summary['comparisons'].items():
        valid=[r for r in records if r['methods'][control]['status']=='valid'];diffs=[r['methods']['balanced']['coordinate_work']-r['methods'][control]['coordinate_work'] for r in valid]
        expected=dict(rows=len(valid),less=sum(v<0 for v in diffs),equal=sum(v==0 for v in diffs),more=sum(v>0 for v in diffs),mean_coordinate_work_difference=str(Fraction(sum(diffs),len(diffs))),min_difference=min(diffs),max_difference=max(diffs),returned_sets_changed=sum(set(r['methods']['balanced']['returned'])!=set(r['methods'][control]['returned']) for r in valid))
        assert stats==expected
    # Every mutation must be rejected by the same public validation functions.
    base=records[-1]
    mutations=[]
    for field in ['documents','coordinate_work','serial_overlap']:
        x=copy.deepcopy(base);x['methods']['balanced'][field]+=1;mutations.append((field,x,validate_case))
    x=copy.deepcopy(base);x['methods']['balanced']['selected']=[];mutations.append(('selected',x,validate_case))
    x=copy.deepcopy(base);x['methods']['balanced']['returned']=[];mutations.append(('returned',x,validate_case))
    x=copy.deepcopy(base);x['methods']['balanced']['steps'][0]['quota']+=1;mutations.append(('quota',x,validate_case))
    x=copy.deepcopy(boundaries[-1]);x['methods']['original']['spans'][0][0]=1;mutations.append(('boundary',x,validate_boundary))
    x=copy.deepcopy(boundaries[-1]);x['methods']['balanced']['status']='empty';mutations.append(('status',x,validate_boundary))
    rejected=[]
    for name,obj,validator in mutations:
        try:validator(obj)
        except AssertionError:rejected.append(name)
        else:raise AssertionError('Undetected mutation: '+name)
    result=dict(boundaries_checked=len(boundaries),replays_checked=len(records),planted_corruptions_rejected=rejected,independence='Explicit per-position membership, rank counting and separate boundary construction; shared Python runtime, no CUDA execution.')
    print(json.dumps(result,indent=2));(ROOT/'analysis').mkdir(exist_ok=True);(ROOT/'analysis'/(folder.name+'-independent.json')).write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'results')

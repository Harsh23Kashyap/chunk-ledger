from pathlib import Path
import copy,json
from run import spans,status,replay
cases=[(1,32,[[0,1]],'valid'),(5,4,[[0,2],[2,4],[4,5],[6,5]],'out-of-range'),(6,4,[[0,2],[2,4],[4,6],[6,6]],'empty'),(7,3,[[0,3],[3,6],[6,7]],'valid'),(8,4,[[0,2],[2,4],[4,6],[6,8]],'valid'),(2,1,[[0,2]],'valid'),(3,9,[[0,1],[1,2],[2,3]],'valid')]
for n,c,ss,state in cases:
 assert spans(n,c,'original')==ss and status(n,ss)==state
 for m in ['balanced','safe-ceiling','serial']:assert status(n,spans(n,c,m))=='valid'
invalid=[(0,1),(-1,1),(1,0),(1,-1),(1.0,2),(2,1.0),(True,2),(2,False)]
for n,c in invalid:
 try:spans(n,c,'balanced')
 except ValueError:pass
 else:raise AssertionError((n,c))
r=dict(n=3,k=2,requested=2,coarse=[3,2,1],full=[1,2,3],tokens=[1,1,1])
for field,value in [('k',0),('coarse',[1,1,1]),('tokens',[0,1,1]),('full',[1,2])]:
 bad=copy.deepcopy(r);bad[field]=value
 try:replay(bad,'balanced')
 except ValueError:pass
 else:raise AssertionError(field)
report=dict(analytic_boundary_fixtures=len(cases),invalid_inputs_rejected=len(invalid)+4)
a=Path(__file__).resolve().parents[1]/'analysis';a.mkdir(exist_ok=True);(a/'controls.json').write_text(json.dumps(report,indent=2)+'\n');print(report)

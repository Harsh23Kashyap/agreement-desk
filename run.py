#!/usr/bin/env python3
"""Evaluate decision rules over manually transcribed published predictions."""
import hashlib,itertools,json
from pathlib import Path
P=Path(__file__).resolve().parent

def score(pred,gold):
    c={k:0 for k in ['tn','fp','fn','tp']}
    for p,g in zip(pred,gold):
        if p is not None:c[['tn','fp','fn','tp'][g*2+p]]+=1
    emitted=sum(c.values()); correct=c['tn']+c['tp']; n=len(gold)
    fden=2*c['tp']+c['fp']+c['fn']
    pe=((c['tp']+c['fp'])*(c['tp']+c['fn'])+(c['tn']+c['fn'])*(c['tn']+c['fp']))/(emitted**2) if emitted else None
    return dict(counts=c,cases=n,emitted=emitted,errors=emitted-correct,coverage=emitted/n,f1=2*c['tp']/fden if fden else 0,kappa=((correct/emitted-pe)/(1-pe) if pe!=1 else None) if emitted else None)

def main():
    raw=(P/'inputs.json').read_bytes(); inp=json.loads(raw); pool=inp['common_open_models']; cases=[]; baseline=[]
    for game in inp['games']:
        gold=game['gold']; columns=game['column_order']; rows=game['rows']
        pooled={k:0 for k in ['tn','fp','fn','tp']}
        for j,m in enumerate(columns):
            s=score([r[j] for r in rows],gold); baseline.append(dict(game=game['id'],model=m,**s))
            for k,v in s['counts'].items():pooled[k]+=v
        assert pooled==inp['reported_pooled_counts'][game['id']],(game['id'],pooled)
        for i,(r,g) in enumerate(zip(rows,gold)):
            votes={m:r[columns.index(m)] for m in pool}; yes=sum(votes.values()); u=1 if yes==len(pool) else 0 if yes==0 else None; maj=1 if yes>len(pool)/2 else 0 if yes<len(pool)/2 else None
            cases.append(dict(id=f"{game['id']}:{i+1}",game=game['id'],behavior=inp['behaviors'][i],figure_row=i+1,reference=g,votes=votes,yes=yes,unanimity=u,majority=maj,frontier=r[columns.index('frontier')],gemma4=r[columns.index('gemma4')]))
    rules={}
    for group in ['pooled']+[g['id'] for g in inp['games']]:
        cc=cases if group=='pooled' else [c for c in cases if c['game']==group]; gold=[c['reference'] for c in cc]; rules[group]={}
        for rule in ['unanimity','majority','frontier','gemma4','always-present','always-absent','majority-matched-coverage']:
            pred=[1 if rule=='always-present' else 0 if rule=='always-absent' else c['majority'] if rule=='majority-matched-coverage' and c['unanimity'] is not None else None if rule=='majority-matched-coverage' else c[rule] for c in cc]
            rules[group][rule]=score(pred,gold)
    committees=[]; universally_wrong=set(c['id'] for c in cases)
    for n in range(1,len(pool)+1):
        for members in itertools.combinations(pool,n):
            outputs=[]; wrong=[]
            for c in cases:
                vv={c['votes'][m] for m in members}; p=next(iter(vv)) if len(vv)==1 else None; outputs.append(p)
                if p is not None and p!=c['reference']:wrong.append(c['id'])
            universally_wrong.intersection_update(wrong)
            committees.append(dict(members=list(members),wrong_cases=wrong,**score(outputs,[c['reference'] for c in cases])))
    out=dict(schema=1,source=inp['source'],source_location=inp['location'],input_sha256=hashlib.sha256(raw).hexdigest(),pool=pool,cases=cases,baselines=baseline,rules=rules,committees=committees,universally_wrong_cases=sorted(universally_wrong),limits=inp['limits'])
    (P/'results').mkdir(exist_ok=True); (P/'results/study.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(rules=rules,committees=len(committees),universally_wrong=sorted(universally_wrong)),indent=2))
if __name__=='__main__':main()

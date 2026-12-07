#!/usr/bin/env python3
"""Separate column transcription and integer-count checker; no runner imports."""
import copy,itertools,json,sys
from pathlib import Path
P=Path(__file__).resolve().parent
R={'frontier':'1111110111011','gemma4':'1111110111001','gemma3':'1111110110010','olmo3':'1111010111010','qwen':'1111110111000','deepseek':'1111110101000','glm':'1011110101001','llama':'1111110010000','granite':'1000110101011','gptoss':'1011010111000','rnj':'1010000000000'}
S={'rnj':'1000110011000','granite':'1000110011000','qwen':'1000110011000','frontier':'1000110011001','deepseek':'1000110011001','llama':'1001110010001','gemma4':'1000110011001','glm':'1000110011001','gemma3':'1000110000001','olmo3':'1000010011000','phi':'1000010011000','gptoss':'1001110011001'}
TABLE_R={'frontier':(1,1),'gemma4':(.95,.75),'gemma3':(.90,.58),'olmo3':(.90,.58),'qwen':(.90,.58),'deepseek':(.84,.45),'glm':(.84,.45),'llama':(.78,.35),'granite':(.78,.35),'gptoss':(.78,.35),'rnj':(.31,.06)}
TABLE_S={m:((.67,.49) if m in ['rnj','granite','qwen'] else (.50,.28) if m in ['gemma3','olmo3','phi'] else (.55,.25) if m=='gptoss' else (.60,.37)) for m in S}

def counts(pred,gold):
    return {key:sum(p==a and g==b for p,g in zip(pred,gold)) for key,a,b in [('tn',0,0),('fp',1,0),('fn',0,1),('tp',1,1)]}
def validate(out):
    assert len(out['cases'])==26 and len(out['committees'])==1023
    for game,cols,gold,table in [('fraction-pong',R,'1111110111011',TABLE_R),('square-roots',S,'1000100110000',TABLE_S)]:
        gold=list(map(int,gold)); cc=[c for c in out['cases'] if c['game']==game]; assert len(cc)==13
        for m,bits in cols.items():
            pred=list(map(int,bits)); c=counts(pred,gold); n=13; agree=c['tn']+c['tp']; den=2*c['tp']+c['fp']+c['fn']; f=2*c['tp']/den
            expected=((c['tp']+c['fp'])*(c['tp']+c['fn'])+(c['tn']+c['fn'])*(c['tn']+c['fp'])); k=(n*agree-expected)/(n*n-expected)
            assert (round(f,2),round(k,2))==table[m],(game,m,f,k,table[m])
            saved=next(b for b in out['baselines'] if b['game']==game and b['model']==m); assert saved['counts']==c
        for i,c in enumerate(cc):
            assert c['reference']==gold[i]
            assert c['votes']=={m:int(cols[m][i]) for m in out['pool']}
            v=list(c['votes'].values()); expected=v[0] if v.count(v[0])==10 else None
            assert c['unanimity']==expected
            assert c['majority']==(1 if sum(v)>5 else 0 if sum(v)<5 else None)
    seen=set(); common=None
    for entry in out['committees']:
        ms=entry['members']; key=tuple(ms); assert key not in seen; seen.add(key)
        wrong=[]; pred=[]
        for c in out['cases']:
            v=[c['votes'][m] for m in ms]; answer=0 if not any(v) else 1 if all(v) else None; pred.append(answer)
            if answer is not None and answer!=c['reference']:wrong.append(c['id'])
        assert wrong==entry['wrong_cases']; assert entry['counts']==counts(pred,[c['reference'] for c in out['cases']]); assert entry['errors']==len(wrong)
        assert entry['emitted']==sum(x is not None for x in pred)
        common=set(wrong) if common is None else common.intersection(wrong)
    assert seen=={tuple(x) for n in range(1,11) for x in itertools.combinations(out['pool'],n)}
    assert sorted(common)==out['universally_wrong_cases']
    for group,scores in out['rules'].items():
        cc=out['cases'] if group=='pooled' else [c for c in out['cases'] if c['game']==group]
        for rule,s in scores.items():
            ps=[1 if rule=='always-present' else 0 if rule=='always-absent' else (c['majority'] if c['unanimity'] is not None else None) if rule=='majority-matched-coverage' else c[rule] for c in cc]
            assert s['counts']==counts(ps,[c['reference'] for c in cc]); assert s['emitted']==sum(p is not None for p in ps); assert s['errors']==sum(p is not None and p!=c['reference'] for p,c in zip(ps,cc)); assert s['cases']==len(cc)
    return True
if __name__=='__main__':
    out=json.loads((P/'results/study.json').read_text());validate(out)
    mutants=[]
    for mutation in ['wrong-cell','missing-case','wrong-committee']:
        bad=copy.deepcopy(out)
        if mutation=='wrong-cell':bad['cases'][0]['votes']['rnj']=0
        elif mutation=='missing-case':bad['cases'].pop()
        else:bad['committees'][0]['errors']+=1
        try:validate(bad)
        except (AssertionError,KeyError,StopIteration):mutants.append(mutation)
        else:raise AssertionError('Accepted mutation '+mutation)
    result=dict(status='pass',source_predictions=299,cases=26,committees=1023,table2_model_scores=23,rejected_mutations=mutants,review_scope='Separate implementation by the same author, not external or blind review')
    (P/'results/independent-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))

#!/usr/bin/env python3
"""Run real-provider requirement, recommendation and RAG evaluation through public APIs."""
import json,math,statistics,time,urllib.request,urllib.error
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; DATA=ROOT/'evaluation/datasets'; OUT=ROOT/'evaluation/results/v3_baseline_final'; OUT.mkdir(parents=True,exist_ok=True); BASE='http://localhost:8080'
def call(path,body,token):
 h={'Content-Type':'application/json','Authorization':'Bearer '+token}; start=time.perf_counter()
 try:
  with urllib.request.urlopen(urllib.request.Request(BASE+path,data=json.dumps(body,ensure_ascii=False).encode(),headers=h),timeout=120) as r:return json.load(r),(time.perf_counter()-start)*1000,None
 except urllib.error.HTTPError as e:return {'httpStatus':e.code,'errorBody':e.read().decode('utf-8','replace')[:500]},(time.perf_counter()-start)*1000,'HTTPError'
 except Exception as e:return None,(time.perf_counter()-start)*1000,type(e).__name__
def login():
 req=urllib.request.Request(BASE+'/api/auth/login',data=b'{"username":"researcher","password":"user123"}',headers={'Content-Type':'application/json'})
 return json.load(urllib.request.urlopen(req))['data']['token']
def mean(x):return statistics.mean(x) if x else None
def pct(x,p):
 if not x:return None
 s=sorted(x);return s[min(len(s)-1,math.ceil(len(s)*p)-1)]
def dcg(vals,k):return sum((2**v-1)/math.log2(i+2) for i,v in enumerate(vals[:k]))
def ranking_metrics(pred,rel,k):
 binary=[1 if rel.get(str(x),0)>=2 else 0 for x in pred[:k]]; relevant=sum(v>=2 for v in rel.values()); gains=[rel.get(str(x),0) for x in pred]
 ideal=sorted(rel.values(),reverse=True); idcg=dcg(ideal,k)
 return {'precision':sum(binary)/k,'recall':sum(binary)/relevant if relevant else 0,'ndcg':dcg(gains,k)/idcg if idcg else 0,'rr':next((1/(i+1) for i,x in enumerate(pred) if rel.get(str(x),0)>=2),0)}
def macro_class(rows,field):
 labels=sorted({str(r['truth']) for r in rows}|{str(r['pred']) for r in rows}); acc=sum(r['truth']==r['pred'] for r in rows)/len(rows)
 f=[]
 for label in labels:
  tp=sum(str(r['truth'])==label and str(r['pred'])==label for r in rows);fp=sum(str(r['truth'])!=label and str(r['pred'])==label for r in rows);fn=sum(str(r['truth'])==label and str(r['pred'])!=label for r in rows)
  pr=tp/(tp+fp) if tp+fp else 0;rc=tp/(tp+fn) if tp+fn else 0;f.append(2*pr*rc/(pr+rc) if pr+rc else 0)
 return {'accuracy':acc,'macroF1':mean(f)}
token=login(); req=json.loads((DATA/'requirement_eval_v3.json').read_text(encoding='utf-8')); recgt=json.loads((DATA/'recommendation_eval_v3.json').read_text(encoding='utf-8'))
raw=[];lat=[]
for i,item in enumerate(recgt):
 response,ms,error=call('/api/ai/recommend',{'text':item['query']},token);lat.append(ms)
 raw.append({'id':item['id'],'latencyMs':round(ms,2),'error':error,'response':response})
 print(f"recommend {i+1}/100",flush=True)
(OUT/'recommendation_raw.json').write_text(json.dumps(raw,ensure_ascii=False,indent=2),encoding='utf-8')
valid=[x for x in raw if x['response'] and x['response'].get('code')==0]; real=[x for x in valid if not x['response']['data']['parsedRequirement']['fallbackUsed']]
fields=['taskType','framework','trainingMethod','cudaRequired','multiGpuRequired']; reqm={}
for field in fields:
 rows=[]
 for x in real:
  idx=int(x['id'].split('-')[-1])-1; rows.append({'truth':req[idx]['groundTruth'][field],'pred':x['response']['data']['parsedRequirement']['requirement'].get(field)})
 reqm[field]=macro_class(rows,field) if rows else None
nums={}
for field in ['requiredGpuMemoryGb','minimumGpuCount','estimatedHours']:
 vals=[];hall=0;nulls=0
 for x in real:
  idx=int(x['id'].split('-')[-1])-1;t=req[idx]['groundTruth'][field];p=x['response']['data']['parsedRequirement']['requirement'].get(field)
  if t is None:nulls+=1;hall+=p not in (None,0)
  else:vals.append((t,p))
 nums[field]={'mae':mean([abs(a-b) for a,b in vals]),'exactMatchRate':mean([a==b for a,b in vals]),'hallucinatedFieldRate':hall/nulls if nulls else 0}
rm=[]
for x in valid:
 idx=int(x['id'].split('-')[-1])-1; pred=[z['resource']['id'] for z in x['response']['data']['recommendations']];rel=recgt[idx]['resourceRelevance'];rm.append(ranking_metrics(pred,rel,3))
metrics={'datasetSize':100,'realSamples':len(real),'fallbackRate':1-len(real)/100,'successRate':len(valid)/100,'classification':reqm,'numeric':nums,'recommendation':{'precisionAt3':mean([x['precision'] for x in rm]),'recallAt3':mean([x['recall'] for x in rm]),'ndcgAt3':mean([x['ndcg'] for x in rm]),'mrr':mean([x['rr'] for x in rm])},'latencyMs':{'average':mean(lat),'p95':pct(lat,.95)}}
(OUT/'requirement_metrics.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2),encoding='utf-8')

rag=json.loads((DATA/'rag_eval_v3.json').read_text(encoding='utf-8')); rr=[]; rlat=[]
for i,item in enumerate(rag):
 response,ms,error=call('/api/ai/chat',{'question':item['question'],'topK':5},token);rlat.append(ms);rr.append({'id':item['id'],'latencyMs':round(ms,2),'error':error,'response':response});print(f"rag {i+1}/{len(rag)}",flush=True)
(OUT/'rag_raw.json').write_text(json.dumps(rr,ensure_ascii=False,indent=2),encoding='utf-8')
answerable=[];reject=[]
for x,item in zip(rr,rag):
 data=x['response']['data'] if x['response'] and x['response'].get('code')==0 else None
 if item['answerable']:
  docs=[s['fileName'] for s in data['sources']] if data else []; rank=next((i+1 for i,d in enumerate(docs) if d==item['relevantDocument']),None);answerable.append(rank)
 else: reject.append(bool(data and ('没有足够信息' in data['answer'] or not data['sources'])))
ragm={'datasetSize':len(rag),'answerableCount':sum(x['answerable'] for x in rag),'unanswerableCount':sum(not x['answerable'] for x in rag),'retrieval':{'recallAt1':mean([r==1 for r in answerable]),'recallAt3':mean([r is not None and r<=3 for r in answerable]),'recallAt5':mean([r is not None and r<=5 for r in answerable]),'mrr':mean([1/r if r else 0 for r in answerable])},'unanswerableRejectionAccuracy':mean(reject),'answerAccuracy':'NOT_EVALUATED_REQUIRES_HUMAN_LABEL','faithfulness':'NOT_EVALUATED_REQUIRES_CLAIM_ANNOTATION','latencyMs':{'average':mean(rlat),'p95':pct(rlat,.95)}}
(OUT/'rag_metrics.json').write_text(json.dumps(ragm,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'requirement':metrics,'rag':ragm},ensure_ascii=False,indent=2))

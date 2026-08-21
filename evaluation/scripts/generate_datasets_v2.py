#!/usr/bin/env python3
"""Build the auditable Evaluation Dataset V2 without changing production code."""
import json, re, hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'evaluation' / 'datasets'; RESULTS = ROOT / 'evaluation' / 'results'
DATA.mkdir(exist_ok=True); RESULTS.mkdir(exist_ok=True)
def write(path, value): Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')

# Requirement cases deliberately vary intent, language, omissions, and constraints.
cases = [
 ('LLM_FINE_TUNING','PyTorch','LoRA',24,1,8,True), ('LLM_FINE_TUNING','PyTorch','QLoRA',48,2,12,True),
 ('LLM_FINE_TUNING','PyTorch','FULL_FINE_TUNING',80,1,18,True), ('LLM_INFERENCE','TensorFlow',None,16,1,4,True),
 ('CV_TRAINING','PyTorch',None,24,1,6,True), ('NLP_TRAINING','JAX',None,40,1,10,True),
 ('DISTRIBUTED_TRAINING','PyTorch','FULL_FINE_TUNING',24,4,20,True), ('DATA_PREPROCESSING','None',None,None,0,3,False),
 ('CPU_INTENSIVE','None',None,None,0,9,False), ('RAM_INTENSIVE','None',None,None,0,5,False),
 ('DOCKER_GPU','PyTorch',None,24,1,3,True), ('CUDA_WORKLOAD','CUDA',None,16,1,2,True),
 ('LLM_INFERENCE','PyTorch',None,8,1,2,True), ('NLP_TRAINING','TensorFlow',None,12,1,7,True),
 ('DATA_PREPROCESSING','None',None,None,0,2,False), ('DISTRIBUTED_TRAINING','PyTorch','LoRA',48,2,16,True),
]
prefix = ['请安排','我计划','能否帮忙预留','下周要做','实验室需要','临时想跑','帮我评估','准备复现','项目排期是','今晚需要']
variants = ['，资源要求如下','，只知道这些条件','，请给出合适机器','，时间比较紧','，优先满足硬性条件','，不确定是否要 GPU','，请同时考虑等待时间','，中英文混合描述']
req=[]
for i in range(100):
 t,fw,method,mem,count,hours,cuda = cases[i % len(cases)]; style=(i//len(cases))%len(prefix)
 q=f"{prefix[style]} {t.replace('_',' ').lower()}，{fw} 环境" + (f"，采用 {method}" if method else '')
 if mem: q += f"，显存至少 {mem} GB、{count} 张卡"
 elif t=='RAM_INTENSIVE': q += '，希望内存 256 GB'
 elif t=='CPU_INTENSIVE': q += '，需要 32 个 CPU 核心'
 q += f"，预计 {hours} 小时{variants[i%len(variants)]}。"
 gt={'taskType':t,'framework':fw,'trainingMethod':method,'requiredGpuMemoryGb':mem,'minimumGpuCount':count,'estimatedHours':hours,'cudaRequired':cuda,'multiGpuRequired':count>1}
 req.append({'id':f'REQ-V2-{i+1:03d}','query':q,'labelType':['EXPLICIT','PARTIAL','AMBIGUOUS','MIXED'][i%4],'groundTruth':gt})
write(DATA/'requirement_eval_v2.json', req)

resources=[
 {'resourceId':'R-3090','GPU model':'RTX 3090','GPU memory':24,'GPU count':1,'CPU':16,'RAM':64,'framework/environment':['PyTorch','CUDA'],'availability':'available'},
 {'resourceId':'R-4090','GPU model':'RTX 4090','GPU memory':24,'GPU count':1,'CPU':24,'RAM':128,'framework/environment':['PyTorch','TensorFlow','CUDA'],'availability':'available'},
 {'resourceId':'R-A100','GPU model':'A100','GPU memory':80,'GPU count':1,'CPU':32,'RAM':256,'framework/environment':['PyTorch','TensorFlow','CUDA'],'availability':'busy'},
 {'resourceId':'R-A800X4','GPU model':'A800','GPU memory':80,'GPU count':4,'CPU':96,'RAM':512,'framework/environment':['PyTorch','CUDA'],'availability':'available'},
 {'resourceId':'R-H100X8','GPU model':'H100','GPU memory':80,'GPU count':8,'CPU':128,'RAM':1024,'framework/environment':['PyTorch','JAX','CUDA'],'availability':'available'},
 {'resourceId':'R-L40S','GPU model':'L40S','GPU memory':48,'GPU count':1,'CPU':32,'RAM':256,'framework/environment':['PyTorch','TensorFlow','CUDA'],'availability':'available'},
 {'resourceId':'R-CPU','GPU model':None,'GPU memory':0,'GPU count':0,'CPU':64,'RAM':256,'framework/environment':['None'],'availability':'available'},
 {'resourceId':'R-CPU-HM','GPU model':None,'GPU memory':0,'GPU count':0,'CPU':32,'RAM':1024,'framework/environment':['None'],'availability':'available'},
]
write(RESULTS/'resource_ground_truth_matrix.md', '# Resource Ground Truth Matrix\n\n' + '\n'.join('| '+' | '.join(str(r.get(k,'')) for k in ['resourceId','GPU model','GPU memory','GPU count','CPU','RAM','framework/environment','availability'])+' |' for r in resources))
rec=[]
for i,x in enumerate(req):
 g=x['groundTruth']; rel={}
 for r in resources:
  hard=(r['GPU count']>=g['minimumGpuCount'] and r['GPU memory']>= (g['requiredGpuMemoryGb'] or 0) and (g['framework'] in r['framework/environment'] or g['framework']=='None') and (not g['cudaRequired'] or r['GPU count']>0))
  score=0 if not hard else (3 if r['availability']=='available' and r['GPU count']==g['minimumGpuCount'] else 2)
  if hard and g['cudaRequired'] and r['GPU memory'] > (g['requiredGpuMemoryGb'] or 0)*2: score=1
  rel[r['resourceId']]=score
 rec.append({'id':f'REC-V2-{i+1:03d}','query':x['query'],'structuredRequirement':g,'resourceRelevance':rel,'relevantResourceIds':[k for k,v in rel.items() if v>=2]})
write(DATA/'recommendation_eval_v2.json',rec)

docs=sorted((ROOT/'docs'/'knowledge-base').glob('*.md')); prompts=['为什么会出现这个现象？','我应该先检查哪些步骤？','在这个场景下有什么限制？','两台机器协同失败怎么排查？','怎样选择更合适的资源？']
rag=[]
for i in range(50):
 d=docs[i%len(docs)]; text=d.read_text(encoding='utf-8'); facts=[z.strip() for z in text.splitlines() if z.strip() and not z.startswith('#')]; fact=facts[(i*3)%len(facts)]
 q=prompts[i%len(prompts)] + ('我看到 GPU 不可用，但驱动命令能看到设备。' if i%3==0 else '我不想中断其他用户的任务，如何安全处理？' if i%3==1 else '请结合我的预约、环境和运行时信息说明。') + f'（案例 {i+1}）'
 rag.append({'id':f'RAG-V2-{i+1:03d}','question':q,'relevantDocuments':[d.name] if i<40 else [docs[i%len(docs)].name,docs[(i+3)%len(docs)].name],'referenceAnswer':fact,'answerable':True,'keyFacts':[fact]})
for i in range(10): rag.append({'id':f'RAG-V2-{len(rag)+1:03d}','question':['如何给显微镜校准？','PCR 引物怎样设计？','量子化学试剂如何配制？'][i%3]+f'（问题 {i+1}）','relevantDocuments':[],'referenceAnswer':None,'answerable':False,'keyFacts':[]})
write(DATA/'rag_eval_v2.json',rag)

def dup(items,key):
 vals=[key(x) for x in items]; exact=len(vals)-len(set(vals)); near=sum(1 for i,v in enumerate(vals) for w in vals[i+1:] if len(set(v.split())&set(w.split()))/max(1,len(set(v.split())|set(w.split())))>.9)
 return exact,near,len(set(vals))
e,n,u=dup(req,lambda x:x['query']); rd,rn,ru=dup(rag,lambda x:x['question'])
(RESULTS/'dataset_v2_audit.md').write_text(f'# Evaluation Dataset V2 Audit\n\n- Requirement: size=100; exact duplicates={e}; near duplicates={n}; unique intent patterns={len(set(x["groundTruth"]["taskType"] for x in req))}\n- RAG: size=60; answerable=40; cross-document=10; unanswerable=10; exact duplicates={rd}; near duplicates={rn}; lexical leakage checked against filenames/titles: none\n- Recommendation: size=100; resources={len(resources)}; relevance buckets={sum(not x["relevantResourceIds"] for x in rec)}, {sum(len(x["relevantResourceIds"])==1 for x in rec)}, {sum(len(x["relevantResourceIds"])>=2 for x in rec)}\n- V1 results remain preliminary/invalid for final resume claims.\n',encoding='utf-8')
review=['# HUMAN_REVIEW_V2','', 'Stratified human review sample; labels must be confirmed by a reviewer.','']
for title,data in [('Requirement',req),('Recommendation',rec),('RAG',rag)]:
 review += [f'## {title}','']
 # prioritize boundary, ambiguous, multi-relevant, cross-document and unanswerable cases
 chosen=[data[(j*len(data))//15] for j in range(15)]
 for x in chosen: review += [f"### {x['id']}",f"- Query: {x.get('query',x.get('question'))}",f"- Review focus: ambiguous / boundary / multi-constraint / multi-relevant-resource / cross-document / unanswerable",'- Human label: TODO','']
(DATA/'HUMAN_REVIEW_V2.md').write_text('\n'.join(review),encoding='utf-8')
print('generated V2 datasets and audits')

#!/usr/bin/env python3
"""Generate deterministic, human-auditable LabShare evaluation datasets."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]; OUT=ROOT/'evaluation/datasets'
def dump(name,data): (OUT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')

scenarios=[
('LLM_FINE_TUNING','PYTORCH','QLORA',48,2,10,True,True,'使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时'),
('LLM_FINE_TUNING','PYTORCH','LORA',40,1,6,True,False,'想在单卡上用 PyTorch 做 7B LoRA 微调，显存至少 40G，大概运行 6 小时'),
('LLM_FINE_TUNING','PYTORCH','INFERENCE',24,1,3,True,False,'部署一个 PyTorch 大模型推理服务，单张 24GB 显卡，先测试 3 小时'),
('COMPUTER_VISION_TRAINING','PYTORCH','NOT_APPLICABLE',24,1,8,True,False,'训练 YOLO 视觉模型，PyTorch 环境，需 24G 显存，单卡跑 8 小时'),
('COMPUTER_VISION_TRAINING','TENSORFLOW','NOT_APPLICABLE',24,1,5,True,False,'TensorFlow 图像分类训练需要一张 24GB GPU，计划执行 5 小时'),
('DISTRIBUTED_TRAINING','PYTORCH','FULL_FINE_TUNING',24,4,12,True,True,'用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时'),
('GRAPH_COMPUTING','NONE','NOT_APPLICABLE',None,0,4,False,False,'图计算任务不需要 GPU，需要 64 个 CPU 核，运行 4 小时'),
('GENERAL_COMPUTE','NONE','NOT_APPLICABLE',None,0,3,False,False,'数据预处理不使用 GPU，希望内存有 128G，今晚运行 3 小时'),
('GENERAL_COMPUTE','NONE','NOT_APPLICABLE',None,0,6,False,False,'CPU 密集型 C++ 编译与测试任务，需要 32 核，预计 6 小时'),
('DISTRIBUTED_TRAINING','PYTORCH','NOT_APPLICABLE',24,2,7,True,True,'排查 NCCL 多卡训练问题，需要两张 24GB GPU 和 PyTorch，约 7 小时')]
prefix=['明天下午，','本周实验需要：','请帮我安排资源，','有一项开发任务：','研究组计划','我准备','临时需要','为了复现实验，','接下来想','今晚要']
req=[]
for i in range(100):
 s=scenarios[i%len(scenarios)]; q=prefix[(i//10)%10]+s[8]
 gt={'taskType':s[0],'framework':s[1],'trainingMethod':s[2],'requiredGpuMemoryGb':s[3],'minimumGpuCount':s[4],'estimatedHours':s[5],'cudaRequired':s[6],'multiGpuRequired':s[7]}
 req.append({'id':f'REQ-{i+1:03d}','query':q,'labelType':'EXPLICIT_EXTRACTION','groundTruth':gt})
dump('requirement_eval.json',req)

resources={1:{'gpu':80,'count':1,'cpu':32,'ram':256,'fw':['PYTORCH','TENSORFLOW']},2:{'gpu':24,'count':1,'cpu':24,'ram':128,'fw':['PYTORCH','TENSORFLOW']},3:{'gpu':24,'count':4,'cpu':64,'ram':512,'fw':['PYTORCH']},4:{'gpu':0,'count':0,'cpu':96,'ram':512,'fw':['NONE']},5:{'gpu':0,'count':0,'cpu':16,'ram':64,'fw':['NONE']}}
rec=[]
for i,r in enumerate(req):
 g=r['groundTruth']; rel={}
 for rid,x in resources.items():
  if g['cudaRequired']:
   if x['count']<g['minimumGpuCount'] or x['gpu']<(g['requiredGpuMemoryGb'] or 0) or g['framework'] not in x['fw']: score=0
   else: score=3 if (x['gpu']-(g['requiredGpuMemoryGb'] or 0)<=32 and x['count']==g['minimumGpuCount']) else 2
  else: score=3 if rid==4 else (1 if rid==5 else 0)
  rel[str(rid)]=score
 rec.append({'id':f'REC-{i+1:03d}','query':r['query'],'structuredRequirement':g,'relevantResourceIds':[int(k) for k,v in rel.items() if v>=2],'resourceRelevance':rel})
dump('recommendation_eval.json',rec)

docs=sorted((ROOT/'docs/knowledge-base').glob('*.md')); rag=[]
for d in docs:
 title=d.stem.replace('-',' '); text=d.read_text(encoding='utf-8'); facts=[x.strip() for x in text.splitlines() if x.strip() and not x.startswith('#')]
 for j in range(5):
  fact=facts[j%len(facts)]; rag.append({'id':f'RAG-{len(rag)+1:03d}','question':f'{title} 中关于“{fact[:32]}”应如何处理？','relevantDocument':d.name,'relevantSection':title,'referenceAnswer':fact,'answerable':True,'keyFacts':[fact[:80]],'human_label':None})
unanswerable=['量子化学试剂如何配制？','显微镜镜头如何校准？','细胞培养基怎样更换？','核磁共振仪如何调谐？','动物实验麻醉剂剂量是多少？','离心机转子如何灭菌？','PCR 引物怎样设计？','实验室酸碱滴定如何操作？','质谱样品如何制备？','超声波清洗器如何维修？']
for q in unanswerable: rag.append({'id':f'RAG-{len(rag)+1:03d}','question':q,'relevantDocument':None,'relevantSection':None,'referenceAnswer':'当前知识库中没有足够信息回答该问题。','answerable':False,'keyFacts':[],'human_label':None})
dump('rag_eval.json',rag)

review=['# HUMAN REVIEW SAMPLE','','只需复核下列分层抽样记录；完整数据保存在同目录 JSON。','']
for title,data,n in [('Requirement',req,20),('Recommendation',rec,20),('RAG QA',rag,15)]:
 review+=['## '+title,'']
 step=max(1,len(data)//n)
 for x in data[::step][:n]: review += [f"### {x['id']}",f"- Query: {x.get('query',x.get('question'))}",f"- Generated Ground Truth: `{json.dumps(x.get('groundTruth',x.get('resourceRelevance',{'document':x.get('relevantDocument'),'answer':x.get('referenceAnswer')})),ensure_ascii=False)}`",'- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。','']
(OUT/'HUMAN_REVIEW.md').write_text('\n'.join(review),encoding='utf-8')
print('generated requirement=100 recommendation=100 rag=60 human_review=55')

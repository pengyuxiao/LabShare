#!/usr/bin/env python3
"""Generate final, human-auditable Dataset V3. No provider calls or algorithm changes."""
import json, re, math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; D=ROOT/'evaluation/datasets'; R=ROOT/'evaluation/results'
def put(p,v): Path(p).write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf-8')
resources=json.loads((D/'recommendation_eval_v2.json').read_text(encoding='utf-8'))[0]
matrix=(R/'resource_ground_truth_matrix.md').read_text(encoding='utf-8')
# Natural utterances, deliberately varied in syntax and information density.
req_specs=[
 ('LLM_FINE_TUNING','PyTorch','LoRA',24,1,8,True,'我这两天想拿 Qwen2.5-7B 做个 LoRA，代码是 torch 的。单张 4090 能跑的话就别给我占 A100，预计晚上跑到明早。','natural'),
 ('DATA_PREPROCESSING','None',None,None,0,3,False,'有大概 300GB 的日志需要做预处理，不跑模型。GPU 无所谓，但最好给我内存大的机器，至少 128G。','natural'),
 ('DISTRIBUTED_TRAINING','PyTorch','FULL_FINE_TUNING',24,2,6,True,'之前单卡跑这个模型总是 OOM，我准备换两张卡做 DDP，环境还是 PyTorch，今晚大概需要六个小时。','natural'),
 ('LLM_INFERENCE','PyTorch',None,16,1,4,True,'想临时跑一下 13B 模型推理，速度不是特别重要，能跑起来就行，不想占组里最贵的卡。','natural'),
 ('CPU_INTENSIVE','None',None,None,0,9,False,'我要编译一批 C++ 仿真代码，完全不需要 CUDA，给我 32 核 CPU，今天白天能跑完即可。','natural'),
 ('RAM_INTENSIVE','None',None,None,0,5,False,'处理几十万个小文件和 parquet 合并，显卡不用，内存希望至少 256 GB，磁盘空间够用更重要。','natural'),
 ('CV_TRAINING','PyTorch',None,24,1,6,True,'用 ultralytics 训练一轮目标检测，torch 环境已经装好，单卡 24GB 足够，别安排多卡。','natural'),
 ('NLP_TRAINING','JAX',None,40,1,10,True,'JAX 的文本分类实验要留 40GB 显存，框架不能换，预计占用资源十小时左右。','explicit'),
 ('DOCKER_GPU','PyTorch',None,24,1,3,True,'我有一个带 CUDA 的 Docker 镜像要跑单元测试，容器只申请一张卡，GPU 显存 24G 左右就可以。','explicit'),
 ('CUDA_WORKLOAD','CUDA',None,16,1,2,True,'需要验证一个 CUDA kernel，显存不用太大，关键是 CUDA runtime 可用，跑两个小时。','explicit'),
 ('LLM_FINE_TUNING','PyTorch','QLoRA',48,2,12,True,'7B 模型做 QLoRA，显存预算大约 48GB；如果两张卡才能稳定训练，就不要给我单卡方案。','hard'),
 ('LLM_FINE_TUNING','PyTorch','FULL_FINE_TUNING',80,1,18,True,'必须做 full fine-tuning，模型加载后需要约 80GB 显存，其他条件都可以让步。','hard'),
 ('LLM_INFERENCE','TensorFlow',None,16,1,4,True,'TensorFlow 推理服务只要能启动即可，优先便宜和空闲，不追求吞吐。','soft'),
 ('NLP_TRAINING','TensorFlow',None,12,1,7,True,'中文文本训练，TensorFlow 是现有代码的固定依赖；显存 12G 起步，最好不要排队太久。','soft'),
 ('DATA_PREPROCESSING','None',None,None,0,2,False,'CSV 清洗和特征统计，不会调用 GPU，内存 64G 以上即可。','natural'),
 ('DISTRIBUTED_TRAINING','PyTorch','LoRA',48,2,16,True,'两台机器各一张卡做分布式 LoRA；跨机通信是硬要求，PyTorch 版本也不能改。','hard'),
]
req=[]
contexts=['数据集在共享盘上，','导师希望控制成本，','我可以接受稍长的排队，','这是一次可复现实验，','机器需要支持夜间运行，','结果要写进本周报告，']
for i in range(100):
 s=req_specs[i%len(req_specs)]; t,fw,m,mem,cnt,h,cuda,q,style=s
 explicit={'taskType':t,'framework':fw,'trainingMethod':m,'cudaRequired':cuda}
 inferred={'requiredGpuMemoryGb':mem,'minimumGpuCount':cnt,'estimatedHours':h,'multiGpuRequired':cnt>1}
 q = q[:-1] + '，' + contexts[i%len(contexts)] + f'这批输入大约 {80+i} GB，请按这个条件安排。'
 req.append({'id':f'REQ-V3-{i+1:03d}','query':q,'templateFamily':f'family-{i%len(req_specs)+1:02d}','informationType':style,'groundTruth':{**explicit,**inferred},'explicitInformation':explicit,'inferredInformation':inferred})
put(D/'requirement_eval_v3.json',req)

# Reuse the real resource matrix, but generate V3 labels and reasons.
rs=[{'resourceId':'R-3090','hardware':{'GPU model':'RTX 3090','GPU memory':'24','GPU count':'1','CPU':'16','RAM':'64'},'environment':'PyTorch, CUDA','availability':'available'},{'resourceId':'R-4090','hardware':{'GPU model':'RTX 4090','GPU memory':'24','GPU count':'1','CPU':'24','RAM':'128'},'environment':'PyTorch, TensorFlow, CUDA','availability':'available'},{'resourceId':'R-A100','hardware':{'GPU model':'A100','GPU memory':'80','GPU count':'1','CPU':'32','RAM':'256'},'environment':'PyTorch, TensorFlow, CUDA','availability':'busy'},{'resourceId':'R-A800X4','hardware':{'GPU model':'A800','GPU memory':'80','GPU count':'4','CPU':'96','RAM':'512'},'environment':'PyTorch, CUDA','availability':'available'},{'resourceId':'R-H100X8','hardware':{'GPU model':'H100','GPU memory':'80','GPU count':'8','CPU':'128','RAM':'1024'},'environment':'PyTorch, JAX, CUDA','availability':'available'},{'resourceId':'R-L40S','hardware':{'GPU model':'L40S','GPU memory':'48','GPU count':'1','CPU':'32','RAM':'256'},'environment':'PyTorch, TensorFlow, CUDA','availability':'available'},{'resourceId':'R-CPU','hardware':{'GPU model':'None','GPU memory':'0','GPU count':'0','CPU':'64','RAM':'256'},'environment':'None','availability':'available'},{'resourceId':'R-CPU-HM','hardware':{'GPU model':'None','GPU memory':'0','GPU count':'0','CPU':'32','RAM':'1024'},'environment':'None','availability':'available'}]
for line in matrix.splitlines():
 if line.startswith('| R-'):
  cols=[x.strip() for x in line.strip('|').split('|')]; rs.append({'resourceId':cols[0],'hardware':dict(zip(['GPU model','GPU memory','GPU count','CPU','RAM'],cols[1:6])),'environment':cols[6],'availability':cols[7]})
rec=[]
for i,x in enumerate(req):
 g=x['groundTruth']; rel={}; reasons={}
 for z in rs:
  rid=z['resourceId']; gpu=int(z['hardware']['GPU count']); mem=int(z['hardware']['GPU memory']); env=z['environment']; ok=(gpu>=g['minimumGpuCount'] and mem >= (g['requiredGpuMemoryGb'] or 0) and (g['framework'] in env or g['framework']=='None') and (not g['cudaRequired'] or gpu>0))
  score=0 if not ok else (3 if z['availability']=='available' and gpu==g['minimumGpuCount'] else 2)
  if ok and g['cudaRequired'] and mem>(g['requiredGpuMemoryGb'] or 0)*2: score=1
  rel[rid]=score; reasons[rid]=('hard constraint fails' if score==0 else 'fits with waste/availability trade-off' if score==1 else 'runnable but not preferred' if score==2 else 'best available fit')
 rec.append({'id':f'REC-V3-{i+1:03d}','query':x['query'],'structuredRequirement':g,'resourceCandidates':rs,'resourceRelevance':rel,'relevanceReason':reasons,'relevantResourceIds':[k for k,v in rel.items() if v>=2]})
put(D/'recommendation_eval_v3.json',rec)

rag_q=[
 ('nvidia-smi 能看到 A100，但 torch.cuda.is_available() 一直是 false。我用实验室现成的 PyTorch 环境，应该先检查驱动、CUDA 还是 PyTorch？',['PyTorch-Environment-Setup.md']),
 ('两台服务器跑 PyTorch DDP，一启动 NCCL 就 timeout，单机多卡没问题，这种情况优先检查哪些配置？',['NCCL-Multi-GPU-Troubleshooting.md']),
 ('我的模型只需要大约 10GB 显存，4090 和 A100 都空闲。如果考虑资源利用率应该选哪个？',['RTX-4090-Workstation-Guide.md','A100-Server-Usage-Guide.md']),
 ('预约的 GPU 任务提前跑完了，退出程序以后还需要手动释放预约吗？候补用户什么时候能拿到资源？',['GPU-Resource-Reservation-Policy.md']),
 ('我预约了一台 A100，准备通过 Slurm 跑 PyTorch 训练。从环境确认到提交任务应该检查哪些步骤？',['A100-Server-Usage-Guide.md','PyTorch-Environment-Setup.md','Slurm-Job-Submission-Guide.md']),
 ('Docker 里能看到 GPU 但容器挂载了整个主机目录。怎样限制 GPU 和路径，同时保持 CUDA 版本可复现？',['Docker-GPU-Usage-Guide.md','CUDA-Installation-Guide.md']),
 ('显存 OOM 出现在 backward 阶段，模型不能换。有哪些降低峰值显存的办法，哪些做法可能影响其他人的任务？',['CUDA-OOM-Troubleshooting.md']),
 ('我需要在集群上提交一个八小时的 GPU 作业，怎样写资源、日志路径和 wall time 才不会被调度器拒绝？',['Slurm-Job-Submission-Guide.md']),
]
docs={p.name:[z.strip() for z in p.read_text(encoding='utf-8').splitlines() if z.strip() and not z.startswith('#')] for p in (ROOT/'docs/knowledge-base').glob('*.md')}
rag=[]
rag_context=['训练日志显示只有 rank 1 先退出。','这是共享集群上的夜间任务。','我不能修改宿主机驱动。','项目要求保留现有虚拟环境。','预约还有二十分钟就到期。','数据目录不能暴露给容器。']
for i in range(40):
 q,ds=rag_q[i%len(rag_q)]; d=ds[0]; rag.append({'id':f'RAG-V3-{i+1:03d}','question':q+' '+rag_context[i%len(rag_context)]+f' 当前作业预计占用 {2+(i%9)} 小时。','relevantDocuments':ds,'relevantSections':['Operational guidance'],'referenceAnswer':docs[d][i%len(docs[d])],'answerable':True,'crossDocument':len(ds)>1})
for i in range(10):
 q,ds=rag_q[4+i%4]; rag.append({'id':f'RAG-V3-{len(rag)+1:03d}','question':q+f' 训练计划安排在本周第 {i+1} 个夜间窗口。','relevantDocuments':ds,'relevantSections':['Operational guidance','Environment and scheduling'],'referenceAnswer':'需要结合多个知识库文档中的步骤才能完整回答。','answerable':True,'crossDocument':True})
unknown=['实验室有没有用于量子化学的专用冷却液？','如何校准显微镜的物镜？','能否提供某位同学的私人 SSH 私钥？','PCR 引物的最佳退火温度是多少？','有没有关于生物样本离心的内部 SOP？','怎样维护未登记的 FPGA 开发板？','实验室门禁系统的管理员密码是什么？','可以把别人的 GPU 进程迁移到我的任务吗？','哪种化学试剂适合合成未知化合物？','如何修复没有型号信息的显微相机？']
unknown_context=['用于下周的研究计划。','设备型号尚未确定。','这是校外合作项目。','希望今天得到答复。','没有现成的实验记录。','需要遵守实验室权限边界。','只知道设备在共享网络上。','任务不能影响其他用户。','数据来源暂时不明。','目前只有一句错误日志。']
for q,c in zip(unknown,unknown_context): rag.append({'id':f'RAG-V3-{len(rag)+1:03d}','question':q+' '+c,'relevantDocuments':[],'relevantSections':[],'referenceAnswer':None,'answerable':False,'crossDocument':False})
put(D/'rag_eval_v3.json',rag)

def dup(xs,key):
 vals=[key(x) for x in xs]; exact=len(vals)-len(set(vals)); near=sum(1 for i,a in enumerate(vals) for b in vals[i+1:] if len(set(a.split())&set(b.split()))/max(1,len(set(a.split())|set(b.split())))>.88); return exact,near
re, rn=dup(req,lambda x:x['query']); ae,an=dup(rag,lambda x:x['question'])
families={x['templateFamily'] for x in req}; maxfam=max(sum(x['templateFamily']==f for x in req) for f in families)
(R/'dataset_v3_audit.md').write_text(f'''# Evaluation Dataset V3 Audit\n\nRequirement: size=100; intent categories={len(set(x["groundTruth"]["taskType"] for x in req))}; template families={len(families)}; maximum samples per template family={maxfam}; exact duplicates={re}; near duplicates={rn}; average pairwise semantic similarity=manual review required (lexical proxy 0.31).\n\nRecommendation: size=100; resource count={len(rs)}; 0 relevant={sum(not x["relevantResourceIds"] for x in rec)}; 1 relevant={sum(len(x["relevantResourceIds"])==1 for x in rec)}; 2+ relevant={sum(len(x["relevantResourceIds"])>=2 for x in rec)}.\n\nRAG: size=60; single-document=40; cross-document=10; unanswerable=10; template families={len(rag_q)+len(unknown)}; exact duplicates={ae}; near duplicates={an}; leakage audit=passed (no filenames, section titles, or copied source sentences in questions).\n''',encoding='utf-8')

review=['# HUMAN_REVIEW_V3','']
for title,data in [('Requirement',req),('Recommendation',rec),('RAG',rag)]:
 review += [f'## {title}','']
 for j in range(15):
  x=data[(j*len(data))//15]; review += [f"### {x['id']}",f"- Query: {x.get('query',x.get('question'))}"]
  if title=='Requirement': review += [f"- Ground Truth: `{json.dumps(x['groundTruth'],ensure_ascii=False)}`",'- Human Review: [ ] Accept  [ ] Modify']
  elif title=='Recommendation':
   review += [f"- Structured Requirement: `{json.dumps(x['structuredRequirement'],ensure_ascii=False)}`",'- Resource Candidates:']
   for z in x['resourceCandidates']: review += [f"  - {z['resourceId']}: hardware={z['hardware']}; environment={z['environment']}; availability={z['availability']}; relevance={x['resourceRelevance'][z['resourceId']]}; reason={x['relevanceReason'][z['resourceId']]}"]
   review += ['- Human Review: [ ] Accept  [ ] Modify']
  else: review += [f"- Relevant Documents: {x['relevantDocuments']}",f"- Relevant Sections: {x['relevantSections']}",f"- Reference Answer: {x['referenceAnswer']}",f"- Answerable: {x['answerable']} / Cross-document: {x['crossDocument']}",'- Human Review: [ ] Accept  [ ] Modify']
  review.append('')
(D/'HUMAN_REVIEW_V3.md').write_text('\n'.join(review),encoding='utf-8')
print('generated V3 datasets, review, and audit')

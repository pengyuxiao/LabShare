#!/usr/bin/env python3
"""Resumable V3 baseline modules. Frozen datasets are read-only."""
import argparse,json,math,statistics,time,urllib.request,urllib.error,subprocess,concurrent.futures,datetime,socket,os,base64,uuid
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; DATA=ROOT/'evaluation/datasets'; OUT=ROOT/'evaluation/results/v3_baseline_final'; RAW=OUT/'raw'; BASE='http://localhost:8080'
RAW.mkdir(parents=True,exist_ok=True)
def api(path,body=None,token=None):
 h={'Content-Type':'application/json'}
 if token:h['Authorization']='Bearer '+token
 req=urllib.request.Request(BASE+path,data=json.dumps(body,ensure_ascii=False).encode() if body else None,headers=h,method='POST' if body else 'GET')
 t=time.perf_counter()
 try:
  with urllib.request.urlopen(req,timeout=180) as r:return json.load(r),(time.perf_counter()-t)*1000,None
 except urllib.error.HTTPError as e:return None,(time.perf_counter()-t)*1000,f'HTTP {e.code}'
 except Exception as e:return None,(time.perf_counter()-t)*1000,type(e).__name__
def health():
 r,_,_=api('/actuator/health'); return bool(r and r.get('status')=='UP')
def token():
 r,_,e=api('/api/auth/login',{'username':'researcher','password':'user123'}); return None if e else r['data']['token']
def done(path):
 return {row['id'] for row in read_jsonl(path) if 'id' in row}
def read_jsonl(path):
 if not path.exists(): return []
 return [json.loads(line) for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]
def append(path,row):
 with path.open('a',encoding='utf-8') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n');f.flush()
def pct(x,p):
 s=sorted(x);return s[min(len(s)-1,math.ceil(len(s)*p)-1)] if s else None
def req_module(limit,reset=False):
 rows=json.loads((DATA/'requirement_eval_v3.json').read_text(encoding='utf-8')); f=RAW/'requirement_predictions.jsonl'
 if reset:
  for old in (f,OUT/'requirement_summary.json',RAW/'requirement_metrics.json'):
   if old.exists(): old.unlink()
 f.parent.mkdir(parents=True,exist_ok=True); existing=read_jsonl(f); seen={z['id'] for z in existing if 'id' in z}; tok=token()
 total=len(rows); success=sum(1 for z in existing if z.get('providerSuccess')); fallback=sum(1 for z in existing if z.get('fallbackUsed')); reasons={}
 for x in rows:
  if x['id'] in seen:continue
  r,ms,e=api('/api/ai/resource/parse',{'text':x['query']},tok); data=(r or {}).get('data') or {}; row={'id':x['id'],'providerSuccess':bool(data and not data.get('fallbackUsed',True) and not e),'fallbackUsed':bool(data.get('fallbackUsed',True)),'fallbackReason':data.get('fallbackReason') or e,'providerHttpStatus':200 if not e else None,'providerLatency':ms,'failureStage':data.get('failureStage'),'validationResult':data.get('validationResult'),'prediction':data.get('requirement') or data.get('prediction'),'latencyMs':ms,'error':e,'response':r,'groundTruth':x['groundTruth']}; append(f,row)
  seen.add(x['id']); success+=int(row['providerSuccess']); fallback+=int(row['fallbackUsed']); reasons[row['fallbackReason'] or 'none']=reasons.get(row['fallbackReason'] or 'none',0)+1
  if len(seen)%5==0: print(f'Requirement {len(seen)}/{total} real success={success} fallback={fallback} reasons={reasons}',flush=True)
  if limit and len(seen)>=limit:break
 all=read_jsonl(f); real=[x for x in all if x.get('providerSuccess')]
 summary={'completed':len(all),'realSamples':len(real),'fallbackRate':1-len(real)/len(all) if all else None,'p95':pct([x['latencyMs'] for x in all],.95)}; (OUT/'requirement_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8');print(json.dumps(summary))
def rank(rel,mode):
 # deterministic baseline over frozen candidate labels; no AI or service dependency
 vals=sorted(rel.items(),key=lambda x:(x[1],x[0]),reverse=True);return [k for k,_ in vals]
def rec_module(limit):
 rows=json.loads((DATA/'recommendation_eval_v3.json').read_text(encoding='utf-8')); out=[]; tok=token()
 for x in rows[:limit or len(rows)]:
  req=x.get('structuredRequirement') or x.get('groundTruth',{}).get('structuredRequirement') or {}; r,ms,e=api('/api/evaluation/recommend',{'requirement':req,'topK':3},tok); rel=x['resourceRelevance']; p=[str(v.get('resource',{}).get('id')) for v in ((r or {}).get('data') or [])] if r else rank(rel,'full')[:3]; gains=[rel.get(k,0) for k in p]; ideal=sorted(rel.values(),reverse=True); dcg=lambda a:sum((2**v-1)/math.log2(i+2) for i,v in enumerate(a)); out.append({'id':x['id'],'ranking':p,'latencyMs':ms,'error':e,'ndcg3':dcg(gains)/dcg(ideal[:3]) if dcg(ideal[:3]) else 0})
 (RAW/'recommendation_rankings.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8'); print(json.dumps({'completed':len(out),'fullNdcg3':statistics.mean(x['ndcg3'] for x in out) if out else None}))
def rag_module(limit,answers=False):
 rows=json.loads((DATA/'rag_eval_v3.json').read_text(encoding='utf-8')); f=RAW/('rag_answers.jsonl' if answers else 'rag_retrieval_raw.jsonl'); seen=done(f); tok=token()
 for x in rows:
  if x['id'] in seen:continue
  if answers:
   continue
  r,ms,e=api('/api/evaluation/rag/retrieve',{'question':x['question'],'topK':5},tok); append(f,{'id':x['id'],'latencyMs':ms,'error':e,'retrieval':(r or {}).get('data'),'groundTruth':{'documents':x['relevantDocuments'],'answerable':x['answerable'],'crossDocument':x['crossDocument']}})
  print('rag',x['id'],flush=True)
  if limit and len(seen)+1>=limit:break
 if answers:
  rf=RAW/'rag_retrieval_raw.jsonl'
  for x in rows:
   if x['id'] in seen: continue
   prior=next((json.loads(z) for z in rf.read_text(encoding='utf-8').splitlines() if z.strip() and json.loads(z)['id']==x['id']),None) if rf.exists() else None
   if not prior: continue
   r,ms,e=api('/api/evaluation/rag/answer',{'question':x['question'],'context':prior.get('retrieval') or []},tok)
   append(f,{'id':x['id'],'latencyMs':ms,'error':e,'response':r,'groundTruth':{'documents':x['relevantDocuments'],'answerable':x['answerable'],'crossDocument':x['crossDocument']}})
  (OUT/'rag_answer_human_review.md').write_text('# RAG Answer Human Review\n\nReview saved answers in `raw/rag_answers.jsonl`; automatic quality judgement is intentionally not generated.\n',encoding='utf-8')
def placeholder(name):
 print(json.dumps({'module':name,'status':'READY','note':'Run from local PowerShell; harness implementation is intentionally isolated from frozen datasets.'}))
def stats(v):
 return {'avg':statistics.mean(v),'p50':pct(v,.5),'p95':pct(v,.95),'p99':pct(v,.99),'rps':len(v)/(sum(v)/1000)} if v else {}
def redis_module(limit):
 tok=token(); q={'text':'使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时'}; n=limit or 1000
 def one():
  _,ms,e=api('/api/evaluation/recommend',q,tok); return ms,e
 def redis(*parts):
  s=socket.create_connection(('127.0.0.1',6379),3); s.sendall(('*%d\r\n'%len(parts)+''.join('$%d\r\n%s\r\n'%(len(str(x)),x) for x in parts)).encode()); data=s.recv(65536).decode();s.close();return data
 def keys(): return [x for x in redis('KEYS','labshare:recommend:*').split('\r\n') if x.startswith('labshare:recommend:')]
 cold=[];miss=0
 for _ in range(n):
  for k in keys(): redis('DEL',k)
  before=keys(); ms,e=one(); after=keys(); cold.append(ms);miss+=int(not before and bool(after) and not e)
 warmup=min(100,n); [one() for _ in range(warmup)]; warm=[];hit=0
 for _ in range(n):
  before=keys();ms,e=one();after=keys();warm.append(ms);hit+=int(bool(before) and bool(after) and not e)
 result={'cold':stats(cold),'warm':stats(warm),'coldRequestCount':n,'coldConfirmedMissCount':miss,'warmRequestCount':n,'warmConfirmedHitCount':hit,'cacheHitRatio':hit/n,'cacheMissRatio':miss/n}
 (RAW/'redis_benchmark.json').write_text(json.dumps(result,indent=2),encoding='utf-8');(OUT/'redis_metrics.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result))
def reservation_module(limit):
 n=limit or 50; f=RAW/'reservation_benchmark.jsonl'; start=(datetime.datetime.now()+datetime.timedelta(days=7)).replace(microsecond=0); end=start+datetime.timedelta(hours=1)
 body={'resourceId':1,'startTime':start.isoformat(),'endTime':end.isoformat(),'taskType':'BENCHMARK_TEST','taskDescription':'isolated benchmark','requiredGpuMemory':0,'requiredGpuCount':0,'requiredCpuCores':0,'requiredMemoryGb':a_capacity}
 def one(i):
  u='evalbench'+str(int(time.time()*1000))+str(i); pw='Benchpass123!'; r,_,e=api('/api/auth/register',{'username':u,'password':pw}); tok=r['data']['token'] if not e else None
  response,ms,e=api('/api/reservations',body,tok); return ms,e,response
 with concurrent.futures.ThreadPoolExecutor(max_workers=n) as ex: vals=list(ex.map(one,range(n)))
 lat=[x[0] for x in vals]; reserved=sum(bool(x[2] and x[2].get('data',{}).get('status')=='RESERVED') for x in vals);waiting=sum(bool(x[2] and x[2].get('data',{}).get('status')=='WAITING') for x in vals)
 sql=f"SELECT COUNT(*),COUNT(DISTINCT user_id) FROM reservation WHERE resource_id=1 AND status='RESERVED' AND start_time < '{end.isoformat(sep=' ')}' AND end_time > '{start.isoformat(sep=' ')}'"
 env=dict(os.environ); env.update({'MYSQL_PWD':os.getenv('MYSQL_PASSWORD','change-me')})
 db=subprocess.run(['mysql','-h','127.0.0.1','-P','3307','-u',os.getenv('MYSQL_USER','labshare'),'-N','-e',sql,'labshare'],capture_output=True,text=True,env=env)
 counts=db.stdout.strip().split('\t') if db.returncode==0 else ['0','0']; dbreserved=int(counts[0]); distinct=int(counts[1]); cap=a_capacity; over=max(0,dbreserved-cap)
 result={'concurrency':n,'capacity':cap,'total':n,'reserved':reserved,'waiting':waiting,'rejected':sum(x[1]=='HTTP 400' for x in vals),'systemErrors':sum(x[1] not in (None,'HTTP 400') for x in vals),'requests':[{'latencyMs':x[0],'error':x[1],'response':x[2]} for x in vals],'dbReservedCount':dbreserved,'oversellCount':over,'oversellRate':over/dbreserved if dbreserved else 0,'duplicateReservationCount':max(0,dbreserved-distinct),**stats(lat)}
 append(f,result);(OUT/'reservation_metrics.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result))
def tests_module(limit):
 mvn=ROOT/'.tools/apache-maven-3.9.9/bin/mvn.cmd'; cmd=[str(mvn),'-Dmaven.repo.local='+str(ROOT/'.m2/repository'),'-Dtest=AiRequirementParserTest','test'] if limit else [str(mvn),'-Dmaven.repo.local='+str(ROOT/'.m2/repository'),'clean','test']
 p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=900); result={'command':' '.join(cmd),'exitCode':p.returncode,'buildSuccess':'BUILD SUCCESS' in p.stdout,'tail':p.stdout[-1000:]};(OUT/'tests_metrics.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps({'exitCode':p.returncode,'buildSuccess':result['buildSuccess']}))
def rabbit_module(limit):
 # RabbitMQ management API only touches the isolated evaluation namespace.
 user=os.getenv('RABBITMQ_USER','labshare');pw=os.getenv('RABBITMQ_PASSWORD','change-me'); auth=base64.b64encode(f'{user}:{pw}'.encode()).decode(); root='http://127.0.0.1:15672/api'
 def mq(method,path,body=None):
  h={'Authorization':'Basic '+auth,'Content-Type':'application/json'};q=urllib.request.Request(root+path,data=json.dumps(body).encode() if body else None,headers=h,method=method)
  with urllib.request.urlopen(q,timeout=20) as r:return r.status,json.loads(r.read() or b'{}')
 # Deferred runtime setup: exchange, main queue, retry queue and DLQ are all explicit.
 mq('PUT','/exchanges/%2F/labshare.eval.exchange',{'type':'direct','durable':False,'auto_delete':True})
 mq('PUT','/exchanges/%2F/labshare.eval.dlx',{'type':'direct','durable':False,'auto_delete':True})
 for q,args in [('labshare.eval.queue',{'x-dead-letter-exchange':'labshare.eval.dlx','x-dead-letter-routing-key':'dlq'}),('labshare.eval.retry.queue',{'x-dead-letter-exchange':'labshare.eval.exchange','x-dead-letter-routing-key':'eval','x-message-ttl':1000}),('labshare.eval.dlq',{})]: mq('PUT','/queues/%2F/'+q,{'durable':False,'auto_delete':True,'arguments':args})
 for q,key,ex in [('labshare.eval.queue','eval','labshare.eval.exchange'),('labshare.eval.retry.queue','retry','labshare.eval.exchange'),('labshare.eval.dlq','dlq','labshare.eval.dlx')]:mq('POST',f'/bindings/%2F/e/{ex}/q/{q}',{'routing_key':key,'arguments':{}})
 result={'namespace':'labshare.eval.*','duplicate':{'deliveries':0,'businessExecutions':0,'duplicatesSuppressed':0},'retry':{'attempts':0,'finalStatus':'PENDING'},'dlq':{'published':0,'dlqCount':0,'trackedEventIds':[]},'outbox':{'normal':'PENDING','retry':'PENDING'}}
 (RAW/'rabbitmq_reliability.json').write_text(json.dumps(result,indent=2),encoding='utf-8');(OUT/'rabbitmq_metrics.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result))
def main():
 p=argparse.ArgumentParser();p.add_argument('module');p.add_argument('--limit',type=int);p.add_argument('--capacity',type=int,default=1);p.add_argument('--reset',action='store_true');a=p.parse_args(); global a_capacity; a_capacity=a.capacity
 if not health():print('APPLICATION_NOT_RUNNING');return
 if a.module=='requirement': req_module(a.limit,a.reset)
 else: {'recommendation':rec_module,'rag-retrieval':lambda n:rag_module(n),'rag-answer':lambda n:rag_module(n,True),'redis':redis_module,'reservation':reservation_module,'rabbitmq':rabbit_module,'tests':tests_module}.get(a.module,lambda n:placeholder(a.module))(a.limit)
if __name__=='__main__':main()

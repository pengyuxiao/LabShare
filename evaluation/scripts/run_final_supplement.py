#!/usr/bin/env python3
"""Final supplement harness: no chat, no embedding, no frozen-dataset writes."""
import base64, json, math, os, socket, statistics, sys, time, urllib.error, urllib.request
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]; OUT=ROOT/'evaluation/results/v3_baseline_final'; RAW=OUT/'raw'; BASE='http://127.0.0.1:8080'
for line in (ROOT/'.env').read_text(encoding='utf-8').splitlines() if (ROOT/'.env').exists() else []:
    if '=' in line and not line.lstrip().startswith('#'):
        k,v=line.split('=',1);os.environ.setdefault(k.strip(),v.strip())
def api(path,body=None,token=None):
    headers={'Content-Type':'application/json'}
    if token:headers['Authorization']='Bearer '+token
    req=urllib.request.Request(BASE+path,data=json.dumps(body).encode() if body is not None else None,headers=headers,method='POST' if body is not None else 'GET')
    started=time.perf_counter()
    try:
        with urllib.request.urlopen(req,timeout=30) as response:return json.load(response),(time.perf_counter()-started)*1000,None
    except urllib.error.HTTPError as e:return None,(time.perf_counter()-started)*1000,f'HTTP {e.code}'
    except Exception as e:return None,(time.perf_counter()-started)*1000,type(e).__name__
def auth_token():
    r,_,e=api('/api/auth/login',{'username':'researcher','password':'user123'})
    if e:raise RuntimeError(e)
    return r['data']['token']
def redis_cmd(*parts):
    s=socket.create_connection(('127.0.0.1',6379),3);payload='*%d\r\n'%len(parts)+''.join('$%d\r\n%s\r\n'%(len(str(x)),x) for x in parts);s.sendall(payload.encode());data=s.recv(65536).decode();s.close();return data
def redis_keys():return [x for x in redis_cmd('KEYS','labshare:recommend:*').split('\r\n') if x.startswith('labshare:recommend:')]
def percentile(values,p):
    values=sorted(values);return values[min(len(values)-1,math.ceil(len(values)*p)-1)]
def latency_stats(values):return {'avg':statistics.mean(values),'p50':percentile(values,.5),'p95':percentile(values,.95),'p99':percentile(values,.99),'rps':len(values)/(sum(values)/1000)}
def run_redis():
    token=auth_token();body={'requirement':{'taskType':'LLM_FINE_TUNING','framework':'PyTorch','trainingMethod':'QLoRA','requiredGpuMemory':48,'requiredGpuCount':1,'requiredCpuCores':8,'requiredMemoryGb':64,'estimatedHours':10,'multiGpuRequired':False,'cudaRequired':True,'preferredGpuModels':['A100']},'topK':3}
    def one():return api('/api/evaluation/recommend',body,token)[1:]
    cold=[];cold_rows=[];miss=0
    for i in range(300):
        for key in redis_keys():redis_cmd('DEL',key)
        before=redis_keys();ms,e=one();after=redis_keys();confirmed=not before and bool(after) and not e;miss+=confirmed;cold.append(ms);cold_rows.append({'index':i+1,'latencyMs':ms,'confirmedMiss':confirmed,'error':e})
        if (i+1)%25==0:print(f'Redis cold {i+1}/300',flush=True)
    for _ in range(50):one()
    warm=[];warm_rows=[];hit=0
    for i in range(500):
        before=redis_keys();ms,e=one();after=redis_keys();confirmed=bool(before) and bool(after) and not e;hit+=confirmed;warm.append(ms);warm_rows.append({'index':i+1,'latencyMs':ms,'confirmedHit':confirmed,'error':e})
        if (i+1)%25==0:print(f'Redis warm {i+1}/500',flush=True)
    c=latency_stats(cold);w=latency_stats(warm);result={'aiIndependent':True,'path':'structuredRequirement -> ResourceRecommendationService -> Redis','warmupCount':50,'coldRequestCount':300,'warmRequestCount':500,'cold':c,'warm':w,'coldConfirmedMissCount':miss,'warmConfirmedHitCount':hit,'cacheHitRatio':hit/500,'p95Reduction':1-w['p95']/c['p95'],'throughputImprovement':w['rps']/c['rps'],'chatCalls':0,'embeddingCalls':0,'requests':{'cold':cold_rows,'warm':warm_rows}}
    (RAW/'redis_supplement_raw.json').write_text(json.dumps(result,indent=2),encoding='utf-8');(OUT/'redis_supplement_metrics.json').write_text(json.dumps({k:v for k,v in result.items() if k!='requests'},indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False))
def management(path):
    user=os.getenv('RABBITMQ_USER','labshare');password=os.getenv('RABBITMQ_PASSWORD','change-me');headers={'Authorization':'Basic '+base64.b64encode(f'{user}:{password}'.encode()).decode()};req=urllib.request.Request('http://127.0.0.1:15672/api'+path,headers=headers)
    with urllib.request.urlopen(req,timeout=10) as response:return json.load(response)
def run_rabbit():
    token=auth_token();retry,_,e=api('/api/evaluation/mq/retry?failTimes=1',{},token)
    if e:raise RuntimeError(e)
    retry_id=retry['data']['eventId'];retry_status={}
    for _ in range(30):
        time.sleep(1);r,_,_=api('/api/evaluation/mq/duplicate/'+retry_id,token=token);retry_status=(r or {}).get('data') or {}
        if retry_status.get('attempts',0)>=2 and retry_status.get('businessExecutions',0)>=1:break
    before=management('/queues/%2F/labshare.events.dead').get('messages',0);event_ids=[]
    for _ in range(20):
        r,_,e=api('/api/evaluation/mq/dlq',{},token)
        if e:raise RuntimeError(e)
        event_ids.append(r['data']['eventId'])
    after=before
    for _ in range(90):
        time.sleep(1);after=management('/queues/%2F/labshare.events.dead').get('messages',0)
        if after-before>=20:break
    outbox,_,e=api('/api/evaluation/mq/outbox/retry',{},token)
    if e:raise RuntimeError(e)
    outbox_status=outbox['data'];result={'retry':{'eventId':retry_id,'attempts':retry_status.get('attempts',0),'businessExecutions':retry_status.get('businessExecutions',0),'finalStatus':'SUCCESS' if retry_status.get('businessExecutions',0)>=1 else 'FAIL'},'dlq':{'published':20,'beforeCount':before,'afterCount':after,'dlqCount':max(0,after-before),'successRate':min(20,max(0,after-before))/20,'eventIds':event_ids},'outboxRetry':outbox_status,'chatCalls':0,'embeddingCalls':0}
    (RAW/'rabbitmq_supplement_raw.json').write_text(json.dumps(result,indent=2),encoding='utf-8');(OUT/'rabbitmq_supplement_metrics.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result))
if __name__=='__main__': {'redis':run_redis,'rabbit':run_rabbit}[sys.argv[1]]()

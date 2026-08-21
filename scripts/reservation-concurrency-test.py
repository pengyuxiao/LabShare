#!/usr/bin/env python3
import argparse, concurrent.futures, datetime, json, math, statistics, time, urllib.request, urllib.error
def call(url, body, token=None):
    data=json.dumps(body).encode(); headers={'Content-Type':'application/json'}
    if token: headers['Authorization']='Bearer '+token
    started=time.perf_counter()
    try:
        with urllib.request.urlopen(urllib.request.Request(url,data=data,headers=headers),timeout=20) as r: return r.status,json.load(r),(time.perf_counter()-started)*1000
    except urllib.error.HTTPError as e: return e.code,json.loads(e.read() or b'{}'),(time.perf_counter()-started)*1000
p=argparse.ArgumentParser();p.add_argument('--url',default='http://localhost:8080');p.add_argument('--username',default='researcher');p.add_argument('--password',default='user123');p.add_argument('--resource-id',type=int,required=True);p.add_argument('--requests',type=int,default=50);p.add_argument('--capacity',type=int,default=1);p.add_argument('--days-offset',type=int,default=2);a=p.parse_args()
_,login,_=call(a.url+'/api/auth/login',{'username':a.username,'password':a.password});token=login['data']['token'];start=(datetime.datetime.now()+datetime.timedelta(days=a.days_offset)).replace(minute=0,second=0,microsecond=0);body={'resourceId':a.resource_id,'startTime':start.isoformat(),'endTime':(start+datetime.timedelta(hours=2)).isoformat(),'taskType':'LOAD_TEST','taskDescription':'concurrency test','capacity':1}
started=time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=a.requests) as pool: results=list(pool.map(lambda _:call(a.url+'/api/reservations',body,token),range(a.requests)))
elapsed=time.perf_counter()-started
states=[x[1].get('data',{}).get('status') for x in results];lat=sorted(x[2] for x in results);success=states.count('RESERVED');waiting=states.count('WAITING');failed=len(results)-success-waiting
print(json.dumps({'totalRequests':len(results),'success':success,'waiting':waiting,'failed':failed,'errorRate':failed/len(results),'averageLatencyMs':round(statistics.mean(lat),2),'p95LatencyMs':round(lat[max(0,math.ceil(len(lat)*.95)-1)],2),'p99LatencyMs':round(lat[max(0,math.ceil(len(lat)*.99)-1)],2),'throughputQps':round(len(results)/elapsed,2),'oversoldCount':max(0,success-a.capacity),'oversellRate':max(0,success-a.capacity)/len(results)},indent=2))

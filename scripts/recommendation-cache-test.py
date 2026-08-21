#!/usr/bin/env python3
import argparse, json, math, statistics, time, urllib.request

def request(url, body, token=None):
    headers = {'Content-Type': 'application/json'}
    if token: headers['Authorization'] = 'Bearer ' + token
    started = time.perf_counter()
    with urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers), timeout=30) as response:
        payload = json.load(response)
    return payload, (time.perf_counter() - started) * 1000

def p95(values):
    values = sorted(values)
    return values[min(len(values) - 1, math.ceil(len(values) * .95) - 1)]

def percentile(values, value):
    values = sorted(values)
    return values[min(len(values) - 1, math.ceil(len(values) * value) - 1)]

parser = argparse.ArgumentParser()
parser.add_argument('--url', default='http://localhost:18081')
parser.add_argument('--pairs', type=int, default=500)
args = parser.parse_args()
login, _ = request(args.url + '/api/auth/login', {'username': 'researcher', 'password': 'user123'})
token = login['data']['token']
bodies = []
for index in range(args.pairs):
    bodies.append({'requirement': {'taskType': 'GENERAL_COMPUTE', 'framework': None,
        'requiredGpuMemory': 0, 'requiredGpuCount': 0, 'requiredCpuCores': 0, 'requiredMemoryGb': 0,
        'estimatedHours': 1, 'preferredGpuModels': ['cache-probe-' + str(index)]}, 'topK': 5})
cold_started = time.perf_counter()
cold = [request(args.url + '/api/recommend/resources', body, token)[1] for body in bodies]
cold_elapsed = time.perf_counter() - cold_started
warm_started = time.perf_counter()
warm = [request(args.url + '/api/recommend/resources', body, token)[1] for body in bodies]
warm_elapsed = time.perf_counter() - warm_started
print(json.dumps({'totalRequests': len(cold) + len(warm), 'coldRequests': len(cold), 'cacheHitRequests': len(warm),
    'cacheHitRatio': len(warm)/(len(cold)+len(warm)),
    'coldAverageMs': statistics.mean(cold), 'coldMedianMs': statistics.median(cold), 'coldP95Ms': p95(cold), 'coldP99Ms': percentile(cold,.99), 'coldThroughputRps':len(cold)/cold_elapsed,
    'hitAverageMs': statistics.mean(warm), 'hitMedianMs': statistics.median(warm), 'hitP95Ms': p95(warm), 'hitP99Ms': percentile(warm,.99), 'hitThroughputRps':len(warm)/warm_elapsed,
    'p95Reduction': (p95(cold)-p95(warm))/p95(cold), 'speedup': statistics.mean(cold) / statistics.mean(warm)}, indent=2))

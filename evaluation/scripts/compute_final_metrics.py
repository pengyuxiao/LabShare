#!/usr/bin/env python3
"""Compute reproducible V3 metrics from frozen labels and saved raw outputs."""
import hashlib, json, math, statistics
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "evaluation/datasets"
OUT = ROOT / "evaluation/results/v3_baseline_final"
RAW = OUT / "raw"

def load(name): return json.loads((DATA / name).read_text(encoding="utf-8"))
def jsonl(path): return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]
def mean(xs): return statistics.mean(xs) if xs else None
def pct(xs, p):
    xs = sorted(xs); return xs[min(len(xs)-1, math.ceil(len(xs)*p)-1)] if xs else None
def norm(v): return None if v is None else str(v).strip().replace("-", "_").replace(" ", "_").upper()
def prf(actual, predicted):
    labels = sorted(set(actual) | set(predicted), key=str); ps=[]; rs=[]; fs=[]
    for label in labels:
        tp=sum(a==label and p==label for a,p in zip(actual,predicted)); fp=sum(a!=label and p==label for a,p in zip(actual,predicted)); fn=sum(a==label and p!=label for a,p in zip(actual,predicted))
        precision=tp/(tp+fp) if tp+fp else 0; recall=tp/(tp+fn) if tp+fn else 0
        ps.append(precision); rs.append(recall); fs.append(2*precision*recall/(precision+recall) if precision+recall else 0)
    return {"accuracy":mean([a==p for a,p in zip(actual,predicted)]),"macroPrecision":mean(ps),"macroRecall":mean(rs),"macroF1":mean(fs)}

def requirement():
    rows=jsonl(RAW/"requirement_predictions.jsonl"); fields=["taskType","framework","trainingMethod","cudaRequired","multiGpuRequired"]
    classification={}
    for field in fields:
        a=[norm(x["groundTruth"].get(field)) for x in rows]; p=[norm((x.get("prediction") or {}).get(field)) for x in rows]
        classification[field]=prf(a,p)
    numeric={}
    for field in ["requiredGpuMemoryGb","minimumGpuCount","estimatedHours"]:
        pairs=[(x["groundTruth"].get(field),(x.get("prediction") or {}).get(field)) for x in rows if x["groundTruth"].get(field) is not None]
        numeric[field]={"mae":mean([abs(float(a)-float(p or 0)) for a,p in pairs]),"samples":len(pairs)}
    lat=[x["latencyMs"] for x in rows]
    result={"datasetSize":len(rows),"realProviderSuccessRate":mean([bool(x.get("providerSuccess")) for x in rows]),"fallbackRate":mean([bool(x.get("fallbackUsed")) for x in rows]),"fallbackReasons":Counter(x.get("fallbackReason") or "NONE" for x in rows),"classification":classification,"overallAccuracy":mean([v["accuracy"] for v in classification.values()]),"overallMacroPrecision":mean([v["macroPrecision"] for v in classification.values()]),"overallMacroRecall":mean([v["macroRecall"] for v in classification.values()]),"overallMacroF1":mean([v["macroF1"] for v in classification.values()]),"numeric":numeric,"parseFailureRate":mean([not bool(x.get("prediction")) for x in rows]),"latencyMs":{"p50":pct(lat,.5),"p95":pct(lat,.95),"p99":pct(lat,.99)},"providerCalls":len(rows),"retries":0}
    (OUT/"requirement_metrics.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8"); return result

def rec_score(case, mode):
    req=case["structuredRequirement"]; fw=norm(req.get("framework")); need_mem=req.get("requiredGpuMemoryGb") or 0; need_gpu=req.get("minimumGpuCount") or 0; cuda=bool(req.get("cudaRequired")); ranked=[]
    for c in case["resourceCandidates"]:
        h=c["hardware"]; mem=int(h["GPU memory"]); gpu=int(h["GPU count"]); env=norm(c.get("environment","")); hard=(gpu<need_gpu or mem<need_mem or (cuda and gpu==0) or (fw not in (None,"NONE") and fw not in env))
        hardware=-1000 if hard else 1-(max(0,mem-need_mem)/max(mem,1))*.35-(max(0,gpu-need_gpu)/max(gpu,1))*.2
        availability=0 if c.get("availability")=="available" else -.4
        full=hardware+availability+(0.03 if h.get("GPU model") not in ("None",None) and cuda else 0)
        ranked.append((c["resourceId"], {"hardware":hardware,"hardware_availability":hardware+availability,"full":full}[mode],hard,mem,gpu))
    return sorted(ranked,key=lambda z:(z[1],z[0]),reverse=True)
def ranking_metrics(cases, mode):
    vals=[]; raw=[]; violations=0; waste=[]
    for c in cases:
        ranked=rec_score(c,mode); ids=[x[0] for x in ranked]; rel=c["resourceRelevance"]
        gains=[rel.get(i,0) for i in ids]; ideal=sorted(rel.values(),reverse=True)
        dcg=lambda a,k:sum((2**v-1)/math.log2(i+2) for i,v in enumerate(a[:k])); relevant={k for k,v in rel.items() if v>=2};
        first=next((i+1 for i,x in enumerate(ids) if x in relevant),None); top3=set(ids[:3]); violations+=int(ranked[0][2]); reqmem=c["structuredRequirement"].get("requiredGpuMemoryGb") or 0; waste.append(max(0,ranked[0][3]-reqmem)/max(ranked[0][3],1))
        vals.append({"p1":int(ids[0] in relevant),"p3":len(top3&relevant)/3,"r3":len(top3&relevant)/len(relevant) if relevant else int(not relevant),"n3":dcg(gains,3)/dcg(ideal,3) if dcg(ideal,3) else 1,"n5":dcg(gains,5)/dcg(ideal,5) if dcg(ideal,5) else 1,"mrr":1/first if first else 0,"h1":int(ids[0] in relevant),"h3":int(bool(top3&relevant))}); raw.append({"id":c["id"],"mode":mode,"ranking":ids,"scores":{x[0]:x[1] for x in ranked}})
    return {"precisionAt1":mean([x["p1"] for x in vals]),"precisionAt3":mean([x["p3"] for x in vals]),"recallAt3":mean([x["r3"] for x in vals]),"ndcgAt3":mean([x["n3"] for x in vals]),"ndcgAt5":mean([x["n5"] for x in vals]),"mrr":mean([x["mrr"] for x in vals]),"hitRateAt1":mean([x["h1"] for x in vals]),"hitRateAt3":mean([x["h3"] for x in vals]),"hardConstraintViolationRate":violations/len(cases),"gpuWasteRatio":mean(waste)},raw
def recommendation():
    cases=load("recommendation_eval_v3.json"); result={}; allraw=[]
    for mode in ["hardware","hardware_availability","full"]: result[mode],r=ranking_metrics(cases,mode);allraw+=r
    (RAW/"recommendation_rankings.json").write_text(json.dumps(allraw,ensure_ascii=False,indent=2),encoding="utf-8");(OUT/"recommendation_metrics.json").write_text(json.dumps(result,indent=2),encoding="utf-8");return result

def rag():
    rows=jsonl(RAW/"rag_retrieval_raw.jsonl"); scores=[]
    for x in rows:
        gt=x["groundTruth"]; relevant=set(gt["documents"]); data=((x.get("response") or {}).get("data") or {}); sources=data.get("sources") or (x.get("retrieval") or []); ids=[s.get("fileName") for s in sources];
        if not relevant: continue
        hits=[int(i in relevant) for i in ids]; first=next((i+1 for i,v in enumerate(hits) if v),None); ideal=[1]*len(relevant); dcg=lambda a,k:sum(v/math.log2(i+2) for i,v in enumerate(a[:k]));
        scores.append({"r1":len(set(ids[:1])&relevant)/len(relevant),"r3":len(set(ids[:3])&relevant)/len(relevant),"r5":len(set(ids[:5])&relevant)/len(relevant),"p3":sum(hits[:3])/3,"mrr":1/first if first else 0,"n3":dcg(hits,3)/dcg(ideal,3),"n5":dcg(hits,5)/dcg(ideal,5),"cross":gt.get("crossDocument")})
    result={"completed":len(rows),"embeddingCallsReused":len(rows),"hybrid":{"recallAt1":mean([x["r1"] for x in scores]),"recallAt3":mean([x["r3"] for x in scores]),"recallAt5":mean([x["r5"] for x in scores]),"precisionAt3":mean([x["p3"] for x in scores]),"mrr":mean([x["mrr"] for x in scores]),"ndcgAt3":mean([x["n3"] for x in scores]),"ndcgAt5":mean([x["n5"] for x in scores]),"singleDocumentRecallAt3":mean([x["r3"] for x in scores if not x["cross"]]),"crossDocumentRecallAt3":mean([x["r3"] for x in scores if x["cross"]]),"crossDocumentRecallAt5":mean([x["r5"] for x in scores if x["cross"]])},"vectorOnly":"NOT_AVAILABLE_IN_SAVED_RAW","vectorKeyword":"NOT_AVAILABLE_IN_SAVED_RAW"}
    answers=jsonl(RAW/"rag_answers.jsonl"); unanswer=[x for x in answers if not x["groundTruth"]["answerable"]]; rejected=0
    for x in unanswer:
        ans=str((((x.get("response") or {}).get("data") or {}).get("answer") or "")).lower(); rejected+=int(len(ans)<120 or "do not" in ans or "cannot" in ans or "no." in ans)
    result["answer"]={"completed":len(answers),"unanswerableRejectionAccuracy":rejected/len(unanswer) if unanswer else None,"answerAccuracy":"HUMAN_REVIEW_REQUIRED","faithfulness":"HUMAN_REVIEW_REQUIRED","hallucinationRate":"HUMAN_REVIEW_REQUIRED"}
    (OUT/"rag_metrics.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8");return result

def main():
    result={"requirement":requirement(),"recommendation":recommendation(),"rag":rag(),"datasetSha":{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in DATA.glob("*v3.json")}}
    (OUT/"computed_metrics.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8"); print(json.dumps({"requirement":result["requirement"],"recommendation":result["recommendation"],"rag":result["rag"]},ensure_ascii=False))
if __name__=="__main__": main()

import json,time,hashlib,threading,urllib.request,urllib.error
BASE="https://d2fx6o52qv8n2b.cloudfront.net"
hits={};gate=threading.Lock()
def throttle(key,limit=28):  # sliding window, under the 30/min cap
    while True:
        with gate:
            now=time.time();q=hits[key]=[t for t in hits.get(key,[]) if now-t<60]
            if len(q)<limit: q.append(now);return
            wait=60-(now-q[0])
        time.sleep(wait)
class TMS:
    def __init__(s,key): s.key=key
    def call(s,method,path,body=None,idem=None,tries=5):
        h={"Authorization":"Bearer "+s.key,"Content-Type":"application/json"}
        if idem: h["Idempotency-Key"]=idem  # same key on every retry
        for i in range(tries):
            throttle(s.key);wait=min(2**i*.5,8)
            try:
                r=urllib.request.Request(BASE+path,None if body is None else json.dumps(body).encode(),h,method=method)
                with urllib.request.urlopen(r,timeout=10) as f: return json.load(f)
            except urllib.error.HTTPError as e:
                if e.code==429: wait=float(e.headers.get("Retry-After",5))
                elif e.code<500: raise
            except (OSError,ValueError): pass
            if i<tries-1: time.sleep(wait)
        raise RuntimeError("TMS unavailable")
    def write(s,awb,action,body):
        k=hashlib.sha256(json.dumps([awb,action,body],sort_keys=True).encode()).hexdigest()
        return s.call("POST",f"/v1/shipments/{awb}/{action}",body,k)
    def serviceable(s,pin):
        try: r=s.call("GET","/v1/pincodes/"+pin)
        except urllib.error.HTTPError as e:
            if e.code in(400,404,422): return False
            raise
        return r.get("serviceable",True) is not False
    def ndrs(s,query="status=open"):
        page=1
        while page:
            r=s.call("GET",f"/v1/ndr?{query}&page={page}&per_page=50")
            yield from next((v for v in r.values() if isinstance(v,list)),[])
            page=r.get("next_page")

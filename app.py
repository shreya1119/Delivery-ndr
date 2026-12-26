import os,json,uuid,time,hashlib,sqlite3,threading
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
import agent
from tms import TMS
db=sqlite3.connect(os.getenv("DB","ndr.db"),check_same_thread=False)
db.execute("create table if not exists c(id text primary key,data text)")
lock=threading.RLock()  # one writer: simple and race-free for a pilot
convs={i:json.loads(d) for i,d in db.execute("select * from c")}
def save(c):
    db.execute("replace into c values(?,?)",(c["id"],json.dumps(c)));db.commit();convs[c["id"]]=c
def log(c,who,text):
    if text: c["timeline"].append({"t":time.time(),"who":who,"text":text if who!="customer" else agent.mask(text)})
def open_conv(ndr,key):
    with lock:
        for c in convs.values():
            if c["ndr"]==ndr["ndr_id"]: return c,[]
        ph=hashlib.sha256(ndr["customer"]["phone"].encode()).hexdigest()
        if any(c["ph"]==ph and c["status"]=="opted_out" for c in convs.values()): return None,[]
        c=dict(id=uuid.uuid4().hex,ndr=ndr["ndr_id"],awb=ndr["awb"],brand=ndr["brand"],reason=ndr["reason_code"],
            city=ndr["address"]["city"],lang=ndr["customer"].get("preferred_language"),ph=ph,key=key,created=time.time(),timeline=[])
        if c["lang"] not in agent.L: c["lang"]="en"
        log(c,"system","NDR "+c["reason"]);m=agent.start(c);log(c,"bot",m);save(c);return c,[m]
def turn(c,text):
    with lock:
        log(c,"customer",text);m=agent.reply(c,text,TMS(c["key"]));log(c,"bot",m)
        log(c,"system",f"status: {c['status']} {c.get('outcome',{}).get('action','')}");save(c)
        return [m] if m else []
def public(c): return {k:v for k,v in c.items() if k not in("key","ph","slots","pending")}
def metrics():
    a=list(convs.values());n=len(a) or 1
    done=[c["resolved"]-c["created"] for c in a if c.get("resolved")]
    return dict(contacted=len(a),resolved=len(done),rescued_pct=round(100*sum(c.get("outcome",{}).get("action") in ("reattempt","address","payment-mode") for c in a)/n,1),
        avg_minutes_to_resolve=round(sum(done)/len(done)/60,1) if done else 0)
def background():
    key,wait=os.getenv("TMS_KEY"),int(os.getenv("REMIND_AFTER","1800"));last=0
    while True:
        try:
            if key and time.time()-last>300:
                last=time.time()
                for _,n in zip(range(int(os.getenv("PILOT_LIMIT","50"))),TMS(key).ndrs()): open_conv(n,key)
            with lock:
                for c in list(convs.values()):
                    if c["status"]!="waiting" or time.time()-c.get("reminded",c["created"])<wait: continue
                    if "reminded" in c: c["status"]="needs_human"
                    else: c["reminded"]=time.time();log(c,"bot",agent.say(c,"remind"))
                    save(c)
        except Exception as e: print("background",type(e).__name__)
        time.sleep(15)
class H(BaseHTTPRequestHandler):
    def log_message(s,*a): pass  # no URLs or bodies in logs
    def out(s,x,code=200,kind="application/json"):
        b=x if isinstance(x,bytes) else json.dumps(x).encode()
        s.send_response(code);s.send_header("Content-Type",kind);s.send_header("Content-Length",str(len(b)));s.end_headers();s.wfile.write(b)
    def do_GET(s): s.route(None)
    def do_POST(s):
        try: s.route(json.loads(s.rfile.read(int(s.headers.get("Content-Length",0))) or b"{}"))
        except json.JSONDecodeError: s.out({"error":"bad json"},400)
    def route(s,body):
        p=s.path.split("?")[0].strip("/").split("/");post=body is not None
        try:
            if p==[""]: return s.out(open("ui.html","rb").read(),kind="text/html; charset=utf-8")
            if p[:3]==["api","eval","conversations"] and os.getenv("EVAL_HOOKS")=="1" and post:
                if len(p)==3:
                    n=next((x for x in TMS(body["tms_api_key"]).ndrs("awb="+body["awb"]) if x["awb"]==body["awb"]),None)
                    if not n: return s.out({"error":"no NDR"},404)
                    c,m=open_conv(n,body["tms_api_key"])
                    if not c: return s.out({"error":"opted out"},409)
                    m=m or [c["timeline"][1]["text"]]
                    return s.out({"conversation_id":c["id"],"messages":[{"text":x} for x in m]})
                return s.out({"messages":[{"text":x} for x in turn(convs[p[3]],body["text"])]})
            if p[:2]==["api","chat"]:  # the random 128-bit id is the customer's link
                c=convs[p[2]]
                if post: turn(c,body["text"])
                return s.out({"timeline":[e for e in c["timeline"] if e["who"]!="system"]})
            tok=os.getenv("CONSOLE_TOKEN")
            if not tok or s.headers.get("X-Token")!=tok: return s.out({"error":"unauthorised"},401)
            if p==["api","conversations"]: return s.out({"metrics":metrics(),"items":[public(c) for c in list(convs.values())]})
            c=convs[p[2]]
            with lock:
                if p[3]=="takeover": c["status"]="human";log(c,"system","agent took over")
                if p[3]=="reply" and c["status"]=="human": log(c,"human",body["text"])
                save(c)
            return s.out(public(c))
        except (KeyError,IndexError): s.out({"error":"not found or missing field"},404)
        except Exception as e: s.out({"error":type(e).__name__},502)
if __name__=="__main__":
    threading.Thread(target=background,daemon=True).start()
    ThreadingHTTPServer(("0.0.0.0",int(os.getenv("PORT","8000"))),H).serve_forever()

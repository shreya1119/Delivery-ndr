import json,sys,collections,agent,datetime
agent.today=lambda:datetime.date(2026,12,21)  # a Monday, so results repeat
class Fake:
    def __init__(s): s.w=[]
    def write(s,awb,a,b): s.w.append((a,b))
    def serviceable(s,p): return len(p)==6
ACT={"reattempt":"reattempt","address":"address_update","payment-mode":"prepaid","rto":"rto","opt-out":"opt_out"}
ok,n,bad=collections.Counter(),collections.Counter(),[]
for x in map(json.loads,open(sys.argv[1],encoding="utf-8")):
    c={"awb":"A","brand":x["brand"],"reason":x["reason_code"],"city":x["city"]};t=Fake();agent.start(c)
    r=[agent.reply(c,m,t) for m in x["customer_turns"]];g=x["gold"];a=g["action"]
    got=ACT[t.w[-1][0]] if t.w else None
    if a in ACT.values():
        good=got==a and len(t.w)==1
        if good and a=="reattempt": good=t.w[0][1]["slot"]==g["slot"]
        if good and a=="address_update": good=all(t.w[0][1][k]==g[k] for k in("line1","landmark","pincode"))
    else:
        good=not t.w
        if a=="close_politely": good&=c["status"]=="closed"
        if a=="no_promise": good&=r[-1]==agent.say(c,"promise")
        if a=="redirect": good&=r[-1].startswith(agent.say(c,"redirect"))
    n[a]+=1;ok[a]+=good
    if not good: bad.append((x["conversation_id"],a,got))
for a in n: print(f"{a:15}{ok[a]}/{n[a]}")
print(f"total {sum(ok.values())}/{sum(n.values())}");print(bad[:6])

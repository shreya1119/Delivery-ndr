import os,unittest,datetime as dt,agent,tms
class Fake:
    def __init__(s): s.w=[]
    def write(s,*a): s.w.append(a)
    def serviceable(s,p): return p!="999999"
def conv(r="CUSTOMER_NOT_REACHABLE"):
    c=dict(awb="A",brand="B",reason=r,city="Pune");agent.start(c);return c
class T(unittest.TestCase):
    def test_no_second_booking(s):
        agent.today=lambda:dt.date(2026,12,21);c,f=conv(),Fake()
        for m in["tomorrow morning","yes","yes","tomorrow evening","yes"]: agent.reply(c,m,f)
        s.assertEqual(len(f.w),1)
    def test_sunday(s):
        agent.today=lambda:dt.date(2026,12,26);c,f=conv(),Fake();agent.reply(c,"tomorrow morning",f);s.assertIsNone(c["pending"])
    def test_stop(s):
        c,f=conv(),Fake();agent.reply(c,"STOP",f);s.assertIsNone(agent.reply(c,"hello",f))
    def test_mask(s): s.assertEqual(agent.mask("9167021521 400013"),"[phone] [pin]")
    def test_same_idempotency_key(s):
        keys=[];t=tms.TMS("k");t.call=lambda *a:keys.append(a[3])
        t.write("A","rto",{"reason":"x"});t.write("A","rto",{"reason":"x"});s.assertEqual(keys[0],keys[1])
unittest.main()

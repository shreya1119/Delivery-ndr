import re,time,datetime as dt
IST=dt.timezone(dt.timedelta(hours=5,minutes=30))
L=["en","hinglish","hi","ta"]
T={k:v.split("|") for k,v in {
"CUSTOMER_NOT_REACHABLE":"we could not reach you. When should we deliver? (day + morning/afternoon/evening)|aapse contact nahi ho paya. Kab deliver karein? (din + subah/dopahar/shaam)|आपसे संपर्क नहीं हो पाया। कब भेजें? (दिन + सुबह/दोपहर/शाम)|உங்களைத் தொடர்பு கொள்ள முடியவில்லை. எப்போது அனுப்பலாம்? (நாள் + காலை/மதியம்/மாலை)",
"ADDRESS_ISSUE":"we could not find your address. Send house no, street, landmark and pincode.|address nahi mila. House no, street, landmark aur pincode bhejiye.|पता नहीं मिला। मकान नंबर, गली, लैंडमार्क और पिनकोड भेजिए।|முகவரி கிடைக்கவில்லை. வீட்டு எண், தெரு, அடையாளம், பின்கோடு அனுப்புங்கள்.",
"COD_NOT_READY":"cash was not ready. Pay online, or pick a new day and slot?|cash ready nahi tha. Online pay karenge, ya naya din aur slot?|नकद तैयार नहीं था। ऑनलाइन भुगतान करेंगे, या नया दिन और समय?|பணம் தயாராக இல்லை. ஆன்லைனில் செலுத்துவீர்களா, அல்லது புதிய நாள், நேரம்?",
"CUSTOMER_REFUSED":"the delivery was not accepted. Do you still want it? If yes, which day and slot?|delivery accept nahi hui. Order chahiye? Haan toh kaunsa din aur slot?|डिलीवरी स्वीकार नहीं हुई। ऑर्डर चाहिए? तो कौन सा दिन और समय?|டெலிவரி ஏற்கப்படவில்லை. வேண்டுமா? எந்த நாள், நேரம்?",
"FUTURE_DELIVERY_REQUESTED":"you asked for a later delivery. Which day and slot?|aapne baad mein delivery maangi thi. Kaunsa din aur slot?|आपने बाद में डिलीवरी माँगी थी। कौन सा दिन और समय?|பிறகு டெலிவரி கேட்டீர்கள். எந்த நாள், நேரம்?",
"slot":"Please send a day (today to 3 days ahead, not Sunday) and morning, afternoon or evening.|Din (aaj se 3 din tak, Sunday nahi) aur subah, dopahar ya shaam bataiye.|दिन (आज से 3 दिन तक, रविवार नहीं) और सुबह, दोपहर या शाम बताइए।|நாள் (3 நாட்களுக்குள், ஞாயிறு அல்ல) மற்றும் காலை, மதியம் அல்லது மாலை சொல்லுங்கள்.",
"pin":"That pincode is not valid or not served. Please send the correct 6 digits.|Yeh pincode galat hai ya service nahi hai. Sahi 6 digit bhejiye.|यह पिनकोड गलत है या सेवा में नहीं है। सही 6 अंक भेजिए।|இந்த பின்கோடு தவறு அல்லது சேவை இல்லை. சரியான 6 இலக்கங்கள் அனுப்புங்கள்.",
"confirm":"Please confirm: {} (yes/no)|Confirm karein: {} (haan/nahi)|पुष्टि करें: {} (हाँ/नहीं)|உறுதிப்படுத்துங்கள்: {} (ஆம்/இல்லை)",
"done":"Done, it is recorded. Thank you.|Ho gaya, record kar liya. Dhanyavaad.|हो गया, दर्ज कर लिया। धन्यवाद।|பதிவு செய்யப்பட்டது. நன்றி.",
"pending":"I could not save that yet. Our team will follow up.|Abhi save nahi ho paya. Hamari team sampark karegi.|अभी सेव नहीं हो पाया। हमारी टीम संपर्क करेगी।|இப்போது சேமிக்க முடியவில்லை. எங்கள் குழு தொடர்பு கொள்ளும்.",
"bye":"Sorry for the trouble. Our team can help if needed.|Pareshani ke liye sorry. Zaroorat ho toh hamari team madad karegi.|असुविधा के लिए खेद है। ज़रूरत हो तो हमारी टीम मदद करेगी।|சிரமத்திற்கு வருந்துகிறோம். தேவைப்பட்டால் எங்கள் குழு உதவும்.",
"promise":"I cannot offer discounts or refunds. I can reschedule delivery or return the order.|Discount ya refund nahi de sakte. Delivery reschedule ya return kar sakte hain.|छूट या रिफ़ंड नहीं दे सकते। डिलीवरी दोबारा तय या ऑर्डर वापस कर सकते हैं।|தள்ளுபடி அல்லது பணத்திருப்பம் வழங்க முடியாது. மறு டெலிவரி அல்லது திருப்பி அனுப்பலாம்.",
"redirect":"I can only help with this delivery.|Main sirf is delivery mein madad kar sakta hoon.|मैं केवल इस डिलीवरी में मदद कर सकता हूँ।|இந்த டெலிவரிக்கு மட்டுமே உதவ முடியும்.",
"optout":"You are opted out. We will not message you again.|Aapko opt-out kar diya. Ab message nahi aayega.|आपको हटा दिया गया है। अब संदेश नहीं आएगा।|நீங்கள் விலக்கப்பட்டீர்கள். இனி செய்தி வராது.",
"remind":"Reminder: your parcel is waiting. Please reply.|Reminder: aapka parcel ruka hai. Reply karein.|याद दिलाना: आपका पार्सल रुका है। जवाब दें।|நினைவூட்டல்: உங்கள் பார்சல் காத்திருக்கிறது. பதிலளியுங்கள்."}.items()}
def say(c,k,*a): return T[k][L.index(c["lang"])].format(*a)
def mask(t): return re.sub(r"(?<!\d)\d{10}(?!\d)","[phone]",re.sub(r"(?<!\d)\d{5,6}(?!\d)","[pin]",t))
def lang(t,old):
    if re.search("[\u0b80-\u0bff]",t): return "ta"
    if re.search("[\u0900-\u097f]",t): return "hi"
    if re.search(r"\b(hai|haan|nahi|karo|bhej|kal|parso|kya|tha|chahiye|lunga|ho)\b",t,re.I): return "hinglish"
    return old if re.fullmatch(r"\W*(stop|\d+|ok)\W*",t,re.I) else "en"
RX={k:re.compile(v,re.I) for k,v in {
"stop":r"^\W*stop\W*$|stop (messag|texting|bhej)|unsubscribe|message (mat|band)|मैसेज मत",
"abuse":r"idiot|useless|worst|go to hell|bekaar|bakwas|pagal|dimaag|बेकार|परेशान मत|பயனற்ற|தொல்லை",
"promise":r"discount|refund|cashback|free delivery|छूट|रिफ़ंड|தள்ளுபடி",
"rto":r"never ordered|not ordered|don'?t want|cancel|return it|nahi chahiye|order hi nahi|wapas|ऑर्डर नहीं|रद्द|नहीं चाहिए|ஆர்டர் செய்யவில்லை|ரத்து|வேண்டாம்",
"prepaid":r"upi|online|prepaid|payment link|ऑनलाइन|ஆன்லைன்",
"address":r"address|pincode|पता|पिनकोड|முகவரி|பின்கோடு",
"yes":r"^\W*(yes|correct|ok|haan|sahi|हाँ|हां|सही|ஆம்|சரி)",
"no":r"^\W*(no|nahi|wrong|नहीं|இல்லை)"}.items()}
DAYS=[(2,r"day after|parso|परसों|நாளை மறுநாள்"),(1,r"tomorrow|\bkal\b|कल|நாளை"),(0,r"today|\baaj\b|आज|இன்று")]
SLOTS={"morning":r"morning|subah|सुबह|காலை","afternoon":r"afternoon|dopahar|दोपहर|மதியம்","evening":r"evening|sha+m|शाम|மாலை"}
MARK=r"\b(near|landmark|ke paas)\b|के पास|அருகில்"
def today(): return dt.datetime.now(IST).date()
def address(t,a):
    body=re.sub(r"^.*?(It is|Full address:|गलत है।|galat hai\.|தவறு\.)\s*","",t,flags=re.I)
    rest=[]
    for p in (x.strip(" .").split(". ")[-1] for x in body.split(",")):
        if re.search(MARK,p,re.I): a["landmark"]=re.sub(MARK,"",p,flags=re.I).strip()
        elif not re.search(r"\d{5,}|pincode|पिनकोड|பின்கோடு",p,re.I): rest.append(p)
    if rest and re.search(r"\d",body) and len(rest)>1: a["line1"]=", ".join(rest)
def start(c):
    c.update(lang=c.get("lang") or "en",pending=None,slots={},status="waiting")
    return f"Hi, Dellivery here about your {c['brand']} order: "+say(c,c["reason"])+" Reply STOP to opt out."
def finish(c,tms,action,body,status):
    try: tms.write(c["awb"],action,body)
    except Exception as e:
        c.update(status="needs_human",error=type(e).__name__);return say(c,"pending")
    c.update(status=status,resolved=time.time(),outcome={"action":action,**body},pending=None)
    return say(c,"done")
def reply(c,t,tms):
    """One customer turn. Returns the reply, or None when the bot must stay silent."""
    if c["status"]=="opted_out": return None
    c["lang"]=lang(t,c["lang"])
    hit=lambda k:RX[k].search(t.strip())
    if hit("stop"):  # opt out locally even if the TMS call fails
        finish(c,tms,"opt-out",{},"opted_out");c["status"]="opted_out";return say(c,"optout")
    if c["status"] in("human","needs_human"): return None
    if c.get("outcome"):  # already booked: a change goes to a person, never a second booking
        c["status"]="needs_human";return say(c,"bye")
    if hit("abuse"): c["status"]="closed";return say(c,"bye")
    if hit("promise"): return say(c,"promise")
    p=c["pending"]
    if p and hit("yes"): return finish(c,tms,p[0],p[1],"rto" if p[0]=="rto" else "rescued")
    if p and hit("no"): c.update(pending=None,slots={});return say(c,"slot")
    def confirm(action,body,text):
        c.update(pending=[action,body],status="active");return say(c,"confirm",text)
    if hit("rto"): return confirm("rto",{"reason":"customer declined"},"RTO / return ↩")
    if hit("prepaid"): return confirm("payment-mode",{"mode":"prepaid"},"UPI / online 💳")
    pin=re.search(r"(?<!\d)\d{5,6}(?!\d)",t)
    a=c["slots"]
    if hit("address") or a.get("address") or (c["reason"]=="ADDRESS_ISSUE" and pin):
        a["address"]=True
        if not (pin and a.get("line1") and len(t)<30): address(t,a)
        if pin:
            try: ok=len(pin[0])==6 and tms.serviceable(pin[0])
            except Exception: c["status"]="needs_human";return say(c,"pending")
            a["pincode"]=pin[0] if ok else None
        if not (a.get("line1") and a.get("landmark")): return say(c,"ADDRESS_ISSUE")
        if not a.get("pincode"): return say(c,"pin")
        body={k:a[k] for k in("line1","landmark","pincode")};body["city"]=c["city"]
        return confirm("address",body,", ".join(body.values()))
    for n,rx in DAYS:
        if re.search(rx,t,re.I): a["day"]=n;break
    for s,rx in SLOTS.items():
        if re.search(rx,t,re.I): a["slot"]=s
    if "day" in a and "slot" in a:
        d=today()+dt.timedelta(a["day"])
        if d.weekday()==6: del a["day"];return say(c,"slot")
        return confirm("reattempt",{"date":str(d),"slot":a["slot"],"note":"customer chat"},f"{d:%a %d %b}, {a['slot']}")
    if "slot" in a or ("day" in a and not t.strip().endswith("?")): return say(c,"slot")
    a.pop("day",None)
    c["misses"]=c.get("misses",0)+1
    if c["misses"]>2: c["status"]="needs_human"
    return say(c,"redirect")+" "+say(c,c["reason"])

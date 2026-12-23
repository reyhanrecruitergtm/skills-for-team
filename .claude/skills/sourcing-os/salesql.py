#!/usr/bin/env python3
"""SalesQL client — waterfall Layer 5: PERSONAL email + direct dial.

Why this layer exists: Prospeo and Apollo return mostly WORK emails. For candidate
sourcing the work address is the wrong channel — you are asking someone to leave the
employer whose inbox you are writing to, and it is often monitored. SalesQL is the
personal-email layer.

Reads SALESQL_API_KEY from .env.

    python3 salesql.py probe
    python3 salesql.py enrich <linkedin_url>
    python3 salesql.py batch <pack.json>          # adds personal_email to each row

As a module:
    import salesql; salesql.enrich("https://www.linkedin.com/in/someone")
"""
import json,os,re,sys,time,urllib.parse,urllib.request,urllib.error

BASE="https://api-public.salesql.com/v1"
RATE_SLEEP=2.5          # SalesQL rate-limits aggressively; be polite by default
MAX_RETRY=4

def _key():
    k=os.environ.get("SALESQL_API_KEY")
    if k: return k
    here=os.path.dirname(os.path.abspath(__file__))
    for _ in range(6):
        p=os.path.join(here,".env")
        if os.path.exists(p):
            for line in open(p,encoding="utf-8"):
                if line.startswith("SALESQL_API_KEY="):
                    return line.split("=",1)[1].strip()
        here=os.path.dirname(here)
    raise RuntimeError("SALESQL_API_KEY not found in environment or .env")

def _get(path,params,retry=MAX_RETRY):
    params=dict(params); params["api_key"]=_key()
    url=f"{BASE}{path}?{urllib.parse.urlencode(params)}"
    for attempt in range(retry):
        try:
            with urllib.request.urlopen(urllib.request.Request(url),timeout=30) as r:
                return {"ok":True,"data":json.loads(r.read().decode())}
        except urllib.error.HTTPError as e:
            body=e.read().decode(errors="replace")
            try: detail=json.loads(body).get("detail",body)
            except ValueError: detail=body
            if e.code==429:                       # rate limited - back off and retry
                time.sleep(4*(attempt+1)); continue
            if e.code in (402,403) or "plan does not support" in str(detail).lower():
                return {"ok":False,"code":e.code,"error":"PLAN_GATE","detail":detail}
            if e.code==401:
                return {"ok":False,"code":401,"error":"AUTH","detail":detail}
            if e.code==404:
                return {"ok":False,"code":404,"error":"NOT_FOUND","detail":detail}
            return {"ok":False,"code":e.code,"error":"HTTP","detail":detail}
        except Exception as e:
            if attempt==retry-1: return {"ok":False,"error":"NETWORK","detail":str(e)}
            time.sleep(2*(attempt+1))
    return {"ok":False,"error":"RATE_LIMIT","detail":"exhausted retries on 429"}

PERSONAL_DOMAINS=("gmail.","yahoo.","hotmail.","outlook.","live.","icloud.","me.com",
                  "aol.","protonmail.","proton.me","gmx.","btinternet.","sky.com",
                  "virginmedia.","talktalk.","ntlworld.","googlemail.")

def is_personal(email):
    e=(email or "").lower()
    return any(d in e.split("@")[-1] for d in PERSONAL_DOMAINS)

def enrich(linkedin_url):
    """Return {personal:[...], work:[...], phones:[...], raw:...} or an error dict."""
    r=_get("/persons/enrich/",{"linkedin_url":linkedin_url})
    if not r.get("ok"): return r
    d=r["data"]
    person=d[0] if isinstance(d,list) and d else d
    emails=person.get("emails") or []
    phones=person.get("phones") or []
    out={"ok":True,"personal":[],"work":[],"phones":[],
         "name":person.get("full_name"),"raw":person}
    for e in emails:
        addr=e.get("email") if isinstance(e,dict) else e
        if not addr: continue
        typ=(e.get("type") if isinstance(e,dict) else "") or ""
        status=(e.get("status") if isinstance(e,dict) else "") or ""
        rec={"email":addr,"status":status}
        if typ.lower()=="personal" or is_personal(addr): out["personal"].append(rec)
        else: out["work"].append(rec)
    for p in phones:
        num=p.get("phone") if isinstance(p,dict) else p
        if num: out["phones"].append(num)
    return out

def batch(rows,sleep=RATE_SLEEP,verbose=True):
    """Add personal_email / personal_email_status / salesql_phone to each row in place."""
    stats={"personal":0,"work_only":0,"none":0,"plan_gate":0,"error":0}
    for i,o in enumerate(rows,1):
        url=o.get("url") or o.get("linkedin")
        if not url: stats["error"]+=1; continue
        r=enrich(url)
        if not r.get("ok"):
            o["salesql_error"]=r.get("error")
            stats["plan_gate" if r.get("error")=="PLAN_GATE" else "error"]+=1
            if r.get("error") in ("PLAN_GATE","AUTH"):
                if verbose: print(f"  STOPPING at row {i}: {r.get('error')} - {r.get('detail')}")
                break
        else:
            if r["personal"]:
                o["personal_email"]=r["personal"][0]["email"]
                o["personal_email_status"]=r["personal"][0].get("status")
                stats["personal"]+=1
            elif r["work"]: stats["work_only"]+=1
            else: stats["none"]+=1
            if r["phones"] and not o.get("mobile"): o["mobile"]=r["phones"][0]
        if verbose:
            print(f"  {i:3d}/{len(rows)} {(o.get('first_clean') or '')[:16]:<16} "
                  f"{(o.get('personal_email') or '-')[:40]}")
        time.sleep(sleep)
    return stats

if __name__=="__main__":
    cmd=sys.argv[1] if len(sys.argv)>1 else "probe"
    if cmd=="probe":
        r=enrich("https://www.linkedin.com/in/anuj-kumar-859b51156")
        print(json.dumps(r,indent=1)[:900])
        if not r.get("ok") and r.get("error")=="PLAN_GATE":
            print("\nPLAN GATE: the key is valid but this SalesQL plan has no API enrichment.")
            print("Upgrade the SalesQL plan to a tier that includes API access, then re-run.")
    elif cmd=="enrich":
        print(json.dumps(enrich(sys.argv[2]),indent=1)[:1200])
    elif cmd=="batch":
        rows=json.load(open(sys.argv[2]))
        st=batch(rows)
        json.dump(rows,open(sys.argv[2],"w"),indent=1)
        print("\n",st)

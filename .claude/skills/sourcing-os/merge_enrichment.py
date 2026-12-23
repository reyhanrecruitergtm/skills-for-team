#!/usr/bin/env python3
"""Merge an enriched CSV (SalesQL / ContactOut / Nymeria export) back into a pack JSON.

Column-name agnostic: finds the LinkedIn URL and any email/phone columns by pattern,
so it works whatever the vendor calls them. Joins on LinkedIn slug, falls back to row_id.

    python3 merge_enrichment.py <enriched.csv> <pack.json>
"""
import csv,json,re,sys
from collections import Counter

PERSONAL=("gmail.","yahoo.","hotmail.","outlook.","live.","icloud.","me.com","aol.",
          "protonmail.","proton.me","gmx.","btinternet.","sky.com","virginmedia.",
          "talktalk.","ntlworld.","googlemail.","hotmail.co.uk","yahoo.co.uk")
EMAIL_RE=re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
PHONE_RE=re.compile(r"\+?\d[\d\s().\-]{7,}\d")

def slug(u):
    u=(u or "").split("?")[0].rstrip("/").lower()
    return u.split("/in/")[-1] if "/in/" in u else ""

def is_personal(e): return any(d in e.lower().split("@")[-1] for d in PERSONAL)

def main(csv_path,pack_path):
    rows=json.load(open(pack_path))
    by_slug={slug(o.get("url")):o for o in rows if slug(o.get("url"))}
    by_id={o.get("row_id"):o for o in rows if o.get("row_id")}
    with open(csv_path,newline="",encoding="utf-8-sig") as f:
        data=list(csv.DictReader(f))
    if not data: print("empty CSV"); return
    cols=list(data[0].keys())
    li_col=next((c for c in cols if re.search(r"linkedin|profile.*url",c,re.I)),None)
    id_col=next((c for c in cols if re.search(r"row.?id",c,re.I)),None)
    print(f"columns: {len(cols)} | linkedin col: {li_col} | row_id col: {id_col}")

    st=Counter(); unmatched=[]
    for r in data:
        o=None
        if li_col and slug(r.get(li_col)): o=by_slug.get(slug(r.get(li_col)))
        if o is None and id_col: o=by_id.get((r.get(id_col) or "").strip())
        if o is None:
            unmatched.append(r.get(li_col) or r.get(id_col) or "?"); st["unmatched"]+=1; continue
        personal,work,phones=[],[],[]
        for c,v in r.items():
            if not v: continue
            v=str(v)
            if re.search(r"mail",c,re.I) or EMAIL_RE.search(v):
                for m in EMAIL_RE.findall(v):
                    (personal if (is_personal(m) or re.search(r"personal|private",c,re.I)) else work).append(m)
            if re.search(r"phone|mobile|cell|direct",c,re.I):
                for m in PHONE_RE.findall(v):
                    if len(re.sub(r"\D","",m))>=9: phones.append(m.strip())
        # de-dup, preserve order
        personal=list(dict.fromkeys(personal)); work=list(dict.fromkeys(work)); phones=list(dict.fromkeys(phones))
        if personal:
            o["personal_email"]=personal[0]
            if len(personal)>1: o["personal_email_alt"]="; ".join(personal[1:3])
            st["personal"]+=1
        if work and not o.get("email"):
            o["email"]=work[0]; o["email_status"]="from enrichment export"; st["work_filled"]+=1
        if phones and not o.get("mobile"):
            o["mobile"]=phones[0]; st["mobile_filled"]+=1
        st["matched"]+=1
    json.dump(rows,open(pack_path,"w"),indent=1)
    print("\nMERGE RESULT")
    for k,v in st.most_common(): print(f"  {k:<14} {v}")
    if unmatched: print("  unmatched sample:",unmatched[:5])
    tot=len(rows)
    print(f"\nPACK NOW: {tot} rows")
    print(f"  personal email : {sum(1 for o in rows if o.get('personal_email'))}")
    print(f"  work email     : {sum(1 for o in rows if o.get('email'))}")
    print(f"  mobile         : {sum(1 for o in rows if o.get('mobile'))}")
    print(f"  no contact     : {sum(1 for o in rows if not any([o.get('personal_email'),o.get('email'),o.get('mobile')]))}")

if __name__=="__main__":
    if len(sys.argv)<3: print(__doc__); sys.exit(1)
    main(sys.argv[1],sys.argv[2])

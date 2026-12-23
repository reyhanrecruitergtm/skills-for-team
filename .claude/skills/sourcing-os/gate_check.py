#!/usr/bin/env python3
"""SourcingOS automated gate check (Locked Rule G).
Runs the mechanical half of the QC checklist over a candidate pack JSON.
The two QC subagents still run - this catches what a regex can catch, so the
agents spend their attention on judgement, not string hygiene.

Usage: python3 gate_check.py <pack.json> [--blocklist qc_blocklist.json]
"""
import json,re,sys,subprocess
from collections import Counter,defaultdict

ROLE_MB=("risk@","info@","admin@","pmo@","hr@","careers@","enquiries@","office@","contact@","hello@")
CRED=r"(irmcert|gradirm|pmp|cmirm|chmc|mapm|ceng|mcmi|cmgr|mciob|acma|cgma)"
CRED_NAME=r"\b(MAPM|MSc|MEng|BEng|BSc|PhD|MBA|IRMCert|GradIRM|CMgr|MCMI|MCIOB|PMP|ChPP|CEng|MIChemE|SIRM|APM|MRICS|MICE|ACMA|CGMA|CMIRM|ChMC)\b"
REGISTERS=("active risk manager","arm","predict!","xactium","riskhive","servicenow")
OWNER=("founder","co-founder","co- founder","founding partner","managing partner",
       "self employed","self-employed")
NOT_PLACEABLE_HEADLINE=(r"\bretired\b",r"\bcareer break\b",r"\bseeking\b",r"\bredundan")
FOREIGN_GEO=("neom","trojena","qiddiya","riyadh","jeddah","dubai","abu dhabi","doha")

def norm(s): return re.sub(r"\s+"," ",(s or "").strip().lower())

def mx(domain,cache={}):
    if domain in cache: return cache[domain]
    try:
        r=subprocess.run(["dig","+short","MX",domain],capture_output=True,text=True,timeout=8)
        cache[domain]=bool(r.stdout.strip())
    except Exception: cache[domain]=None
    return cache[domain]

def run(rows,blocklist=None,check_mx=True):
    F=defaultdict(list)
    def flag(code,o,msg): F[code].append(f"{o.get('first_clean') or o.get('first')} {o.get('last_clean') or o.get('last')}: {msg}")
    bydomain=defaultdict(set); emails=Counter()
    for o in rows:
        e=(o.get("email") or "").lower().strip()
        nm=norm(f"{o.get('first_clean') or ''} {o.get('last_clean') or ''}")
        first=norm(o.get("merge_first") or "")
        last=norm(o.get("last_clean") or "")
        title=(o.get("title") or ""); head=(o.get("headline") or "")
        co=(o.get("company") or "")

        # ---- G-CONTACT ----
        if e:
            emails[e]+=1
            local,_,dom=e.partition("@")
            if e.startswith(ROLE_MB): flag("G1",o,f"role/shared mailbox {e}")
            if re.search(CRED,local): flag("G2",o,f"local-part built from a credential: {e}")
            if last and first and local.startswith(last.split()[0][:4]) and not local.startswith(first[:3]):
                flag("G3",o,f"reversed local-part: {e}")
            if last and "-" in last:
                parts=[p for p in last.split("-") if p]
                if not all(p[:4] in local.replace(".","") for p in parts):
                    flag("G4",o,f"double-barrelled surname truncated: {e} vs {last}")
            if co:
                dd=re.sub(r"[^a-z0-9]","",dom.rsplit(".",1)[0].replace(".co","").replace(".org","").replace(".gov",""))
                cn=norm(co)
                all_w=[w for w in re.split(r"[^a-z0-9]+",cn) if w]
                stop={"the","and","of","for","group","ltd","limited","plc","llp","uk","inc","in","ireland"}
                cw=[w for w in all_w if w not in stop] or all_w
                joined="".join(cw)
                cands={joined, "".join(w[0] for w in all_w), "".join(w[0] for w in cw),
                       "".join(w[:3] for w in cw), "".join(w[:4] for w in cw), cw[0]}
                cands={c for c in cands if len(c)>=3}
                hit=any(c in dd or dd in c or dd in joined for c in cands)
                if not hit: flag("G5",o,f"domain may not match employer: {e} vs {co}")
            if dom.endswith((".fr",".de",".es",".it",".nl")) : flag("G6",o,f"foreign-country domain: {e}")
            if "-usa." in dom or dom.endswith(".us"): flag("G6",o,f"US-entity domain for a UK pack: {e}")
            bydomain[norm(co)].add(dom)
            if o.get("email_status")=="PATTERN-GUESS": flag("G9",o,f"unverified pattern guess: {e}")
            if check_mx and mx(dom) is False: flag("G8",o,f"domain has NO MX record: {dom}")
        # ---- G-PERSON ----
        if any(w in title.lower() for w in OWNER): flag("G11",o,f"owns the firm: {title}")
        for pat in NOT_PLACEABLE_HEADLINE:
            if re.search(pat,head,re.I): flag("G10",o,f"not placeable, per HEADLINE: {head[:70]}")
        # ---- G-FIELD ----
        for fld,lbl in ((o.get("first_clean"),"first"),(o.get("last_clean"),"last")):
            if fld and re.search(CRED_NAME,fld,re.I): flag("G21",o,f"credential left in {lbl} name: {fld}")
        if not last or re.fullmatch(r"[a-z]\.?",last): flag("G22",o,"unusable surname - cannot merge")
        if re.search(r"[*|]|\s{2,}",f"{co}{title}"): flag("G25",o,f"residue in company/title: {co} | {title}")
        if head and title:
            SEN=["head of","director","associate director","principal","lead","senior","manager",
                 "consultant","analyst","engineer","coordinator","planner"]
            t_sen=[w for w in SEN if w in title.lower()]
            h_sen=[w for w in SEN if w in head.lower()]
            # employer named in headline that differs from the company field
            m=re.search(r"\bat\s+([A-Z][A-Za-z&.\- ]{3,40})",head)
            if m and co:
                hco=norm(m.group(1)); 
                if hco[:6] and hco[:6] not in norm(co) and norm(co)[:6] not in hco:
                    flag("G26",o,f"employer conflict: field='{co}' headline='{m.group(1).strip()}'")
            if t_sen and h_sen and not set(t_sen)&set(h_sen):
                flag("G26",o,f"seniority conflict: title='{title}' headline='{head[:60]}'")
        # BUY SIGNAL, not a defect - surface it
        if re.search(r"open to work|seeking (a )?new|looking for (a )?new|#opentowork",head,re.I):
            flag("G-SIGNAL",o,f"states OPEN TO WORK in headline - prioritise: {head[:70]}")
        # ---- G-CLAIM ----
        op=(o.get("opener") or "").lower()
        for r_ in REGISTERS:
            if re.search(r"\b"+re.escape(r_)+r"\b",op) and ("model" in op or "modelling" in op):
                flag("G19",o,f"register named as a modelling tool in opener: {r_}")
        if op and o.get("current_role_proof")=="No (career history)":
            if re.search(r"\b(are you running|you run|you are running|currently running)\b",op):
                flag("G28",o,"present-tense claim on past-role evidence")
        if not op: flag("G27",o,"no opener")
        # ---- G-GEOGRAPHY ----
        blob=norm(f"{title} {head} "+" ".join(e_['quote'] for e_ in (o.get('prose_ev') or [])))
        for g in FOREIGN_GEO:
            if g in blob: flag("G31",o,f"role/evidence references {g.upper()} - verify stated city {o.get('city')}")
        # ---- G-EVIDENCE ----
        ev=o.get("prose_ev") or []
        seen=set(); dupes=0
        for x in ev:
            k=norm(x["quote"])[:120]
            if k in seen: dupes+=1
            seen.add(k)
        if dupes: flag("G17",o,f"{dupes} duplicate evidence quote(s) counted separately")
        if len(ev)<2 and o.get("confidence")=="VERIFIED": flag("G18",o,"single quote but marked VERIFIED")
    # ---- cross-row ----
    for co,doms in bydomain.items():
        if len(doms)>1: F["G7"].append(f"{co}: {len(doms)} different domains -> {sorted(doms)}")
    for e,n in emails.items():
        if n>1: F["G-DUP"].append(f"{e} appears {n}x")
    byemp=defaultdict(list)
    for o in rows: byemp[norm(o.get("company"))].append(o)
    for co,people in byemp.items():
        if len(people)<2 or not co: continue
        seniors=[p for p in people if re.search(r"head of|director|lead|principal",(p.get('title') or ''),re.I)]
        if seniors and len(people)>1:
            F["G15"].append(f"{co}: {len(people)} rows incl. senior ({seniors[0].get('first_clean')}) - conflict-pair risk")
    if blocklist:
        bl={norm(b) for b in blocklist}
        for o in rows:
            n=norm(f"{o.get('first_clean')} {o.get('last_clean')}")
            if any(b in n or n.startswith(b) for b in bl): F["G33"].append(f"{n} is on the blocklist but is in the pack")
    return F

if __name__=="__main__":
    rows=json.load(open(sys.argv[1]))
    bl=None
    if "--blocklist" in sys.argv:
        bl=json.load(open(sys.argv[sys.argv.index("--blocklist")+1]))
    F=run(rows,bl)
    tot=sum(len(v) for v in F.values())
    print(f"GATE CHECK - {len(rows)} rows, {tot} flag(s)\n")
    for code in sorted(F):
        print(f"[{code}] {len(F[code])}")
        for m in F[code][:8]: print("    -",m)
        if len(F[code])>8: print(f"    ... +{len(F[code])-8} more")
    print("\nPASS" if tot==0 else f"\n{tot} item(s) to review before send")

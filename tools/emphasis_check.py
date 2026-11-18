import json, sys, importlib.util
spec=importlib.util.spec_from_file_location("pg","tools/parse_gemini.py")
pg=importlib.util.module_from_spec(spec); spec.loader.exec_module(pg)

DECKS=["CT","GI","HEPATOBILIARY","RESPI","UTI"]
CANDIDATES=["လုံးဝ","ချက်ချင်း","အရေးကြီးဆုံး","တန်းစဉ်းစား","သတိထား","မမေ့","exam trap","must be excluded","single most"]

def high_pct(deck, extra):
    d=json.load(open(f"raw/{deck}.json"))
    words=tuple(list(pg.EMPHASIS)+extra)
    n=hi=0
    for b in d["blocks"]:
        if b["p"]=="SKIP": continue
        n+=1
        h=(b.get("hi") or "").lower()
        if h.strip() and any(w in h for w in words): hi+=1
    return hi,n,round(100*hi/n) if n else 0

print(f"{'deck':14} {'now':>10}   " + "  ".join(f"{c[:9]:>10}" for c in CANDIDATES))
for deck in DECKS:
    base=high_pct(deck,[])
    row=f"{deck:14} {base[0]:>3}/{base[1]:<3}{base[2]:>3}%  "
    for c in CANDIDATES:
        h,n,p=high_pct(deck,[c])
        row+=f"  {h:>3}/{n:<3}{p:>3}%"
    print(row)

print()
print("=== ALL candidates together ===")
for deck in DECKS:
    h,n,p=high_pct(deck,CANDIDATES)
    print(f"  {deck:14} {h:>3}/{n:<3} = {p:>3}%")

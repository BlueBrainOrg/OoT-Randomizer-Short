# usage: adult_weighted.py
# Adult focus costs and checks opened elsewhere, weighted over the draft child focus shares (Young Link quest), from
# results/adult_dungeons.json. Every unused trial item allowed as a pad.
import json, os, sys
from itertools import combinations, product
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from adult_dungeons import DUNGEONS, KEYS
R=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results', 'adult_dungeons.json'), encoding='utf-8'))
FOCI=('Deku Tree','Bottom of the Well','Jabu Jabus Belly','Dodongos Cavern','Spirit Temple')
def focus_weights(r):
    v=r['variant']; bb='Bomb Bag' in v; gg=v.get('Progressive Strength Upgrade',0)>=3
    w={'Deku Tree':1,'Bottom of the Well':1,'Jabu Jabus Belly':1}
    if bb: w['Dodongos Cavern']=2
    w['Spirit Temple']=(0.5 if bb else 0.25) if gg else 1
    t=sum(w.values()); return {k:x/t for k,x in w.items()}
def best(r,f,d):
    p=r['by_child'][f][d]['packages']['most']
    if not p: return None
    c=min(len(x['items']) for x in p); b=[x for x in p if len(x['items'])==c]
    return c, min(x['elsewhere'] for x in b), b
rows=[]
for r in R:
    fw=focus_weights(r)
    for f,w in fw.items(): rows.append((r['weight']*w, r, f))
tot=sum(w for w,_,_ in rows)
print('focus shares', {f: round(sum(w for w,_,g in rows if g==f)/tot,3) for f in FOCI})
print('\nper dungeon, weighted over child focus: cost(pads) pickups elsewhere mean/min/max, share')
for d in DUNGEONS:
    vals=[(w,best(r,f,d)) for w,r,f in rows]; ok=[(w,b) for w,b in vals if b]; sw=sum(w for w,_ in ok)
    c=sum(w*b[0] for w,b in ok)/sw; e=sum(w*b[1] for w,b in ok)/sw
    print(f'  {d:24} pads {c:.1f} pickups {c+KEYS[d]:.1f} elsewhere {e:.1f} ({min(b[1] for _,b in ok)}-{max(b[1] for _,b in ok)}) in {100*sw/tot:.0f}%')
    for f in FOCI:
        sub=[(w,b) for (w,b),(_,_,g) in zip(vals,rows) if g==f and b]
        if sub:
            s=sum(w for w,_ in sub)
            print(f'      {f:20} pads {sum(w*b[0] for w,b in sub)/s:.1f} elsewhere {sum(w*b[1] for w,b in sub)/s:.1f} ({min(b[1] for _,b in sub)}-{max(b[1] for _,b in sub)})')
print('\ncombos weighted')
for k in (1,2,3):
    res=[]
    for ds in combinations(DUNGEONS,k):
        acc=0; sw=0
        for w,r,f in rows:
            opts=[]
            for d in ds:
                p=r['by_child'][f][d]['packages']['most'] or []
                opts.append([set(x['items']) for x in p])
            if any(not o for o in opts): continue
            acc+=w*min(len(set().union(*c)) for c in product(*opts)); sw+=w
        if sw: res.append((acc/sw+sum(KEYS[d] for d in ds), sw/tot, ds))
    res.sort()
    for c,s,ds in res[:8]: print(f'  {" + ".join(ds):66} pickups {c:4.1f} in {100*s:3.0f}%')
# baseline child pads cost
cp={'Deku Tree':1,'Bottom of the Well':2,'Jabu Jabus Belly':3,'Dodongos Cavern':1,'Spirit Temple':3}
print('child focus pickups mean', sum(w*cp[f] for w,_,f in rows)/tot)

# usage: token_rewards.py
# How often each Skulltula reward can be reached, per number of tokens, token deals per shop and share of steered tokens.
# Reads results/focus_tree.sqlite (run focus_query.py summarize first). A Monte Carlo estimate, no seeds are generated.
import json
import os
import random
import sqlite3
from collections import defaultdict,Counter
random.seed(1)
c=sqlite3.connect('file:' + os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results', 'focus_tree.sqlite') + '?mode=ro',uri=True)
BOSS={'FOREST_TEMPLE','FIRE_TEMPLE','WATER_TEMPLE','SHADOW_TEMPLE','SPIRIT_TEMPLE'}
rows=c.execute('''select n.id,n.parent,n.n_adults,n.adults,n.version,n.trials,n.variant,t.share*p.share,s.free_spots,s.prog_pickups,s.locked_areas,k.n_pads+k.keys,a.areas,s.checks
 from node n join sample s on s.node=n.id join sample_area a on a.node=s.node and a.world=s.world join node p on p.id=n.parent
 join node t on t.pick=n.pick and t.level='trials' join package k on k.id=s.package where n.level='adult' and n.n_adults<=2''').fetchall()
V={'Forest':1,'Water':2,'Shadow':2,'Fire':0,'Light':8,'Spirit':2}; M={'Forest':3,'Water':1,'Shadow':2,'Fire':0,'Light':1,'Spirit':6}
cand=[]; castle=Counter()
for r in rows:
    if not BOSS&set(r[3].split('+')) or r[11]>8 or r[10]<10: continue
    ar=json.loads(r[12]); castle[ar.get('INSIDE_GANONS_CASTLE',[0]*5)[2]]+=1
    act=r[5].split('+'); tab=V if r[4]=='vanilla' else M
    gg=json.loads(r[6]).get('Progressive Strength Upgrade',0)>=3
    tot=sum(n for t,n in tab.items() if t not in act)
    rch=tot-(8 if r[4]=='vanilla' and not gg else 0)
    F=r[8]-ar.get('INSIDE_GANONS_CASTLE',[0]*5)[3]
    cand.append((r[1],r[2],r[7],F,r[9],tot,rch,r[13]))
print('castle reach counts',castle.most_common(3),'samples',len(cand))
# 72% of the weight on pairs where a child node has them (the measured share with the maximum of 2), even split otherwise
cnt=Counter((x[0],x[1]) for x in cand)
w=[x[2]*(.72 if x[1]==2 else .28)/cnt[x[0],x[1]] for x in cand]
S=random.choices(cand,w,k=20000)
q=lambda v,p:sorted(v)[int(p*len(v))]
print('free normal spots mean',sum(x[3] for x in S)/len(S),'p10',q([x[3] for x in S],.1),'p90',q([x[3] for x in S],.9),'pairs',sum(x[1]==2 for x in S)/len(S))
print('trial reach mean',sum(x[6] for x in S)/len(S),'all',sum(x[5] for x in S)/len(S))
def hyp(F,N,T): return sum(i<F for i in random.sample(range(N),min(T,N)))
def run(total,deals,skip,mode):
    got=[];need=defaultdict(list)
    for _,_,_,F,prog,tot,rch,_ in S:
        shop=8*deals; reach=7*deals
        if skip: shop=reach; trial=rch
        else: trial=tot
        T=total-shop-trial; N=max(261-20-prog,F)
        if mode=='random': k=hyp(F,N,T)
        else: k=min(round(T*mode),F)+hyp(F-min(round(T*mode),F),N-min(round(T*mode),F),T-min(round(T*mode),F))
        g=reach+rch+k; got.append(g)
        for r in(20,30,40,50):
            if g>=r: need[r].append(max(0,r-reach-rch)/max(k,1))
    f=lambda r:f"{sum(g>=r for g in got)/len(got):4.0%}/{(sum(need[r])/len(need[r]) if need[r] else 0):4.0%}"
    print(f'total {total} deals {deals} skip {skip!s:5} steer {mode!s:6} mean {sum(got)/len(got):5.1f} |',*(f'{r}: {f(r)}' for r in(20,30,40,50)))
print('possible in % of seeds / share of the reachable free normal checks to search')
for a in [(60,1,False,'random'),(60,2,False,'random'),(60,2,True,'random'),(70,2,True,'random'),(80,2,True,'random'),(90,2,True,'random'),(100,2,True,'random'),(60,2,True,.5),(60,2,True,.6),(60,2,True,.75),(60,2,True,1.0),(70,2,True,.5)]: run(*a)

# usage: adult_weights.py
# Tunes the child focus weights of the adult focus dungeons to the decided targets (Adult Link quest), with the Ice Cavern
# left out, and prints the picks per child focus before and after. Reads results/adult_combos.json.
import json, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import adult_combos as C
R=json.load(open(C.OUT))
cases=[(r['weight']*w, f, r['by_child'][f]) for r in R for f,w in r['focus_weights'].items() if f in r['by_child']]
EX=('ICE_CAVERN',)
CAPS=(10,12,8,1)
def run(weights):
    return C.weighted_greedy(cases,*CAPS,weights,EX)
def share(st,f,d): return st['picked'][f][d]/st['focus'][f]
weights={'Deku Tree':{'FOREST_TEMPLE':0.5},'Bottom of the Well':{'FOREST_TEMPLE':0.5},'Spirit Temple':{'SPIRIT_TEMPLE':1},'Dodongos Cavern':{'SHADOW_TEMPLE':1,'SPIRIT_TEMPLE':1}}
targets=[('Spirit Temple','SPIRIT_TEMPLE',0.50),('Dodongos Cavern','SHADOW_TEMPLE',0.35),('Dodongos Cavern','SPIRIT_TEMPLE',0.30)]
for it in range(25):
    st=run(weights)
    err=[(f,d,t,share(st,f,d)) for f,d,t in targets]
    if all(abs(a-t)<0.01 for _,_,t,a in err): break
    for f,d,t,a in err:
        weights[f][d]*= (t/max(a,0.01))**1.5
print('weights', {f:{d:round(v,2) for d,v in w.items()} for f,w in weights.items()})
for label, wts, ex in (('before (no weights, Ice Cavern in)',{},()),('no weights, Ice Cavern out',{},EX),('weighted, Ice Cavern out',weights,EX)):
    st=C.weighted_greedy(cases,*CAPS,wts,ex); tot=sum(st['focus'].values())
    print(f'\n== {label}: fallback {100*st["fallback"]/tot:.0f}%  sizes '+' '.join(f'{k}:{100*st["sizes"][k]/tot:.0f}%' for k in (1,2,3))+f'  pickups {st["pickups"]/tot:.1f}  exterior {st["exterior"]/tot:.1f}')
    allp=C.Counter(); allb=C.Counter()
    for f in st['focus']:
        for d,v in st['picked'][f].items(): allp[d]+=v
        for d,v in st['boss'][f].items(): allb[d]+=v
    print('   all seeds picked: '+', '.join(f'{d.split("_")[0].title()} {100*allp[d]/tot:.0f}%' for d in C.DUNGEONS)+'  | boss: '+', '.join(f'{d.split("_")[0].title()} {100*allb[d]/tot:.0f}%' for d in C.DUNGEONS if allb[d]))
    for f in ('Deku Tree','Bottom of the Well','Jabu Jabus Belly','Dodongos Cavern','Spirit Temple'):
        n=st['focus'][f]
        print(f'   {f:20} sizes '+' '.join(f'{k}:{100*st["sizes_focus"][f][k]/n:.0f}%' for k in (1,2,3))+'  picked '+', '.join(f'{d.split("_")[0].title()} {100*st["picked"][f][d]/n:.0f}' for d in C.DUNGEONS)+'  boss '+', '.join(f'{d.split("_")[0].title()} {100*st["boss"][f][d]/n:.0f}' for d in C.DUNGEONS if st['boss'][f][d]))
print()
for fw in (0.5, 0.25, 0.1):
    w2={k:dict(v) for k,v in weights.items()}
    w2['Deku Tree']['FOREST_TEMPLE']=fw; w2['Bottom of the Well']['FOREST_TEMPLE']=fw
    st=C.weighted_greedy(cases,*CAPS,w2,EX)
    for f in ('Deku Tree','Bottom of the Well'):
        n=st['focus'][f]
        print(f'Forest weight {fw}: {f:20} sizes '+' '.join(f'{k}:{100*st["sizes_focus"][f][k]/n:.0f}%' for k in (1,2,3))+'  picked '+', '.join(f'{d.split("_")[0].title()} {100*st["picked"][f][d]/n:.0f}' for d in C.DUNGEONS if d!='ICE_CAVERN')+'  boss '+', '.join(f'{d.split("_")[0].title()} {100*st["boss"][f][d]/n:.0f}' for d in C.DUNGEONS if st['boss'][f][d]))

import json, sys
from PIL import Image
from mobmeta import meta
ACTS=['stand','move','attack1','hit1','die1']
tag=sys.argv[1]; mids=sys.argv[2:]
uniq=[]; keyidx={}; plan={}
for mid in mids:
    info,acts=meta(mid)
    plan[mid]={'info':{k:info.get(k) for k in ('level','maxHP','PADamage','MADamage','PDRate','MDRate','eva','acc','exp')},'acts':{}}
    for a in ACTS:
        if a not in acts: continue
        lst=[]
        for f in acts[a]:
            k=(f['path'],f['ox'],f['oy'])
            if k not in keyidx:
                im=Image.open(f['path']); w,h=im.size
                keyidx[k]=len(uniq)
                uniq.append({"path":f['path'],"subCategory":"monster","filter":0,"wrapMode":1,"border":{"x":0,"y":0,"z":0,"w":0},"pivot":{"x":round(f['ox']/w,5),"y":round(1-f['oy']/h,5)}})
            lst.append({'u':keyidx[k],'delay':f['delay']})
        plan[mid]['acts'][a]=lst
json.dump(uniq,open('mobup/sprites_%s.json'%tag,'w'),ensure_ascii=False)
json.dump(plan,open('mobup/plan_%s.json'%tag,'w'),ensure_ascii=False)
bad=[u for u in uniq if not(0<=u['pivot']['x']<=1 and 0<=u['pivot']['y']<=1)]
print(tag,len(uniq),'bad',len(bad))

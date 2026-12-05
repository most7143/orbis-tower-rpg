import json, sys
tag=sys.argv[1]
plan=json.load(open('mobup/plan_%s.json'%tag)); res=json.load(open('mobup/res_%s.json'%tag))
names=json.load(open('mobname.json'))
clips=[]; order=[]
for mid,p in plan.items():
    for a,lst in p['acts'].items():
        sp=[{"spriteRUID":res[f['u']]['RUID'],"delay":round(f['delay']/1000.0,3),"customOffset":{"x":0,"y":0}} for f in lst]
        clips.append({"clipName":"Mob_%s_%s"%(mid,a),"clipDesc":"%s %s 원본 %d프레임 (층 확장)"%(names.get(mid,mid),a,len(sp)),"subCategory":"monster","sprites":sp})
        order.append([mid,a])
json.dump(clips,open('mobup/clips_%s.json'%tag,'w'),ensure_ascii=False)
json.dump(order,open('mobup/cliporder_%s.json'%tag,'w'))
print(len(clips))

import xml.etree.ElementTree as ET, json, sys, glob, os
base='/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/Map/Map/Map/'
out={}
for fn in sorted(glob.glob(base+'Map*.xml')):
    ctx=ET.iterparse(fn,events=('start','end'))
    stack=[]
    cur=None
    for ev,el in ctx:
        if ev=='start':
            nm=el.get('name')
            if el.tag=='img':
                cur={'id':nm.replace('.img',''),'name':el.get('itemName',''),'info':{},'back':[],'life':[],'fh':0,'fhx':[1e9,-1e9],'fhy':[1e9,-1e9],'tS':set()}
                stack=[]
            elif el.tag=='node':
                stack.append(nm)
            continue
        # end
        if el.tag=='img':
            c=cur; c['tS']=sorted(c['tS']); out[c['id']]=c; el.clear(); cur=None; continue
        if el.tag=='node':
            path=stack
            if cur is not None and len(path)>=2:
                top=path[0]
                vals={v.get('name'):v.get('value') for v in el if v.tag=='value'}
                if top=='back' and len(path)==2:
                    cur['back'].append((vals.get('bS'),vals.get('no'),vals.get('ani'),vals.get('type'),vals.get('front')))
                elif top=='life' and len(path)==2:
                    cur['life'].append((vals.get('type'),vals.get('id')))
                elif top=='foothold' and len(path)==4:
                    try:
                        x1,y1,x2,y2=[int(vals[k]) for k in('x1','y1','x2','y2')]
                        cur['fh']+=1
                        cur['fhx']=[min(cur['fhx'][0],x1,x2),max(cur['fhx'][1],x1,x2)]
                        cur['fhy']=[min(cur['fhy'][0],y1,y2),max(cur['fhy'][1],y1,y2)]
                    except Exception: pass
                elif len(path)==2 and path[1]=='info' and top.isdigit():
                    if vals.get('tS'): cur['tS'].add(vals['tS'])
            if cur is not None and len(path)==1 and path[0]=='info':
                cur['info']={v.get('name'):v.get('value') for v in el if v.tag=='value'}
            stack.pop()
            if len(stack)<=2: el.clear()
    print(fn,len(out),file=sys.stderr)
json.dump(out,open('map_index.json','w',encoding='utf-8'),ensure_ascii=False)

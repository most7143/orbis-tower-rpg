import re, os, html, json
M='/Volumes/P7/MapleStoryWorld/메이플데이터/'
VERS=['2003_KMS_v1.21','2009_KMS_v2.84','2010_KMS_v2.114','2012_KMS_v2.160','2026_KMS_v1.2.421']
def jobdir(sid):
    j=int(sid)//10000
    return str(j).zfill(3)
def load(v):
    sk={}
    if v.startswith('2003'):
        cur=None
        for line in open(M+v+'/Data/Data/Skill.xml',encoding='utf-8'):
            m=re.search(r'<node name="(\d{7})"',line)
            if m: cur=m.group(1); sk.setdefault(cur,['','','']); continue
            m=re.search(r'<value name="(name|desc|h\d*)" value="([^"]*)"',line)
            if m and cur:
                k=m.group(1); val=html.unescape(m.group(2))
                if k=='name': sk[cur][0]=val
                elif k=='desc': sk[cur][1]=val
                elif not sk[cur][2]: sk[cur][2]=val
        sk={k:tuple(v) for k,v in sk.items() if v[0]}
    else:
        for m in re.finditer(r'<entry id="(\d+)"([^>]*)/>', open(M+v+'/_Strings/Skill.xml',encoding='utf-8').read()):
            a=dict(re.findall(r'(\w+)="([^"]*)"',m.group(2)))
            if 'name' in a:
                h=a.get('h') or a.get('h1') or ''
                for k in sorted(a):
                    if re.match(r'h\d+$',k): h=a[k]  # last level
                sk[m.group(1)]=(html.unescape(a['name']),html.unescape(a.get('desc','')),html.unescape(h))
    return sk
def icon(v,sid):
    if v.startswith('2003'): base=M+v+'/_Resources/Data/Skill/'
    elif v.startswith('2026'): base=M+v+'/_Resources/Skill/_Canvas/'
    else: base=M+v+'/_Resources/Skill/'
    for j in {jobdir(sid), str(int(sid)//10000)}:
        p=f'{base}{j}.img/skill/{sid}/icon.png'
        if os.path.exists(p): return p
    return None

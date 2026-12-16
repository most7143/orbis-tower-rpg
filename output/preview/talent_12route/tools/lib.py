import re, os, csv, json, html
BASE='/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421'
PROJ='/Users/seogeon-u/orbis-tower-rpg'
D=PROJ+'/RootDesk/MyDesk/Data/'
def load_skills():
    sk={}
    for m in re.finditer(r'<entry id="(\d+)"([^>]*)/>', open(BASE+'/_Strings/Skill.xml',encoding='utf-8').read()):
        attrs=dict(re.findall(r'(\w+)="([^"]*)"',m.group(2)))
        if 'name' in attrs: sk[m.group(1)]=(html.unescape(attrs['name']),html.unescape(attrs.get('desc','')),html.unescape(attrs.get('h',attrs.get('h1',''))))
    return sk
def icon_path(sid):
    job=str(int(sid)//10000).zfill(3) if int(sid)//10000<1000 else str(int(sid)//10000)
    # folder naming: try variants
    for j in [str(int(sid)//10000).zfill(3), str(int(sid)//10000)]:
        p=f'{BASE}/_Resources/Skill/_Canvas/{j}.img/skill/{sid}/icon.png'
        if os.path.exists(p): return p
    return None
def rows(f): return list(csv.DictReader(open(D+f,encoding='utf-8-sig')))
def exclusions():
    ids={}; names={}
    def addi(i,src):
        if i and i.strip().isdigit(): ids.setdefault(i.strip(),set()).add(src)
    def addn(n,src):
        if n: names.setdefault(n.strip(),set()).add(src)
    for r in rows('JobSkillTable.csv'): addi(r['OriginalId'],'JobSkillTable'); addn(r['Name'],'JobSkillTable')
    for r in rows('HeroSkillTable.csv'): addn(r['Name'],'HeroSkillTable')
    for r in rows('SkillOrigTable.csv'): addi(r['OrigId'],'SkillOrigTable'); addn(r['OrigName'],'SkillOrigTable')
    for r in rows('AccSetTable.csv'): addi(r['SkillId'],'AccSetTable(세트 효과)')
    for r in rows('SkillBreakTable.csv'): addn(r['Name'],'SkillBreakTable(돌파)')
    for r in rows('CharLevelEffectTable.csv'):
        for n in re.findall(r'\[([^\]]+)\]',r['Label']): addn(n,'CharLevelEffectTable')
    for f in os.listdir(D):
        if f.endswith('.csv') and f not in('TalentTable.csv','TalentRouteTable.csv'):
            rr=rows(f)
            if rr and 'Name' in rr[0]:
                for r in rr: addn(r['Name'],f.replace('.csv',''))
    # icon RUIDs used in other tables -> orig ids
    used=set()
    for f in os.listdir(D):
        if f.endswith('.csv') and f!='TalentTable.csv':
            used|=set(re.findall(r'[0-9a-f]{32}',open(D+f,encoding='utf-8-sig').read()))
    res=json.load(open(PROJ+'/Docs/Skills/V2/Orig/resources.json'))
    for e in res:
        if e.get('OrigId'): addi(e['OrigId'],'플레이어 스킬 리소스(resources.json)')
    return ids,names

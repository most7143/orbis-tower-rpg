import re,pickle
s=open('/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/Packs/Mob/Mob/_root.xml',encoding='utf-8').read()
idx={}
for m in re.finditer(r'\n  <img name="(\d+)\.img"',s):
    idx[m.group(1)]=m.start()+1
print(len(idx))
pickle.dump(idx,open('idx.pkl','wb'))
# inspect variety
print(set(re.findall(r'<canvas name="[^"]*" width="(\d+)"',s[:5000000]))  - {'1'} and 'has real sizes')
print(s.count('_inlink'), s.count('name="head"'))

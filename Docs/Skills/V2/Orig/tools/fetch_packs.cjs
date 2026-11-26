// 사용: node fetch_packs.cjs <skill_orig.json> <출력 packs.json>
// 원본 스킬마다 MSW 리소스 팩 skill/<img>/skill/<id> 를 조회해 요소(rel_path → RUID, 종류, 프레임 수)를 저장한다.
const fs = require('fs');
const api = require('/Users/seogeon-u/orbis-tower-rpg/.claude/skills/msw-search/scripts/msw_resource_api.cjs');
(async () => {
  const items = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const out = fs.existsSync(process.argv[3]) ? JSON.parse(fs.readFileSync(process.argv[3], 'utf8')) : {};
  const ids = [...new Set(items.filter(i => i.img && i.OrigId).map(i => i.img + '/' + i.OrigId))];
  const todo = ids.filter(k => !(k in out));
  for (let i = 0; i < todo.length; i += 8) {
    await Promise.all(todo.slice(i, i + 8).map(async k => {
      const [img, id] = k.split('/');
      const pid = `skill/${img}/skill/${id}`;
      try {
        const j = await api.getResource(pid);
        const el = {};
        for (const e of (j.payload && j.payload.elements) || []) {
          const rp = e.rel_path || e.relPath || (e.payload || {}).rel_path || e.name;
          el[String(rp)] = [e.ruid || e.id, e.type, ((e.payload || {}).frames || []).length];
        }
        out[k] = el;
      } catch (err) { out[k] = null; }
    }));
  }
  fs.writeFileSync(process.argv[3], JSON.stringify(out));
  console.log('packs', Object.keys(out).length, 'null', Object.values(out).filter(v => !v || !Object.keys(v).length).length);
})();

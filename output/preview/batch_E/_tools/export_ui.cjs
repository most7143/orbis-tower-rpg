// .ui → 미리보기용 평면 목록(JSON). UIBuilder 읽기 API만 사용.
const ROOT = process.env.PROJECT_ROOT || "/Users/seogeon-u/orbis-tower-rpg";
process.chdir(ROOT);
const { UIBuilder } = require(ROOT + "/.claude/skills/msw-ui-system/scripts/msw_ui_builder.cjs");
const name = process.argv[2];
const force = (process.argv[3] || "").split(",").filter(Boolean);   // 강제로 켤 경로
const hide = (process.argv[4] || "").split(",").filter(Boolean);    // 강제로 끌 경로
const b = UIBuilder.read("ui/" + name + "." + "ui");
const list = b.listEntities();
const nodes = {};
for (const e of list) {
  const ent = b.find(e.path);
  const js = ent.jsonString;
  const comps = {};
  for (const c of js["@components"]) comps[c["@type"].replace("MOD.Core.", "")] = c;
  nodes[ent.path] = { path: ent.path, name: js.name, enable: js.enable !== false, order: js.displayOrder || 0, comps, children: [] };
}
const rootPath = "/ui/" + name;
for (const p of Object.keys(nodes)) {
  if (p === rootPath) continue;
  const par = p.slice(0, p.lastIndexOf("/"));
  if (nodes[par]) nodes[par].children.push(p);
}
const out = [];
function rel(p) { return p.slice(rootPath.length + 1); }
function walk(p, prect, T) {
  T = T || { ox: 0, oy: 0, s: 1 };   // 3-E: 화면 = o + s·로컬 (UIScale 누적)
  const n = nodes[p];
  const r = rel(p);
  let en = n.enable;
  if (force.includes(r)) en = true;
  if (hide.includes(r)) en = false;
  if (!en) return;
  const t = n.comps.UITransformComponent || {};
  const amin = t.AnchorsMin || { x: 0.5, y: 0.5 }, amax = t.AnchorsMax || { x: 0.5, y: 0.5 };
  const piv = t.Pivot || { x: 0.5, y: 0.5 };
  const pos = t.anchoredPosition || { x: 0, y: 0 };
  const size = t.RectSize || { x: 100, y: 100 };
  let x0, x1, y0, y1;
  const [px0, py0, px1, py1] = prect;
  const pw = px1 - px0, ph = py1 - py0;
  if (amin.x === amax.x) {
    const ax = px0 + amin.x * pw + pos.x;
    x0 = ax - piv.x * size.x; x1 = x0 + size.x;
  } else {
    const om = t.OffsetMin || { x: 0 }, oM = t.OffsetMax || { x: 0 };
    x0 = px0 + amin.x * pw + (om.x || 0); x1 = px0 + amax.x * pw + (oM.x || 0);
  }
  if (amin.y === amax.y) {
    const ay = py0 + amin.y * ph + pos.y;
    y0 = ay - piv.y * size.y; y1 = y0 + size.y;
  } else {
    const om = t.OffsetMin || { y: 0 }, oM = t.OffsetMax || { y: 0 };
    y0 = py0 + amin.y * ph + (om.y || 0); y1 = py0 + amax.y * ph + (oM.y || 0);
  }
  const lrect = [x0, y0, x1, y1];
  const ns = (t.UIScale && t.UIScale.x) || 1;
  const pvx = x0 + piv.x * (x1 - x0), pvy = y0 + piv.y * (y1 - y0);
  const T2 = { ox: T.ox + T.s * pvx * (1 - ns), oy: T.oy + T.s * pvy * (1 - ns), s: T.s * ns };
  const rect = [T2.ox + T2.s * x0, T2.oy + T2.s * y0, T2.ox + T2.s * x1, T2.oy + T2.s * y1];   // 자기 배율도 피벗 기준 적용
  const s = n.comps.SpriteGUIRendererComponent, tx = n.comps.TextGUIRendererComponent;
  const item = { path: r, rect, scale: t.UIScale || null };
  const ks = T2.s;
  if (s && s.Enable !== false) item.sprite = { ruid: (s.ImageRUID && s.ImageRUID.DataId) || "", type: s.Type, color: s.Color, fill: s.Type === 3 ? s.FillAmount : null };
  if (tx && tx.Enable !== false) item.text = { s: tx.Text, size: tx.FontSize * ks, color: tx.FontColor, font: tx.Font, h: tx.HorizontalAlignment, v: tx.VerticalAlignment, bold: tx.FontStyle === 1 };
  item.mask = !!n.comps.MaskComponent;
  out.push(item);
  const kids = n.children.slice().sort((a, c) => nodes[a].order - nodes[c].order);
  for (const k of kids) walk(k, lrect, T2);
}
walk(rootPath, [-960, -540, 960, 540]);
process.stdout.write(JSON.stringify(out));

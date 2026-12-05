// 3-E 전투 중 화면 묶음: 기존 엔티티(UUID·배치·크기 유지)에 키트 그림·팔레트를 입히고 이펙트·선택 강조·등급 테두리 노드를 추가한다.
// 실행: node output/preview/batch_E/_tools/build_batchE.cjs  (프로젝트 루트 기준, .ui 는 UIBuilder 로만 수정)
// 대상: TarotUI(직업 선택·스킬/돌파 선택지), DealUI(여신의 제안), WorkshopUI(정비소·장신구 상점), MysteryUI(물음표 사건).
// 같은 경로 노드는 덮어쓰기라 다시 돌려도 결과는 같다. TarotUI Choice/Pick 의 UIScale 0.72 는 건드리지 않는다.
const ROOT = process.env.PROJECT_ROOT || "/Users/seogeon-u/orbis-tower-rpg";
process.chdir(ROOT);
const { UIBuilder } = require(ROOT + "/.claude/skills/msw-ui-system/scripts/msw_ui_builder.cjs");
const kit = require(ROOT + "/.claude/skills/msw-ui-system/scripts/ui_kit.cjs");
const M = kit.manifest, P = kit.palette;
const SPR = "MOD.Core.SpriteGUIRendererComponent", TXT = "MOD.Core.TextGUIRendererComponent", BTN = "MOD.Core.ButtonComponent", CG = "MOD.Core.CanvasGroupComponent";
const WHITE_SQ = "2860136c06ab075439721c027de365af";
const U = (n) => "ui/" + n + "." + "ui";
const W = (a) => ({ r: 1, g: 1, b: 1, a: a === undefined ? 1 : a });

function reskin(b, p, key, o = {}) {
  const a = M.assets[key];
  b.patchComponent(p, SPR, { ImageRUID: { DataId: kit.ruid(key) }, Type: a.type === "Simple" ? 0 : 1, Color: W(o.alpha), PreserveSprite: 0, Enable: true });
}
function solid(b, p, hex, alpha) { b.patchComponent(p, SPR, { ImageRUID: { DataId: WHITE_SQ }, Type: 0, Color: kit.hex(hex, alpha) }); }
function clear(b, p) { b.patchComponent(p, SPR, { ImageRUID: { DataId: WHITE_SQ }, Type: 0, Color: W(0) }); }   // 옛 그림 정리(투명)
function dim(b, p) { solid(b, p, "#000000", 0.55); }
function txt(b, p, o) {
  const u = {};
  if (o.font) u.Font = o.font;
  if (o.color) u.FontColor = kit.hex(o.color, o.alpha);
  if (o.size) u.FontSize = o.size;
  b.patchComponent(p, TXT, u);
}
function swapGroup(b, p, group, o = {}) {
  const g = M.groups[group];
  const r = (k) => ({ DataId: kit.ruid(g[k] && M.assets[g[k]] ? g[k] : g.normal) });
  const t = M.assets[g.normal].type === "Simple" ? 0 : 1;
  b.patchComponent(p, SPR, { ImageRUID: r(o.selected ? "selected" : "normal"), Type: t, Color: W(), PreserveSprite: 0 });
  if (b.hasComponent(p, BTN)) b.patchComponent(p, BTN, { Transition: 2, Selectable: false, ImageRUIDs: { HighlightedSprite: r("hover"), PressedSprite: r("pressed"), SelectedSprite: r("selected"), DisabledSprite: r("disabled") } });
}
function addCG(b, p) {
  if (!b.hasComponent(p, CG)) b.addComponent(p, CG, { "@type": CG, Enable: true, GroupAlpha: 1, Interactable: true, BlocksRaycasts: true });
}
function closeX(b, p, pos) {
  swapGroup(b, p, "close");
  b.patch(p, pos ? { rect_size: [66, 66], pos } : { rect_size: [66, 66] });
  if (b.hasComponent(p, TXT)) b.patchComponent(p, TXT, { Enable: false });
}
function selLoop(b, p, w, h, pos) { kit.fx(b, p, "fx_select_loop", { rect_size: [w + 28, h + 28], pos: pos || [0, 0] }); }
function ring(b, p, size, pos) { kit.grade(b, p, "rare", { anchor: "middle-center", pos: pos || [0, 0], rect_size: size }); b.patch(p, { enable: false }); }
const REVEAL_OFF = [-110, 120];   // 등급 공개 캔버스 그림 중심 보정(원본 px, 배율 곱해 사용) — 3-D 메모
function revealSet(b, base, scale, pos) {
  const p0 = pos || [0, 0];
  kit.fx(b, base + "/FxReveal", "fx_reveal_epic", { scale, pos: [p0[0] + Math.round(REVEAL_OFF[0] * scale), p0[1] + Math.round(REVEAL_OFF[1] * scale)] });
  kit.fx(b, base + "/FxGet", "fx_get", { scale: scale * 5, pos: p0 });
}
const COLOR_MAP = { "#337A1F": P.green_text, "#BF382E": P.red, "#B23743": P.red, "#23272F": P.text_1, "#232B36": P.text_1, "#242B36": P.text_1, "#596674": P.text_2, "#506074": P.text_2, "#1F5785": P.blue };
function hexOf(c) { return "#" + [c.r, c.g, c.b].map((v) => Math.round(v * 255).toString(16).padStart(2, "0")).join("").toUpperCase(); }
function normalizeText(b) {
  for (const e of b.listEntities()) {
    const c = b.getComponent(e.path, TXT);
    if (!c) continue;
    const u = {};
    if (c.Font === "Dotum") u.Font = "Default";
    if (c.FontColor) { const m = COLOR_MAP[hexOf(c.FontColor)]; if (m) u.FontColor = kit.hex(m, c.FontColor.a); }
    if (Object.keys(u).length) b.patchComponent(e.path, TXT, u);
  }
}
function each(n, f) { for (let i = 1; i <= n; i++) f(i); }
const exists = (b, p) => !!b.find(p);
const size = (b, p) => { const t = b.getComponent(p, "MOD.Core.UITransformComponent"); return [Math.round(t.RectSize.x), Math.round(t.RectSize.y)]; };
const posOf = (b, p) => { const t = b.getComponent(p, "MOD.Core.UITransformComponent"); return [Math.round(t.anchoredPosition.x), Math.round(t.anchoredPosition.y)]; };

// ───── TarotUI
{
  const b = UIBuilder.read(U("TarotUI"));
  // 스킬·돌파 선택 카드 3장(Pick, UIScale 0.72 유지): 칸 5상태 + 등급 테두리 + 선택 강조 루프 + 공개 연출
  const Pk = "Choice/Pick";
  each(3, (i) => {
    const c = `${Pk}/Card${i}`;
    swapGroup(b, c, "slot");
    const [w, h] = size(b, c);
    reskin(b, `${c}/Badge`, "new");
    b.patch(`${c}/Badge`, { rect_size: [116, 64] });            // NEW 표식 2배(원본 58×32 의 2배), 위치는 로직이 정함
    each(3, (k) => { reskin(b, `${c}/Star${k}`, "star_empty"); b.patch(`${c}/Star${k}`, { rect_size: [44, 40] }); });
    txt(b, `${c}/Name`, { font: "Maple" });
    ring(b, `${c}/Ring`, [w, h]);                                // 카드 종류 → 등급 테두리(런타임)
    selLoop(b, `${c}/Sel`, w, h);                               // 마우스를 올린 카드 맥동
    revealSet(b, c, 0.6, [0, 40]);                               // 카드가 펼쳐질 때 공개 연출
  });
  reskin(b, `${Pk}/Heading`, "panel_dark");
  txt(b, `${Pk}/HeadingText`, { font: "Maple", color: P.text_on_dark });
  reskin(b, `${Pk}/SubPanel`, "panel_inner");
  txt(b, `${Pk}/Remain`, { color: P.text_on_dark });           // 어두운 바탕(0.93) 위 글자
  // 옛 작은 카드(Choice/Card*, 꺼짐)·옛 직업 펼침(Draft, 쓰지 않음): 옛 그림 정리만
  const oldCard = (c, starPaths, newPath) => {
    reskin(b, c, "slot_normal");
    if (b.hasComponent(c, BTN)) swapGroup(b, c, "slot");
    clear(b, `${c}/Gold`);
    reskin(b, `${c}/Gold/Face`, "panel_inner");
    for (const s of starPaths) reskin(b, s, "star_empty");
    if (newPath) reskin(b, newPath, "new");
  };
  each(3, (i) => oldCard(`Choice/Card${i}`, [1, 2, 3].map((k) => `Choice/Card${i}/Gold/Face/Star${k}`), `Choice/Card${i}/New`));
  each(7, (i) => oldCard(`Draft/Card${i}`, [], null));
  for (const t of ["Choice/Title", "Draft/Title"]) txt(b, t, { font: "Maple" });
  clear(b, "JobSelect/Ornaments");                              // 옛 solid_white(투명) 정리
  // 직업 선택: 카드 칸 5상태(로직이 상태 그림을 칠함) + 선택 카드 맥동, 확인 버튼 = 공용 초록 long
  each(3, (i) => {
    const c = `JobSelect/Cards/Card_${i}`;
    reskin(b, c, "slot_normal");
    const [w, h] = size(b, c);
    selLoop(b, `${c}/Sel`, w, h);
  });
  const gl = M.buttons.ruids.green.long;
  b.patchComponent("JobSelect/Confirm", SPR, { ImageRUID: { DataId: gl.normal }, Type: 1, Color: W(), PreserveSprite: 0 });
  b.patchComponent("JobSelect/Confirm/Label", TXT, { FontColor: W(), OutlineColor: M.buttons.textByColor.green.OutlineColor });
  // 선택 확정 연출: 화면(Choice)이 바로 닫혀도 보이도록 루트 바로 아래(맨 위 그리기)
  kit.fx(b, "FxPickBurst", "fx_burst", { scale: 0.6 });
  kit.fx(b, "FxPickLevel", "fx_levelup", { scale: 0.6 });
  normalizeText(b);
  b.write(U("TarotUI"));
}

// ───── DealUI (여신의 제안): window_titled + 두 제안 판 panel_inner, 열림 fx_burst, 선택 fx_get
{
  const b = UIBuilder.read(U("DealUI"));
  const D = "Deal";
  reskin(b, D, "window_titled");
  addCG(b, D);
  b.patch(`${D}/Title`, { pos: [0, 420 - 32] });                // 머리띠(64) 가운데
  txt(b, `${D}/Title`, { font: "Maple", size: 30, color: P.text_on_dark });
  txt(b, `${D}/Sub`, { font: "Default", color: P.text_2 });
  for (const k of ["Angel", "Devil"]) {
    const c = `${D}/Col_${k}`;
    reskin(b, c, "panel_inner");
    reskin(b, `${c}/Good`, "panel_inner", { alpha: 0 });
    reskin(b, `${c}/Bad`, "panel_inner", { alpha: 0 });
    txt(b, `${c}/Name`, { font: "Maple" });
  }
  dim(b, `${D}/Dim`);
  dim(b, "ScreenDim");
  kit.fx(b, `${D}/FxBurst`, "fx_burst", { scale: 0.9 });          // 보스 보상 제안 창이 열릴 때 가운데
  for (const [k, x] of [["Angel", -316], ["Devil", 316]]) kit.fx(b, `FxGet${k}`, "fx_get", { scale: 2.2, pos: [x, -28] });   // 고른 제안(창이 닫혀도 보이게 루트)
  normalizeText(b);
  b.write(U("DealUI"));
}

// ───── WorkshopUI (정비소): window_titled + 묶음 판, 진열 카드 row, 장착 칸 slot, 놓을 칸 깜빡임 = fx_select_loop
{
  const b = UIBuilder.read(U("WorkshopUI"));
  dim(b, "Dim");
  const Wn = "Win";
  reskin(b, Wn, "window_titled");
  addCG(b, Wn);
  const band = 930 / 2 - 32;                                      // 433
  b.patch(`${Wn}/Title`, { pos: [posOf(b, `${Wn}/Title`)[0], band] });
  txt(b, `${Wn}/Title`, { font: "Maple", size: 30, color: P.text_on_dark });
  b.patch(`${Wn}/Meso`, { pos: [posOf(b, `${Wn}/Meso`)[0], band] });
  txt(b, `${Wn}/Meso`, { font: "Maple", size: 26, color: P.text_on_dark });
  closeX(b, `${Wn}/Close`, [posOf(b, `${Wn}/Close`)[0], band]);
  for (const p of ["Party", "Shop", "Detail"]) reskin(b, `${Wn}/${p}`, "panel_inner");
  for (const p of ["Party/Head", "Shop/Head"]) txt(b, `${Wn}/${p}`, { font: "Maple" });
  each(3, (m) => {
    const r = `${Wn}/Party/Row${m}`;
    reskin(b, r, "row_normal");
    each(3, (s) => {
      const c = `${r}/Slot${s}`;
      swapGroup(b, c, "slot");
      const [w, h] = size(b, c);
      b.remove(`${c}/Blink`);                                      // 옛 금색 테두리 → 키트 선택 루프(같은 경로·이름)
      selLoop(b, `${c}/Blink`, w, h);
      kit.fx(b, `${c}/FxGet`, "fx_get", { scale: 1.5 });          // 구매·바꿔 끼기 안착
    });
  });
  each(3, (i) => swapGroup(b, `${Wn}/Shop/Item${i}`, "row"));
  kit.fx(b, `${Wn}/Shop/FxReroll`, "fx_execute", { pos: posOf(b, `${Wn}/Shop/Reroll`), rect_size: [112, 96] });   // 다시 뽑기 누름
  normalizeText(b);
  b.write(U("WorkshopUI"));
}

// ───── MysteryUI (물음표): window_titled + 본문 판, 열림 PopupOpen, 받기 fx_get
{
  const b = UIBuilder.read(U("MysteryUI"));
  dim(b, "Dim");
  reskin(b, "Win", "window_titled");
  addCG(b, "Win");
  b.patch("Win/Title", { pos: [0, 230 - 32] });
  txt(b, "Win/Title", { font: "Maple", size: 30, color: P.text_on_dark });
  reskin(b, "Win/Body", "panel_inner");
  kit.fx(b, "FxGet", "fx_get", { scale: 2.2, pos: [0, 10] });     // 받는다(창이 닫혀도 보이게 루트)
  normalizeText(b);
  b.write(U("MysteryUI"));
}
console.log("done");

// ───── DealUI 보정: 화면 어둡게(ScreenDim)가 창(Deal) 위에 그려지던 순서를 창 아래로(형제 순서만 교체)
{
  const b = UIBuilder.read(U("DealUI"));
  b.patch("ScreenDim", { display_order: 0 });
  b.patch("Deal", { display_order: 1 });
  b.write(U("DealUI"));
}

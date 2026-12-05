// 3-D 캐릭터·뽑기 묶음: 기존 엔티티(UUID·배치 유지)에 키트 그림·팔레트를 입히고 이펙트·알림·등급 테두리 노드를 추가한다.
// 실행: node output/preview/batch_D/_tools/build_batchD.cjs  (프로젝트 루트 기준, .ui 는 UIBuilder 로만 수정)
// 대상: CharacterUI, CharGachaUI, GachaUI(스킬 뽑기), PetUI.  RelicUI 는 보류(다른 작업과 겹침).
// 한 번만 실행하는 스크립트다(이펙트 노드는 같은 경로면 덮어쓰기라 다시 돌려도 결과는 같다).
const ROOT = process.env.PROJECT_ROOT || "/Users/seogeon-u/orbis-tower-rpg";
process.chdir(ROOT);
const { UIBuilder } = require(ROOT + "/.claude/skills/msw-ui-system/scripts/msw_ui_builder.cjs");
const kit = require(ROOT + "/.claude/skills/msw-ui-system/scripts/ui_kit.cjs");
const M = kit.manifest, P = kit.palette;
const SPR = "MOD.Core.SpriteGUIRendererComponent", TXT = "MOD.Core.TextGUIRendererComponent", BTN = "MOD.Core.ButtonComponent", CG = "MOD.Core.CanvasGroupComponent";
const WHITE_SQ = "2860136c06ab075439721c027de365af";
const U = (n) => "ui/" + n + "." + "ui";
const W = (a) => ({ r: 1, g: 1, b: 1, a: a === undefined ? 1 : a });
const REVEAL_SCALE = 0.3;   // 등급 공개 캔버스 734~866px → 약 220×263

function reskin(b, p, key, o = {}) {
  const a = M.assets[key];
  b.patchComponent(p, SPR, { ImageRUID: { DataId: kit.ruid(key) }, Type: a.type === "Simple" ? 0 : 1, Color: W(o.alpha), PreserveSprite: 0, Enable: true });
}
function solid(b, p, hex, alpha) {
  b.patchComponent(p, SPR, { ImageRUID: { DataId: WHITE_SQ }, Type: 0, Color: kit.hex(hex, alpha) });
}
function dim(b, p) { solid(b, p, "#000000", 0.55); }
function txt(b, p, o) {
  const u = {};
  if (o.font) u.Font = o.font;
  if (o.color) u.FontColor = kit.hex(o.color);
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
  if (b.hasComponent(p, TXT)) b.patchComponent(p, TXT, { Enable: false });   // 닫기는 글자 없이 X 그림만
}
// 좌우 넘김 화살표(3-D 키트 추가분): 그림 78×48, 글자 끔, 88 터치 확장
function arrow(b, p, dir) {
  swapGroup(b, p, "arrow_" + dir);
  b.patch(p, { rect_size: [78, 48] });
  if (b.hasComponent(p, TXT)) b.patchComponent(p, TXT, { Enable: false });
  b.sprite(p + "/Hit", { anchor: "middle-center", pos: [0, 0], rect_size: [96, 88], color: { r: 1, g: 1, b: 1, a: 0 }, sprite_type: 0, raycast: true });
}
function tabText(b, p, size) { txt(b, p, { font: "Maple", color: "#D5DAE0", size }); }
function divider(b, p) { reskin(b, p, "divider"); }
// 선택 강조 루프(fx_select_loop): 칸보다 28px 크게, 꺼진 상태로 추가. 재생은 _MainPanelLogic:UiPulse
function selLoop(b, p, w, h, pos) { kit.fx(b, p, "fx_select_loop", { rect_size: [w + 28, h + 28], pos: pos || [0, 0] }); }
// 등급 테두리(꺼짐). 그림은 런타임에서 등급에 맞게 바꾼다(기본 rare)
function ring(b, p, size, pos) {
  kit.grade(b, p, "rare", { anchor: "middle-center", pos: pos || [0, 0], rect_size: size });
  b.patch(p, { enable: false });
}
// 결과 칸 이펙트 세트: 등급 공개(fx_reveal_*: 한 노드, 런타임에서 키 선택) + 일반 획득(fx_get)
// 등급 공개 원본 캔버스는 그림이 오른쪽 아래에 치우쳐 있다(그림 중심 = 캔버스 중심 + (110, -120)px, 0.3배 → (33, -36)). 노드를 반대로 옮겨 칸 가운데에 맞춘다.
const REVEAL_SHIFT = [-34, 32];
function revealSet(b, base, pos) {
  const p0 = pos || [0, 0];
  kit.fx(b, base + "/FxReveal", "fx_reveal_epic", { scale: REVEAL_SCALE, pos: [p0[0] + REVEAL_SHIFT[0], p0[1] + REVEAL_SHIFT[1]] });
  kit.fx(b, base + "/FxGet", "fx_get", { pos: pos || [0, 0] });
}
// 글자: Dotum → Default, 팔레트 밖 색을 팔레트로
const COLOR_MAP = { "#337A1F": P.green_text, "#BF382E": P.red, "#23272F": P.text_1, "#232B36": P.text_1, "#1F5785": P.blue, "#242B36": P.text_1 };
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

// 전체 페이지 골격(성장창과 같음): 바탕 window_titled, 위 띠 charcoal 단색, 띠 아래 선 파랑, 닫기 X
function fullPage(b, R) {
  reskin(b, `${R}/Bg`, "window_titled");
  if (exists(b, `${R}/Bg/HeadBg`)) b.remove(`${R}/Bg/HeadBg`);       // 꺼진 옛 겹판(panel_outer) 정리
  solid(b, `${R}/Frame`, P.charcoal, 1);
  solid(b, `${R}/HeadLine`, P.blue, 1);
  closeX(b, `${R}/Close`);
}

// ───── CharacterUI: 배치/정보 하위 탭 구조·기능 그대로, 그림·톤만 키트로
{
  const b = UIBuilder.read(U("CharacterUI"));
  const R = "Root";
  fullPage(b, R);
  for (const t of ["TabPlace", "TabInfo"]) { swapGroup(b, `${R}/${t}`, "tab"); tabText(b, `${R}/${t}`, 30); }
  kit.notify(b, `${R}/TabInfo/FxNotify`, { anchor: "middle-center", pos: [140, 32], scale: 0.6 });   // 레벨업 가능 캐릭터 알림
  for (const p of ["List", "Party", "PlaceList", "Detail"]) reskin(b, `${R}/${p}`, "panel_inner");
  // 정보 탭 세로 목록: 줄 + 잠금 덮개 + 편성 번호 + 선택 루프 + 레벨업 가능 알림
  each(5, (n) => {
    const c = `${R}/List/Job${n}`;
    swapGroup(b, c, "row");
    reskin(b, `${c}/Lock`, "cooldown_cover", { alpha: 0.85 });
    reskin(b, `${c}/Lock/Icon`, "lock_small");
    b.patch(`${c}/Lock/Icon`, { rect_size: [40, 46] });
    reskin(b, `${c}/PartyMark`, "tab_selected");
    txt(b, `${c}/PartyMark/Num`, { font: "Maple", color: P.text_on_dark });
    const [w, h] = size(b, c);
    selLoop(b, `${c}/Sel`, w, h);
    kit.notify(b, `${c}/FxNotify`, { anchor: "middle-center", pos: [w / 2 - 14, h / 2 - 14], scale: 0.6 });
  });
  // 배치 탭 캐릭터 줄: 칸
  each(5, (n) => {
    const c = `${R}/PlaceList/Job${n}`;
    swapGroup(b, c, "slot");
    reskin(b, `${c}/Lock`, "cooldown_cover", { alpha: 0.85 });
    reskin(b, `${c}/PartyMark`, "tab_selected");
    txt(b, `${c}/PartyMark/Num`, { font: "Maple", color: P.text_on_dark });
    const [w, h] = size(b, c);
    selLoop(b, `${c}/Sel`, w, h);
  });
  // 편성 칸 3개: 칸 + 메인 표식 + 선택 루프
  each(3, (k) => {
    const c = `${R}/Party/Slot${k}`;
    swapGroup(b, c, "slot");
    if (exists(b, `${c}/Main`)) { reskin(b, `${c}/Main`, "tab_selected"); txt(b, `${c}/Main/Label`, { font: "Maple", color: P.text_on_dark }); }
    const [w, h] = size(b, c);
    selLoop(b, `${c}/Sel`, w, h);
  });
  // 상세: 경험치 게이지, 경험의 서 줄, 스킬 8칸, 스킬 상세, 돌파 칩
  const D = `${R}/Detail`;
  reskin(b, `${D}/ExpBg`, "gauge_track");
  reskin(b, `${D}/ExpFill`, "gauge_fill_green");
  swapGroup(b, `${D}/Book1`, "row");
  kit.fx(b, `${D}/Book1/FxExec`, "fx_execute", { pos: [-104, 0], rect_size: [84, 72] });   // 레벨업 누름
  kit.fx(b, `${D}/FxLevel`, "fx_levelup", { pos: [-560, 300], scale: 0.5 });                 // 레벨업·전직(차수 돌파) 결과
  kit.fx(b, `${D}/FxExecTier`, "fx_execute", { pos: [-704, 346], rect_size: [96, 82] });     // 전직 누름(차수 배지 위)
  kit.fx(b, `${D}/FxGet`, "fx_get", { pos: [-704, 346] });                                   // 공용 카드 해금
  each(8, (i) => {
    const c = `${D}/Skills/Skill${i}`;
    swapGroup(b, c, "slot");
    const [w, h] = size(b, c);
    selLoop(b, `${c}/Sel`, w, h);
    kit.fx(b, `${c}/FxNew`, "fx_levelup", { pos: [0, 22], scale: 0.3 });   // 새 스킬 획득
  });
  reskin(b, `${D}/SkillInfo`, "row_normal");
  each(6, (k) => swapGroup(b, `${D}/SkillInfo/Break${k}`, "row"));
  txt(b, `${D}/TierName`, { font: "Maple" });
  normalizeText(b);
  b.write(U("CharacterUI"));
}

// ───── CharGachaUI: 전체 페이지 + 배너·결과 판, 확률·교환 창 popup, 결과 칸 등급 테두리·공개 연출
{
  const b = UIBuilder.read(U("CharGachaUI"));
  const R = "Root";
  fullPage(b, R);
  txt(b, `${R}/Title`, { font: "Maple" });
  reskin(b, `${R}/Banner`, "panel_inner");
  reskin(b, `${R}/Result`, "panel_inner");
  reskin(b, `${R}/Banner/IconBox`, "slot_normal");
  reskin(b, `${R}/Banner/PointBox`, "row_normal");
  txt(b, `${R}/Banner/Title`, { font: "Maple" });
  // 결과 칸 10개: 칸 + 등급 테두리(아이콘 둘레) + 공개 연출
  each(10, (n) => {
    const c = `${R}/Result/Cell${n}`;
    reskin(b, c, "slot_normal");
    ring(b, `${c}/Ring`, [140, 140], [0, 44]);
    revealSet(b, c, [0, 30]);
  });
  for (const k of ["BtnOne", "BtnTen"]) kit.fx(b, `${R}/Result/${k}/FxExec`, "fx_execute", { rect_size: [112, 96] });   // 뽑기 누름
  // 확률·교환 창: window_titled(머리띠 64) + 본문 묶음 판, 제목·닫기를 머리띠 가운데로
  const Mo = `${R}/Modal`;
  dim(b, `${Mo}/Dim`);
  for (const w of ["Exchange", "Rate"]) {
    reskin(b, `${Mo}/${w}`, "window_titled");
    addCG(b, `${Mo}/${w}`);
    reskin(b, `${Mo}/${w}/Body`, "panel_inner");
    b.patch(`${Mo}/${w}/Title`, { pos: [24, -4] });          // 위쪽 왼쪽 피벗, 높이 56 → 가운데 = 머리띠 가운데(-32)
    txt(b, `${Mo}/${w}/Title`, { font: "Maple", size: 30, color: P.text_on_dark });
    closeX(b, `${Mo}/${w}/Close`, [-12, 0]);
  }
  each(5, (n) => {
    const c = `${Mo}/Exchange/Body/Job${n}`;
    swapGroup(b, c, "slot");
    const [w, h] = size(b, c);
    selLoop(b, `${c}/Sel`, w, h);
  });
  normalizeText(b);
  b.write(U("CharGachaUI"));
}

// ───── GachaUI (스킬 뽑기 popup): window_titled, 칸 slot, 화살표 키트, 등급 테두리·공개 연출, 새 스킬 fx_levelup
{
  const b = UIBuilder.read(U("GachaUI"));
  dim(b, "Dim");
  const Pn = "Panel";
  addCG(b, Pn);
  reskin(b, `${Pn}/Bg`, "window_titled");
  if (exists(b, `${Pn}/Bg/ThemeBody`)) b.remove(`${Pn}/Bg/ThemeBody`);   // 옛 본문 겹판
  if (exists(b, `${Pn}/TitleBg`)) b.remove(`${Pn}/TitleBg`);             // 제목은 차콜 머리띠 위 흰 글자
  const bandY = 420 - 32;                                                 // 창 위 끝(420)에서 머리띠(64) 가운데
  b.patch(`${Pn}/Title`, { pos: [0, bandY] });
  txt(b, `${Pn}/Title`, { font: "Maple", size: 30, color: P.text_on_dark });
  closeX(b, `${Pn}/Close`, [375, bandY]);
  reskin(b, `${Pn}/ProgressBg`, "panel_inner");
  reskin(b, `${Pn}/Select/Tag`, "panel_inner");
  arrow(b, `${Pn}/Select/Prev`, "left");
  arrow(b, `${Pn}/Select/Next`, "right");
  kit.fx(b, `${Pn}/Stage/FxExec`, "fx_execute", { pos: [0, -182], rect_size: [168, 144] });   // 뽑기 누름(상자 위)
  const cell = (c) => {
    reskin(b, `${c}/Frame`, "slot_normal");
    b.patchComponent(`${c}/Icon`, SPR, { ImageRUID: { DataId: "" }, Type: 0, PreserveSprite: 0 });   // 아이콘은 공개 때 스킬 그림
    ring(b, `${c}/Ring`, [128, 128]);
    revealSet(b, c);
  };
  each(10, (i) => cell(`${Pn}/Results/Cell_${i}`));
  cell(`${Pn}/Single`);
  const Un = `${Pn}/Unlock`;
  reskin(b, Un, "window_light");
  addCG(b, Un);
  if (exists(b, `${Un}/ThemeBody`)) b.remove(`${Un}/ThemeBody`);
  reskin(b, `${Un}/Frame`, "slot_normal");
  b.patchComponent(`${Un}/Icon`, SPR, { ImageRUID: { DataId: "" }, Type: 0, PreserveSprite: 0 });
  ring(b, `${Un}/Ring`, [128, 128], [0, 70]);
  kit.fx(b, `${Un}/FxLevel`, "fx_levelup", { pos: [0, 90], scale: 0.55 });   // 새 스킬 획득
  txt(b, `${Un}/Title`, { font: "Maple" });
  normalizeText(b);
  b.write(U("GachaUI"));
}

// ───── PetUI (성장 4번 탭): 묶음 판 panel_inner, 칸 slot, 게이지, 결과 popup window_titled, 등급 테두리·공개 연출
{
  const b = UIBuilder.read(U("PetUI"));
  const Pn = "Panel";
  for (const p of ["DetailBg", "GachaBg", "ListBg", "SlotBg"]) reskin(b, `${Pn}/${p}`, "panel_inner");
  divider(b, `${Pn}/DetailBg/Div`);
  reskin(b, `${Pn}/DetailBg/IconBg`, "slot_normal");
  ring(b, `${Pn}/DetailBg/IconBg/Ring`, [140, 140]);
  reskin(b, `${Pn}/GachaBg/ExpBg`, "gauge_track");
  b.patchComponent(`${Pn}/GachaBg/ExpBg/Fill`, SPR, { ImageRUID: { DataId: kit.ruid("gauge_fill_green") }, Type: 3, FillMethod: 0, Color: W(), PreserveSprite: 0 });
  swapGroup(b, `${Pn}/GachaBg/Rates`, "row");
  for (const d of ["Draw1", "Draw10"]) kit.fx(b, `${Pn}/GachaBg/${d}/FxExec`, "fx_execute", { rect_size: [112, 96] });   // 뽑기 누름
  kit.fx(b, `${Pn}/GachaBg/FxGet`, "fx_get", { pos: [-413, 38] });                    // 뽑기권 구매 획득(뽑기권 아이콘 위)
  kit.fx(b, `${Pn}/GachaBg/FxLevel`, "fx_levelup", { pos: [-60, 120], scale: 0.35 });  // 뽑기 레벨 상승
  each(5, (r) => {
    const chip = `${Pn}/ListBg/Row${r}/Chip`;
    reskin(b, chip, "panel_inner");
  });
  each(23, (i) => {
    const row = Math.min(5, Math.floor((i - 1) / 5) + 1);
    const c = `${Pn}/ListBg/Row${row}/Cell_${i}`;
    if (!exists(b, c)) return;
    swapGroup(b, c, "slot");
    reskin(b, `${c}/Dim`, "cooldown_cover", { alpha: 0.75 });
    const [w, h] = size(b, c);
    selLoop(b, `${c}/Sel`, w, h);
  });
  each(3, (s) => {
    const c = `${Pn}/SlotBg/Slot${s}`;
    swapGroup(b, c, "slot");
    const [w, h] = size(b, c);
    selLoop(b, `${c}/Sel`, w, h);      // 장착 가능(대상) 칸 강조
  });
  const Rs = `${Pn}/Result`;
  dim(b, `${Rs}/Dim`);
  reskin(b, `${Rs}/Box`, "window_titled");
  addCG(b, `${Rs}/Box`);
  b.patchComponent(`${Rs}/Box/Head`, SPR, { ImageRUID: { DataId: WHITE_SQ }, Type: 0, Color: W(0) });   // 머리띠는 window_titled 가 그린다(옛 panel_outer 정리)
  txt(b, `${Rs}/Box/Head/Title`, { font: "Maple", size: 30, color: P.text_on_dark });
  each(10, (k) => {
    const c = `${Rs}/Box/R${k}`;
    reskin(b, c, "slot_normal");
    ring(b, `${c}/Ring`, [112, 112], [0, 18]);
    revealSet(b, c, [0, 10]);
  });
  normalizeText(b);
  b.write(U("PetUI"));
}
console.log("done");

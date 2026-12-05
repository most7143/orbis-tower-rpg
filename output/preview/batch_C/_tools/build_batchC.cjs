// 3-C 성장 묶음: 기존 엔티티(UUID·배치 유지)에 키트 그림·팔레트를 입히고 이펙트·알림 노드를 추가한다.
// 실행: node output/preview/batch_C/_tools/build_batchC.cjs  (프로젝트 루트 기준, .ui 는 UIBuilder 로만 수정)
// 대상: GrowthUI(장비 탭 포함), EngraveUI, GraceUI, SymbolUI, SkillUI, MagicBookUI, GoddessStatusUI
const ROOT = process.env.PROJECT_ROOT || "/Users/seogeon-u/orbis-tower-rpg";
process.chdir(ROOT);
const { UIBuilder } = require(ROOT + "/.claude/skills/msw-ui-system/scripts/msw_ui_builder.cjs");
const kit = require(ROOT + "/.claude/skills/msw-ui-system/scripts/ui_kit.cjs");
const M = kit.manifest, P = kit.palette;
const SPR = "MOD.Core.SpriteGUIRendererComponent", TXT = "MOD.Core.TextGUIRendererComponent", BTN = "MOD.Core.ButtonComponent", CG = "MOD.Core.CanvasGroupComponent", SCR = "MOD.Core.ScrollLayoutGroupComponent";
const WHITE_SQ = "2860136c06ab075439721c027de365af";
const U = (n) => "ui/" + n + "." + "ui";
const W = (a) => ({ r: 1, g: 1, b: 1, a: a === undefined ? 1 : a });
const SELECT_LOOP = M.effects.fx_select_loop.ruids[0];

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
// 선택 강조 루프(fx_select_loop) 그림: 칸보다 28px 크게, 입력 가로채지 않음. 재생은 _MainPanelLogic:UiPulse
function selectLoop(b, p, size) {
  b.patch(p, { rect_size: size });
  b.patchComponent(p, SPR, { ImageRUID: { DataId: SELECT_LOOP }, Type: 1, Color: W(), PreserveSprite: 0, RaycastTarget: false });
}
// 가로 구분선 = 키트 divider, 세로선은 그림이 없어 팔레트 line 색 단색
function divider(b, p) {
  const t = b.getComponent(p, "MOD.Core.UITransformComponent");
  if (t.RectSize.x >= t.RectSize.y) reskin(b, p, "divider");
  else solid(b, p, P.line, 1);
}
function closeX(b, p, pos) {
  swapGroup(b, p, "close");
  b.patch(p, pos ? { rect_size: [66, 66], pos } : { rect_size: [66, 66] });
}
function tabText(b, p, size) { txt(b, p, { font: "Maple", color: "#D5DAE0", size }); }
// 키트 스크롤(원본 홈·손잡이)
function kitScroll(b, p, thick) {
  b.patchComponent(p, SCR, {
    ScrollBarBgImageRUID: { DataId: kit.ruid("scroll_track") }, ScrollBarHandleImageRUID: { DataId: kit.ruid("scroll_thumb_normal") },
    ScrollBarBackgroundColor: W(), ScrollBarHandleColor: W(), ScrollBarThickness: thick,
  });
}
// 글자: Dotum → Default, 팔레트 밖 색을 팔레트로
const COLOR_MAP = { "#337A1F": P.green_text, "#BF382E": P.red, "#23272F": P.text_1, "#232B36": P.text_1, "#1F5785": P.blue };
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

// ───── GrowthUI: 전체 페이지(window_titled + 차콜 탭 줄) + 장비 탭(슬롯 강화)
{
  const b = UIBuilder.read(U("GrowthUI"));
  const R = "Root";
  reskin(b, `${R}/Bg`, "window_titled");           // 머리띠(64)는 Frame 아래에 가려지고 밝은 본문만 보인다
  solid(b, `${R}/Frame`, P.charcoal, 1);            // 탭 줄 바탕: 화면 폭 전체라 둥근 판 대신 팔레트 charcoal 단색(window_titled 머리띠와 같은 색)
  closeX(b, `${R}/Close`);
  each(5, (i) => {
    const T = `${R}/Tab${i}`;
    swapGroup(b, T, "tab");
    tabText(b, T, 30);
    kit.notify(b, T + "/FxNotify", { anchor: "middle-center", pos: [140, 32], scale: 0.6 });   // 강화 가능 알림(탭 오른쪽 위)
  });
  solid(b, `${R}/TabJoin`, P.blue, 1);
  const S = `${R}/Slot`;
  for (let t = 0; t <= 3; t++) swapGroup(b, `${S}/Card${t}`, "slot");
  reskin(b, `${S}/Cost`, "panel_inner");
  reskin(b, `${S}/Panel`, "panel_inner");
  divider(b, `${S}/Div1`); divider(b, `${S}/Div2`);
  for (const p of ["ModeScroll", "ModePot", "Party1", "Party2", "Party3"]) { swapGroup(b, `${S}/${p}`, "tab"); tabText(b, `${S}/${p}`); }
  // 성공/실패 이펙트 노드 2개(번갈아 재생): 옛 애니메이션 클립 → 키트 fx_success 첫 프레임. 재생은 SlotUILogic.PlayFx → UiFx
  for (const f of ["Fx1", "Fx2"]) {
    b.patch(`${S}/${f}`, { rect_size: [230, 240] });
    b.patchComponent(`${S}/${f}`, SPR, { ImageRUID: { DataId: M.effects.fx_success.ruids[0] }, Type: 0, Color: W(), PreserveSprite: 0, RaycastTarget: false });
  }
  reskin(b, `${S}/Preview`, "slot_normal");
  kit.fx(b, `${S}/Preview/FxExec`, "fx_execute", { rect_size: [150, 128] });
  for (const id of ["Cap", "Cape", "Coat", "Glove", "Shoes", "Weapon"]) {
    const p = `${S}/Slot_${id}`;
    if (!exists(b, p)) continue;
    swapGroup(b, p, "slot");
    const t = b.getComponent(p, "MOD.Core.UITransformComponent");
    selectLoop(b, p + "/Selected", [t.RectSize.x + 28, t.RectSize.y + 28]);
  }
  // 잠재능력 모드
  reskin(b, `${S}/Pot/Before`, "panel_inner");
  reskin(b, `${S}/Pot/After`, "row_selected");
  each(4, (i) => {
    swapGroup(b, `${S}/Pot/Cube${i}`, "slot");
    kit.fx(b, `${S}/Pot/Cube${i}/FxGet`, "fx_get", { pos: [-68, 0] });   // 구매 획득(아이콘 위)
  });
  b.patchComponent(`${S}/Pot/Glow`, SPR, { ImageRUID: { DataId: SELECT_LOOP }, Type: 1, Color: W(0), PreserveSprite: 0, RaycastTarget: false });
  normalizeText(b);
  b.write(U("GrowthUI"));
}

// ───── EngraveUI (성장 2번 탭): 창 window_light, 루트 판 panel_inner, 칸 slot, 잠금 덮개, 알림, 선택 루프
{
  const b = UIBuilder.read(U("EngraveUI"));
  dim(b, "Dim");
  const L = "Panel/Left", Rt = "Panel/Right";
  reskin(b, `${L}/Body`, "window_light");
  reskin(b, `${Rt}/Bg`, "window_light");
  for (const t of ["Tab_Atk", "Tab_Def", "Tab_Spc"]) { swapGroup(b, `${L}/${t}`, "tab"); tabText(b, `${L}/${t}`, 28); }
  solid(b, `${L}/TabJoin`, P.blue, 1);
  each(3, (r) => {
    const base = `${L}/Route${r}`;
    reskin(b, `${base}/Bg`, "panel_inner");
    each(3, (i) => reskin(b, `${base}/Bonus${i}`, "row_disabled"));   // 런타임: 달성 = 공용 초록 그림, 미달성 = row_disabled
    for (let t = 1; t <= 5; t++) for (let k = 1; k <= 2; k++) {
      const n = `${base}/Node_${t}_${k}`;
      if (!exists(b, n)) continue;
      swapGroup(b, n, "slot");
      b.patch(`${n}/Dot`, { rect_size: [24, 24] });
      reskin(b, `${n}/Dot`, "reddot");
      kit.notify(b, `${n}/Dot/FxNotify`, { anchor: "middle-center", pos: [0, 0], scale: 0.6 });
      reskin(b, `${n}/Lock`, "cooldown_cover", { alpha: 0.85 });
      kit.badge(b, `${n}/Lock/Icon`, "lock_small", { anchor: "middle-center", pos: [0, 18], rect_size: [30, 34] });
      selectLoop(b, `${n}/Sel`, [132, 132]);
    }
  });
  for (const p of ["EffectBox", "PointsBox"]) reskin(b, `${Rt}/${p}`, "panel_inner");
  reskin(b, `${Rt}/IconFrame`, "slot_normal");
  kit.fx(b, `${Rt}/IconFrame/FxExec`, "fx_execute", { rect_size: [128, 110] });
  kit.fx(b, `${Rt}/IconFrame/FxOk`, "fx_success");
  for (const p of ["Div1", "Div2"]) if (exists(b, `${Rt}/${p}`)) divider(b, `${Rt}/${p}`);
  normalizeText(b);
  b.write(U("EngraveUI"));
}

// ───── GraceUI (성장 5번 탭): 창 window_light, 줄 row, 프리셋 탭, 잠금 lock_small, 결과 이펙트
{
  const b = UIBuilder.read(U("GraceUI"));
  dim(b, "Dim");
  const P0 = "Panel";
  reskin(b, `${P0}/MainBg`, "window_light");
  reskin(b, `${P0}/BookBg`, "window_light");
  closeX(b, `${P0}/Close`);
  reskin(b, `${P0}/LockIcon`, "lock_small");
  b.patchComponent(`${P0}/LockIcon`, SPR, { Color: kit.hex(P.text_2) });   // 밝은 면 위 자물쇠: 보조 글자색으로 틴트(대비)
  for (const p of ["Preset1", "Preset2", "Preset3"]) { swapGroup(b, `${P0}/${p}`, "tab"); tabText(b, `${P0}/${p}`); }
  each(22, (i) => {
    const it = `${P0}/Book/List/Item_${i}`;
    if (!exists(b, it)) return;
    swapGroup(b, it, "row");
    reskin(b, it + "/Sel", "select_ring");
  });
  kitScroll(b, `${P0}/Book/List`, 12);
  for (const p of ["Div0", "DivG1", "DivG2", "DivG3", "DivG4", "DivG5", "DivV"]) divider(b, `${P0}/Book/${p}`);
  each(5, (i) => {
    const row = `${P0}/Rows/Row_${i}`;
    swapGroup(b, row, "row");
    reskin(b, row + "/LockIcon", "lock_small");
    b.patchComponent(row + "/LockIcon", SPR, { Color: kit.hex(P.text_2) });
    b.patchComponent(row + "/Flash", SPR, { ImageRUID: { DataId: SELECT_LOOP }, Type: 1, Color: W(0.6), RaycastTarget: false });
    kit.fx(b, row + "/FxExec", "fx_execute", { pos: [-470, 0], rect_size: [112, 96] });   // 은총 받기 누름(새로 뽑힐 줄의 등급 칸 위)
    kit.fx(b, row + "/FxOk", "fx_success", { pos: [-470, 0], scale: 0.9 });             // 결과: 가장 높은 등급 줄
  });
  normalizeText(b);
  b.write(U("GraceUI"));
}

// ───── SymbolUI: 창 window_light, 묶음 panel_inner, 칸 slot, 단계 게이지 키트, 선택 루프
{
  const b = UIBuilder.read(U("SymbolUI"));
  dim(b, "Dim");
  reskin(b, "Panel", "window_light");
  closeX(b, "Panel/Close");
  for (const p of ["CountBg", "DetailBg", "PermBg", "StepBadge"]) reskin(b, `Panel/${p}`, "panel_inner");
  for (let i = 1; i <= 3; i++) if (exists(b, `Panel/Div${i}`)) divider(b, `Panel/Div${i}`);
  each(20, (i) => {
    const c = `Panel/Grid/Cell_${i}`;
    swapGroup(b, c, "slot");
    each(3, (s) => {
      reskin(b, `${c}/Gauge/Seg${s}`, "gauge_track");
      reskin(b, `${c}/Gauge/Seg${s}/Fill`, "gauge_fill_green");
    });
  });
  selectLoop(b, "Panel/Grid/Select", [234, 174]);
  normalizeText(b);
  b.write(U("SymbolUI"));
}

// ───── SkillUI: 창 window_light, 칸 slot, 직업 탭, 선택 루프, 결과 이펙트(실행·성공/실패·레벨업)
{
  const b = UIBuilder.read(U("SkillUI"));
  dim(b, "Dim");
  const P0 = "Panel";
  reskin(b, `${P0}/LeftBg`, "window_light");
  reskin(b, `${P0}/RightBg`, "window_light");
  divider(b, `${P0}/Div1`);
  divider(b, `${P0}/Equip/Div`);
  for (const d of ["Div1", "Div2"]) if (exists(b, `${P0}/Info/${d}`)) divider(b, `${P0}/Info/${d}`);
  for (const s of ["Passive", "Slot_1", "Slot_2", "Slot_3", "Slot_4", "Slot_5"]) {
    const p = `${P0}/Equip/${s}`;
    swapGroup(b, p, "slot");
    selectLoop(b, p + "/Mark", [158, 158]);
    b.patchComponent(p + "/Icon", SPR, { PreserveSprite: 0 });
  }
  each(15, (i) => {
    const c = `${P0}/Grid/Card_${i}`;
    swapGroup(b, c, "slot");
    reskin(b, c + "/EquipBg", "row_selected", { alpha: 0.6 });
    b.patch(c + "/EquipBg", { enable: false });
    b.patchComponent(c + "/Icon", SPR, { PreserveSprite: 0 });
  });
  reskin(b, `${P0}/Info/Frame`, "slot_normal");
  b.patchComponent(`${P0}/Info/Icon`, SPR, { PreserveSprite: 0 });
  kit.fx(b, `${P0}/Info/Frame/FxExec`, "fx_execute", { rect_size: [120, 104] });
  kit.fx(b, `${P0}/Info/Frame/FxOk`, "fx_success");
  kit.fx(b, `${P0}/Info/Frame/FxFail`, "fx_fail", { scale: 0.85 });
  kit.fx(b, `${P0}/Info/Frame/FxLevel`, "fx_levelup", { scale: 0.5 });
  for (const j of ["Hero", "Bishop", "NightLord", "Bowmaster", "Viper"]) { swapGroup(b, `${P0}/JobTab/${j}`, "tab"); tabText(b, `${P0}/JobTab/${j}`); }
  normalizeText(b);
  b.write(U("SkillUI"));
}

// ───── MagicBookUI (탑 상점 스테이지 popup): window_titled + 머리띠 정렬, 줄 row, 탭, 실행 이펙트
{
  const b = UIBuilder.read(U("MagicBookUI"));
  dim(b, "Dim");
  reskin(b, "Win", "window_titled");
  addCG(b, "Win");                                 // 팝업 열림 연출(알파)
  reskin(b, "Win/Body", "panel_inner");
  const bandY = 440 - 32;                          // 창 위 끝(440)에서 머리띠(64) 가운데
  b.patch("Win/Title", { pos: [-370, bandY] });
  txt(b, "Win/Title", { font: "Maple", size: 30, color: P.text_on_dark });
  b.patch("Win/Stone", { pos: [270, bandY] });
  closeX(b, "Win/Close", [564, bandY]);
  txt(b, "Win/Desc", { color: P.text_2 });
  each(3, (i) => { swapGroup(b, `Win/Tab${i}`, "tab"); tabText(b, `Win/Tab${i}`); });
  each(7, (i) => {
    const r = `Win/Body/Row${i}`;
    swapGroup(b, r, "row");
    kit.fx(b, r + "/FxExec", "fx_execute", { pos: [-516, 0], rect_size: [84, 72] });
  });
  normalizeText(b);
  b.write(U("MagicBookUI"));
}

// ───── GoddessStatusUI: 전투 HUD 작업분(아이콘 칸·숫자 1배 그림)은 유지, 효과 툴팁만 키트 툴팁 틀로
{
  const b = UIBuilder.read(U("GoddessStatusUI"));
  reskin(b, "Tooltip", "tooltip_frame");
  b.patchComponent("Tooltip/List", SPR, { ImageRUID: { DataId: WHITE_SQ }, Type: 0, Color: W(0) });   // 투명 목록 바탕(옛 panel_outer RUID 정리)
  kitScroll(b, "Tooltip/List", 10);
  b.write(U("GoddessStatusUI"));
}
console.log("done");

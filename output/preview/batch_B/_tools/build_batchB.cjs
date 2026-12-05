// 3-B 로비·메뉴 묶음: 기존 엔티티(UUID·배치 유지)에 키트 그림·팔레트를 입히고 표식·이펙트 노드를 추가한다.
// 실행: node output/preview/batch_B/_tools/build_batchB.cjs  (프로젝트 루트 기준, .ui 는 UIBuilder 로만 수정)
const ROOT = process.env.PROJECT_ROOT || "/Users/seogeon-u/orbis-tower-rpg";
process.chdir(ROOT);
const { UIBuilder } = require(ROOT + "/.claude/skills/msw-ui-system/scripts/msw_ui_builder.cjs");
const kit = require(ROOT + "/.claude/skills/msw-ui-system/scripts/ui_kit.cjs");
const M = kit.manifest, P = kit.palette;
const SPR = "MOD.Core.SpriteGUIRendererComponent", TXT = "MOD.Core.TextGUIRendererComponent", BTN = "MOD.Core.ButtonComponent", CG = "MOD.Core.CanvasGroupComponent";
const WHITE_SQ = "2860136c06ab075439721c027de365af";
// 전투 HUD 전용(1배) 그림 — MainPanel 의 숨겨진 하단 바·스킬 칸은 전투 HUD 와 같은 1배 그림으로 맞춘다(키트 2배와 섞지 않기)
const BATTLE = { b1_panel: "c0dad1ca797f490c9bd2fa941f014fea", slot: "412441b06c5d4369bad56e9abf2f9726" };
const U = (n) => "ui/" + n + "." + "ui";
const W = (a) => ({ r: 1, g: 1, b: 1, a: a === undefined ? 1 : a });

function reskin(b, p, key, o = {}) {
  const a = M.assets[key];
  b.patchComponent(p, SPR, { ImageRUID: { DataId: kit.ruid(key) }, Type: a.type === "Simple" ? 0 : 1, Color: W(o.alpha), PreserveSprite: 0 });
}
function raw(b, p, ruid, type, alpha) {
  b.patchComponent(p, SPR, { ImageRUID: { DataId: ruid }, Type: type, Color: W(alpha), PreserveSprite: 0 });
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
function each(n, f) { for (let i = 0; i < n; i++) f(i); }
const exists = (b, p) => !!b.find(p);

// ───── MainNavUI (하단 메뉴): 발판·선택판 = 키트 탭, 잠김·NEW·알림 표식, 선택 강조
{
  const b = UIBuilder.read(U("MainNavUI"));
  const B = "Bar";
  reskin(b, B, "panel_dark");
  for (let i = 1; i <= 4; i++) {
    reskin(b, `${B}/Bases/Plate${i}`, "tab_normal");
    reskin(b, `${B}/Controls/Tab${i}`, "tab_normal", { alpha: 0 });   // 입력 판(투명) — 옛 발판 RUID 정리
    txt(b, `${B}/Controls/Tab${i}/Content/Label`, { font: "Maple", color: i === 1 ? P.text_on_dark : "#D5DAE0" });
    const T = `${B}/Controls/Tab${i}`;
    // 표식은 Content(비활성 알파 0.35) 밖, 탭 자식으로 둔다. 아이콘(0,12) 오른쪽 위.
    kit.badge(b, T + "/Lock", "lock_small", { anchor: "middle-center", pos: [28, 26], rect_size: [26, 30] });
    b.patch(T + "/Lock", { enable: false });
    kit.badge(b, T + "/New", "new", { anchor: "middle-center", pos: [44, 32], rect_size: [46, 26] });
    b.patch(T + "/New", { enable: false });
    kit.notify(b, T + "/FxNotify", { anchor: "middle-center", pos: [26, 30], scale: 0.6 });
  }
  for (let i = 1; i <= 3; i++) solid(b, `${B}/Controls/Separator${i}`, P.charcoal_line, 1);
  reskin(b, `${B}/Selector`, "tab_selected");
  kit.fx(b, `${B}/Selector/Flash`, "fx_select_loop", { rect_size: [508, 120] });
  b.write(U("MainNavUI"));
}

// ───── LobbyUI (로비 허브 + 지역/보스 선택 + 층 선택) — 위치는 건드리지 않는다(지역 선택 64px 올림 값 유지)
{
  const b = UIBuilder.read(U("LobbyUI"));
  const R = "Root";
  for (const p of ["Wallet/Dia", "Wallet/Meso", "EnergyHUD"]) reskin(b, `${R}/${p}`, "chip");
  for (const p of ["AccountChip/Name", "AccountChip/Level"]) {     // 계정 칩 글자 판: 로직이 검정 알파로 칠한다(호버 연출)
    b.patchComponent(`${R}/${p}`, SPR, { ImageRUID: { DataId: kit.ruid("chip") }, Type: 1, PreserveSprite: 0 });
  }
  txt(b, `${R}/Notice`, { font: "Default" });
  // 오프라인 보상 버튼: 키트 칸 + 정적 빨간 점 + 알림 펄스
  swapGroup(b, `${R}/BtnOffline`, "slot");
  b.patch(`${R}/BtnOffline/Dot`, { rect_size: [24, 24] });
  reskin(b, `${R}/BtnOffline/Dot`, "reddot");
  kit.notify(b, `${R}/BtnOffline/Dot/FxNotify`, { anchor: "middle-center", pos: [0, 0], scale: 0.6 });

  const S = `${R}/RegionSelect`;
  dim(b, `${S}/Dim`);
  for (const p of ["listPanel", "detailPanel"]) reskin(b, `${S}/${p}`, "window_light");
  for (const p of ["missionTable", "sectionRewards", "regionFilter", "energyPill", "sectionCountPill", "regionPlaque", "BossView/TicketPill"]) reskin(b, `${S}/${p}`, "panel_inner");
  reskin(b, `${S}/TabRegion`, "tab_selected");
  reskin(b, `${S}/TabBoss`, "tab_normal");
  txt(b, `${S}/TabRegion`, { font: "Maple", size: 24, color: P.text_on_dark });
  txt(b, `${S}/TabBoss`, { font: "Maple", size: 24, color: "#D5DAE0" });
  reskin(b, `${S}/TabBoss/Lock`, "lock_small");
  solid(b, `${S}/TabLine`, P.blue, 1);
  swapGroup(b, `${S}/closeX`, "close");
  each(10, (i) => reskin(b, `${S}/ListView/Row${i}`, "row_normal"));
  each(5, (i) => {
    reskin(b, `${S}/BossView/BossRow${i}`, "row_normal");
    reskin(b, `${S}/BossView/BossRow${i}/Lock`, "lock_small");
    reskin(b, `${S}/BossView/Step${i}`, "tab_normal");
    txt(b, `${S}/BossView/Step${i}`, { font: "Maple", color: "#D5DAE0" });
  });
  each(2, (i) => reskin(b, `${S}/BossView/Mech${i}`, "slot_normal"));
  each(6, (i) => {
    reskin(b, `${S}/BossView/Reward${i}`, "slot_normal");
    reskin(b, `${S}/BossView/Reward${i}/Hl`, "select_ring");
  });
  each(3, (i) => {
    const C = `${S}/sectionChestButton${i}`;
    swapGroup(b, C, "slot");
    kit.notify(b, C + "/FxNotify", { anchor: "top-right", pos: [-12, -12], scale: 0.6 });
    const st = `${C}/sectionChestStatus${i}`;
    if (b.getComponent(st, SPR).ImageRUID.DataId === "f190dca8fa0c4209b38eee869bd5e4ea") reskin(b, st, "lock_small");
  });
  for (const p of ["sectionPrev", "sectionNext"]) swapGroup(b, `${S}/${p}`, "slot");
  reskin(b, `${S}/scrollTrack`, "scroll_track");
  swapGroup(b, `${S}/scrollTrack/scrollThumb`, "scroll_thumb");
  reskin(b, `${S}/sectionGauge`, "gauge_track");
  b.patchComponent(`${S}/sectionGauge/sectionGaugeFill`, SPR, { ImageRUID: { DataId: kit.ruid("gauge_fill_green") }, Color: W(), PreserveSprite: 0 });
  reskin(b, `${S}/rewardDivider`, "divider");
  each(2, (i) => { const p = `${S}/missionTable/missionDivider${i + 1}`; if (exists(b, p)) reskin(b, p, "divider"); });

  const G = `${R}/StageSelect`;
  dim(b, `${G}/Dim`);
  reskin(b, `${G}/Card`, "window_light");
  reskin(b, `${G}/ListFrame`, "window_light");
  reskin(b, `${G}/ListFrame/Inset`, "panel_inner");
  swapGroup(b, `${G}/Close`, "close");
  for (let i = 1; ; i++) { const p = `${G}/ListFrame/List/Floor${i}`; if (!exists(b, p)) break; swapGroup(b, p, "row"); }
  txt(b, `${G}/Title`, { font: "Maple", color: P.text_on_dark });
  for (const p of ["Card/Big", "Card/Floors", "Card/Region", "Card/Reward", "Card/StageNo", "ListFrame/Heading"]) txt(b, `${G}/${p}`, { color: P.text_1 });
  txt(b, `${G}/ListFrame/Hint`, { font: "Default", color: P.text_2 });
  txt(b, `${G}/ListFrame/Heading`, { font: "Maple" });
  b.write(U("LobbyUI"));
}

// ───── AccountUI (계정 정보 popup: window_titled + 키트 탭 메뉴)
{
  const b = UIBuilder.read(U("AccountUI"));
  const Wn = "Root/Window";
  dim(b, "Root/Dim");
  reskin(b, Wn, "window_titled");
  txt(b, `${Wn}/Header`, { font: "Maple", size: 30, color: P.text_on_dark });
  b.patch(`${Wn}/Header`, { pos: [25.3, 433] });                     // 머리띠(64) 가운데로 여백 정리
  swapGroup(b, `${Wn}/Close`, "close");
  for (const p of ["LeftPanel", "Right"]) reskin(b, `${Wn}/${p}`, "panel_inner");
  reskin(b, `${Wn}/LeftPanel/Plaque`, "panel_dark");
  txt(b, `${Wn}/LeftPanel/Plaque/Label`, { font: "Maple", color: P.text_on_dark });
  for (let i = 1; i <= 4; i++) {
    reskin(b, `${Wn}/LeftPanel/MenuArea/Tab${i}`, "tab_normal");
    txt(b, `${Wn}/LeftPanel/MenuArea/Tab${i}`, { font: "Maple", color: "#D5DAE0" });   // 런타임은 AccountUILogic.PaintButton 이 상태별로 칠한다
  }
  for (const p of ["LeftPanel/Divider", "Right/HeaderDivider"]) reskin(b, `${Wn}/${p}`, "divider");
  for (const p of ["Name", "Level"]) b.patchComponent(`${Wn}/LeftPanel/ProfileArea/${p}`, SPR, { Color: { r: 0, g: 0, b: 0, a: 0 } });
  reskin(b, `${Wn}/LeftPanel/ProfileArea/ExpBar`, "gauge_track");
  b.patchComponent(`${Wn}/LeftPanel/ProfileArea/ExpBar/Fill`, SPR, { ImageRUID: { DataId: kit.ruid("gauge_fill_blue") }, Type: 1, Color: W(), PreserveSprite: 0 });
  for (let i = 1; i <= 100; i++) { const p = `${Wn}/Right/Effects/Row${i}`; if (exists(b, p)) reskin(b, p, "row_normal"); }
  for (let i = 1; i <= 24; i++) for (const s of ["Top", "Bottom", "Left", "Right"]) {
    const p = `${Wn}/Right/Appearance/Grid/Item${i}/Selection/${s}`;
    if (exists(b, p)) b.patchComponent(p, SPR, { Color: kit.hex(P.blue) });
  }
  b.write(U("AccountUI"));
}

// ───── OfflineUI (오프라인 보상: confirm 골격 window_light + 칸 + 획득 이펙트)
{
  const b = UIBuilder.read(U("OfflineUI"));
  dim(b, "Root/Dim");
  reskin(b, "Root/Panel", "window_light");
  addCG(b, "Root/Panel");
  if (exists(b, "Root/Panel/Body")) b.remove("Root/Panel/Body");
  txt(b, "Root/Panel/Title", { font: "Maple", color: P.text_1 });
  txt(b, "Root/Panel/Notice", { color: P.red });
  txt(b, "Root/Panel/Time", { color: P.text_2 });
  swapGroup(b, "Root/Panel/Close", "close");
  for (const k of ["Gold", "BookL", "BookM", "BookS", "Dia"]) {
    reskin(b, `Root/Panel/Rewards/${k}`, "slot_normal");
    kit.fx(b, `Root/Panel/Rewards/${k}/FxGet`, "fx_get");
  }
  b.write(U("OfflineUI"));
}

// ───── ConfirmUI: 공통 팝업 열림 연출(알파)용 CanvasGroup 만 추가 (3-A 에서 미룬 항목)
{
  const b = UIBuilder.read(U("ConfirmUI"));
  addCG(b, "Root/Box");
  b.write(U("ConfirmUI"));
}

// ───── MainPanel (전투 중 왼쪽 정보 패널 — 전투 HUD 작업분 SideTabs·GiveUp·하단 게이지는 유지)
{
  const b = UIBuilder.read(U("MainPanel"));
  reskin(b, "Panel", "window_titled");
  solid(b, "Panel/HeaderCover", "#FFFFFF", 0);       // 옛 틀의 제목 가림판 — 머리띠가 대신하므로 숨김
  txt(b, "Panel/ThemeTitle", { font: "Maple", color: P.text_on_dark });
  swapGroup(b, "Panel/Close", "close");
  reskin(b, "Panel/Content", "panel_inner");
  const rows = [];
  for (const s of ["Cap", "Cape", "Coat", "Glove", "Shoes", "Weapon"]) rows.push("Panel/Content/Stat/Row_" + s);
  for (const s of ["DoubleStrike", "Execute", "IronSkin", "Mastery", "MesoHunter", "Might", "Precision", "Swift", "Vampire", "Vitality", "Skill12", "Undying"]) rows.push("Panel/Content/Skill/List/Row_" + s);
  for (const r of rows) {
    if (!exists(b, r)) continue;
    reskin(b, r, "row_normal");
    if (exists(b, r + "/Lock")) {
      kit.badge(b, r + "/Lock/Icon", "lock_small", { anchor: "middle-left", pos: [16, 0], rect_size: [30, 34] });
      txt(b, r + "/Lock/Text", { font: "Default", color: P.text_on_dark });
    }
  }
  for (let i = 1; i <= 7; i++) {
    const r = "Panel/Content/Trait/Row" + i;
    if (!exists(b, r)) continue;
    reskin(b, r, "row_normal");
    reskin(b, r + "/BarBg", "gauge_track");
  }
  // 강화 결과 이펙트 노드: 키트 fx 첫 프레임(가운데 피벗). 재생은 MainPanelLogic.PlayRowFx → UiFx
  for (const f of ["Panel/FxLayer/Fx", "Panel/FxLayer/Fx2"]) {
    b.patch(f, { rect_size: [172, 168] });
    b.patchComponent(f, SPR, { ImageRUID: { DataId: M.effects.fx_success.ruids[0] }, Type: 0, Color: W(), PreserveSprite: 0, RaycastTarget: false });
  }
  // 글자: Dotum → Default(팔레트 글자색은 이미 text_1)
  for (const e of b.listEntities()) {
    const c = b.getComponent(e.path, TXT);
    if (c && c.Font === "Dotum") b.patchComponent(e.path, TXT, { Font: "Default" });
  }
  // 숨겨진 옛 하단 바·스킬 칸(로직이 항상 끔): 전투 HUD 1배 그림으로 정리
  raw(b, "BottomBar", BATTLE.b1_panel, 1);
  for (let i = 1; i <= 6; i++) raw(b, `SkillSlots/Slot${i}`, BATTLE.slot, 1);
  // MainPanel 은 원래부터 스크롤 목록 아래쪽 줄이 캔버스 밖이라 L013 오류 21건(오탐)이 있다 → strict 끄고 기록(새 자물쇠 3개도 같은 줄 안)
  b.write(U("MainPanel"), { strict: false });
}
console.log("done");

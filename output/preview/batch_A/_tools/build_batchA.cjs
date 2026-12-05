// 3-A 공용 팝업 묶음: 기존 엔티티(UUID·배치 유지)에 키트 그림·팔레트를 입히고 이펙트 노드를 추가한다.
const ROOT = process.env.PROJECT_ROOT || "/Users/seogeon-u/orbis-tower-rpg";
process.chdir(ROOT);
const { UIBuilder } = require(ROOT + "/.claude/skills/msw-ui-system/scripts/msw_ui_builder.cjs");
const kit = require(ROOT + "/.claude/skills/msw-ui-system/scripts/ui_kit.cjs");
const M = kit.manifest, P = kit.palette;
const SPR = "MOD.Core.SpriteGUIRendererComponent", TXT = "MOD.Core.TextGUIRendererComponent", BTN = "MOD.Core.ButtonComponent";
const WHITE_SQ = "2860136c06ab075439721c027de365af";
const U = (n) => "ui/" + n + "." + "ui";

function reskin(b, p, key, o = {}) {
  const a = M.assets[key];
  b.patchComponent(p, SPR, { ImageRUID: { DataId: kit.ruid(key) }, Type: a.type === "Simple" ? 0 : 1, Color: { r: 1, g: 1, b: 1, a: o.alpha === undefined ? 1 : o.alpha }, PreserveSprite: 0 });
}
function dim(b, p, alpha) {
  b.patchComponent(p, SPR, { ImageRUID: { DataId: WHITE_SQ }, Type: 0, Color: { r: 0, g: 0, b: 0, a: alpha } });
}
function txt(b, p, o) {
  const u = {};
  if (o.font) u.Font = o.font;
  if (o.color) u.FontColor = kit.hex(o.color);
  if (o.size) u.FontSize = o.size;
  b.patchComponent(p, TXT, u);
}
function swapGroup(b, p, group) {
  const g = M.groups[group];
  const r = (k) => ({ DataId: kit.ruid(g[k] || g.normal) });
  b.patchComponent(p, SPR, { ImageRUID: r("normal"), Type: 1, Color: { r: 1, g: 1, b: 1, a: 1 }, PreserveSprite: 0 });
  b.patchComponent(p, BTN, { Transition: 2, Selectable: false, ImageRUIDs: { HighlightedSprite: r("hover"), PressedSprite: r("pressed"), SelectedSprite: r("selected"), DisabledSprite: r("disabled") } });
}
function order(b, parent, names) {
  names.forEach((n, i) => b.patch(parent + "/" + n, { display_order: i }));
}

// ───── ToastGroup
{
  const b = UIBuilder.read(U("ToastGroup"));
  reskin(b, "Toast_message", "toast");
  txt(b, "Toast_message", { font: "Default", size: 24, color: P.text_on_dark });
  b.write(U("ToastGroup"));
}

// ───── PopupGroup (엔진 기본 팝업 — 확인창 골격)
{
  const b = UIBuilder.read(U("PopupGroup"));
  dim(b, "PopupBack", 0.55);
  reskin(b, "PopupBack/PopupPanel", "window_light");
  b.remove("PopupBack/PopupPanel/ThemeBody");
  reskin(b, "PopupBack/PopupPanel/deco_line", "divider");
  txt(b, "PopupBack/PopupPanel/PopupMessage", { font: "Default", color: P.text_1 });
  b.write(U("PopupGroup"));
}

// ───── ConfirmUI (confirm 골격: window_light + 어둡게 0.55 + 회색/초록 버튼)
{
  const b = UIBuilder.read(U("ConfirmUI"));
  dim(b, "Root/Dim", 0.55);
  reskin(b, "Root/Box", "window_light");
  b.remove("Root/Box/ThemeBody");
  txt(b, "Root/Box/Title", { font: "Maple", color: P.text_1 });
  txt(b, "Root/Box/Body", { font: "Default", color: P.text_2 });
  b.write(U("ConfirmUI"));
}

// ───── TooltipUI (틀·구분선은 이미 키트 tooltip_frame/line)
{
  const b = UIBuilder.read(U("TooltipUI"));
  for (let i = 1; i <= 12; i++) {
    reskin(b, `ItemTip/Body/Slot${i}`, "slot_normal");
    reskin(b, `ItemTip/Body/Slot${i}/Icon`, "slot_normal", { alpha: 0 });
    b.patchComponent(`ItemTip/Body/Slot${i}/Icon`, SPR, { Type: 0 });
  }
  for (const t of ["ItemTip", "SkillTip", "TextTip"]) reskin(b, t + "/Body", "panel_inner", { alpha: 0 });
  reskin(b, "SkillTip/IconBg/Icon", "slot_normal", { alpha: 0 }); b.patchComponent("SkillTip/IconBg/Icon", SPR, { Type: 0 });
  txt(b, "SkillTip/Body/Text", { color: P.text_on_dark });
  txt(b, "TextTip/Body/Text", { color: P.text_on_dark });
  txt(b, "SkillTip/Kind", { color: P.blue_soft });
  b.write(U("TooltipUI"));
}

// ───── ResultPopup
{
  const b = UIBuilder.read(U("ResultPopup"));
  const R = "Root/Result2";
  dim(b, "Root/Dim", 0.55);
  reskin(b, "Root/Panel", "window_light");
  txt(b, "Root/Panel/Title", { font: "Maple", color: P.text_1 });
  txt(b, "Root/Panel/Body", { font: "Default", color: P.text_1 });
  txt(b, "Root/Panel/EntryInfo", { color: P.text_2 });
  dim(b, R + "/Dim", 0.55);
  reskin(b, R + "/resultPanel", "window_light");
  b.remove(R + "/resultPanel/ThemeBody");
  for (const p of ["resultMissions", "resultSectionPanel", "battleRewardsPanel"]) reskin(b, R + "/" + p, "panel_inner");
  for (const [plq, t] of [["battleRewardsPlaque", "battleRewardsTitle"], ["resultSectionPlaque", "resultSectionTitle"]]) {
    reskin(b, R + "/" + plq, "panel_dark");
    txt(b, R + "/" + plq + "/" + t, { font: "Maple", color: P.text_on_dark });
  }
  for (const [pill, t] of [["combatTimePill", "combatTime"], ["remainingHpPill", "remainingHp"]]) {
    reskin(b, R + "/" + pill, "chip");
    txt(b, R + "/" + pill + "/" + t, { color: P.text_on_dark });
  }
  reskin(b, R + "/newStarBadge", "chip");
  txt(b, R + "/newStarBadge/newStarCount", { color: P.text_on_dark });
  for (let k = 0; k <= 7; k++) {
    const L = `${R}/LootView/Loot${k}`;
    reskin(b, L, "slot_normal");
    kit.fx(b, L + "/FxGet", "fx_get");
  }
  reskin(b, R + "/resultSectionGauge", "gauge_track");
  b.patchComponent(R + "/resultSectionGauge/resultSectionFill", SPR, { ImageRUID: { DataId: kit.ruid("gauge_fill_green") }, Color: { r: 1, g: 1, b: 1, a: 1 } });
  reskin(b, R + "/AccountExp/Bar", "gauge_track");
  reskin(b, R + "/AccountExp/Bar/Fill", "gauge_fill_blue");
  txt(b, R + "/AccountExp/Effect", { color: P.text_2 });
  const claimPlate = M.buttons.ruids.green.short.normal;
  for (let i = 0; i < 3; i++) {
    const T = `${R}/resultChestTile${i}`;
    swapGroup(b, T, "slot");
    b.patchComponent(`${T}/ClaimBody${i}`, SPR, { ImageRUID: { DataId: claimPlate }, Type: 1, Color: { r: 1, g: 1, b: 1, a: 1 }, PreserveSprite: 0 });
    // 수령 가능 강조: 정지 그림 fx_select_loop(칸 +28) — 로직이 알파 맥동
    b.patch(`${T}/Ready${i}`, { rect_size: [204, 132] });
    b.patchComponent(`${T}/Ready${i}`, SPR, { ImageRUID: { DataId: M.effects.fx_select_loop.ruids[0] }, Type: 1, Color: { r: 1, g: 1, b: 1, a: 1 }, PreserveSprite: 0, RaycastTarget: false });
    kit.fx(b, `${T}/FxGet`, "fx_get");
  }
  // 중요 결과 팝업 열림: 가운데 fx_burst (꺼진 상태, 맨 위)
  kit.fx(b, R + "/FxBurst", "fx_burst", { scale: 0.7 });
  b.write(U("ResultPopup"));
}

// ───── LevelUpUI
{
  const b = UIBuilder.read(U("LevelUpUI"));
  const B = "Root/Band";
  for (const l of ["LineTop", "LineBottom"]) reskin(b, B + "/" + l, "divider", { alpha: 0.6 });
  txt(b, B + "/Title", { font: "Maple", color: P.text_on_dark });
  txt(b, B + "/Level", { font: "Maple", color: P.text_on_dark });
  txt(b, B + "/Hint", { color: P.text_3 });
  txt(b, B + "/Unlock", { color: P.green_action });
  kit.fx(b, B + "/FxLevelUp", "fx_levelup", { scale: 0.5, pos: [0, 200] });
  order(b, B, ["LineTop", "LineBottom", "FxLevelUp", "Title", "Level", "Rewards", "Unlock", "Hint"]);
  kit.fx(b, B + "/Rewards/FxMeso", "fx_get", { pos: [-190, 0] });
  kit.fx(b, B + "/Rewards/FxDia", "fx_get", { pos: [60, 0] });
  b.write(U("LevelUpUI"), {
    bind: {
      mlua: "RootDesk/MyDesk/Account/LevelUpUILogic.mlua",
      props: { fxLevelUp: B + "/FxLevelUp", fxMeso: B + "/Rewards/FxMeso", fxDia: B + "/Rewards/FxDia" },
    },
  });
}
console.log("done");

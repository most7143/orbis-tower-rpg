# 원본 UI 전면 교체 — 4.5 전 화면 정적 일관성 점검

> 2026-11-27 · 대상: `ui/` 29개 화면(RelicUI·SkillTestUI 제외), 엔티티 5,231개. 읽기는 UIBuilder 읽기 API 만 썼다. Maker 실측은 하지 않았다(사용자 허락 대기).
> 기준: [UI-Kit-Guide.md](UI-Kit-Guide.md), `output/ui/kit/manifest.json`, `output/ui/battle_hud_orig/manifest.json`.
> 점검 도구: `.builder-work/review45/`(audit.cjs · classify.py · colors.py · fix.cjs · fix2.cjs · overview.py). 고친 기록 원문: `fixlog.json`, `fixlog2.json`.
> 전체 개요: ![전체 개요](../../output/preview/ui_overview.png)

## 요약

| 항목 | 발견 | 고침 | 남김 |
|---|---|---|---|
| 1. 그림 RUID | 옛 growth_neutral 1 · 옛 임시 틀 그림 15 · 출처 확인 필요 틀 그림 6종 | 16 | 6종(아래 1-3) + mlua 하드코딩 |
| 2. 색 | 그림색 13가지 243곳 · 글자색 9가지 123곳 | 그림 8가지 86곳 · 글자 7가지 90곳 | 런타임·콘텐츠 색 7가지 190곳 + mlua 상수 79개 |
| 3. 글꼴·상태·Sliced | 잘못된 글꼴 15 · 상태 그림 빈칸 0 · Sliced 누락 후보 16 | 글꼴 9 | 꺼진 원본 글자 6, Sliced 후보는 모두 의도된 값 |
| 4. 이펙트 지점 | 빠진 지점 2 | 0 | 2 |
| 5. 1배·2배 혼용 | 전투 그림 × 키트 2배 혼용 0 | — | 키트가 정한 1배 게이지·3배 닫기는 규칙 안 |
| 6. 가이드 | 실제와 다른 곳 6 | 6 | — |

배치·크기·기능·저장 데이터는 바꾸지 않았다. 바꾼 화면: BattleHUD, MainPanel, LobbyUI, PetUI, CharacterUI, GoddessStatusUI, EngraveUI, GraceUI, GrowthUI.

## 1. 그림 RUID 전수 조사

### 1-1. 분류 (그림이 있는 렌더러 기준)

| 분류 | 개수 | 내용 |
|---|---|---|
| 키트(kit manifest: 부품·공용 버튼·이펙트) | 1,834 | 점검 전 1,819 → 고친 뒤 1,834 |
| 전투 HUD(battle manifest) | 227 | 점검 전 226 |
| 콘텐츠(데이터 CSV 의 아이콘) | 112 | 펫·각인·심볼·스킬·장비·큐브·속성 아이콘 |
| 다른 프로젝트 manifest | 375 | `ui/account` 342(단색 판 `solid_white`·초상·계정 표식), `tier_badges` 22, `main_bottom_nav` 4, `character_avatar_display` 3, `route_portals` 3, `equipment_slots` 1 |
| 로직이 넣는 그림(mlua 에만 있음) | 169 | 별·보상 아이콘·스킬 아이콘·등급 테두리 등. 런타임에 바뀜 |
| 흰 사각(빌더 기본 그림) | 244 | 어둡게 판(검정 0.55)·구분선·차콜 띠·아이콘 자리표시. 판·칸으로 쓴 것은 0 |
| 출처가 manifest 에 없음 | 91(36종) | 메타데이터로 확인: 콘텐츠 30종, 틀 그림 6종(1-3) |
| 옛 growth_neutral | 1 → **0** | |
| 빈 RUID | 1,900 | 글자 엔티티의 투명 바탕(알파 0) |

### 1-2. 고친 것

| 화면 · 엔티티 | 전 | 후 | 이유 |
|---|---|---|---|
| BattleHUD `HeroRes` | growth_neutral `panel_outer`(ad1157dd) | 전투 판 b1_panel(c0dad1ca, Sliced) | 옛 RUID. 전투 판 위라 1배 전투 그림으로 |
| BattleHUD `HeroRes/ManaBg`, `/Fill` | 흰 사각 + `#1E2B44` / `#3E8BFF` | 키트 `gauge_groove` / `gauge_fill_mp`(1배) | 흰 사각으로 만든 게이지 |
| MainPanel `BottomBar/Exp·Hp·Mp` | 임시 제작 `hud_gauge_player_frame_664x32` | 키트 `gauge_groove`(Sliced) | 원본이 아닌 임시 그림(2026-11-21 제작) |
| MainPanel `BottomBar/*/Fill` | 임시 `hud_gauge_{exp,hp,mp}_fill_16x20` | 키트 `gauge_fill_green` / `gauge_fill_hp` / `gauge_fill_mp`(Filled 유지) | 같음 |
| MainPanel `Trait/Row1~7/BarBg/Fill` | 흰 사각 + 금색 `#C9A44C` | 키트 `gauge_fill_green`(Filled 유지) | 흰 사각 게이지 + 옛 금색 테마 |

미리보기: [MainPanel 점검 후](../../output/preview/review45/MainPanel_after.png)

### 1-3. 남긴 것 (틀 그림인데 키트 밖)

| 화면 · 엔티티 | 그림 | 남긴 이유 |
|---|---|---|
| BattleHUD `PlayerHP/Left·Center·Right·Fill` | 임시 `gauge_*_cap/background/fill`(11-19 제작) | 어떤 스크립트도 참조하지 않는데 켜져 있음(화면 가운데 68×16). 지워도 되는지 사용자 확인 필요 |
| LobbyUI `RegionSelect/sectionPrev·Next/…Icon` | 임시 `icon_chevron_left/right_32x40` | 버튼 안 아이콘. 키트 `arrow_*` 는 버튼 전체 그림이라 바꾸면 버튼 구조가 바뀜 |
| TooltipUI `SkillTip/IconBg` | `tooltip_skill_icon_bg`(키트 밖 업로드) | 어두운 툴팁용 칸. 키트 칸은 밝은 면용이라 대응 부품 없음 |
| AccountUI `Effects/Row*/Mark` | 계정 전용 `mark_major` / `mark_special` | 계정 작업분 표식. 키트에 대응 표식 없음 |
| LobbyUI·ResultPopup 별(약 47곳) | 옛 `output/ui/stars`(64×62) | TarotUI 는 키트 `star_full/empty`(44×40). 두 별 세트가 섞여 있음. 바꾸려면 로직 property(`RegionSelectLogic`·`ResultPopupLogic` StarFilled/StarEmpty/StarNew)와 칸 비율을 함께 바꿔야 해 Maker 확인 뒤로 미룸 |
| 보이지 않는 옛 그림 | `button_normal`(알파 0~0.02, 2곳), `img_panel`(알파 0, 2곳), `panel_tooltip2`(알파 0, 4곳), SymbolBanner `Edge` 금색(꺼짐) | 화면에 안 보임. 정리만 남음 |

### 1-4. mlua 하드코딩 RUID

| 분류 | 개수 | 비고 |
|---|---|---|
| 키트 | 229 | 화면 로직의 상태 그림·이펙트 프레임 |
| 전투 HUD | 26 | |
| 옛 growth_neutral | 98 | `UIButtonLogic` 48(옛 역할 대체용, 의도), `GrowthUILogic.StyleButton` 49(키트 버튼에는 `SetSkin` 이 키트 skin 을 우선해 효과 없음), RelicUI 1(제외 화면) |
| 콘텐츠·다른 manifest | 107 | 데이터 아이콘·포털·계정·티어 |
| manifest 밖 | 317 | 전투 이펙트(HeroCombat 등) 약 200. UI 로직에서 틀 성격인 것: `UIButtonLogic` Normal/Hover/DisabledRUID(기본값), `GachaUILogic` 은색 버튼·닫기·화살표 skin(키트 버튼이라 덮어씀), `GraceUILogic` EmptySlot/EmptyTag, `CharacterUILogic` SkillGradeRUIDs·HintPressedRUID, `HeroSkillUILogic` LockedIconRUID, 별·체크(`RegionSelectLogic`·`ResultPopupLogic`), `MainPanelLogic` FxSuccessRUID/FxFailRUID(쓰지 않는 property) |

mlua 는 고치지 않았다(작업 범위가 `.ui` 규칙 위반이고, 바꾸면 Maker 확인이 필요).

## 2. 색 전수 조사

허용: manifest 팔레트 18색 + 탭 글자색(`#D5DAE0`·`#8C949C`·`#6C7785`) + 실측 파랑 `#3692D0` + 흑백 + 예외표(등급 4색·B04·별). 거리 10 이내는 같은 색으로 봤다. 그림은 흰색(원본 그대로)이면 통과.

### 2-1. 고친 것

| 화면 · 엔티티 | 전 | 후 | 개수 |
|---|---|---|---|
| LobbyUI `RegionSelect/monsterList/*`, MainPanel `SkillSlots/*/LvChip` 받침 | `#1A1A1A`(빌더 기본 회색, 알파 0.24) | charcoal `#2E353D`(알파 유지) | 42 |
| EngraveUI `Route*/HLink*` 연결선 | `#9EA6B2` | text_3 `#A7AEB6` | 24 |
| GraceUI `Roll/Div`, LobbyUI `missionDivider0` | `#8796AB` | line `#C9CED4` | 2 |
| GrowthUI `Slot/Avatar` 받침 | `#BFC7D1` | line `#C9CED4` | 1 |
| LobbyUI `StageSelect/ListFrame/List` | `#1F1A33`(알파 0.02) | charcoal | 1 |
| MainPanel `Trait/Row*/Band` | 금색 `#C9A44C` | green_action `#99B80E` | 7 |
| (그림 교체로 해소) BattleHUD ManaBg·Fill, MainPanel Trait Fill | `#1E2B44`·`#3E8BFF`·`#C9A44C` | 키트 그림 + 흰색 | 9 |
| GoddessStatusUI `Tooltip/List/Row*/Target`(어두운 툴팁 위) | `#E1E4E9` | text_on_dark `#FFFFFF` | 32 |
| BattleHUD `Members/P*/S*·A*/Lv`, `Members/P*/State`(밝은 카드 위) | `#1E2329` / `#3A4048` | text_1 `#242B36` | 27 |
| BattleHUD `BossWarn/Mark` | `#FF5A4A` | red `#D94545` | 1 |
| PetUI `ListBg/*/Eq`, `GachaBg/DrawLv` | `#1E5FA8` | blue `#3A9CDD` | 24 |
| LobbyUI `BossView/BossRow*/Prog` | `#2F6FE0` | blue | 5 |
| CharacterUI `Detail/SkillInfo/Next` | `#2673BF` | blue | 1 |

### 2-2. 남긴 것

| 화면 · 엔티티 | 값 | 이유 |
|---|---|---|
| AccountUI·LobbyUI 계정 테두리 4변(108) | `#E4C176` 등 | 계정 꾸미기 프레임 색(콘텐츠). `AccountUILogic.SquareFrame` 이 런타임에 칠함 → 가이드 §1 예외에 추가 |
| PetUI 등급 막대(39) | `#808080` | 자리표시. `PetUILogic.GradeColor` 가 등급색으로 칠함 |
| GrowthUI 부위 실루엣(7) | `#404A57` | UI-Design-System 실루엣 규칙, `SlotUILogic` 이 칠함 |
| LobbyUI 파노라마 대체색(2) | `#5475B8` | 캡처 그림이 없을 때 로직이 칠하는 하늘색 |
| BattleHUD `SymbolBanner/Edge`(1) | `#E8C25A` | 꺼진 옛 금색 띠(전투 HUD 작업에서 숨김) |
| GoddessStatusUI `Tooltip/List/Row*/Value`(32) | `#A7E985` / `#FF9196` | 로직이 유리/불리로 칠함. 팔레트에 어두운 면용 유리/불리 색이 없음 → 사용자 결정 |
| BattleHUD `BossBar/Groggy`(1) | `#FFE14D` | 그로기 경고 노랑. 팔레트에 대응 색 없음 → 사용자 결정 |
| LobbyUI `kit.chip` 검정 0.62 틴트(2) | — | 그림 위 어두운 칩으로 쓰는 의도된 틴트로 보임. Maker 확인 때 판단 |
| UI 로직 색 상수 79개(15파일) | AccountUILogic 20, TarotLogic 11, UIButtonLogic 10(옛 역할), LobbyUILogic 8, PetUILogic 6, BossSelect 5, HeroSkillUI 4, RegionSelect 4, GachaUI 2, GoddessStatusUI 2, GrowthUI 2, SlotUI 2(유리/불리 `#337A1F`/`#C73333`), CharacterUI 1, CharGachaUI 1, EngraveUI 1 | mlua 는 고치지 않음. 등급·꾸미기 색 등 의미색이 섞여 있어 하나씩 판단 필요 |

## 3. 글꼴·글자 크기·버튼 상태·Sliced

| 점검 | 발견 | 처리 |
|---|---|---|
| 허용 밖 글꼴 `Dotum` | 15 | **고침 9**: BattleHUD `HeroRes/*` 6·`ProcText`·`SymbolBanner/Sub` → Default, `SymbolBanner/Title` → Maple. **남김 6**: ConfirmUI·PopupGroup·ResultPopup 공용 버튼의 꺼진 원본 글자(화면에 안 나오고 Front 가 Maple) |
| 공용 버튼 글자 크기(가이드 'Maple 32') | Front 83개 중 32 는 3개 | 실제는 버튼 높이 × 0.4(최대 36)로 일관. 배치에 맞춘 값이라 고치지 않고 **가이드를 실측 규칙으로 고침**. 비율 밖 5개(높이 80에 24~26, 88에 22: 긴 글자 버튼) |
| 탭 글자(가이드 'Maple 24') | 키트 탭 36개 중 24 는 일부 | 크기는 탭 높이에 비례(20~30, 단계 숫자 40). 글꼴은 모두 Maple(MainNavUI 4개는 빈 글자). 가이드를 실측 규칙으로 고침 |
| 18 미만 작은 글자 | 117(BattleHUD 40·SkillUI 36·PetUI 23·TarotUI 17·GachaUI 1) | 전투 HUD 카드 숫자(12, 계획서 확정값)·칸 안 수량 등 공간 제약. 남김(가이드에 하한 권장 추가) |
| 버튼 상태 그림 빈칸 | SpriteSwap 577개 중 0 | — |
| Transition 없는 버튼 182 | 공용 글자 버튼(의도), 로직이 칠하는 탭(MainNavUI·AccountUI·RegionSelect·BossSelect), 각인 달성 표시칸(클릭 없음), 투명 클릭 영역 | 규칙 위반 아님 |
| 9-slice 판인데 Sliced 아님 | 후보 16 | 실제 위반 0: 게이지 채움 3개는 Filled(3) 가 정상, TooltipUI 아이콘 13개는 자리표시(런타임에 아이템·스킬 아이콘으로 바뀌고 Simple 이 맞음) |
| 키트 그림에 흰색 아닌 틴트 | 8 | GraceUI `lock_small` text_2 틴트 6(가이드 3-C 메모대로), LobbyUI chip 2(2-2) |

## 4. 이펙트 필수 지점 대조

| 지점 | 화면 | 상태 |
|---|---|---|
| 성장 실행 → 성공/실패 | GrowthUI·EngraveUI·GraceUI·SkillUI·MagicBookUI·PetUI | 있음. GraceUI·EngraveUI 는 실패 결과가 없어 fx_fail 해당 없음. MagicBookUI 는 사용(실행)만 |
| 〃 | SymbolUI | **해당 없음** — 실행 버튼이 없음(심볼은 전투로 얻음). 표에서 빼도 됨 |
| 뽑기 결과 공개 | GachaUI·CharGachaUI·TarotUI | 있음(fx_reveal_* + fx_get) |
| 보상 수령 | OfflineUI·ResultPopup·LevelUpUI·DealUI·MysteryUI·WorkshopUI | 있음. ResultPopup·LevelUpUI 는 3-A 의 화면 전용 타이머 재생(공통 함수 이전 방식) |
| 새 항목·수령 가능 알림 | MainNavUI·LobbyUI·GrowthUI 탭 | 있음 |
| 〃 | **MainPanel** | **빠짐** — fx_notify 노드 없음. 무엇을 알릴지(강화 가능?) 정해야 함 |
| 〃 | **AccountUI** | **빠짐** — 알림 노드 없음. 계정 화면에 '수령 가능' 상황이 있는지부터 정해야 함 |
| 선택 칸 강조 | CharacterUI·SkillUI·PetUI·EngraveUI·SymbolUI | 있음 |
| 레벨업·돌파·새 스킬 | LevelUpUI·CharacterUI·SkillUI | 있음 |
| 중요 결과 팝업 | ResultPopup·DealUI | 있음. '강화 결과' 팝업은 존재하지 않음(결과가 칸 위에 바로 나옴) → 해당 없음 |
| 일반 팝업 열림 | 키트 창 popup | PopupOpen 또는 화면 자체 열림 연출(RegionSelect `ApplyOpen`, LobbyUI `PrepareOpenAnim`, UIPopup `StartTween`) 있음 |

빠진 2곳은 무엇을 알릴지 기획 결정이 필요해 고치지 않았다.

## 5. 1배(전투 HUD)·2배(키트) 혼용

| 확인 | 결과 |
|---|---|
| 전투 HUD 1배 그림이 키트 2배 판 안에 들어간 곳 | **0**. 전투 그림은 BattleHUD 와 MainPanel 의 전투 판(BottomBar·SideTabs·GiveUp)에만 있다 |
| 이번 고침 | MainPanel BottomBar(전투 판 1배) 안 게이지를 1배 키트 게이지로 바꿔 판과 배율을 맞춤 |
| 키트 2배 판 안의 키트 1배 게이지·3배 닫기/화살표 | 18묶음. 키트가 정한 배율(§2 '게이지 채움 1배', '닫기 3배')이라 규칙 안 |

## 6. 가이드 대조와 보완

| 실제와 다른 곳 | 보완 |
|---|---|
| 버튼 글자 'Maple 32' 고정, 글자 위치 설명 없음 | Labels/Front 가 실제 글자, 크기 = 높이 × 0.4(최대 36) (§3) |
| 탭 글자 'Maple 24' 고정 | 높이 비례 20~30 (§3) |
| 글꼴 허용 목록 없음 | Default·Maple 만 (§3) |
| manifest `rules.states` 'Transition=None' ↔ 가이드 'SpriteSwap' | manifest 를 실제(공용 버튼 None / 키트 부품 SpriteSwap / 체크·토글 None)로 고침, 가이드 §9 에도 적음 |
| 런타임 콘텐츠 색(계정 테두리·펫 등급·실루엣·파노라마)이 예외표에 없음 | §1 예외표에 4행 추가 + 팔레트 빈칸(어두운 면 유리/불리, 그로기 노랑) 명시 |
| 새 화면 순서가 짧아 바인딩·UIButtonLogic·공통 이펙트 함수·점검 도구를 따로 찾아야 함 | §6 을 9단계로 다시 씀(파일 이름 규칙, kit 함수 필수, `write({bind})`, `SetSelected/SetDisabled`, 공통 이펙트 함수, 정적 점검, 기록). §9 에 `SetSkin` 동작 메모, §10 점검 도구 추가 |

`kit.notify`·`kit.arrow`·별(`star_full/empty`)·공통 연출 함수(§4)·UIButtonLogic 키트 역할(§9)은 가이드에 이미 맞게 적혀 있었다.

## 다음에 할 일

1. Maker 실측 때 이번에 바꾼 9개 화면 확인(특히 MainPanel 하단 게이지, BattleHUD 상태 줄·심볼 배너 글꼴).
2. 사용자 결정: BattleHUD `PlayerHP` 지우기, 두 별 세트 통일, 어두운 면 유리/불리 색, 그로기 색, MainPanel·AccountUI 알림 지점.
3. mlua 정리(선택): `GrowthUILogic.StyleButton` 옛 skin 표·`MainPanelLogic` 안 쓰는 Fx property·`GachaUILogic` 은색 skin 제거.

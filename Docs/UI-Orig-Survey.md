> 최신 기준: 2026-12-08 · 상태: 참고 자료 — 원본 메이플 UI 그림 후보 조사. 적용 규칙은 `UI/UI-Kit-Guide.md`

# 메이플 원본 UI 그림 조사 (2026-11-26)

- 목적: 인게임 UI 전반 개편에 쓸 원본 그림 후보 정리. 읽기 전용 조사이며 게임 파일·Maker는 건드리지 않았다.
- 기준: [UI-Design-System.md](UI-Design-System.md) — 차콜 외곽 + 밝은 내부, 파랑 = 탭·선택, 초록 = 성장 실행, 글자 최소.
- 원본 위치: `/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Resources/UI/_Canvas/` (아래 경로는 이 폴더 기준). 23·24번만 `_Resources/Effect/_Canvas/`.
- 대조표: [output/preview/ui_survey/ui_orig_candidates.png](../output/preview/ui_survey/ui_orig_candidates.png) — 번호는 아래 표의 번호와 같다.
- 원본은 대부분 작은 픽셀 그림이다. 지금까지처럼 nearest 2배(또는 3배) 확대, Point 필터로 올리는 것을 전제로 한다.
- 적합도: **맞음** = 그대로 써도 기준과 어울림 / **색 바꾸면** = 형태는 좋고 색만 기준색으로 바꾸면 됨 / **안 맞음** = 참고만.

## 핵심 발견

1. **최신 메이플 창(2021년 이후 개편 계열)이 지금 기준과 거의 같다.** `UIEquip`, `UIInventory/Bag/New`, `UINpcShop`, `UISettings`, `Quest`, `UIWindow8/Title` 등은 차콜(밝기 약 52, 알파 230) 외곽 + 밝은 회색(밝기 약 238) 내부다. 지금 manifest의 `panel_outer`/`panel_light` 대신 원본 그림으로 바꿔도 톤이 그대로 이어진다.
2. 최신 계열의 탭·선택은 **청록(#33BBCC 부근)**, 비선택은 **슬레이트 회색**이다. 구조는 기준과 같고 청록만 프로젝트 파랑으로 바꾸면 된다.
3. **`IdleStoryUI.img`는 메이플 안의 방치형 미니게임 UI**다. 등급 테두리, 스테이지 진행 바, 보스 아이콘, 자물쇠, 재화 아이콘, 오프라인 보상 팝업이 들어 있어 이 게임과 용도가 가장 가깝다. 다만 창 바탕은 짙은 네이비라 바탕은 쓰지 않고 부품만 고른다.
4. 원본 탭은 normal/selected 두 상태뿐이고, 글자 없는 4상태 버튼은 원본에 거의 없다. 탭의 hover/pressed/disabled는 밝기 조정으로 만들어야 하고, 실행 버튼은 이미 만든 `common_buttons`를 계속 쓴다.

## 대표 후보 30개 (대조표 번호)

| # | 원본 경로 | 크기 | 9-slice | 상태 그림 | 쓸 화면 | 적합도 |
|---|---|---|---|---|---|---|
| 1 | `UIEquip.img/Equip/Symbol/backgrnd` | 228×339 | 가능. 외곽 8px + 내부 둥근 모서리 → 경계 약 16/16/16/18 (원본 px) | 없음 | 모든 일반 창·팝업 바탕(제목 글자가 없는 드문 원본) | 맞음 |
| 2 | `UIWindow4.img/bossArena/result/backgrnd` | 340×261 | 가능. 바탕에 잔무늬가 있어 가운데는 Sliced보다 Tiled 확인 필요 | 없음 | 결과창·확인창 차콜 바탕 | 맞음 |
| 3 | `UIMapleHome.img/mapleHomeToast/backgrnd` | 327×89 | 좌우 가능 | 없음 | 토스트(왼쪽 위 ! 아이콘이 그림에 들어 있음, 지우거나 덮어야 함) | 맞음 |
| 4 | `UINpcShop.img/Shop/tab_npc/normal/0` | 70×22 | 좌우 가능 | normal·selected만 | 성장·뽑기 등 모든 탭 비선택 | 맞음(회색) |
| 5 | `UINpcShop.img/Shop/tab_npc/selected/0` | 70×22 | 좌우 가능 | 위와 같음 | 탭 선택 | 색 바꾸면(청록→파랑) |
| 6 | `UINpcShop.img/Shop/itemList/back/normal` | 336×45 | 좌우 가능(왼쪽 44px 흰 아이콘 칸은 고정) | normal·selected | 상점·목록 줄, 오프라인 보상 줄 | 맞음 |
| 7 | `UINpcShop.img/Shop/itemList/back/selected` | 336×45 | 위와 같음 | 위와 같음 | 목록 줄 선택 | 색 바꾸면 |
| 8 | `UIInventory.img/Bag/New/Bag_wnd/scroll_slot/enabled/thumb0~2`, `base` | 9×26 / 9×456 | 세로 가능 | thumb0·1·2 = 기본·호버·누름 | 모든 스크롤 목록 | 맞음 |
| 9 | `Basic.img/BtClose3/{normal,mouseOver,pressed,disabled}/0` | 13×13 | 아니오 | 4상태 | 공통 64×64 차콜 사각 위에 얹는 X 그림 | 맞음 |
| 10 | `UIWindow4.img/invadeSetting/btClose/{4상태}/0` | 22×21 | 아니오 | 4상태 | 사각 닫기 버튼 통째로 대체 | 색 바꾸면(청록→차콜) |
| 11 | `UIEquip.img/Equip/EquipTab/Slots/1` (번호별 같은 칸) | 42×42 | 가능(모서리 4px) | 없음 | 장비·각인·심볼 밝은 칸 | 맞음 |
| 12 | `IdleStoryUI.img/equip/empty` | 44×44 | 가능 | 없음. 같은 크기 선택칸 `inventory/New/inventory/base`(청록) 있음 | 장비·스킬 장착 칸 기본 / 선택 | 맞음(선택칸은 색 바꾸면) |
| 13 | `IdleStoryUI.img/fusion/potentialBorder/rare` | 80×80 | 가능(가운데 투명) | 없음 | 등급 테두리 — 파랑 | 맞음 |
| 14 | `IdleStoryUI.img/fusion/potentialBorder/epic` | 80×80 | 가능 | 없음 | 등급 테두리 — 보라 | 맞음 |
| 15 | `IdleStoryUI.img/fusion/potentialBorder/unique` | 80×80 | 가능 | 없음 | 등급 테두리 — 금색 | 맞음 |
| 16 | `IdleStoryUI.img/fusion/potentialBorder/legendary` | 80×80 | 가능 | 없음 | 등급 테두리 — 초록 | 맞음 |
| 17 | `IdleStoryUI.img/character/skillIcon/cover` | 36×36 | 가능 | 없음 | 스킬 잠금·사용 불가 덮개, 쿨타임 덮개(FillAmount로 깎아 쓰기) | 맞음 |
| 18 | `UIWindow.img/Skill/CoolTime/0~14` | 32×32 ×15 | 아니오 | 15프레임 애니 | 쿨타임 덮개(아래서 차오름) | 안 맞음(검정 굵은 외곽, 구식) — 17번 + FillAmount 권장 |
| 19 | `StatusBar3.img/mainBar/quickSlot/selected/0` | 40×40 | 가능 | 없음 | 퀵슬롯·장착칸 선택 발광 | 색 바꾸면(노랑→파랑) |
| 20 | `IdleStoryUI.img/battle/ui/layer_progress_back` + `gaugeBar_progress/gauge`(122×11) + `layer_bossIcon_On/Off`(10×9) | 176×19 | 좌우 가능 | 보스 아이콘 켬/끔 | 전투 HUD 층 진행 바(끝에 보스 표시) | 맞음(채움 청록은 색 바꾸면) |
| 21 | `StatusBar3.img/mainBar/status/gauge/hp/layer_0`, `mp/layer_0` | 171×13 | 좌우 가능 | 없음 | 플레이어 HP·MP | 맞음 |
| 22 | `UIWindow2.img/MobGage/backgrnd` (+ `backgrnd2/3/4` 막대 조각, `Mob/<몹ID>` 25×25, `number/0~9`) | 37×37 | 막대 조각은 3조각 구조 | 없음 | 보스 HP(일부 이미 사용 중) | 색 바꾸면(구식 흰 테두리) |
| 23 | Effect `BasicEff.img/ComboKill/0~5/0~9` | 약 17×23 | 아니오 | 세트 6종 | 콤보 숫자 | 맞음(전투 연출) |
| 24 | Effect `BasicEff.img/NoRed1/0~9` (NoRed0~3, NoCri0~3, NoBlue, NoViolet) | 약 33×38 | 아니오 | 일반·치명 세트 | 데미지 숫자 | 맞음. 단 MSW 데미지 스킨이 더 간단 |
| 25 | `Quest.img/Main/questInfo/summary/reward/icon/meso` (+ `exp` 33×26) | 32×32 | 아니오 | 없음 | 메소·경험치 보상 아이콘 | 맞음 |
| 26 | `UIEventList.img/UIList/flags/new` (+ hot, main, chal, pass, premium) | 29×16 | 아니오 | 없음 | NEW 표식 | 맞음(연두) |
| 27 | `UIWindowEvent5.img/2606eterion/layer_redDot` (작은 것: `UIEventList.img/UIList/layer_redDot1~3` 6×6) | 20×20 | 아니오 | 없음 | 하단 메뉴·탭 빨간 알림 점 | 맞음 |
| 28 | `IdleStoryUI.img/map/buttons/lock` (작은 것: `character/skillIcon/locked` 20×23) | 36×36 | 아니오 | 없음 | 잠긴 층·스킬·메뉴 자물쇠 | 맞음 |
| 29 | `UIWindow4.img/bossWarning/warning/0~5` (+ `jump/0~11`, `arrow0~7`) | 544×224 | 아니오 | 6프레임 애니 | 보스 등장 경고 | 맞음(전투 연출이라 원색 유지) |
| 30 | `UIWindow4.img/TowerResult/Floor/floor` | 121×3726 | 아니오 | 층별 세로 띠 | 탑 결과창 참고 | 안 맞음(해저 층 그림·글자 굽힘) |

## 범주별 추가 후보

### 1. 창 틀·탭·버튼·닫기·스크롤

| 원본 경로 | 크기 | 비고 | 적합도 |
|---|---|---|---|
| `UIWindow4.img/Equip/backgrnd` + `backgrnd2` | 232×354 / 214×256 | 차콜 외곽 + 흰 내부 2장 겹침. 제목 영문이 그림에 있음 | 맞음(제목 지우면) |
| `UIWindow8.img/Title/backgrnd` | 380×550 | 최신 차콜+밝은 내부. 작은 영문 제목 있음 | 맞음(제목 지우면) |
| `UINpcShop.img/Shop/backgrnd`, `UISettings.img/settings/backgrnd`, `Quest.img/Main/questList/backgrnd` | 380×681 등 | 같은 계열 큰 창 | 맞음 |
| `UIcollectionCard.img/filter/backgrnd` | 250×235 | 차콜 + 둥근 밝은 내부(글자 굽힘) | 맞음(글자 지우면) |
| `GuildUI2.img/guild/main/pages/board/tab_board` | 78×20 | 글자 없는 탭 normal·selected | 색 바꾸면 |
| `UIInventory.img/Bag/New/Bag_wnd/tab_bag` | 46×18 | 글자 없는 작은 탭 | 색 바꾸면 |
| `UIInventory.img/Bag/New/tab_category`, `UIEquip.img/Equip/main/tab_detailTab` | 71×28 / 171×22 | 글자 굽힘 → 형태 참고만 | 안 맞음 |
| `IdleStoryUI.img/management/button_*` | 120×59 | normal·mouseOver·pressed·disabled·**checked** 5상태 메뉴 버튼. 아이콘·글자 굽힘, 네이비 | 안 맞음(상태 구성 참고) |
| `Basic.img/Notice6/{t,c,s}`, `UIWindow2.img/UtilDlgEx/{t,c,s}` | 260폭 / 519폭 | 위·가운데·아래 3조각 알림창. 파란 광택 구식 | 안 맞음 |
| `UINpcShop.img/Shop/scroll_shop/enabled/base` | 5×495 | 가는 스크롤 홈 | 맞음 |

### 2. 칸·등급·스킬 칸·쿨타임

| 원본 경로 | 크기 | 비고 | 적합도 |
|---|---|---|---|
| `IdleStoryUI.img/ItemIcon/grade/1~8` | 14×14 | 단계 숫자 배지(회색→보라→연두) | 맞음 |
| `IdleStoryUI.img/inventory/New/inventory/base` | 44×44 | 청록 선택 칸 | 색 바꾸면 |
| `IdleStoryUI.img/fusion/emptyIcon` | 76×76 | 큰 빈 칸 | 맞음 |
| `UISkill.img/skill/main/skillList/unit/{normal,disabled,vacant}` + `cover_locked` 38×38 | 242×59 | 스킬 목록 줄 | 맞음 |
| `UIInventory.img/Inventory/CoolTime/0~15` | 42×42 | 반투명 남색 쿨타임 덮개 | 색 바꾸면 |
| `UIWindow2.img/SkillCooldownNumber/1~2/0~9` | 9×12 | 쿨타임 남은 초 숫자 | 맞음 |
| `UIWindow2.img/Cube_Red/grade/{rare,epic,unique,legendary}` | 173×91 | 등급 이름판(글자 굽힘) | 안 맞음 |

### 3. 게이지·숫자

| 원본 경로 | 크기 | 비고 | 적합도 |
|---|---|---|---|
| `StatusBar3.img/mainBar/EXPBar/<해상도>/layer_back·layer_gauge` | 800~1920폭 ×10/7 | EXP 바 | 맞음 |
| `IdleStoryUI.img/battle/world/{characterHP,mobHP,reviveGauge}/gauge` | 56×6 | 머리 위 작은 HP 바 | 맞음 |
| `UICashShop.img/mvpView/gradeWnd/gaugeBar_next/gauge` | 700×12 | 초록 둥근 게이지(이미 방치 보상에 사용) | 맞음 |
| `Basic.img/ItemNo/0~9`, `StatusBar3.img/mainBar/status/gauge/number/0~9` | 8×11 / 7×9 | 수량·HP 작은 숫자 | 맞음 |
| `IdleStoryUI.img/battle/world/reward/num/0~9`, `+` | 12×11 | 보상 획득 숫자 | 맞음 |

### 4. 재화·보상·표식

| 원본 경로 | 크기 | 비고 | 적합도 |
|---|---|---|---|
| `IdleStoryUI.img/battle/world/gold/gold`, `reward/{coin,cube,equip,weapon}` | 18~22px | 골드·큐브·장비 획득 아이콘 | 맞음 |
| `UIcollectionCard.img/fullScreenMode/canvas_new` | 26×26 | 둥근 NEW | 맞음 |
| `UIWindow4.img/enchantUI/miniGame/star/STAR` | 32×31 | 별(이미 사용 중) | 맞음 |

### 5. 전투 HUD

| 원본 경로 | 크기 | 비고 | 적합도 |
|---|---|---|---|
| `StatusBar3.img/mainBar/quickSlot/backgrnd` | 557×67 | 퀵슬롯 바(키 칸 촘촘, PC용) | 안 맞음 |
| `StatusBar3.img/BuffSetting/favoriteBuff/{nw..se}` | 5px 9조각 | 버프 칸 테두리 | 색 바꾸면 |
| `IdleStoryUI.img/battle/ui/layer_noticeMsg` | 218×16 | 전투 중 한 줄 알림 띠 | 맞음 |
| `IdleStoryUI.img/battle/ui/button_{menu,portal,especia}` | 36~66px | 4상태 HUD 아이콘 버튼(네이비) | 색 바꾸면 |

### 6. 토스트·팝업·결과창

| 원본 경로 | 크기 | 비고 | 적합도 |
|---|---|---|---|
| `UIWindowEvent3.img/TeraToast/background/{top,middle,bottom}` | 326×30/5/15 | 세로로 늘어나는 3조각 토스트. 청록 | 색 바꾸면 |
| `UImapleAuction.img/component/toastPop/backgrnd` | 337×110 | 청록 + 경고 삼각형 | 색 바꾸면 |
| `SoulUI.img/DungeonScreenMsg/backgrnd` | 648×81 | 화면 가로 알림 띠 | 색 바꾸면 |
| `IdleStoryUI.img/offlineRewardPopup/backgrnd` | 342×264 | 오프라인 보상 팝업(제목 글자·네이비) | 안 맞음(배치 참고) |
| `UIWindow4.img/TowerResult/backgrnd` | 484×266 | 탑 결과창("RESULT" 굽힘) | 안 맞음(배치 참고) |
| `SoulUI.img/DungeonResult/backgrnd` | 342×140 | "FINAL RESULT" 굽힘 | 안 맞음 |
| `HexaMatrixUI.img/hexaSkillPopUp/enforcementResult/backgrnd`, `UIMapleUnion.img/.../dlgSlotEnhanceResult/backgrnd` | 348×414 / 360×391 | 남색 반짝이 강화 결과창, 글자 굽힘 | 안 맞음 |
| `UIWindow7.img/UtilDlgEx_MannequinAlert/backgrnd` + `backgrnd2` | 368×258 | 차콜 + 파란 머리 + 경고 아이콘 확인창 | 색 바꾸면 |

## 찾지 못한 것

- 글자 없는 4상태 범용 실행 버튼: 원본에 거의 없음 → 기존 `common_buttons`(초록·파랑·회색) 유지.
- 최신 계열 탭의 hover·pressed·disabled: 원본에 없음 → 밝기 조정으로 만들어야 함.
- UI 폴더 안의 콤보·데미지 숫자: 없음 → Effect `BasicEff.img`에 있음(23·24번).
- 버프 아이콘 전용 칸: 독립 그림 없음(9조각 테두리만).

## 다음에 고를 것

1. 창 바탕: 1번(일반 창)과 2번(결과·확인)을 manifest의 `panel_outer`/`panel_light`와 실제 화면에서 겹쳐 비교할지.
2. 탭: 4·5번 형태를 채택해 청록을 프로젝트 파랑으로 바꾸고 hover·pressed·disabled를 새로 만들지.
3. 등급 테두리: 13~16번 네 색을 장비·스킬·유물 칸 등급 표시에 쓸지.
4. 전투 HUD: 20번 층 진행 바와 29번 보스 경고를 BattleHUD에 넣을지.
5. 알림 표식: 26번 NEW, 27번 빨간 점, 28번 자물쇠를 하단 메뉴·성장 탭에 통일해 쓸지.

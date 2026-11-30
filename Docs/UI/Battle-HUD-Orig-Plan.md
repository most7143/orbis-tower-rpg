# 전투 HUD 원본 그림 적용안 (구상, 2026-11-26)

- 상태: **구상 단계**. 게임 파일(.mlua/.ui/.map/.model/.csv)과 Maker는 건드리지 않았다.
- 근거: [UI-Orig-Survey.md](../UI-Orig-Survey.md)(후보 번호 = 대조표 번호), [UI-Design-System.md](../UI-Design-System.md), CLAUDE.md 확정 규칙(원본 그림 사용·글자 최소·툴팁·x≥740·y≥410 클릭 금지).
- 원본 위치: `/Volumes/P7/MapleStoryWorld/최신메이플데이터/_Resources/UI/_Canvas/` (아래 원본 경로는 이 폴더 기준, 23·24번만 `_Resources/Effect/_Canvas/`).
- 목업: [일반 층](../../output/preview/battle_hud/battle_hud_normal_before_after.jpg) · [보스전](../../output/preview/battle_hud/battle_hud_boss_before_after.jpg) · [색 수정 부품](../../output/preview/battle_hud/battle_hud_recolor_parts.png)
  - 기준 화면: `output/verification/stage_C5_f5_2.jpg`(5층), `stage_C3_boss_B1_2.jpg`(머쉬맘) — 1600×900 = 1920×1080 UI의 0.833배. 지금 HUD 좌표 위에 원본 그림을 nearest 확대로 얹었다.

## 1. 지금 전투 HUD 구조

파일: `ui/BattleHUD.ui`(UIBuilder `listEntities`로 읽음, 엔티티 230개), 로직: `RootDesk/MyDesk/Tower/BattleHUDLogic.mlua`, 장신구 칸: `AccessoryHUDLogic.mlua`, 데미지 숫자: `TowerPlayer.mlua`(`_DamageSkinService`).
좌표는 1920×1080 UI px. `W1` = 단색 흰 사각 `2860136c06ab075439721c027de365af`(색을 입혀 막대·칸으로 씀).

| 요소 | 엔티티 | 그림 RUID | 크기 | 위치(앵커·좌표) | 갱신 방식 |
|---|---|---|---|---|---|
| 층·스테이지 제목 | `FloorText` | `951c44d6…`(panel_light, Sliced) | 900×88 | 위 가운데, (0,−16) | 글자 `5층 … 스테이지 1/10` (`mgr.FloorTitle`) |
| 스테이지 진행 | (없음) | — | — | — | 제목 글자 안의 `스테이지 n/10`뿐 |
| 구성원 패널 ×3 | `Members/P1~P3` | W1(차콜) / 안쪽 `Inner` W1(밝은 회색) | 620×170 | 아래 가운데, 중심 x −630·0·630 | `UpdateMember` |
| 구성원 HP | `P*/HpBg`·`HpFill`·`HpText` | W1 빨강 | 180×22 / 채움 176×18 | 패널 기준 (−195,18) | 채움 **폭**을 줄임, 숫자 글자 |
| 구성원 MP | `P*/MpBg`·`MpFill` | W1 파랑 | 180×16 / 176×12 | (−195,−10) | 채움 폭 |
| 직업·레벨, 자원 | `P*/Job`, `P*/State` | 글자 | 188×30 / 190×28 | (−195,52) / (−195,−44) | `1 크루세이더 Lv.13`, `콤보 0` 등 |
| 스킬 칸 8개 | `P*/S1~S8` (+`Icon`·`Cd`·`CdText`·`Lv`) | W1 흰 칸 / 아이콘은 스킬표 RUID | 44×44, 아이콘 38 | y 24, x −60~262(46 간격) | 쿨타임 = `Cd` **높이**를 줄임(W1 반투명), 남은 초 글자, 궁극기 % |
| 장신구 칸 3개 | `P*/A1~A3` | `a88cfe62…`(card_normal) | 52×52 | (33/110/187, −50) | `AccessoryHUDLogic` |
| 재화 | `Wallet/Stone`·`Meso` | W1 반투명 + 아이콘 `45820819…`·`6dc65c8e…` | 180·200×52 | 왼쪽 아래 (20,178) | 수량 글자 |
| 보스 HP | `BossBar` (+`Bg`·`Fill`·`Shield`·`Name`·`HpText`·`Timer`·`Weak0/1`·`Aura`·`Groggy`) | 틀 `ad1157dd…`(panel_outer), 막대 W1 | 920×74 / 막대 880×22 | 위 가운데, (0,−206) | 채움 폭, 보호막 흰 막대, 시간 |
| 보스 초상 | (없음) | — | — | — | — |
| 보스 기술 예고 | `BossWarn` (+`Fill`·`Gauge`·`Mark "!"`) | 틀 panel_outer, 막대 W1 | 640×40 | 위 가운데, (0,−292) | 줄어드는 빨간 띠, 저지 게이지 |
| 보스 등장 경고 | (없음) | — | — | — | — |
| 방어 버튼 | `GuardBtn` (+`Cd`·`Glow`·`Icon`) | `65d8340b…`(button_normal), `Cd` W1 Radial, 아이콘 `545b80cc…` | 128×128 | 아래 가운데 (760,250) | 쿨타임 원형 채움, 입력 차단 |
| 몬스터 머리 위 HP | `MonsterHP` + `Fill` (대기 몬스터는 복제) | 틀 `a00a9a21…`, 채움 `5f770cf0…` Filled | 112×24 / 100×14 | 월드 좌표 따라감 | `FillAmount` |
| 몬스터 이름표 | `MonsterTag` | `92390963…` | 160×40 | 발밑 | 글자 길이로 폭 |
| 메소 떨어짐 | `MesoDrop/Coin1~8` | 애니 `7b417b1a…` | 26×22 | 월드 | 물리 흉내 |
| 심볼 획득 배너 | `SymbolBanner` | panel_outer + 심볼 아이콘 | 620×110 | 위 가운데 (0,−200) | 3초 |
| 데미지 숫자 | (UI 아님) | 데미지 스킨 `3271c3e7…`, 회복 `d58b67cf…` | — | 대상 머리 위 | `_DamageSkinService:Play` |
| 콤보 | (UI 아님) | — | — | — | 히어로 콤보는 캐릭터 주위 구슬 + `State` 글자 |
| 기타 | `HeroRes`(상태 줄), `ProcText`, `AccTip` | — | — | — | 글자 위주 |

참고: 화면 왼쪽 `정보·직업·스킬`, 위쪽 `중단`, 오른쪽 위 버튼 2개, 제목 아래 아이콘 2개는 BattleHUD가 아니다(이번 범위 밖).

## 2. 요소별 적용안

색 수정 표시: **원색** = 그대로 / **색 수정** = SSD `/Volumes/P7/MapleStoryWorld/수정한리소스/_Resources/UI/_Canvas/<원본과 같은 경로>`에 저장하고 `README.txt`에 기록(이번 단계에서는 저장하지 않았고 목업 안에서만 바꿨다).
업로드는 지금까지처럼 nearest 2배, Point 필터.

| 요소 | 원본 후보(번호·경로) | 색 | 9-slice·상태 | 바뀌는 점 |
|---|---|---|---|---|
| **스테이지 진행(신규)** | 20 `IdleStoryUI.img/battle/ui/layer_progress_back`(176×19) + `gaugeBar_progress/gauge`(122×11) + `layer_bossIcon_On/Off`(10×9) | **색 수정**: 바탕 왼쪽 칸·채움의 청록 → 프로젝트 파랑(58,156,221). 보스 아이콘은 원색 | 바탕은 좌우 Sliced(왼쪽 칸 고정 44px, 오른쪽 끝 10px, 원본 기준). 채움은 Filled(가로) `FillAmount`. 아이콘 켬/끔 2상태 | 제목 띠 안 오른쪽에 진행 바. 제목 글자는 `5층 작은 버섯 동산 ‹1›`만 남기고 `스테이지 1/10` 글자 삭제(툴팁으로 `1/10`). 왼쪽 칸 보스 아이콘은 보스 스테이지일 때 켬 |
| 층 제목 띠 | 원본 바탕 쓰지 않음(1번 차콜+밝은 창은 제목 띠에 비해 큼) | — | 지금 panel_light 유지 | 글자만 줄어듦 |
| **구성원 HP 채움** | 21 `StatusBar3.img/mainBar/status/gauge/hp/layer_0`(171×13) | 원색(분홍빨강) | 좌우 Sliced(경계 2px) 또는 Filled. 바탕 `HpBg`는 지금 차콜 유지 | 단색 빨강 → 원본 광택 게이지. 지금처럼 폭 줄이기를 쓰면 Sliced 필수, `FillAmount`로 바꾸면 Simple+Filled |
| **구성원 MP 채움** | 21 `…/gauge/mp/layer_0`(171×13) | 원색(청록) — MP는 선택 색이 아니라 파랑 규칙 대상 아님 | 위와 같음 | 단색 파랑 → 원본 청록 게이지 |
| HP 바탕 틀 | `StatusBar3…/status/backgrnd`(198×37, HP·MP 2단 틀) | 색 수정 필요(은회색) | — | **지금 것 유지 권장**(패널 안 배치와 크기가 안 맞음) |
| **스킬 빈 칸** | 12 `IdleStoryUI.img/equip/empty`(44×44) | 원색(밝은 회색) | Sliced(모서리 4px) | 흰 사각 → 원본 밝은 칸. 장신구 칸 `A1~A3`도 같은 그림 |
| **쿨타임 덮개** | 17 `IdleStoryUI.img/character/skillIcon/cover`(36×36) | 원색, 렌더러 알파 0.7 | Sliced. 지금 방식(높이 줄이기) 유지 시 아래 기준 피벗, 또는 Filled Vertical `FillAmount` | 단색 덮개 → 원본 둥근 덮개(모서리가 칸과 맞음). 숫자 글자는 그대로 |
| 잠긴 칸(신규) | 28 `IdleStoryUI.img/character/skillIcon/locked`(20×23) | 원색 | Simple | 아직 못 여는 칸(예: 5차·궁극기)에 자물쇠. 글자 없이 구분 |
| **선택 발광** | 19 `StatusBar3.img/mainBar/quickSlot/selected/0`(40×40) | **색 수정**: 노랑 → 파랑(37,143,227) | Simple(겹쳐 얹음) | 쓰임새 결정 필요(질문 2). 목업은 칸 1개에 표시 |
| 구성원 패널 바탕 | 원본 없음 | — | — | 지금 것 유지 |
| 재화 | 원본 `IdleStoryUI…/battle/world/gold/gold` 등 | — | — | **지금 것 유지**(판 안 은색 메소·스킬석은 이미 원본 아이콘) |
| **보스 HP 채움** | 21 `…/gauge/hp/layer_0` | 원색 | 좌우 Sliced | 단색 빨강 → 원본 게이지. 틀(panel_outer)·이름·시간·약점 점은 유지 |
| **보스 초상(신규)** | 22 `UIWindow2.img/MobGage/backgrnd`(37×37) + `MobGage/Mob/<몹ID>`(25×25, 예: 머쉬맘 6130101) | **색 수정**: 밝은 회색 틀 → 차콜, 가장 밝은 테두리만 연회색 | Simple | 보스 막대 왼쪽에 74×74 초상. 몹ID별 그림은 보스마다 업로드 필요(없으면 초상 숨김) |
| 보스 막대 조각 | 22 `MobGage/backgrnd2·4` | 구식 흰 테두리 | 3조각 | **쓰지 않음**(지금 차콜 틀이 기준에 맞음) |
| 보스 기술 예고 띠 | 원본 없음 | — | — | 지금 것 유지 |
| **보스 등장 경고(신규)** | 29 `UIWindow4.img/bossWarning/warning/0~5`(544×224, 6프레임) | 원색(전투 연출) | 애니메이션 클립 1개 | 보스가 처음 나올 때 화면 가운데 위 약 1.2초. 그림에 영어 `WARNING!!`이 들어 있음(질문 3) |
| 방어 버튼 쿨타임 | 17 cover를 128 칸에 Sliced + Radial | 원색 | — | 선택 사항. 버튼 자체는 공용 버튼 대상 아님(아이콘 버튼) |
| **몬스터 머리 위 HP** | `IdleStoryUI.img/battle/world/characterHP/0`(59×9 틀) + `mobHP/gauge`(56×6) | 원색 | 틀 Simple, 채움 Filled | 지금 112×24 틀 → 원본 가는 막대(약 1.9배, 112×17). 대기 몬스터 복제본도 같이 바뀜 |
| 몬스터 이름표 | 원본 없음 | — | — | 지금 것 유지 |
| 등급 테두리 13~16 | `IdleStoryUI.img/fusion/potentialBorder/*` | — | — | 전투 HUD에는 쓸 곳 없음(성장·유물 칸용) |
| 빨간 점 27 | `UIWindowEvent5.img/2606eterion/layer_redDot` | — | — | 전투 HUD에는 쓸 곳 없음(하단 메뉴용) |
| 심볼 배너, 상태 줄, 발동 문구 | 원본 없음 | — | — | 지금 것 유지 |

### 데미지 숫자·콤보 숫자 (MSW 기본 시스템)

| 항목 | 원본 | 가능 여부 |
|---|---|---|
| 데미지 숫자 | 24 Effect `BasicEff.img/NoRed1/0~9`, `NoCri1`(치명) 등 | 지금 `_DamageSkinService:Play(대상, HitSkinRUID, …)`가 처리한다. **바꾸는 방법은 `HitSkinRUID`를 다른 데미지 스킨 RUID로 바꾸는 것뿐**이고, 원본 숫자 PNG를 올려 데미지 스킨으로 등록하는 방법은 확인하지 못했다(msw-search로 원본 계열 기본 스킨이 있는지 먼저 찾는 것을 권장). 숫자 그림을 직접 쓰려면 UI/월드 스프라이트로 숫자를 그리는 자체 구현이 필요해 비용이 크다 → **지금 데미지 스킨 유지 권장** |
| 콤보 숫자 | 23 Effect `BasicEff.img/ComboKill/0~5/0~9` | 지금 이 게임에 처치 연속(킬 콤보) 표시가 없다. 히어로 콤보는 캐릭터 주위 구슬로 이미 표시 → **이번 범위 밖**(새 기능으로 원하면 따로) |

## 3. 적용 순서(진행 확정 시)

1. 원본 PNG 복사·색 수정(20 바탕·채움, 19, 22 틀) → SSD `수정한리소스/`에 같은 경로로 저장, README 기록.
2. nearest 2배로 업로드, 슬라이스 경계·Point 등록 → RUID 기록.
3. 원본·MSW 썸네일 나란히 미리보기(`output/preview/`).
4. `BattleHUD.ui`를 UIBuilder로 수정: `FloorText` 아래 진행 바 엔티티 추가, `BossBar/Portrait` 추가, `HpFill`·`MpFill`·`Fill`·`S*`·`S*/Cd`·`A*`·`MonsterHP` 그림 교체, 경고 엔티티 추가.
5. `BattleHUDLogic.mlua`: 제목 글자에서 스테이지 부분 분리(`mgr.Floor`·`mgr.Stage`·`StagesPerFloor`로 진행 비율), 보스 초상 RUID 지정, 등장 경고 1회 재생, 잠긴 칸 표시.
6. 짧게 플레이 확인(일반 층·보스 층 각각 1회).

## 4. 정해야 할 것

1. 스테이지 진행 바 위치 — **추천: 제목 띠 안 오른쪽**(목업). 대안: 제목 아래 별도 줄(제목 아래 아이콘 2개와 겹침 정리 필요).
2. 19번 파란 선택 발광의 의미 — **추천: 궁극기 게이지가 가득 찬 칸**. 대안: 지금 시전 중인 스킬 칸.
3. 보스 등장 경고 29번 — **추천: 원본 그대로(영어 `WARNING!!` 포함) 전투 연출로 사용**. 대안: 글자를 지운 폭발 배경만 쓰고 한글 `경고` 글자 얹기.
4. 몬스터 머리 위 HP를 원본 가는 막대로 바꿀지 — **추천: 바꿈**(목업 반영). 대안: 지금 112×24 유지.

## 사용자 확정 (2026-11-26)
- 스테이지 진행 바: 제목 띠 안 오른쪽, "스테이지 n/10" 글자는 툴팁으로.
- 파란 선택 발광(19): 궁극기 게이지가 가득 찬 칸.
- 보스 등장 경고(29): 원본 WARNING!! 그대로.
- 몬스터 머리 위 HP: 원본 가는 막대로 교체.

## 하단 바탕·구성원 카드 후보

- 조사일 2026-11-26, 구상 단계(게임 파일·Maker 변경 없음). 원본 경로는 `_Resources/UI/_Canvas/` 기준, 크기·경계는 원본 px.
- 대조표: [bottom_candidates.png](../../output/preview/battle_hud/bottom_candidates.png) (번호 = 아래 표 번호) · 목업: [bottom_mockup.jpg](../../output/preview/battle_hud/bottom_mockup.jpg) (지금 / 조합 A / 조합 B)
- 핵심: 2021년 이후 신형 창(`StatusBar3` 서브메뉴, `UIParty` 신형 파티 창, `UIEquip`, `UIMapleHome`)은 모두 같은 차콜(46,53,61, 알파 230) + 1px 어두운 테두리 + 1px 밝은 윤곽이다. 지금 기준(차콜 외곽 + 밝은 내부)과 색이 그대로 맞아 **바탕·카드는 색 수정 없이** 쓸 수 있다.
- 원본에 "전투 하단 HUD 전체 띠"라는 그림은 없다. `StatusBar3.img/mainBar`(신형 하단 바)는 상태·퀵슬롯·메뉴가 따로 떠 있는 구조이고, 그 공통 바탕이 아래 B1(서브메뉴 판)이다. `StatusBar2/StatusBar`의 통짜 하단 바는 은색·파랑 구식이라 맞지 않는다.

| # | 원본 경로 | 크기 | 조각 구조(9-slice) | 상태 그림 | 적합도 | 추천 |
|---|---|---|---|---|---|---|
| B1 | `StatusBar3.img/mainBar/submenu/backgrnd/0.png`(위) + `2.png`(아래), 구분선 `1.png` | 121×29 + 121×44 | 두 장 이어 붙여 121×73 → l8·t8·r8·b14(아래 그림자 포함). 가운데 단색이라 가로·세로 모두 늘어남 | 없음 | 맞음(원색, 글자 없음) | **하단 판 1순위**(구성원 판 3개 각각). 같은 그림을 제목 띠·왼쪽 메뉴·보스 막대에도 써서 통일 |
| B2 | `UIParty.img/mainUI/backgrnd.png` | 528×578 | l·t·r·b 10 | 없음 | 맞음 — 단 왼쪽 위 `PARTY` 글자와 머리 띠를 지워야 함(수정) | **하단 판 2순위**(가운데 미세 무늬가 B1보다 고름) |
| B3 | `UIMapleHome.img/mapleHomeToast/backgrnd.png` | 327×89 | 7 | 없음 | 맞음 — 왼쪽 위 `!` 아이콘 지워야 함(수정) | 하단 판 대안 / 심볼 배너 바탕 |
| B4 | `UIWindow7.img/pvp_main/hpBar/backgrnd.png` | 200×80 | 6 — 가운데 무늬가 고르지 않아 늘리면 줄무늬가 생김(목업에서 확인) | 없음 | 안 맞음(흰 테두리, 줄무늬) | 쓰지 않음 |
| B5 | `UIParty.img/partyInfo/mid.png` | 300×20 | 가로만(Tiled). 위아래 테두리 없음 | 없음 | 맞음(띠 전용) | 판 위아래 구분 띠로만 |
| B6 | `StatusBar3.img/mainBar/quickSlot/backgrnd.png` | 557×67 | 칸 격자(14×2) | 없음 | 안 맞음(어두운 칸 = 밝은 스킬 칸 기준 위반) | 참고 |
| B7 | `StatusBar2.img/mainBar/backgrnd.png` | 1366×85 | 통짜 | 없음 | 안 맞음(구식 은색, 퀵슬롯 박힘) | 참고 |
| B8 | `UIWindow4.img/bossArena/result/backgrnd.png` | 340×261 | 약 16, 가운데 잔무늬는 Tiled 확인 필요 | 없음 | 맞음(위쪽 광택이 조금 구식) | 보스전 결과창 쪽이 적합 |
| C1 | `UIEquip.img/Equip/Symbol/backgrnd.png` | 228×339 | 14(외곽 8 + 안쪽 흰 윤곽·둥근 모서리) | 없음 | 맞음(차콜 틀 + 밝은 안 238, 글자 없음) | **카드 1순위**. 목업은 1배 경계(틀이 두꺼우면 판과 겹쳐 보임) |
| C2 | `UIParty.img/mainUI/partyWnd/entity/back/normal·selected·blank.png` | 476×39 ×3 | 4 | 기본·선택·빈칸 3상태 | 기본 맞음 / 선택은 색 수정(청록→파랑) | **카드 2순위**. 선택 = 지금 조작·지정 중인 구성원, 빈칸 = 빈 자리 |
| C3 | `UISkill.img/skill/main/skillList/unit/normal·disabled·vacant.png` | 242×59 ×3 | l60(왼쪽 아이콘 칸 고정)·t6·r8·b6 | 기본·비활성·빈칸 | 맞음(밝은 회색) | 카드 대안(왼쪽 칸에 직업 아이콘을 넣을 때) |
| C4 | `StatusBar3.img/mainBar/status/layer_cover.png` (+ `backgrnd.png`, `gauge/hp·mp/layer_0`) | 204×70 | 좌우만(l28·r8). 위 이름 띠 높이가 원본 7px라 이름 글자 넣으려면 세로 늘림 필요 | 없음 | 맞음 — 단 `HP`·`MP` 글자 박힘(감점) | 원본 그대로의 "이름+HP·MP" 위젯. 카드 크기가 원본 비율(약 3:1)로 바뀜 |
| C5 | `StatusBar3.img/mainBar/status/backgrnd.png` | 198×37 | l18(라벨 칸, 목업은 잘라냄)·r4 | 없음 | 맞음 | 카드 안 HP·MP 홈(1·2순위 공통) |
| C6 | `StatusBar3.img/BuffSetting/favoriteBuffSetting/layer_list.png` | 442×44 | 홈 10칸(시작 x48, 간격 39, 칸 36). 8칸만 잘라(x44~362) Simple | 선택 줄 `layer_listSelected` | 맞음(밝은 줄 + 회색 홈) | 스킬 칸 묶음 바탕 대안(조합 B). 홈이 곧 빈 칸이 됨 |
| C7 | `IdleStoryUI.img/character/backgrnd.png` | 428×544 | — | — | 안 맞음(남색, `MERCENARY`·한글 라벨 박힘) | 참고(스킬 3+6칸 배치) |
| C8 | `IdleStoryUI.img/character/slotHighlight.png` | 108×142 | 12 | — | 색 바꾸면(청록→파랑) | 카드 선택 발광(선택 사항) |

추천 조합(목업):

- **조합 A(추천)**: 하단 판 B1 + 카드 C1 + HP·MP 홈 C5 + 게이지 21 + 스킬 칸 12 + 궁극기 발광 19(파랑). 모두 원색, 수정은 B1 두 장 이어 붙이기뿐. 스킬 칸 묶음은 따로 판을 두지 않고 B1 판 자체가 어두운 판 역할(B4를 얹어 봤으나 줄무늬로 탈락).
- **조합 B**: 하단 판 B2(글자 지움) + 카드 C2(1번 구성원은 선택 상태, 파랑으로 색 수정) + 스킬 줄 C6 + 장신구 칸 T11 `buffIconCover`.
- 구성원 자원 줄(콤보·성수·에너지): 글자 대신 W11 칸형 표시(콤보 10칸, 성수 5칸), 에너지는 W10 보라 게이지 + 작은 숫자. 정확한 수치는 툴팁.
- 색 수정 필요: 조합 A 없음 / 조합 B는 C2 선택 그림(청록→파랑)과 B2 글자 지우기.

## 전투 화면 전체 교체표

- 사용자 지시(2026-11-26): 인게임 전투의 모든 요소를 원본 리소스로 교체하는 것을 전제로 한다. 아래 표에 "지금 것 유지"는 없다.
- 대조표: [bottom_candidates.png](../../output/preview/battle_hud/bottom_candidates.png)(B·C), [all_candidates_1.png](../../output/preview/battle_hud/all_candidates_1.png)(T: 위·왼쪽·오른쪽), [all_candidates_2.png](../../output/preview/battle_hud/all_candidates_2.png)(W: 보스·월드·구성원 줄), 앞선 번호(12·17·19·20·21·22·28·29)는 [UI-Orig-Survey.md](../UI-Orig-Survey.md).
- 목업: [일반 층](../../output/preview/battle_hud/all_mockup_normal.jpg) · [보스전](../../output/preview/battle_hud/all_mockup_boss.jpg) (왼쪽 지금 / 오른쪽 전체 교체안 A). 목업의 텍스트는 인게임 글자로 그렸고, 지금 그림을 지운 자리는 위아래 색으로 메운 근사치다.
- 표기: **원색** / **수정**(SSD `수정한리소스/`에 같은 경로로 저장 + README 기록 대상).

| 요소 | 지금 엔티티 | 1순위 원본(번호·경로) | 대안 | 색·수정 | 조각·상태 |
|---|---|---|---|---|---|
| 하단 구성원 판 | `Members/P1~P3` | B1 `StatusBar3…/submenu/backgrnd/0+2` | B2 `UIParty…/mainUI/backgrnd`(글자 지움) | 원색(이어 붙임) | l8 t8 r8 b14 |
| 구성원 카드 | `P*/Inner` | C1 `UIEquip…/Symbol/backgrnd` | C2 파티원 줄 3상태 / C4 상태바 덮개 | 원색 | 14 |
| 이름·레벨 | `P*/Job` | 글자 + W12 `StatusBar3…/status/layer_Lv`·`lvNumber/0~9`(어두운 바탕일 때) | 글자만 | 원색(노랑이라 밝은 카드에는 글자 권장) | Simple |
| HP·MP 홈 | `P*/HpBg`·`MpBg` | C5 `StatusBar3…/status/backgrnd`(라벨 칸 잘라냄) | C4 덮개에 포함 | 수정(왼쪽 18px 잘라냄) | l4 r4 |
| HP·MP 채움 | `P*/HpFill`·`MpFill` | 21 `…/gauge/hp·mp/layer_0` | — | 원색 | 확정 |
| HP 숫자 | `P*/HpText` | W13 `…/status/gauge/number/0~9`(단 `1` 그림이 없음 → `/`도 없음) | T12 `Basic.img/ItemNo/0~9`, 또는 글자 | 원색 | 숫자 조합 |
| 콤보·성수·에너지 줄 | `P*/State` | W11 `IdleStoryUI…/battle/world/skillGauge/0`+`gauge`(칸형), W10 `…/gauge/df/layer_2`(에너지) | 글자 + 툴팁 | 원색 | 칸 반복 / Filled |
| 스킬 칸·쿨타임·잠김·궁극기 발광 | `P*/S1~S8` | 12·17·28·19 | C6 즐겨찾기 줄 홈 | 19만 수정(노랑→파랑) | 확정 |
| 장신구 칸 | `P*/A1~A3` | 12 `IdleStoryUI…/equip/empty` | T11 `buffIconCover` | 원색 | Sliced 4 |
| 재화 칸 | `Wallet/Stone`·`Meso` | T9 `StatusBar3.img/main/namePlate/backgrnd`(오른쪽으로 옅어짐) | T10 `IdleStoryUI…/layer_itemNotice_equip` 알약(아이콘 잘라냄) | 원색 / 대안은 수정 | 좌우 Sliced(l6 r2) |
| 재화 아이콘 | `Stone/Icon`·`Meso/Icon` | 지금 원본 아이콘 + T13 `IdleStoryUI…/gold/gold`(골드형) | 25 `Quest…/icon/meso` | 원색 | Simple |
| 층 제목 띠 | `FloorText` | B1 서브메뉴 판(가로로 늘림, 흰 글자) | T1 `UIWindow2.img/MiniMap/Min/w·e`(맵 이름 막대, 가운데는 w 열 반복 — 수정, 3배 이상 늘리면 테두리가 굵어짐) | 원색 | l8 t8 r8 b14 |
| 스테이지 진행 | (신규) | 20 | — | 수정(청록→파랑) | 확정 |
| 왼쪽 세로 메뉴(정보·직업·스킬) | 로비 쪽 UI(범위 확인 필요) | T2 서브메뉴 위·구분선·아래 판 + 인게임 흰 글자 | T3 `submenu/character/button_*` 글자 버튼(한글 박힘, 기본·누름 2상태뿐 → 호버·비활성은 밝기로 만들어야 함) | 원색 | 판 Sliced, 줄마다 구분선 `1.png` |
| 중단 버튼 | (BattleHUD 밖) | T4 `StatusBar3…/menu/button_ExitDungeon` 4상태(마우스 올리면 `던전 아웃` 글자) | 공용 회색 버튼(글자 `중단`) | 수정(보라→회색, 보조 버튼 규칙) | 4상태 34×37 |
| 오른쪽 위 아이콘 2개 | (BattleHUD 밖) | T5 `menu/button_Community`(구성원), T6 `menu/button_Menu`(메뉴) 4상태 | T7 `button_Setting`, T8 `IdleStoryUI…/button_menu` | 원색(파랑 = 탐색 규칙에 맞음) | 4상태 |
| 제목 아래 버프 아이콘 칸 | (아이콘 2개) | T11 `favoriteBuffSetting/buffIconCover`(기본)·`…Selected`(선택) | — | 원색 | Sliced 6, 2상태 |
| 버프 수량 숫자 | 아이콘 오른쪽 아래 `0` | T12 `Basic.img/ItemNo/0~9` | 글자 | 원색 | 숫자 조합 |
| 몬스터 이름표 | `MonsterTag` | W1 `BossBlackMageUI.img/Timer/backgrnd`(양끝 옅은 검정 띠) | W2 `UIWindow2.img/MobGage/backgrnd5`(`x` 지움) | 원색 / 대안 수정 | 좌우 Sliced |
| 몬스터 머리 위 HP | `MonsterHP` | `IdleStoryUI…/battle/world/characterHP/0` + `mobHP/gauge` | — | 원색 | 확정 |
| 보스 HP 틀 | `BossBar/Bg` | B1 서브메뉴 판(가로) | 22 `MobGage/backgrnd2·4` 3조각(색 수정) | 원색 | l8 t8 r8 b14 |
| 보스 HP 채움 | `BossBar/Fill` | 21 `…/gauge/hp/layer_0` | — | 원색 | 확정 |
| 보스 초상 | (신규) | 22 `MobGage/backgrnd` + `Mob/<몹ID>` | — | 수정(차콜) | 확정 |
| 보스 이름 | `BossBar/Name` | 글자(인게임) | — | — | — |
| 보스 남은 시간 | `BossBar/Timer` | W1 검정 띠를 시간 뒤에 깔기 + 글자 | W6 `UIWindow5.img/16th_BossUI/timer/backgrnd`(`TIME` 박힘), `BossWillUI.img/Timer/number/0~9`(6×9 숫자) | 원색 | 좌우 Sliced |
| 보스 보호막 | `BossBar/Shield` | `StatusBar3…/gauge/hp/layer_barrier`(171×13, 보호막 덮개) | `…/gauge/df/layer_barrier` | 원색 | Filled |
| 약점 점·오라·그로기 | `Weak0/1`·`Aura`·`Groggy` | W7 `UIWindow4.img/bossArena/mainUi/bossIcon/0~5` | `IdleStoryUI…/layer_bossIcon_On/Off` | 원색 | Simple |
| 보스 기술 예고 띠 | `BossWarn` | 바탕 B1 판(얇게) + 채움 W3 `IdleStoryUI…/layer_noticeMsg`(분홍, 좌우 Sliced, 줄어드는 폭) | W5 `UIWindow7.img/CerniumAttackTimer/backgrnd`(한글 `다음 공격까지 남은 시간` 박힘 — 막대 부분만 잘라 씀) | 원색 | 바탕 Sliced / 채움 l8 r8 |
| 기술 예고 `!` 표식 | `BossWarn/Mark` | B3 `mapleHomeToast` 왼쪽 위 `!` 잘라냄(수정) | `UIWindow4.img/bossWarning/arrow*` | 수정 | Simple |
| 저지 게이지 | `BossWarn/Gauge` | W4 `IdleStoryUI…/battle/world/fatalGauge/backgrnd`(노랑→빨강 + 아래 표식) | — | 원색 | Filled |
| 보스 등장 경고 | (신규) | 29 | — | 원색 | 확정 |
| 오른쪽 아래 큰 아이콘 칸(방어 버튼) | `GuardBtn` | 바탕 T11 `buffIconCover`(늘림) + 준비 발광 W8 `IdleStoryUI…/character/skillHighlight`(청록→파랑) + 쿨타임 17 Radial | W15 `IdleStoryUI…/button_especia` 4상태(상자 아이콘 지움) | 발광 수정 | Sliced 6, 4상태는 밝기로 |
| 심볼 획득 배너 | `SymbolBanner` | W16/B3 `UIMapleHome…/mapleHomeToast/backgrnd`(`!` 그대로 = 알림 의미) + 큰 칸 W9 `IdleStoryUI…/fusion/emptyIcon` 또는 12 | `SoulUI.img/DungeonScreenMsg/backgrnd`(사신 그림 박힘 — 안 맞음) | 원색 | 7 |
| 상태 줄·발동 문구 | `HeroRes`·`ProcText` | W3 `layer_noticeMsg`(짧은 알림 띠) 또는 T9 이름판 | — | 원색 | 좌우 Sliced |
| 장신구 설명 | `AccTip` | W14 `UIToolTip.img/Item/Common/frame` 모서리 4조각 | `UIToolTip.img/EasyMove/Frame` 9조각 | 원색 | 9조각 |
| 메소 떨어짐 | `MesoDrop` | 지금 원본 애니(이미 원본) | — | — | — |
| 데미지 숫자 | (데미지 스킨) | 24 `BasicEff.img/NoRed1` 계열(데미지 스킨 등록 가능 여부 확인 필요) | — | — | 앞 절 참고 |

### 정해야 할 것(하단·전체)

1. 하단 조합 — **추천 A**(B1 판 + C1 흰 카드, 색 수정 없음). 대안 B(파티 창 바탕 + 파티원 줄, 선택 구성원을 파랑 카드로 표시).
2. 중단 버튼 — **추천: T4 던전 나가기 아이콘(회색으로 색 수정)**. 대안: 공용 회색 버튼에 `중단` 글자(공용 버튼 규칙 그대로).

## 구현 결과 (2026-11-26)

- 상태: 파일 작업 완료. Maker가 플레이 중(로비 맵)이어서 refresh·플레이 실측은 하지 않았다(**실측 대기**). 사용자 플레이가 끝나면 refresh → 빌드 로그 → 일반 층·보스전 확인이 필요하다.
- 리소스: 66개 업로드(원색 41 + 수정 25). RUID·원본 경로·배율·9-slice 경계·쓰는 곳은 [manifest.json](../../output/ui/battle_hud_orig/manifest.json), 업로드 파일은 `output/ui/battle_hud_orig/`. 9-slice 대상 26개는 `border_*`·`filter_mode Point` 등록.
- 수정본: SSD `수정한리소스/_Resources/UI/_Canvas/` 아래 원본과 같은 경로에 저장, `README.txt`에 2026-11-26 항목으로 기록.
- 미리보기: [원본 ↔ MSW 썸네일](../../output/preview/battle_hud/picked_vs_msw.png), 카드 배치 재현 [전체](../../output/preview/battle_hud/card_layout_sim.png) · [3배 확대](../../output/preview/battle_hud/card_layout_sim_zoom3x.png)(실제 업로드 그림으로 9-slice를 그대로 재현한 정적 확인, Maker 화면 아님).
- 배율 원칙: 판·카드·홈·게이지·칸은 원본 1배(1 텍셀 = UI 1px, 목업과 같은 테두리 두께), 작은 아이콘·버튼·진행 바·몬스터 HP는 nearest 2배.

### 구성원 카드 게이지 정렬 (사용자 추가 지시 반영)

카드 200×152(중심 x −195) 안 밝은 면은 x −287~−103(184px). 모든 줄을 내용 폭 168px(좌우 여백 8px 동일)에 맞췄다.

| 줄 | 기준(왼쪽 위, P 중심 기준) | 크기 | 비고 |
|---|---|---|---|
| 이름·레벨 | 중심 (−195, 45) | 168×22 | 글자 18, 진한 회색 |
| HP 홈 | (−279, 21) | 168×21 | 원본 status backgrnd 한 줄(좌우 3px Sliced) |
| HP 채움 | (−275, 17) = 홈 +4,−4 | 최대 160×13 | 홈 안쪽 162×15에서 1px 띄움. 4px 미만이면 숨김(양끝 조각 겹침 방지) |
| HP 숫자 | (−276, 18) = 홈 안쪽 | 162×15 | 가로·세로 가운데, 글자 12 + 외곽선 |
| MP 홈 / 채움 | (−279, −13) / (−275, −17) | 168×21 / 160×13 | HP와 같은 규칙 |
| 자원 줄 | 중심 (−195, −50) | 168×6(칸) / 168×10(게이지) | 칸 수 n이면 칸 폭 = (168 − 2(n−1)) / n (10칸 15, 5칸 32), 채움은 칸 안쪽 1px |

줄 사이 간격: 밝은 면 위 → 이름 12, 이름 → HP 13, HP → MP 13, MP → 자원 13, 자원 → 아래 13.

### 요소별 적용 (교체표 37행)

| 요소 | 결과 | 적용 그림(RUID 앞 8자리) | 비고 |
|---|---|---|---|
| 하단 구성원 판 | 교체 | B1 `c0dad1ca` | 0+2 이어 붙임, 0.png 아래 구분선 2줄 메움(수정) |
| 구성원 카드 | 교체 | C1 `926e93ed` | 원색, 경계 14 |
| 이름·레벨 | 글자 유지 | — | 계획대로 밝은 카드엔 글자. 앞 번호("1 ") 제거 |
| HP·MP 홈 | 교체 | `a1ae3232` | 라벨 칸·MP 줄 잘라 한 줄 홈(수정) |
| HP·MP 채움 | 교체 | `023486dc` / `9ab34a66` | 원색 |
| HP 숫자 | **미교체** | — | 원본 W13 숫자 그림에 `1`·`/`가 없어 글자 유지(계획의 대안) |
| 콤보·성수·표식·화살·에너지 줄 | 교체 | 칸 `ccce979b`+`5fe9f84b`, 게이지 `0b135fb8` | 글자 삭제, 수치는 툴팁. 10칸 초과·에너지는 보라 게이지 |
| 스킬 칸·쿨타임·잠김·궁극기 발광 | 교체 | `412441b0` / `8a35f245` / `cbe5fd42` / `b8e6de65` | 발광은 노랑→파랑(수정). 빈 칸 = 자물쇠, 궁극기 게이지 가득 = 발광 |
| 장신구 칸 | 교체 | `412441b0` + 상태 3종 | 4상태(밝기로 만든 3상태는 수정본) |
| 재화 칸 | 교체 | `9d138ac0` | 좌우 Sliced |
| 재화 아이콘 | 유지 | — | 이미 원본 아이콘 |
| 층 제목 띠 | 교체 | B1 | 흰 글자, 진행 바가 있으면 왼쪽 정렬 |
| 스테이지 진행 | 교체(신규) | `8f7470ef` / `5b95d41b` / 보스 `5c338d9d`·`075894f2` | 청록→파랑(수정). `스테이지 n/10` 글자는 제목에서 떼고 툴팁 |
| 왼쪽 세로 메뉴 | 교체 | B1 판 + 구분선 `7e825fc6` + 탭 4상태 `7415237e`·`589a8dfe`·`cff91560` | 흰 글자. 기존 비활성(입력 차단) 유지 |
| 중단 버튼 | 교체 | `150867da`·`0271dd76`·`19abbc66`·`5ddca1cb` | 보라→회색(수정), 4상태, 68×74 |
| 오른쪽 위 아이콘 2개 | **불가** | — | MSW 시스템 버튼(게임 UI가 아님), 교체 수단 없음 |
| 버프 아이콘 칸 | 교체 | `5d62073c` / 선택 `726e0195` | 툴팁이 열린 쪽은 선택 칸 |
| 버프 수량 숫자 | 교체 | ItemNo 0~9 (`19a704ea` 외 9개) | 오른쪽 정렬 2자리 |
| 몬스터 이름표 | 교체 | `1f553f1f` | 원색 |
| 몬스터 머리 위 HP | 교체 | `c0dfd71c` / `edfcc14d` | 2배 118×18, 대기 몬스터 복제본도 같은 그림 |
| 보스 HP 틀 | 교체 | B1 + 홈 | |
| 보스 HP 채움 | 교체 | `023486dc` | 폭 872 기준 |
| 보스 초상 | 교체(신규) | 틀 `a56ead78`(차콜 수정) + 얼굴 5종 | 머쉬맘·주니어 발록·피아누스·그리프·마뇽. 그림 없는 필드 보스는 숨김 |
| 보스 이름 | 글자 | — | 1순위가 글자 |
| 보스 남은 시간 | 교체 | 검정 띠 `1f553f1f` | |
| 보스 보호막 | 교체 | `6a8c4997` | HP 채움과 같은 자리에 덮음 |
| 약점 점·오라·그로기 | **부분** | 오라 `aa730686`(W7), 약점 점 = 대안 `layer_bossIcon_On`(속성색 틴트) | W7은 보스 얼굴 그림이라 속성 점으로 쓰기 부적합. 그로기는 글자 유지 |
| 보스 기술 예고 띠 | 교체 | B1 + 바탕 `ccce979b` + 채움 `0b7c8822` | |
| 기술 예고 `!` | 교체 | `e5ec6079` | 토스트 왼쪽 위 ! 잘라냄(수정) |
| 저지 게이지 | 교체 | `0631780c` | Filled, 띠 아래 153×24 |
| 보스 등장 경고 | 교체(신규) | WARNING 6프레임 `2e31c819` 외 5 | 보스가 맨 앞에 처음 나올 때 0.1초 × 12 = 1.2초 |
| 방어 버튼 | 교체 | `5d62073c` + 상태 3종 + 발광 `3ac3dfb6`(파랑 수정) + 쿨타임 덮개 | 비활성 = 그림 + 입력 차단 |
| 심볼 획득 배너 | 교체 | `7d5e8265`(점 지움 수정) + 아이콘 칸 `412441b0` | 옛 금색 띠 숨김 |
| 상태 줄·발동 문구 | 교체 | `0b7c8822` | 글자 있을 때만 바탕 표시, 발동 문구는 함께 사라짐 |
| 장신구 설명 | 교체 | `82f92906` | 모서리 4조각 → 9-slice(수정) |
| 메소 떨어짐 | 유지 | — | 이미 원본 애니 |
| 데미지 숫자 / 콤보 숫자 | 범위 밖 | — | 데미지 스킨 그대로, 킬 콤보 표시 없음 |

### 바뀐 파일

- `ui/BattleHUD.ui`, `ui/MainPanel.ui`, `ui/GoddessStatusUI.ui` (UIBuilder, 작업 스크립트 `.builder-work/battle_hud_orig.cjs`)
- `RootDesk/MyDesk/Tower/BattleHUDLogic.mlua` — 제목/진행 바 분리, 자원 칸·게이지, 잠김·궁극기 발광, 덮개 폭, 보스 초상·경고 애니, 게이지 폭 상수, 툴팁 2종, 방어 버튼 비활성 처리
- `RootDesk/MyDesk/Tower/MainPanelLogic.mlua` — 중단·세로 탭 원본 스킨(`SetSkin`)
- `RootDesk/MyDesk/Tower/GoddessStatusUILogic.mlua` — 아이콘 칸 선택 상태, 숫자 그림
- 다른 세션 파일(TowerRunManager·WorkshopUI·RunConfig·LobbyUI)은 건드리지 않았다(제목 분리는 HUD에서 처리).

### 남은 것

1. Maker refresh → 빌드 로그 → 일반 층·보스전(`DebugStartFloor`) 실측, 구성원 3명 카드 확대 확인, 스크린샷 `output/verification/hud_orig_*.jpg`.
2. HP 숫자 원본화는 원본 숫자 세트에 `1`·`/`가 있는 다른 숫자 그림을 찾으면 가능.
3. 그로기 표시용 원본 그림 선정, 약점 점 1순위(W7) 재검토.
4. 중단 버튼 68×74는 모바일 권장 터치 88보다 작다(원본 2배 크기 유지).

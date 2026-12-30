> 최신 기준: 2026-12-10 · 상태: 현재 유효 — 원본 메이플 리소스 공통 UI 키트·UI 소리 기준(소리 표 RUID = `UISoundLogic.SoundDefs()` 값, 2026-12-10 황금 진열 소리 추가). 스킬 뽑기·캐릭터 뽑기·정비소 화면 언급은 폐지된 화면

# 공통 UI 키트 가이드 (원본 메이플 리소스)

> 작성 2026-11-27 · 단계 1·2 결과물. 새 화면을 만들거나 기존 화면을 교체할 때 **이 문서 + `output/ui/kit/manifest.json` + `ui_kit.cjs`** 만 보면 되도록 정리했다.
> 우선순위: CLAUDE.md 사용자 확정 규칙 > 이 문서 > [UI-Design-System.md](../UI-Design-System.md)(색 의미·버튼 4상태 원칙은 그대로 이어받음).

## 0. 폴더 구조

| 위치 | 내용 | 범위 |
|---|---|---|
| `output/ui/kit/manifest.json` | 부품 키 → RUID·원본 경로·수정 여부·크기·9-slice·상태 그림·팔레트·규칙·창 골격·이펙트 | 키트 전체의 기준표 |
| `output/ui/kit/common/frame/` | 창 틀·판(window_light, window_titled, panel_dark, panel_inner, toast) | common |
| `output/ui/kit/common/control/` | 탭·닫기·칸·목록 줄·스크롤·체크·토글·입력·구분선·재화 칩·게이지 | common |
| `output/ui/kit/common/mark/` | 등급 테두리·알림 점·자물쇠·NEW·쿨타임 덮개·선택 테두리 | common |
| `output/ui/kit/common/button/` | 승인 공용 버튼 36장(초록·파랑·회색 × 3길이 × 4상태, `common_buttons`와 같은 파일·같은 RUID) | common |
| `output/ui/kit/common/fx/<키>/NN.png` | UI 이펙트 프레임 | common |
| `output/ui/kit/screen/<화면>/` | 한 화면에서만 쓰는 그림(3단계에서 화면별로 추가) | screen |
| `output/ui/battle_hud_orig/` | 전투 HUD 전용 원본 그림(다른 에이전트 작업). 게이지·홈·재화판 4종은 키트 공용으로 승격 | screen(BattleHUD) |
| `/Volumes/P7/MapleStoryWorld/수정한리소스/ui_kit_common/<분류>/` | 위 common 과 같은 파일(SSD 보관본). 원본 경로 대응은 `수정한리소스/README.txt` 2026-11-27 항목 | common |
| `output/preview/ui_kit/kit_sheet.png` | 모든 부품·상태·팔레트·이펙트 대조표(원본 / MSW 등록본 나란히) | 미리보기 |
| `.claude/skills/msw-ui-system/scripts/ui_kit.cjs` | UIBuilder 를 감싼 키트 도우미 | 도구 |

옛 위치(파일은 지우지 않음, manifest `legacy` 에 '이전됨' 표시):
- `output/ui/growth_neutral/` → 키트 키로 대체(panel_* → window_light/panel_inner, tab_* → tab_*, card_*/slot_* → slot_*/row_*, close_* → close_*, outline_selected → select_ring).
- `output/ui/common_buttons/`, `수정한리소스/common_buttons/` → `kit/common/button/` 로 복사, RUID 동일.

미리보기: ![키트 대조표](../../output/preview/ui_kit/kit_sheet.png)

## 1. 팔레트 (모든 부품을 이 색으로 맞춘다)

| 키 | 색 | 쓰임 |
|---|---|---|
| charcoal | `#2E353D`(알파 0.9) | 창 외곽·머리띠·어두운 판 (원본 신형 창 차콜 그대로) |
| charcoal_line / charcoal_hi | `#242C34` / `#475460` | 차콜 판 바깥선 / 안쪽 밝은 윤곽, 비선택 탭(#6C7785 계열) |
| body / inner / slot | `#EEEEEE` / `#DCDFE0` / `#C4C4C4` | 밝은 본문 / 정보 묶음 판 / 칸 면 |
| line | `#C9CED4` | 밝은 면 구분선 |
| blue / blue_soft | `#3A9CDD` / `#A5D4F4` | 탭 선택·선택 테두리·탐색 / 선택된 줄·칸의 옅은 면 |
| green_action / green_text | `#99B80E` / `#347F24` | 성장 실행 버튼 / 유리한 수치 |
| red / red_dot | `#D94545` / `#E4293F` | 부족·오류·불리한 수치 / 알림 점 |
| gray | `#878787` | 취소·보조 버튼 |
| text_1 / text_2 / text_3 | `#242B36` / `#5C6675` / `#A7AEB6` | 밝은 면 기본 / 보조 / 비활성 글자 |
| text_on_dark | `#FFFFFF` | 차콜·파랑·초록 위 글자 |

**보정 규칙**: 원본 그림의 색이 팔레트와 다르면 **색상(Hue)만** 바꾼다(밝기·음영·알파·형태 유지). 이번 키트에서 청록(#33BBCC 부근)→파랑 `#3A9CDD`, 노랑 발광→파랑, 청록 닫기→차콜로 보정했다.

**의미 색 예외(보정하지 않음)**

| 예외 | 색 | 이유 |
|---|---|---|
| 등급 테두리 rare / epic / unique / legendary | `#74AFFF` / `#D189FF` / `#FFCC00` / `#00FF00` | 등급 의미색 |
| 공용 파랑 버튼 B04 | `#37A6C4`(청록 기운) | 사용자 승인본. 특수 기능 버튼에만 쓰므로 그대로 둔다 |
| HP / MP 게이지 | 분홍빨강 / 청록 | 체력·마나 의미색 |
| fx_success 금빛, fx_levelup 원본, 등급 공개 연출 | 원본 | 성공·레벨업·등급 의미 |
| 직업·스킬·아이템 아이콘, 일러스트 | 원본 | 콘텐츠 그림 |
| star_full 노랑 별 (3-E) | `#FFD800` | 별 단계(스타포스) 의미색 |
| 계정 꾸미기 테두리 색 (4.5 확인) | 금 `#E3C276` · 파랑 · 보라 · 은 · 초록 · 분홍 · 주황 · 빨강 · 프리즘 | 계정 프레임 아이템 색(콘텐츠). `AccountUILogic.SquareFrame` 이 칠한다 |
| 펫 등급 막대 (4.5 확인) | `PetUILogic.GradeColor` | 펫 등급 의미색. `.ui` 의 회색 `#808080` 은 자리표시 |
| 슬롯 강화 부위 실루엣 (4.5 확인) | `#404A57` | UI-Design-System 실루엣 규칙. `SlotUILogic.SlotSilhouetteColor` |
| 지역·보스 파노라마 대체 하늘색 (4.5 확인) | `#5475B8` | 캡처 그림이 없을 때만 쓰는 바탕(로직이 칠함) |

> 팔레트에 아직 없는 색(4.5 점검에서 발견, 사용자 결정 대기): 어두운 판·툴팁 위 유리/불리 수치(현재 `GoddessStatusUILogic` 이 `#A6E885` / `#FF9196` 사용), 보스 그로기 노랑(`#FFE14D`). 새 화면은 쓰지 말고, 필요하면 팔레트에 `good_on_dark` / `bad_on_dark` 를 먼저 정한 뒤 쓴다.

## 2. 부품 목록

배율: 원본 픽셀을 nearest **2배**(체크·토글·닫기 3배, 게이지 채움 1배), 필터 Point, 피벗 (0.5, 0.5). 9-slice 값은 업로드 그림 기준(px)이며 MSW 저장소에 등록해 두었다. 모든 렌더러 Color 흰색·PreserveSprite None.

### 2-1. 창 틀·판

| 키 | 원본 | 수정 | 크기 | 9-slice L/B/R/T | 쓰임 |
|---|---|---|---|---|---|
| window_titled | `UIWindow8.img/Title/backgrnd` | 영문 제목 지움, 머리띠 100→32px·아래 띠 축소 | 96×148 | 36/52/36/80 | 팝업·전체 페이지(머리띠 64 + 밝은 본문) |
| window_light | `UIEquip.img/Equip/Symbol/backgrnd` | 가운데만 잘라 줄임 | 80×80 | 28/28/28/28 | 확인창·카드·제목 없는 창 |
| panel_dark | `StatusBar3.img/mainBar/submenu/backgrnd/0+2` | 두 장 이어 붙임 | 80×92 | 16/28/16/16 | HUD 판·어두운 정보 판 |
| panel_inner | `UISettings.img/settings/searchResultBox/Top+1px+bottom` | 세 조각 이어 붙임 | 64×48 | 12/12/12/12 | 본문 안 정보 묶음 |
| toast | `UIMapleHome.img/mapleHomeToast/backgrnd` | `!` 아이콘·점 지움 | 48×48 | 12/12/12/12 | 토스트 |
| tooltip_frame / tooltip_line | `UIToolTip.img/Item/Equip/frame/common` | 기존 업로드 재사용 | 648×120 / 648×6 | 16/24/16/60 · 32/0/32/0 | 툴팁 |
| (dim) | — | 흰 사각 + 검정 0.55 | — | — | 팝업 뒤 어둡게(원본 그림 불필요) |
| fill_white (2026-11-30) | — (도구 그림) | 8×8 흰 사각 | 8×8 Simple | — | 화면 폭 단색 띠(탭 줄 차콜 띠 등). 기본 그림 `2860136c` 는 모서리가 둥글게 번져 늘이면 뒤 판이 비친다. RUID `6279aa94…` |

### 2-2. 컨트롤 (상태 그림 = SpriteSwap)

| 그룹 | 상태 키 | 원본 | 수정 | 크기 / 9-slice |
|---|---|---|---|---|
| tab | normal, hover, pressed, disabled, selected | `UINpcShop.img/Shop/tab_npc/normal·selected` | 선택 청록→파랑, 호버·눌림·비활성 새로 만듦 | 48×44 / 12,16,12,8 |
| tab_join (2026-11-30) | — | 위 `tab_npc/selected` | 파랑 보정 선택 탭 맨 아래 줄 색 `#237BB7` 단색 띠 | 16×8 Simple, 표시 높이 4 · RUID `f1e07e7c…` |
| close | normal, hover, pressed, disabled | `UIWindow4.img/invadeSetting/btClose/4상태` | 청록 몸체→차콜, 22×22 맞춤 | 66×66 Simple(터치 88 확장) |
| arrow_left, arrow_right (3-D 추가) | normal, hover, pressed, disabled | `UIBoss.img/Main/Recruit_wnd/button_Prev·button_Next/4상태` | 색 보정 없음(원본 차콜이 팔레트와 같은 계열), nearest 3배 | 78×48 Simple(터치 96×88 확장) |
| slot | normal, hover, pressed, disabled, selected | `UIEquip.img/Equip/EquipTab/Slots/1` | 상태 새로 만듦, 선택=옅은 파랑+파랑 테두리 | 84×84 / 12 |
| row | normal, hover, pressed, disabled, selected | `UIParty.img/mainUI/partyWnd/entity/back/normal·selected` | 선택 청록→옅은 파랑, 나머지 새로 만듦 | 64×78 / 8 |
| scroll_thumb, scroll_track | normal, hover, pressed (+disabled=알파 0.4) | `UIInventory.img/Bag/New/Bag_wnd/scroll_slot/enabled/thumb0~2, base` | 원본 그대로(홈만 줄임) | 18×52, 18×80 / 0,8,0,8 |
| check | off, on (+disabled=알파 0.45) | `Basic.img/CheckBox49/0·1` | 체크 청록→파랑 | 36×36 |
| toggle | off, on (+disabled=알파 0.45) | `Basic.img/CheckBox52/0·1` | 켬 청록→파랑 | 75×39 |
| input | — | `UISettings…/layer_editbg_burstShotCount` | 줄임 | 48×48 / 8 |
| divider | — | `UISettings.img/settings/divider` | 줄임 | 120×4 / 4,0,4,0 |
| chip(재화) | — | `UISettings.img/settings/layer_searchBg` | 줄임 | 64×48 / 24,0,24,0 |
| gauge_track / gauge_fill_green / gauge_fill_blue | — | `UICashShop.img/mvpView/gradeWnd/gaugeBar_next·now/gauge` | 회색 바탕(기존), 파랑은 청록→파랑 | 1배, 6,0,6,0 |
| gauge_groove / gauge_fill_hp / gauge_fill_mp / currency_plate | — | `StatusBar3.img/mainBar/status…`, `main/namePlate` | 전투 HUD 작업분 승격(1배) | battle manifest |
| button | normal, hover, pressed, disabled × green/blue/gray × short/medium/long | 승인 공용 버튼 | 그대로 | 160/280/426×80 / 16,12,16,12 |

### 2-3. 표식

| 키 | 원본 | 크기 | 쓰임 |
|---|---|---|---|
| grade_rare/epic/unique/legendary | `IdleStoryUI.img/fusion/potentialBorder/*` | 40×40 / 16(Sliced) | 칸 위 등급 테두리 |
| gradethick_rare/epic/unique/legendary (2026-12-01) | 위 grade_* 를 nearest 2배 더 키움 | 80×80 / 32(Sliced) | 장비 칸 등급 테두리(선 4px, 칸 크기 그대로·UIScale 없이) |
| gradebg_rare/epic/unique/legendary (2026-12-01) | `UIEquip.img/Equip/EquipTab/Slots/1`(키트 slot_normal)에 등급색 `#3A9CDD/#9A5CD0/#E0AA1E/#6CC04A` 42% 곱 | 84×84 / 12(Sliced) | 장비 칸 연한 등급 배경(칸 그림 위·테두리 아래). 일반 등급은 끔 |
| reddot | `UIWindowEvent5.img/2606eterion/layer_redDot` | 40×40(표시 24) | 정적 알림 점 |
| lock / lock_small | `IdleStoryUI.img/map/buttons/lock`, `character/skillIcon/locked` | 72×72 / 40×46 | 잠긴 메뉴·층 / 잠긴 칸 |
| new | `UIEventList.img/UIList/flags/new` | 58×32 | 새 항목 |
| cooldown_cover | `IdleStoryUI.img/character/skillIcon/cover` | 72×72 / 12 | 쿨타임·사용 불가 덮개 |
| select_ring | `StatusBar3.img/mainBar/quickSlot/selected/0`(노랑→파랑) | 80×80 / 16 | 칸 선택 테두리(얹기) |
| star_full / star_empty (3-E 추가) | `Enchant.img/starForce/summaryStar/normal·empty` | 44×40(nearest 4배) | 별 단계 표시(채운 별 / 빈 별, 다음에 채울 칸 = 채운 별 + 알파 0.45) |

## 3. 공통 규칙

| 항목 | 규칙 |
|---|---|
| 여백 단위 | 8px. 창 안쪽 24, 묶음 사이 16, 컨트롤 사이 12, 머리띠 64, 목록 줄 64, 칸 88/112/132 |
| 제목 글자 | Maple 30 흰색(차콜 머리띠 위), 외곽선 없음, 왼쪽 정렬 여백 24 |
| 본문 글자 | Default 24 `#242B36` / 보조 20 `#5C6675` / 유리 `#347F24` / 불리 `#D94545` |
| 탭 글자 | Maple, 크기 = 탭 높이 × 0.4 안팎(20~30, 기본 24 · 숫자만 있는 단계 탭은 40까지), 선택 흰색 · 기본 `#D5DAE0` · 비활성 `#8C949C` |
| 버튼 글자 | `common_buttons/IMPLEMENTATION.md` 구조(Labels/Glow/Front, 외곽선·그림자, 호버 발광, 눌림 Y−2, 비활성 알파 0.35 + 입력 차단). 글자는 **Labels/Front**(버튼 자체 글자는 꺼진 원본이며 로직이 쓰는 곳). 크기 = 버튼 높이 × 0.4(높이 80 → 32, 최대 36). 4.5 점검 실측: 83개 중 대부분이 이 비율 |
| 글꼴 | `Default`(본문·숫자) 또는 `Maple`(제목·탭·버튼)만 쓴다. `Dotum` 등 다른 이름은 쓰지 않는다(4.5 에서 전투 HUD 10곳 고침) |
| 글자 크기 하한 | 본문 20 이상 권장. 18 미만은 전투 HUD 숫자·칸 안 작은 수량처럼 공간이 없는 곳만 |
| 상태 전환 | 글자 버튼: 공용 버튼 구조(UIButtonLogic 이 RUID로 자동 인식). 그 밖의 클릭 부품: ButtonComponent Transition=SpriteSwap(2) + ImageRUIDs(Highlighted/Pressed/Disabled), Selectable=false — UIButtonLogic 이 키트 역할(kit_tab·row·slot·close·check·toggle, §9)로 자동 인식해 팔레트 글자색을 쓴다. 영구 선택은 기본 그림을 selected 로 교체(UIButtonLogic.SetSelected). 비활성은 ButtonComponent.Enable=false + CanvasGroup.Interactable=false(UIButtonLogic.SetDisabled 가 둘 다 처리) |
| 색 의미 | 파랑=탭·선택·탐색 / 초록=성장 실행·유리 / 빨강=부족·오류·알림 / 회색=보조·취소 / 차콜+밝은 회색=모든 창 골격 |
| 글자 최소화 | 칸 종류·안내 문장은 화면에 쓰지 않는다. 구분은 아이콘·테두리·색, 설명은 툴팁(`kit.tooltip`) |
| 섞지 않기 | 한 판 안에서 2배 키트 부품과 1배 전투 HUD 그림, 구 `growth_neutral` 그림을 섞지 않는다 |
| 탭 붙이기 (2026-11-30) | 탭 줄은 본문 판에 붙인다: **탭 아래 변 = tab_join 띠(높이 4) = 판 위 변**, 틈 0. 선택 탭(파랑)은 같은 파랑 띠로 본문까지 이어지고, 선택 안 된 탭은 차콜(tab_normal)로 한 단계 어둡다. 판 안 하위 탭은 판 안쪽 위 왼쪽(테두리 12 안)에 붙이고 판 안쪽 폭만큼 띠를 깐다. 원본 조사: 글자 없는 붙는 탭은 `UINpcShop tab_npc`(키트 tab) 뿐이고 `UIWindow8 Title/tab_categoryTab`·`UIBoss tab_mainTab`·`UIGuildCastle tab_mainTab`·`UIMapleTalk tab_main` 은 같은 모양에 글자가 박혀 있어, `Basic.img/Tab·Tab4` 는 옛 사선 3조각 탭이라 쓰지 않는다. 미리보기 `output/preview/tab_attached/orig_vs_msw.png` |
| 본문 여백 (2026-11-30) | fullpage 창(window_titled 1920×988) 안 판은 흰 본문(화면 x ±937, 탭 줄 아래 ~ 화면 y −412) 안: 좌우 24·아래 12 이상. Root 좌표로 x ±913, y ≥ −446. 탭 줄 차콜 띠는 fill_white(단색 사각)로 칠한다 |
| 등급 표시 (2026-11-30) | 칸 안에 등급 글자("레어"·"에픽")를 쓰지 않는다. 칸 자식 `Grade` = 키트 grade_* 테두리(칸과 같은 크기, Sliced, 칸 배경 바로 위·아이콘 아래)로 구분하고 등급 이름은 칸 밖 상세 줄·툴팁에만 |
| 금지 영역 | 화면 오른쪽 위 x≥740, y≥410(PC 기본 메뉴)에 클릭 UI 금지. 닫기 X 는 그 왼쪽 |
| 장비 칸 (2026-12-01) | 칸(키트 slot) 자식 순서 `GBg`(gradebg_*) → `Grade`(gradethick_*) → `Mask/Atlas`(장비 아이콘, EquipItemTable.IconRUID) → `TierBadge`(칸 왼쪽 위 단계 숫자 표식, 원본 ItemIcon/grade 배지 3배 업로드, 높이 28/42). 단계 1~5 일반(배경·테두리 끔) / 6~10 레어 / 11~15 에픽 / 16~20 유니크 / 21~22 레전더리(2026-12-01 변경). 그리기는 `EquipUILogic.SetCell(칸, 장비)`. 빌드 도우미 `.builder-work/equip_gacha/equip_cell.cjs` |
| 늘이기 주의 (2026-12-01) | 처음 꺼져 있는 패널·창 안에서 늘이기(stretch, 크기 0) 자식은 크기 0으로 잡혀 안 보이거나 글자가 세로로 찍힐 수 있다(장비 뽑기·합성 실측). 그런 곳의 칸 자식·공용 버튼 Labels/Glow/Front·창 Frame 은 고정 크기(middle-center + 부모 크기)로 둔다. 런타임에 켠 칸에서는 UIScale 2 도 적용되지 않아 등급 테두리는 칸 크기 그대로 쓴다 |

### 창 종류별 골격

| 종류 | 바탕 | 기본 크기 | 앵커 | 닫기 X | 어둡게 | 구성 |
|---|---|---|---|---|---|---|
| fullpage | window_titled | 1920×988 | 위 가운데 | 없음(하단 탭 이동) | 없음 | 머리띠(제목) + 탭 줄 + 본문 |
| popup | window_titled | 880×640 | 가운데 | 있음 | 0.55 | 머리띠(제목·X) + 본문 + 아래 버튼 줄 |
| confirm | window_light | 640×360 | 가운데 | 없음 | 0.55 | 한두 줄 + 회색 취소 / 초록 확인 |
| toast | toast | 640×88 | 위 가운데 | 없음 | 없음 | 흰 글자 한 줄, 2초 뒤 사라짐 |
| tooltip | tooltip_frame | 420×160 | 자유 | 없음 | 없음 | 제목 + 구분선 + 설명 |
| hud_plate | panel_dark | 320×92 | 자유 | 없음 | 없음 | 정보 판·제목 띠 |

## 4. UI 이펙트

원본 UI 연출(`Enchant.img`, `IdleStoryUI.img`, `HexaMatrixUI.img`, `StatusBar3.img`)에서 골랐다. 프레임은 원본 XML 기준점(origin)으로 정렬해 같은 캔버스에 맞췄고(피벗 가운데), 간격은 원본 delay 를 프레임 수로 나눠 다시 잡았다. MSW 자원 검색에서 같은 원본 애니메이션을 찾지 못해 **프레임별 스프라이트로 업로드**했다(업로드 도구가 animationclip 을 받지 않음, 기존 상자 연출과 같은 방식).

| 키 | 원본 | 프레임 / 간격 | 루프 | 권장 크기 | 쓰는 곳 |
|---|---|---|---|---|---|
| fx_execute | `Enchant.img/effect/common/itemUse`(청록→파랑) | 4 / 150ms | 1회 | 96×96 | 성장 실행 버튼을 누른 순간, 대상 칸 위 |
| fx_success | `Enchant.img/effect/starForce/0/success/itemIcon/front` | 4 / 180ms | 1회 | 172×168 | 강화·합성·돌파 성공 |
| fx_fail | `…/starForce/0/fail/itemIcon/front` | 3 / 240ms | 1회 | 200×208 | 강화 실패 |
| fx_get | `Enchant.img/effect/common/itemIncome` | 4 / 165ms | 1회 | 88×88 | 보상 수령·아이템 획득·결과 칸 공개 |
| fx_reveal_epic / unique / legendary | `Enchant.img/fullScreen_potential/choiceBox/eff/rankUp/*`(back+front 합성) | 2~3 / 220~330ms | 1회 | 180×216 | 뽑기·등급 상승 결과 카드 공개(등급색 예외) |
| fx_notify | `StatusBar3.img/mainBar/menu/Notify` | 3 / 240ms | 루프 | 38×44 | 수령 가능·새 항목 알림(메뉴·탭 오른쪽 위) |
| fx_select_loop | `IdleStoryUI.img/character/skillHighlight`(청록→파랑) | 1장 + 알파 맥동 720ms | 루프 | 칸 +28px | 선택 칸·장착 가능 칸·다음에 누를 칸 |
| fx_levelup | `IdleStoryUI.img/battle/world/levelUp`(LEVEL UP 원본 글자) | 5 / 300ms | 1회 | 212×244 | 레벨업·차수 돌파·새 스킬 획득 |
| fx_burst | `HexaMatrixUI.img/hexaSkillPopUp/enforcementAlert/enforcementEffect`(청록→파랑) | 4 / 150ms | 1회 | 324×308 | 중요 결과 팝업이 열릴 때 가운데 |
| fx_boss_warning | `UIWindow4.img/bossWarning/warning/0~5`(전투 HUD 작업분) | 6 / 200ms | 1회 | 544×224 | 보스 첫 등장(전투 화면 전용) |

### 이펙트를 꼭 넣어야 하는 상호작용 지점

| 지점 | 이펙트 | 대상 화면(3단계) |
|---|---|---|
| 성장 실행 버튼 누름(강화·합성·은총·각인·심볼 강화) | fx_execute → 결과에 따라 fx_success / fx_fail | GrowthUI, GraceUI, EngraveUI, SymbolUI, SkillUI, MagicBookUI, PetUI, RelicUI |
| 몬스터 머리 위 체력바 (2026-12-12) | `BattleHUD/MonsterHP`(테두리 Frame 위에 빨간 채움 HpFill `023486dc…` Filled 가로) 복제본 = 일반 몬스터마다 하나. **체력이 깎였을 때만** 보이고, 위치 = 피격 박스 꼭대기와 몬스터 그림 꼭대기(몬스터별로 잼) 중 낮은 쪽 + `QueueBarHitGap` 10px | BattleHUD |
| 카드 효과 비행 (2026-12-12) | `Tower/CardFlyLogic` + `ui/FlyFxUI`(그룹 30, 구슬 6개 × 머리 1 + 꼬리 24 — `Orb1~3` 캐릭터용, `Orb4~6` 판 안 장비 칸 1~3용(2026-12-28: 장비 카드는 같은 구슬이 캐릭터 대신 그 부위 칸으로 간다, `CardFlyLogic.FlyToUI`). 빌드 `.builder-work/fly_orb/build_FlyFxUI.cjs` → `.builder-work/book_pick/build.cjs --write`). 상점에서 카드를 살 때만(스킬·돌파 = 그 직업, 그 외 파티 전원. 카드 선택 화면에서는 나오지 않음 — 2026-12-12 사용자 확정) 카드 위치에서 하얀 빛 구슬(`00000001b5003300e88f1f67b8578a85`, 가장자리가 연하게 퍼지는 빛 그림 `output/ui/fly_orb/orb_glow.png`, 머리 126, 꼬리 112)이 2차 베지어 곡선으로 움직임 = 튀어나오기 `PopDur` 0.16초(2차 감속) → 멈칫 `HoldDur` 0.01초 → 빨려 들기 `HomeDur` 0.38초(완만한 가속, 튀어나온 방향을 잇는 곡선), 구슬마다 ±10% 흔듦. 첫 도착 약 0.55초, 모두 사라짐 약 0.7초. 머리는 빠를수록 진행 방향으로 최대 1.6배 길쭉, 닿으면 0.08초 동안 작아지며 사라짐. 꼬리 = 최근 `TrailTime` 0.13초 동안 지나온 실제 자리 24칸(빠르면 길고 멈칫하면 짧아짐), 몸에 닿은 자리부터 감춰 뒤따라 들어가며 사라짐을 겹쳐 하나의 선처럼 — 빨라질수록 길게 늘어나고 뒤로 갈수록 가늘고 옅게. 일반 카드는 도착 이펙트 없음. 돌파(상점 돌파 카드)는 구슬 1.3배·연한 금빛, 고리 ×0.85 + 몸을 타고 오르는 빛(`2ca64ceef0194b55a30e268e1d772b13`). **장비 카드는 구슬 대신 장비 아이콘이 장비 칸으로 날아간다**(`FlyFxUI/GearFly1~5`, `FloorGearHUDLogic.FlyFromCard`, 2026-12-28 — `Docs/Run-Shop-Redesign.md` "구매 연출·소리") | RunShopUI |
| 뽑기 결과 공개 | 등급별 fx_reveal_* (레어 이하는 fx_get) | GachaUI, CharGachaUI, RelicUI(유물 뽑기). TarotUI 선택 카드는 2026-12-12부터 뺌 |
| 보상 수령·획득 | fx_get | OfflineUI, ResultPopup, LevelUpUI, DealUI, MysteryUI, WorkshopUI |
| 새 항목·수령 가능 알림 | fx_notify(+정적 reddot 대체) | MainNavUI, LobbyUI, MainPanel, AccountUI, GrowthUI 탭 |
| 선택 칸·장착 가능 칸 강조 | fx_select_loop | CharacterUI, SkillUI, PetUI, EngraveUI, SymbolUI |
| 레벨업·돌파·새 스킬 | fx_levelup | LevelUpUI, CharacterUI(차수 돌파), SkillUI |
| 중요 결과 팝업 열림 | fx_burst | 강화 결과, 보스 보상(DealUI) (판 결과 화면 ResultPopup은 쓰지 않는다 — 원형 번짐 금지, 2026-12-06) |
| 일반 팝업 열림 | 이펙트 없음 — 0.2초 아래 24px에서 올라오며 알파 0→1 (크기 변화 금지, 2026-12-06) | 모든 popup |

### 공통 런타임 함수 (3-B, 2026-11-27 — 이것을 먼저 쓴다)

모든 화면이 같은 함수를 쓰도록 `RootDesk/MyDesk/Tower/MainPanelLogic.mlua`(항상 켜진 @Logic)에 모았다. 타이머 없이 `OnUpdate` 에서 프레임을 넘기므로 정리할 타이머가 없다. 프레임 RUID 는 manifest `effects` 와 같다(`UiFxDef`).

| 호출 | 하는 일 |
|---|---|
| `_MainPanelLogic:PopupOpen(box)` | 일반 팝업 열림: 0.2초 아래 24px에서 올라오며 (box 에 CanvasGroup 이 있으면) 알파 0→1. 크기 변화는 쓰지 않는다(2026-12-06). 창 루트를 켠 직후 부른다 |
| `_MainPanelLogic:UiFx(fx, "fx_get")` | kit.fx 노드를 첫 프레임부터 재생. 1회 이펙트는 끝나면 스스로 꺼진다 |
| `_MainPanelLogic:UiStopFx(fx)` | 멈추고 끈다 |
| `_MainPanelLogic:UiNotify(fx, true)` | kit.notify 노드를 알림 펄스로 등록. 화면에 보일 때(`EnabledInHierarchy`)만 프레임을 넘기므로, 점(부모)을 켜고 끄면 같이 보이고 숨는다 |
| `_MainPanelLogic:UiFlash(fx, 0.4)` | fx_select_loop 그림을 켜고 알파 1→0 (탭 선택 순간) |
| `_MainPanelLogic:UiPulse(fx, true)` | fx_select_loop 알파 1.0↔0.4 맥동 (선택·수령 가능 칸) |
| `_MainPanelLogic:UiRiseIn(e, delay, dist, dur)` | delay 초 뒤 dur 초 동안 아래 dist px 에서 제자리로 올라오며 알파 0→1 (카드·결과 칸 등장, 권장 24px·0.25초·간격 0.06~0.12초) |
| `_MainPanelLogic:PopupClose(box, onDone)` | 팝업 닫힘(2026-12-06): 0.15초 위로 16px + 알파 1→0, 시작 즉시 `CanvasGroup.Interactable=false`. 끝나면 box 를 끄고 위치·알파·입력을 되돌린 뒤 `onDone()`(없으면 nil). 닫히는 중 `PopupOpen` 이 오면 열림이 이기고 onDone 은 불리지 않는다. 기존 `root:SetEnable(false)` 자리를 이것으로 바꾼다 |
| `_MainPanelLogic:UiRiseOut(e, delay, dist, dur, disableAtEnd, onDone)` | 위로 dist px 올라가며(가속 p²) 알파 1→0, 시작 즉시 입력 막음. 끝나면 위치 제자리·알파 1·입력 가능으로 복구(disableAtEnd 면 먼저 끔) 후 `onDone()`. 구매 `(0, 28, 0.22, false, fn)` / 리롤 `(0, 12, 0.10, false, fn)` |
| `_MainPanelLogic:UiToast(e, text, hold, bad)` | 토스트: e 를 켜고 자식 `Text`(없으면 e 자신·첫 글자 자식)에 text → 아래 24px에서 0.2초 등장 → hold 초(0 이하 = 1.4) 머묾 → 위로 16px 0.25초 사라짐 후 끔. 떠 있는 중에 다시 부르면 글자만 바꾸고 머묾을 다시 셈. 입력 안 받음. 소리 = bad 면 `fail`, 아니면 `toast` |
| `_MainPanelLogic:UiPress(e)` | 그림 없는 칸·카드·아이콘 버튼 눌림: 0.06초 아래 2px → 0.08초 제자리 (공용 글자 버튼은 Pressed 그림 + 글자 Y−2 가 이미 있으므로 쓰지 않는다) |
| `_MainPanelLogic:UiNudge(e)` | 실패 흔들림: 0.24초 좌우 +6 → −4 → +2 → 0 px (메소·다이아 부족, 잠긴 기능). 소리 `fail` 은 부르는 쪽에서 |
| `_MainPanelLogic:UiCountTo(textComp, from, to, dur, prefix)` | 숫자 굴림(권장 0.3초, 감속, 정수 반올림). 글자 = prefix .. 숫자, 끝값은 반드시 to |

- 공통 규칙(2026-12-06): **스케일 변화·원형 번짐 금지**(모든 함수가 UIScale 을 건드리지 않는다). 같은 엔티티에 새 위치 연출(`PopupOpen`·`UiRiseIn`·`UiRiseOut`·`PopupClose`·`UiPress`·`UiNudge`·`UiToast`)이 오면 **새 연출이 이긴다** — 이전 기록을 지우고 저장된 제자리(base)에서 다시 시작한다(`UiTakeBase`). 알파 연출은 CanvasGroup 이 있어야 한다. 엔티티가 중간에 지워지면 기록만 지운다(`UiRiseOut`·`PopupClose` 의 onDone 은 그래도 불리므로 콜백 안에서 `isvalid` 확인).
- 모든 신규 함수는 같은 엔티티 첫 호출 때 `[VRF] fx <함수명> <엔티티 이름> scale=x,y` 로그를 남긴다.

- 적용 예: ConfirmUI(중단 확인)·OfflineUI·AccountUI 열림 = `PopupOpen`, OfflineUI 보상 안착 = `UiFx(…,"fx_get")`, 로비 오프라인 버튼·구간 상자·하단 메뉴 알림 = `UiNotify`, 하단 메뉴 선택 = `UiFlash`, MainPanel 강화 = `fx_execute` → `fx_success`/`fx_fail`.
- 3-C 적용 예(성장 묶음): 실행 버튼 누름 = 대상 칸 위 `UiFx(…,"fx_execute")`, 서버 결과 = `fx_success`/`fx_fail`(슬롯 강화·각인·은총·스킬 합성), 스킬 레벨업·고유 패시브·새 스킬 = `fx_levelup`, 큐브 구매 = `fx_get`, 선택 칸 = 칸 +28px `fx_select_loop` 노드를 `UiPulse(노드, 선택 여부)`(옛 `SetEnable` 대신), 성장 탭·각인 칸 알림 = `kit.notify` + `UiNotify`. 마법의 서 열림 = `PopupOpen(Win)`.
- 3-C 메모: 화면 폭 전체 띠(성장 탭 줄)는 둥근 panel_dark 대신 팔레트 charcoal 단색. 밝은 면 위 lock_small 은 보조 글자색(text_2) 틴트. 달성/미달성 표시 칸(각인 루트 보너스)은 달성 = 공용 초록 버튼 normal 그림 + 흰 글자, 미달성 = row_disabled + 보조 글자.
- 3-D 적용 예(캐릭터·뽑기 묶음): 뽑기 버튼 누름 = 버튼 자식 `FxExec` 에 `fx_execute`, 결과 칸 공개 = 칸 자식 `Ring`(kit.grade, 꺼짐) 그림을 등급에 맞게 바꿔 켜고 `FxReveal` 한 노드에 등급 키(`fx_reveal_epic/unique/legendary`)로 `UiFx`, 낮은 등급은 `FxGet` 에 `fx_get`. 등급 대응: 캐릭터 뽑기 2~5 → 레어~레전더리(공개 연출 3·4·5), 스킬 뽑기 3차·4차·하이퍼·5차 → 레어~레전더리(공개 4차 이상), 펫 1~5 일반·레어·에픽·유니크·레전더리(2026-12-12 한 단계씩 내린 이름) → 같은 등급(공개 에픽 이상, 일반은 테두리 없음). 캐릭터 레벨업·전직 = `fx_levelup`, 전직으로 새로 배운 스킬 칸 = 칸 자식 `FxNew` 에 `fx_levelup`, 스킬 뽑기 새 스킬 팝업 = `fx_levelup`, 레벨업 가능 캐릭터 = 목록 줄·[정보] 탭 `kit.notify` + `UiNotify`, 선택 칸(목록·편성·스킬·교환 직업·펫 칸·장착 대상 칸) = `Sel` 노드 `UiPulse`. 확률·교환 창·펫 결과 창·새 스킬 팝업·스킬 뽑기 창 열림 = `PopupOpen`.
- 3-D 메모: `UiFxDef` 에 `fx_reveal_epic/unique/legendary` 3종을 더했다(같은 캔버스라 노드 하나로 재생). 등급 공개 원본 캔버스는 그림이 오른쪽 아래로 치우쳐 있어(그림 중심 = 캔버스 중심 + (110, −120)px) 0.3배 노드는 `pos` 를 (−34, +32) 옮겨 칸 가운데에 맞춘다. `fx_levelup` 은 그림이 캔버스 위쪽에 있어 노드 중심보다 위(0.5배 기준 약 +59px)에 그려진다. 닫기 X 로 바꾼 버튼에 글자가 있던 화면(스킬 뽑기 닫기/뒤로)은 글자 컴포넌트를 끄고 X 그림 하나로 둔다(기능은 그대로).
- 3-E 적용 예(전투 중 화면 묶음): 스킬·돌파 선택 카드(TarotUI Choice/Pick, UIScale 0.72 유지) = 칸 slot 5상태 + 카드 종류별 등급 테두리 `Ring`(패시브 rare / 액티브 epic / 하이퍼 unique / 5차 legendary) + 마우스 올린 카드 `Sel` 의 `UiPulse` + 카드가 펼쳐질 때 등급 공개(레어 = `fx_get`, 그 위 = `fx_reveal_*`) + 고른 순간 루트 노드 `FxPickBurst`(`fx_burst`, 강화·돌파) / `FxPickLevel`(`fx_levelup`, 새 스킬)을 고른 카드 위치로 옮겨 재생. 직업 선택 카드 = 칸 slot 상태 그림(로직 `JobCardRUIDs`) + 선택 카드 `Sel` 맥동, 확인 버튼 = 공용 초록 long 4상태. 여신의 제안(DealUI) 열림 = `PopupOpen` + `fx_burst`, 제안 고름 = 루트 `FxGetAngel/Devil` 에 `fx_get`. 정비소(WorkshopUI) 열림 = `PopupOpen`, 진열 카드 = 줄 row(선택·판매 완료는 UIButtonLogic 선택·비활성), 장착 칸 = slot, 놓을 칸 깜빡임 `Blink` = `fx_select_loop` 그림 + `UiPulse`, 구매·바꿔 끼기·판매 = 칸 `FxGet` 에 `fx_get`, 다시 뽑기 = `fx_execute`. 물음표(MysteryUI) 열림 = `PopupOpen`, 받는다 = 루트 `FxGet` 에 `fx_get`.
- 3-E 메모: 누르면 창이 바로 닫히는 화면(스킬 선택·여신의 제안·물음표)의 확정 연출은 창 안이 아니라 화면 파일 루트 바로 아래 노드에 둔다(창이 꺼져도 이어서 보임). 카드 별은 키트 `star_full/star_empty`(새 표식), NEW 배지는 키트 `new`(116×64 = 2배). 여신의 제안은 화면 어둡게 판(ScreenDim)이 창 위에 그려지던 형제 순서를 창 아래로 바꿨다.
- `PopupOpen` 의 알파는 CanvasGroup 이 있어야 한다. 없는 창은 `addComponent(…CanvasGroupComponent…)` 로 넣는다(3-B 에서 ConfirmUI Box·OfflineUI Panel 추가).

### UI 소리 기준 (2026-12-06)

소리 도우미 = `RootDesk/MyDesk/Game/UISoundLogic.mlua`(@Logic). 화면 로직은 RUID 를 직접 쓰지 말고 키로 부른다.

| 호출 | 하는 일 |
|---|---|
| `_UISoundLogic:PlayClick()` | 버튼 클릭(기존, 모든 Bind 도우미가 부름 — 그대로 둔다) |
| `_UISoundLogic:Play(key)` | 키 소리 1회(클라이언트). 표에 없거나 RUID 가 빈 키는 무시. 로그 `[VRF] ui sfx key=…` |
| `_UISoundLogic:PlayScaled(key, volScale)` | 볼륨 배율을 곱해 재생 |
| `_UISoundLogic:PlayBest({ k1, k2, … })` | 같은 순간 여러 소리 중 우선순위가 가장 높은 하나만 재생, 고른 키를 돌려줌 (reveal_legend·gold_jackpot·gold_triple > levelup > reveal_unique > reveal_rare > gold_star5~1 > gold_buy > success > reward_get > meso_get > gacha_start > shop_levelup > buy > fail > toast > reroll > card_appear > popup_open > lock > tab > click > hover) |
| `_UISoundLogic:PlayToUser(key, userId)` | 서버에서 한 유저에게만(판 안 레벨업 등) |
| `_UISoundLogic:GetRUID(key)` / `GetVolume(key)` | 키의 RUID·볼륨(서버에서 `_SoundService:PlaySound(ruid, vol, userId)` 를 직접 쓸 때) |

- 원칙: 원본 `Sound/UI.img`·`Game.img` 소리를 **직접 올려** 쓴다(공용 MSW 소리는 들리지 않음 — 아래). 표의 '예비' 열은 옛 공용 소리 기록이며 쓰지 않는다.
- 표를 바꿀 때: 코드의 `SoundDefs()` 표를 고치거나, 인스펙터 `SoundOverride` 에 `key=ruid@vol;key2=ruid2@vol2`(볼륨 생략 가능, RUID 를 비우면 그 키는 무음).

| 키 | 상황 | 원본 이름 (길이) | RUID (코드 `SoundDefs()` 기준) | 볼륨 | 예비 (옛 MSW 대체 소리) |
|---|---|---|---|---|---|
| `click` | 버튼 클릭 | `UI.img/BtMouseClick` (0.26) | `54111b0b10464ff7a85ae8888407953a` (원본 직접 올림 2026-12-06) | 0.8 | — |
| `hover` | 마우스 올림(카드·칸) | `UI.img/BtMouseOver` (0.26) | `cd57c55fdeba443c8ca527074b622404` (원본 직접 올림 2026-12-06) | 0.4 | `4b8b139af562495d9c816fabe80c9a48` (etc 0.287) |
| `tab` | 탭 전환 | `UI.img/Tab` (0.156) | `12a909b7079f46938837e0ec7779b1aa` (원본 직접 올림 2026-12-06) | 0.6 | — |
| `popup_open` | 일반 팝업 열림 | `UI.img/MenuUp` (0.39) | `b264b36d9e9641f3853c9e1e7e93bf8b` (원본 직접 올림 2026-12-06) | 0.45 | `06e985dbc42c4511a38f8b8862623439` (etc 0.627) |
| `toast` | 토스트·알림 | `UI.img/DlgNotice` (0.962) | `470ad768413c408e9dcc71dace9e834c` (원본 직접 올림 2026-12-06) | 0.4 | `3075b90f03484d118743857c7d7a6db4` (etc 0.993) |
| `fail` | 메소·다이아 부족, 불가 | `UI.img/SkillUseFail` (0.836) | `34b783904a8f463c80296d2f274602d3` (원본 직접 올림 2026-12-06) | 0.5 | `750075f4f0684f9ca3f6b7ecb1386c82` (etc 0.862) |
| `buy` | 상점 카드 구매 | `UI.img/BuyShopItem` (1.17) | `47e29028a2624a59a52c35a8bf21a5bd` (원본 직접 올림 2026-12-06) | 0.7 | `110f1ed7081c40669be64a4e6bc52319` (item 0.470, 옛 값) |
| `reroll` | 상점 리롤 | `UI.img/RollUp` (0.702) | `73c4042091664a49bce3d8466b00d5f0` (원본 직접 올림 2026-12-06) | 0.6 | `5ffcdd8177a943638529749d26627f67` (etc 0.888) |
| `lock` | 카드 잠금·잠금 모드 | `UI.img/Lock` (0.209) | `1ccc5bf76cd24defb1d51069b4697290` (원본 직접 올림 2026-12-06) | 0.7 | `96b51917b88744599fde8ab50aaf37a3` (etc 0.601, 옛 값) |
| `unlock` | 잠금 해제 | `UI.img/Unlock` (0.235) | `7af00fdd61704d01a83ffe59bf304a12` (원본 직접 올림 2026-12-06) | 0.7 | 같음 |
| `shop_levelup` | 상점 레벨업 | `UI.img/CashShopComplete` (0.809) 느낌 | `3c5f0f906740486f85c8d29e70eb8c4e` (원본 직접 올림 2026-12-06) | 0.6 | `a0f10d19dd36446e935ff0f784a83d2b` (etc 0.862) |
| `card_appear` | 카드·결과 칸 등장(10장 동시면 첫 장만) | `UI.img/DragStart` (0.338) 대체 | `2e3683c60e604b2190465d9025195fa0` (원본 직접 올림 2026-12-06) | 0.35 | — |
| `gacha_start` | 뽑기 버튼(장신구·장비·펫·유물·큐브) | `UI.img/mysticSealWait` (1.304) | `5b3943b74b12444292d4829f4c58c952` (원본 직접 올림 2026-12-06) | 0.55 | — |
| `gacha_start_scroll` | 스킬 뽑기 시작 | `UI.img/ScrollOpen` (1.378) | `81eb42bc63dc4de096859ffe64d54f78` (원본 직접 올림 2026-12-06) | 0.55 | — |
| `reveal_rare` | 레어·에픽 공개 | `UI.img/royalStyle_common_end` (1.41) 느낌 | `5bb1adf29be6412abffc9cab3546834c` (원본 직접 올림 2026-12-06) | 0.45 | `1f7f9d1e81fd44f284f045e8f38817f7` |
| `reveal_unique` | 유니크 공개, 큐브 등급 상승 | `UI.img/wonderBerry_special_end` (1.20) | `5ffa2387a034452e8a070d2039615720` (원본 직접 올림 2026-12-06) | 0.55 | `b39a65fe47ac4fdf8a4c8a53c3994788` (etc 1.149) |
| `reveal_legend` | 레전더리 공개 | `UI.img/ArtifactGradeUp` (2.29) | `e5af6c31d3684a1bab393d850da64b38` (원본 직접 올림 2026-12-06) | 0.6 | `9a5a09ba7ecc494eacd4f6fcc91e3a01` (etc 2.194) |
| `reward_get` | 보상·아이템 획득 | `Game.img/PickUpItem` (1.118) | `b3450014c1064a48bab5c529294125d1` (원본 직접 올림 2026-12-06) | 0.5 | — |
| `meso_get` | 메소·다이아 획득 | `Game.img/PickUpItem` (동전) | `b3450014c1064a48bab5c529294125d1` (원본 직접 올림 2026-12-06) | 0.5 | `cbfed61f6291460e831b7dbfd32b2bc3` (etc 1.149) |
| `success` | 합성·강화 성공 | `UI.img/EnchantSuccess` (2.136) | `654f7ec24f43488f8df53855e23fb5e8` (원본 직접 올림 2026-12-06) | 0.55 | `2bc2c08dab17475c85cb36e02f2c7c6b` (etc 2.194) |
| `levelup` | 판 안 레벨업(서버, 유저 지정) | `Game.img/LevelUp` (5.02) | `7c7a499e660b4d52835e1af5d84ec817` (원본 직접 올림 2026-12-06) | 0.6 | `655fec4efe3643d88eac1c686e5af922` (etc 3.892) |
| `gold_star1`~`gold_star5` | 황금 진열 금테 카드 차례 등장(1~5장째, 단계별) | `UI.img/EnchantStar1~5` 원본 직접 올림(2026-12-10). 원본 1·2는 같은 파일 | 1·2 `144c6e494ee94178a3e4eaa2ff69bfa0` / 3 `6811f09449c7425aa48adece57ea9f76` / 4 `4af01c25c2da4d9d911225fbc98dd12a` / 5 `f7af66569ff847d8a05bab83f742a93f` (etc) | 0.55 | — |
| `gold_buy` | 금테 카드 구매·무료 리롤 당첨 | `UI.img/EnchantStarSuccess` 원본 직접 올림(2026-12-10) | `5d35246406a646eaa9a5ce0ed0a1691f` (etc) | 0.55 | — |
| `gold_triple` | 황금 삼연 마지막 | `UI.img/EnchantStarSuccess` | `5d35246406a646eaa9a5ce0ed0a1691f` (gold_buy 와 같음) | 0.6 | — |
| `meteor` | 특수 카드 운석 착지 | `Mob.img/9300166/Attack1` | `21447d43e2ab4c4b99539c4f83d54e74` (bomb 와 같음) | 0.5 | — |
| `execute` | 특수 카드 처형 | 펫 스킬 '사신의 낫' 타격음 | `d8cdda1f13b1440c88b32af0126e0326` | 0.5 | — |
| `pinkbean` | 특수 카드 핑크빈 공격 | `Skill.img/2321007/Hit` | `8b83542fac064814ad12e45287fdf222` | 0.5 | — |
| `time_stop` | 특수 카드 시간 정지 | `Skill.img/2311009/Use` | `fe9cae1a0dc7417092b46f189b80110b` | 0.55 | — |
| `gold_jackpot` | 황금 진열 대박(금테·메소 비 마지막) | `UI.img/ArtifactGradeUp` (원본 `ExceptionalSuccess` 는 `EnchantSuccess` 와 같은 파일이라 이 소리 유지) | `e5af6c31d3684a1bab393d850da64b38` | 0.65 | — |

- 팝업 닫힘(`UI.img/MenuDown` 0.182)은 별도 소리 없음 — 닫기 클릭음이 이미 난다.
- **공용 소리 RUID는 재생되지 않는다(사용자 귀 확인 2026-12-27).** MSW 리소스 검색으로 찾은 공용 소리는 `_SoundService:PlaySound` 로 틀어도 이 월드에서 들리지 않는다. 전투·UI 소리는 전부 **SSD 원본(`_Resources/Sound/...`) mp3 → ogg 로 바꿔 직접 올린 RUID**만 쓴다. 새 소리를 넣을 때 검색으로 찾은 RUID를 쓰지 않는다.
- 전투 소리(몬스터 피격·사망 `MonsterTable`/`BossTable` `HitSoundRUID`·`DieSoundRUID`, 스킬 `SkillActionTable` `UseSound`·`HitSound`, 펫 `PetSkillTable` `SfxUseRUID`·`SfxHitRUID`, 직업 무기 휘두르는 소리 `CharJobTable` `AttackSoundRUID`, `HeroCombat` 소리 속성)의 원본 경로 → ogg → RUID 기록은 `output/sound/combat/manifest.json`(`files` = md5별 원본·ogg·RUID, `monster_use`·`skill_use`·`pet_use`·`code_use`·`weapon_use` = 어디에 쓰는지), 원본이 없어 다른 소리로 대신한 목록은 같은 폴더 `substitutes_monster.json`·`substitutes_skill.json`. 다시 만들기: `.builder-work/combat_sound/plan.py`(몬스터·무기 대응, 원본 `Sound.xml` 의 uol 연결과 몬스터 `link` 를 따라감) · `plan_skill.py`(스킬 = `SkillOrigTable.OrigId` 의 `Skill.img/<id>/Use·Hit`) → `next.py`(올릴 `upload_audioclip "<ogg>" -json -subcategory monster|skill|etc` 줄, 한 번에 한 파일만 받음) → `rec.py 이름=RUID …` → `apply_monster.py`·`apply_skill.py`(표 반영).
- 소리는 클라이언트에서만 낸다. 서버에서는 `TowerRunManager:SfxToPlayer(ruid, vol)`(Client RPC `ClientSfx`)로 보낸다. 기본 공격 휘두르는 소리는 서버 `TowerPlayer.QueueHit` 이 직업 소리(`SwingSoundOf`)를 `PlayAttackMotion`(Client RPC)의 `castSounds` 맨 앞에 넣어 동작 시작과 함께 난다(구성원 포함, 로그 `[VRF] attack sound client`).
- 배경 음악(2026-12-27): `RootDesk/MyDesk/Game/BgmLogic.mlua`(@Logic, 클라이언트)가 로비에서는 `RunConfig.LobbyBgmRUID`, 탑에서는 `FloorTable.BgmRUID`(지금 층, 비면 아래 층 곡)를 `_SoundService:PlayBGM`으로 튼다. 크기는 `RunConfig.BgmVolume`. 곡은 각 층 원본 맵(`#SourceMap`)의 `info/bgm`을 `Sound/Bgm*.img`에서 ogg로 바꿔 직접 올린 것이고, 기록은 `output/sound/bgm/manifest.json`. 로비는 오르비스 곡 `Bgm04/UponTheSky`.
- 원본 소리 직접 올리기: mp3 는 `asset_create_account_resource_storage_item` 2단계(`fileUrl`)에서 "unexpected error"로 실패한다. **ogg 로 바꿔 올린다**(`ffmpeg -i X.mp3 -c:a vorbis -strict -2 -ac 2 X.ogg`, 이 컴퓨터 ffmpeg 에는 libvorbis 가 없어 내장 vorbis 사용). 2단계 `fileUrl` 은 쿼리 없는 경로로 된다. Maker 콘솔 `upload_audioclip` 도 ogg 만 받는다.

### 런타임 재생 패턴 (참고 — 위 공통 함수를 못 쓰는 특수한 경우만 화면 로직에 직접)

```lua
-- .ui 에는 kit.fx 로 만든 꺼진 스프라이트(Enable=false)가 있다. frames = manifest.effects[key].ruids
@ExecSpace("ClientOnly")
method void PlayFx(Entity fx, table frames, number frameMs, boolean loop)
	if not isvalid(fx) or frames == nil or #frames == 0 then return end
	local spr = fx.SpriteGUIRendererComponent
	if self._T.fxTimers == nil then self._T.fxTimers = {} end
	local old = self._T.fxTimers[fx.Id]
	if old ~= nil then _TimerService:ClearTimer(old) end
	local i = 1
	spr.ImageRUID = DataRef(frames[1])
	spr.Color = Color(1, 1, 1, 1)
	fx:SetEnable(true)
	local id = 0
	id = _TimerService:SetTimerRepeat(function()
		i = i + 1
		if i > #frames then
			if loop then i = 1 else
				_TimerService:ClearTimer(id)
				self._T.fxTimers[fx.Id] = nil
				fx:SetEnable(false)
				return
			end
		end
		spr.ImageRUID = DataRef(frames[i])
	end, frameMs / 1000)
	self._T.fxTimers[fx.Id] = id
end

-- fx_select_loop: 그림 1장, 알파만 1.0 ↔ 0.4 맥동
@ExecSpace("ClientOnly")
method void PulseFx(Entity fx, boolean on)
	if not isvalid(fx) then return end
	fx:SetEnable(on)
	if not on then return end
	local spr = fx.SpriteGUIRendererComponent
	local t = 0
	if self._T.pulse ~= nil then _TimerService:ClearTimer(self._T.pulse) end
	self._T.pulse = _TimerService:SetTimerRepeat(function()
		if not isvalid(fx) or not fx.Enable then return end
		t = t + 0.05
		local a = 0.7 + 0.3 * math.cos(t * 2 * math.pi / 0.72)
		spr.Color = Color(1, 1, 1, a)
	end, 0.05)
end
```
- 프레임 RUID 목록은 화면 로직의 `property` 문자열(쉼표 구분)로 두거나 표로 상수화한다. 화면을 닫을 때(`OnEndPlay`·창 닫힘) 타이머를 모두 `ClearTimer` 한다.
- 이펙트 노드는 결과 칸·버튼의 **자식**으로 두고 raycast 를 끈다(입력을 가로채지 않음). 연출 중에도 닫기·탭 전환은 허용한다.

## 5. ui_kit.cjs 사용법

```js
// 스킬 루트에서 실행: cd .claude/skills/msw-ui-system && node build_xxx.cjs (또는 프로젝트 루트에서 require 경로 지정)
const { UIBuilder } = require("./scripts/msw_ui_builder.cjs");
const kit = require("./scripts/ui_kit.cjs");           // output/ui/kit/manifest.json 자동 로드

const b = new UIBuilder("ShopUI");                       // 파일 이름 = 그룹 이름
const w = kit.window(b, "Root", { type: "popup", title: "상점", rect_size: [880, 640] });
//   → w.root / w.dim / w.frame / w.header / w.title / w.close / w.body

kit.tabBar(b, w.body + "/Tabs", ["장비", "소모", "기타"], { selected: 0, anchor: "top-left", pos: [0, 0] });
kit.panel(b, w.body + "/Info", "inner", { anchor: "middle-center", rect_size: [600, 200] });
kit.text(b, w.body + "/Info/Desc", "공격력 +12", "value_good", { anchor: "middle-center", rect_size: [560, 40] });
kit.slot(b, w.body + "/Item1", { size: 112, anchor: "middle-left", pos: [0, -120], grade: "unique", count: 3 });
kit.badge(b, w.body + "/Item1/Dot", "reddot", { anchor: "top-right", pos: [4, 4] });
kit.gauge(b, w.body + "/Exp", { color: "green", value: 0.6, anchor: "bottom-center", pos: [0, 120], rect_size: [400, 12] });
kit.button(b, w.body + "/Buy", "구매", "green", "medium", { anchor: "bottom-right", pos: [0, 0] });
kit.button(b, w.body + "/Cancel", "취소", "gray", "short", { anchor: "bottom-left", pos: [0, 0] });
kit.fx(b, w.body + "/Item1/FxGet", "fx_get");           // 꺼진 상태로 생성, 런타임 PlayFx 로 재생
b.write("ui/ShopUI.ui");                                 // ui_lint 자동 실행
```

| 함수 | 만드는 것 |
|---|---|
| `window(b, path, {type, title, rect_size, anchor, pos, close, dim})` | 창 골격(어둡게·틀·머리띠·제목·닫기·본문) |
| `panel(b, path, 'inner'|'dark'|'light'|'toast'|'tooltip', opts)` | 판 |
| `text(b, path, str, style, opts)` | 규칙 글자(style: title_on_dark, body_on_light, sub_on_light, chip, value_good, value_bad) |
| `button(b, path, label, 'green'|'blue'|'gray', 'short'|'medium'|'long', opts)` | 공용 글자 버튼(Labels/Glow/Front 구조, `disabled:true` 지원) |
| `closeX(b, path, opts)` | 닫기 X 4상태 + 88 터치 확장 |
| `arrow(b, path, 'left'|'right', opts)` | 좌우 넘김 화살표 4상태 + 터치 확장(3-D 추가). 글자 없음 |
| `tab / tabBar` | 탭 5상태(선택은 selected 그림) |
| `slot(b, path, {size, icon, grade, count, selected, disabled})` | 칸 5상태 + 아이콘(중앙 64%)·등급·수량 |
| `row(b, path, {label, rect_size, selected})` | 목록 줄 5상태 |
| `gauge(b, path, {color:'green'|'blue'|'hp'|'mp', value, rect_size})` | 바탕 + 채움(폭으로 표현, 피벗 왼쪽) |
| `scroll(b, path, opts)` | 세로 스크롤 목록(원본 홈·손잡이) |
| `check / toggle / input / divider / chip` | 각 부품 |
| `badge(b, path, 'reddot'|'new'|'lock'|'lock_small'|'select_ring'|'cooldown_cover'|'star_full'|'star_empty')` | 표식(별 2종 3-E 추가) |
| `grade(b, path, 'rare'|'epic'|'unique'|'legendary')` | 등급 테두리 |
| `cooldown(b, path, {radial})` | 쿨타임 덮개 |
| `tooltip(b, path, {title, line, body, rect_size})` / `toast(b, path, str)` | 툴팁 / 토스트 |
| `fx(b, path, key, {scale, rect_size, enable})` | 이펙트 노드(첫 프레임, 기본 꺼짐) |
| `notify(b, path, {anchor, pos, scale})` | 알림 펄스(fx_notify) 노드. 원본 캔버스 556×76 의 오른쪽 아래 38×44 에 그림이 있어 캔버스 그대로 두고 피벗을 그림 중심(0.9658, 0.2895)에 맞춘다 → `pos` = 알림 점 중심. scale 0.6 = 23×26. 기본 꺼짐, `UiNotify` 로 재생 |
| `kit.ruid(key)`, `kit.palette`, `kit.manifest` | RUID·색·전체 표 직접 조회 |

## 6. 새 화면 만드는 순서

처음 보는 사람이 이 절만 따라 해도 되도록 적었다(4.5 보완). 예시 이름은 `ShopUI`.

1. **창 종류 고르기** — §3 골격 표에서 하나(fullpage / popup / confirm / toast / tooltip / hud_plate). 화면 이름 = `.ui` 파일 이름 = UIGroup 이름(`ui/ShopUI.ui` ↔ `new UIBuilder("ShopUI")`). 전투 중 화면(전투 HUD 판 위)이면 1배 전투 그림(`battle_hud_orig`)만, 그 밖은 2배 키트만 쓴다(§3 '섞지 않기').
2. **부품 목록 적기** — 배치를 스케치하고 칸마다 §2 키만 적는다(창 틀, 판, 탭, 칸, 줄, 버튼 색·길이, 표식, 이펙트 키). 설명 문장은 쓰지 않고 툴팁으로 뺀다. 키트에 없는 부품만 원본(`2026_KMS_v1.2.421/_Resources`)에서 찾아 `output/ui/kit/screen/<화면>/` 에 두고 manifest `screens` 에 적는다. 두 화면 이상 쓰면 `common` 으로 옮기고 §2 표에 행을 더한다.
3. **빌드 스크립트 쓰기** — `.builder-work/<작업>/build_ShopUI.cjs` 에 §5 예시처럼 `UIBuilder` + `ui_kit.cjs` 로 만든다. 직접 JSON 편집 금지. 클릭 부품은 반드시 kit 함수(`kit.button / tab / tabBar / slot / row / closeX / arrow / check / toggle`)로 만들어야 상태 그림·글자 규칙이 같이 들어간다. 알림 펄스는 `kit.notify`(kit.fx 아님, §8 7-1), 나머지 이펙트는 `kit.fx`(꺼진 상태).
4. **쓰기 + 바인딩** — `b.write("ui/ShopUI.ui", { bind: { mlua: "RootDesk/MyDesk/<폴더>/ShopUILogic.mlua", props: { … } } })` 로 로직의 `property Entity/ButtonComponent …` 기본값에 UUID 를 넣는다(builder-protocol-ui §3.6). ui_lint 오류 0 확인. L007(88 미만 터치) 경고는 PC 전용 작은 버튼이면 허용.
5. **상태 연결(로직)** — 버튼 상태는 `UIButtonLogic` 이 그림 RUID 로 자동 등록하므로 따로 할 일 없음(§9). 화면 로직에서 부르는 것만: 영구 선택 `_UIButtonLogic:SetSelected(e, true)`, 비활성 `_UIButtonLogic:SetDisabled(e, true)`, 공용 버튼 글자는 버튼 자체 TextGUIRenderer 에 쓰면 Front·Glow 로 복사된다. 로직이 그림을 직접 바꿔야 하면 RUID 를 `property string` 으로 두고 키트 RUID(`kit.ruid(key)` 값)만 넣는다. 새 키트 상태 그림을 추가했다면 `UIButtonLogic.KitSets()` 에도 넣는다(§8-1).
6. **이펙트 연결** — §4 '꼭 넣어야 하는 지점' 표의 해당 화면 행을 모두 넣는다. 재생은 공통 함수만 쓴다: 창 열림 `_MainPanelLogic:PopupOpen(창)`(창에 CanvasGroup 필요), 1회 연출 `UiFx(노드, "fx_get")`, 알림 `UiNotify(노드, true)`, 선택 강조 `UiPulse(노드, 선택여부)`, 탭 순간 `UiFlash`. 창이 바로 닫히는 확정 연출은 창이 아니라 화면 루트 아래 노드에 둔다(3-E 메모).
7. **정적 점검** — §10 점검 도구를 돌려 옛 RUID·팔레트 밖 색·글꼴·상태 그림 빈칸이 0 인지 본다. 미리보기는 `output/preview/batch_B/_tools/export_ui.cjs <화면>` → `render_ui.py` 로 `output/preview/<작업>/` 에 만든다.
8. **Maker 확인** — Maker Refresh → 빌드 로그 → Play 로 표시·선택·비활성·이펙트를 짧게 확인(`[VRF]` 로그).
9. **기록** — manifest(새 부품·screens)·이 문서(§2 표·§4 적용 예) 기록을 갱신한다(옛 진행 기록 `Archive/Docs-20261208/UI/Orig-UI-Overhaul-Progress.md`는 보관본이라 더 쓰지 않는다). 원본을 고친 그림은 SSD `수정한리소스/` 에 같은 경로로 저장하고 README 에 적는다.

## 7. 화면별 교체 체크리스트 (3단계)

전수 조사: `ui/` 31개 화면을 UIBuilder `read/listEntities` 로 읽고 엔티티 이름·컴포넌트로 부품 종류를 집계(이름 기반 추정치 — 실제 교체 때 다시 확인).

| 화면 | 엔티티 | 창 | 내부판 | 제목띠 | 탭 | 버튼 | 닫기 | 칸 | 줄 | 스크롤 | 게이지 | 툴팁 | 배지 | 알림점 | 자물쇠 | NEW | 재화 | 구분선 | 어둡게 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AccountUI | 607 | 28 | 3 | 4 | 4 | 1 | 1 | 24 | 100 | 2 | 3 |  |  |  |  |  |  | 2 | 1 |
| BattleHUD | 230 | 6 | 4 | 1 |  | 25 |  | 9 |  |  | 24 | 1 |  |  |  |  | 12 |  |  |
| CharGachaUI | 139 | 7 | 6 | 7 |  | 5 | 3 | 5 |  |  | 11 |  |  |  |  |  |  | 1 | 1 |
| CharacterUI | 206 | 23 | 5 | 4 | 2 | 4 | 1 | 28 | 2 |  | 4 |  | 15 |  | 19 |  | 1 | 1 |  |
| ConfirmUI | 15 | 2 | 3 | 1 |  | 2 |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| DealUI | 48 | 2 | 6 | 1 |  | 3 |  |  |  |  |  |  |  |  |  |  | 2 |  | 2 |
| EngraveUI | 291 | 5 | 7 | 3 | 4 | 4 |  | 36 |  |  |  |  |  | 27 | 27 |  |  |  | 1 |
| GachaUI | 123 | 15 | 29 | 3 |  | 8 | 1 |  |  | 1 | 1 |  | 12 |  | 1 |  |  |  | 1 |
| GoddessStatusUI | 172 | 1 |  | 1 |  |  |  |  | 33 | 1 | 1 | 1 |  |  |  |  |  |  |  |
| GraceUI | 164 | 1 | 2 | 5 |  | 4 | 1 | 27 | 3 | 1 |  |  | 5 |  | 7 |  |  |  | 1 |
| GrowthUI | 126 | 4 | 2 | 4 | 5 | 9 | 1 | 14 | 7 | 1 | 1 |  | 2 |  |  |  | 2 | 6 |  |
| LevelUpUI | 15 | 1 |  | 1 |  |  |  |  |  |  |  |  |  |  | 2 |  | 2 | 2 | 1 |
| LobbyUI | 996 | 5 | 11 | 7 | 2 | 25 | 2 | 333 | 55 | 5 | 4 |  |  | 2 | 6 |  | 3 | 5 | 2 |
| MagicBookUI | 44 | 1 | 1 | 1 | 3 | 1 | 1 | 7 |  |  | 1 |  |  |  |  |  | 1 |  | 1 |
| MainNavUI | 32 |  | 4 |  | 4 |  |  |  |  |  | 1 |  |  |  |  |  |  | 3 |  |
| MainPanel | 327 | 3 | 26 | 2 | 4 | 19 | 1 |  | 26 | 1 | 22 |  |  |  | 18 |  | 7 |  |  |
| MysteryUI | 14 | 1 | 1 | 1 |  | 2 |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| OfflineUI | 32 | 2 | 1 | 1 |  | 1 | 1 |  |  |  | 2 |  |  | 1 |  |  | 1 | 1 | 1 |
| PetUI | 281 | 2 | 5 | 6 |  | 7 |  | 26 | 6 |  | 8 |  | 35 |  |  |  |  |  | 24 |
| PopupGroup | 14 | 1 | 1 |  |  | 2 |  |  |  |  |  |  |  |  |  |  |  | 1 |  |
| RelicUI | 185 | 1 | 3 | 4 |  | 3 |  | 24 |  |  |  |  |  | 25 |  |  | 2 |  | 24 |
| ResultPopup | 117 | 3 | 21 | 4 |  | 4 |  | 3 | 1 |  | 6 |  | 1 |  |  | 2 | 2 |  | 2 |
| SkillUI | 188 | 2 | 2 | 3 | 5 | 5 |  | 21 |  |  |  |  | 17 |  |  |  |  |  | 1 |
| SymbolUI | 264 | 1 | 4 | 5 |  | 2 | 1 | 20 |  |  | 60 |  | 2 |  |  |  |  |  | 1 |
| TarotUI | 176 | 1 | 1 | 5 |  | 6 |  | 6 |  |  | 3 |  | 6 |  |  | 3 | 10 |  | 1 |
| ToastGroup | 2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| TooltipUI | 43 |  | 3 | 2 |  |  |  |  |  |  |  | 4 |  |  | 1 |  |  | 3 | 1 |
| WorkshopUI | 84 | 1 | 6 | 3 |  | 3 | 1 | 12 | 3 |  |  |  |  |  |  |  | 4 |  | 1 |
| ScreenFade / DefaultGroup / SkillTestUI | — | 페이드 1장 / 빈 그룹 / 테스트 전용(제외) | | | | | | | | | | | | | | | | | |

**화면마다 확인할 항목**
- [ ] 창 골격을 §3 표의 종류로 맞췄다(창 틀 = window_titled / window_light / panel_dark 중 하나).
- [ ] 옛 그림 RUID(growth_neutral `65d8340b…` `a88cfe62…` `951c44d6…` `bea05f1e…` `ad1157dd…` `e9221d56…`, 흰 사각 `2860136c…` 로 만든 판·칸)가 남지 않았다.
- [ ] 모든 클릭 부품이 4상태(+선택) 그림을 쓰고, 비활성은 입력도 막힌다.
- [ ] 탭은 본문 위에 붙어 있고 선택 탭만 파랑이다.
- [ ] 글자색이 팔레트(text_1/2/3, 흰색, 유리 초록, 불리 빨강)에서만 나온다. 예외색은 §1 표에 있는 것뿐이다.
- [ ] 설명 문장을 툴팁으로 뺐다(글자 최소).
- [ ] §4 '꼭 넣어야 하는 지점'의 이펙트를 넣고 재생·정리(타이머 해제)를 연결했다.
- [ ] 화면 기능·배치·수치·저장 데이터를 바꾸지 않았다(테마 교체만).
- [ ] ui_lint 오류 0, Maker 실측에서 영역 넘침·흔들림이 없다.

## 8. 3단계 교체 때 주의할 점

1. **UIButtonLogic 글자색**: 3-A 에서 해결함(§9). 키트 tab·row·slot·close·check·toggle 의 상태 그림 RUID 를 UIButtonLogic 이 알아보고 팔레트 글자색을 쓴다. 새 키트 상태 그림을 추가하면 `UIButtonLogic.KitSets()` 에도 같이 넣어야 한다.
2. **배율 섞지 않기**: 키트 공용은 2배, 전투 HUD(`battle_hud_orig`)는 1배다. 같은 판 안에 섞으면 테두리 두께가 달라 보인다.
3. **window_titled 머리띠 64px 고정**: 9-slice 위 경계 80(머리띠 64 + 본문 시작 16)이라 창 높이는 최소 160 이상으로 둔다. 제목 없는 작은 창은 window_light.
4. **공용 파랑 버튼은 청록(B04)**: 승인본이라 그대로 두었다. 탭·선택의 파랑(#3A9CDD)과 나란히 놓이면 색 차이가 보이므로 파랑 버튼은 '특수 기능' 한 화면 1개 수준으로만 쓴다(색 보정 여부는 사용자 결정 사항).
5. **칸 아이콘**: 칸 그림은 그대로 두고 아이콘만 자식으로 교체. 슬롯 강화의 어두운 실루엣·스킬 아이콘 중앙 정렬 규칙(UI-Design-System §7)은 유지.
6. **이펙트 크기**: 등급 공개(180×216)·버스트(324×308)는 크므로 칸보다 크게 겹쳐 그리고 입력을 막지 않게 raycast 끔. 원본 투명 여백이 커서 rect 를 줄이면 그림이 작아진다.
7-1. **fx_notify 는 kit.fx 로 만들지 않는다**: 프레임 캔버스가 556×76(그림은 오른쪽 아래 38×44)이라 rect 를 38×44 로 줄이면 그림이 찌그러진다. 반드시 `kit.notify` 로 만든다.
7. **체크·토글·스크롤 비활성**은 별도 그림 없이 같은 그림 + 알파(0.45/0.4)로 처리한다(공용 버튼 비활성과 같은 방식).
8. **원본에 없는 부품**: 범용 4상태 글자 버튼(공용 버튼 사용), 탭 호버·눌림·비활성(밝기로 만듦), 칸·줄의 호버·눌림(밝기로 만듦), 선택 강조 루프(정지 그림 + 알파 맥동)는 새로 만든 것이다.
9. **기존 화면은 제자리 교체**: 이미 있는 `.ui` 는 kit 생성 함수로 다시 만들지 않는다(엔티티 UUID·로직 바인딩·배치가 바뀐다). `UIBuilder.read` → 해당 엔티티의 `SpriteGUIRendererComponent` 를 키트 RUID·Type(Simple 0 / Sliced 1)·Color 흰색·PreserveSprite 0 으로 `patchComponent`, 글자는 Font·FontColor 만 팔레트로 패치, 옛 본문 겹판(`ThemeBody` 등)은 지운다. 새로 넣는 것(이펙트 노드 등)만 kit 함수로 만든다. 예시 스크립트: `output/preview/batch_A/_tools/build_batchA.cjs`(reskin·dim·txt·swapGroup 도우미), 합성 미리보기: 같은 폴더 `export_ui.cjs` + `render_ui.py`.

## 9. UIButtonLogic 키트 역할 (3-A, 2026-11-27)

`RootDesk/MyDesk/UIButtonLogic.mlua` 는 시작할 때 `/ui` 전체를 훑어 버튼을 등록한다. 키트 부품은 **현재 그림 RUID(어느 상태 그림이든)** 로 역할을 알아본다(`KitSets` / `KitRole` / `KitSkin`).

| 역할 | 알아보는 그림 | 글자색 (기본 / 호버 / 선택 / 비활성) | 동작 |
|---|---|---|---|
| kit_tab | tab_* 5장 | `#D5DAE0` / 흰색 / 흰색 / `#8C949C` | SpriteSwap. `SetSelected` → selected 그림, `SetDisabled` → disabled 그림 + 입력 차단 |
| kit_row | row_* 5장 | `#242B36` 고정 / 비활성 `#A7AEB6` | 같음 |
| kit_slot | slot_* 5장 | `#242B36` 고정 / 비활성 `#A7AEB6` | 같음 |
| kit_close | close_* 4장 | (글자 없음) | 같음(선택 없음) |
| kit_arrow_left / kit_arrow_right | arrow_*_* 4장씩 (3-D) | (글자 없음) | 같음(선택 없음) |
| kit_check / kit_toggle | check_off·on / toggle_off·on | (글자 없음) | Transition None 그대로 등록. `SetSelected(e, true/false)` = 켬/끔 그림 교체, `SetDisabled` = 같은 그림 알파 0.45 + ButtonComponent.Enable·CanvasGroup.Interactable 끔 |

- 선택 그림으로 저장된 탭·줄·칸(kit.tab `selected:true` 등)은 처음부터 선택 상태로 등록돼, `SetSelected(false)` 하면 normal 그림으로 돌아간다(예전에는 선택 그림이 기본 그림으로 굳었다).
- 키트 역할 버튼은 `SetDisabled` 때 CanvasGroup 이 있으면 `Interactable` 도 함께 끈다.
- 예전 growth_neutral 역할(button·card·tab·action·close·primary)과 공용 글자 버튼(RegisterCommon) 처리는 바꾸지 않았다. 역할이 없는 SpriteSwap 버튼도 예전과 같다(기본 연파랑·선택 금색) — 키트로 교체하지 않은 화면의 글자색은 그대로다.
- 확인 로그: `[VRF] UIButtonLogic common theme ready buttons=… commonButtons=… kitParts=…`.
- 3-B: `UseTheme(e, role)` 은 이미 키트 역할(kit_*)로 인식된 버튼이면 아무것도 하지 않는다. 옛 화면 로직이 `UseTheme(…,"close"/"button")` 을 불러도 키트 그림이 growth_neutral 로 되돌아가지 않는다.
- 화면 로직이 상태 그림을 직접 칠하는 화면(MainNavUI·RegionSelect·BossSelect·AccountUI)은 그 로직의 RUID property 를 키트 RUID 로 바꿨다. 차콜 탭(tab_normal) 위 글자는 `#D5DAE0`, 잠김 `#8C949C`, 선택 흰색.
- 4.5: `SetSkin(e, skin)` 도 키트 역할 버튼이면 넘겨받은 skin 대신 키트 skin 을 쓴다(`ThemeRole` 이 키트 RUID 를 먼저 본다). 그래서 `GrowthUILogic.StyleButton`·`GachaUILogic` 에 남은 옛 growth_neutral·은색 skin 표는 키트 버튼에는 효과가 없다. 새 화면 로직에서는 `SetSkin` 으로 옛 skin 을 넘기지 않는다.
- 4.5: 공용 글자 버튼은 Transition=None(UIButtonLogic 이 직접 교체), 그 밖의 키트 클릭 부품은 Transition=SpriteSwap + 상태 그림 4장. 로직이 상태 그림을 직접 칠하는 탭(위 4화면)만 Transition=None 이다.

## 10. 정적 점검 도구 (4.5, 2026-11-27)

Maker 없이 모든 화면을 UIBuilder 읽기 API 로 훑는 스크립트. 화면을 바꾼 뒤 돌려서 아래 숫자가 늘지 않았는지 본다. 결과 보고서 예: [../../Archive/Docs-20261208/UI/Orig-UI-Overhaul-Review.md](../../Archive/Docs-20261208/UI/Orig-UI-Overhaul-Review.md).

```bash
node .builder-work/review45/audit.cjs        # 모든 화면 → dump.json (RelicUI·SkillTestUI 제외)
python3 .builder-work/review45/classify.py   # RUID 분류: kit / battle / old_gn / white / content / other_manifest / mlua_only / unknown
python3 .builder-work/review45/colors.py     # 팔레트·예외 색 밖의 그림색·글자색 목록 (허용 거리 10)
python3 .builder-work/review45/overview.py   # 전체 개요 이미지 output/preview/ui_overview.png
```

- `old_gn` 은 0 이어야 한다. `unknown` 은 콘텐츠 그림(아이콘·초상·NPC)인지 확인하고, 판·칸·게이지 같은 틀이면 키트 부품으로 바꾼다.
- `colors.py` 에 남는 값은 로직이 런타임에 칠하는 색(§1 예외 표)뿐이어야 한다.

## 11. 선택 카드 화면 (2026-11-27)

스킬·돌파처럼 "카드 2~3장 중 하나를 고르는" 화면의 공통 규칙. 기준 구현: TarotUI 의 `Choice/Pick` + `RootDesk/MyDesk/Tarot/TarotLogic.mlua`(직업 선택 카드는 별도 화면이라 이 규칙 밖). 미리보기: `output/preview/break_card/orig_vs_msw.png`, 실측: `output/verification/break_card_new_{anim,full,hover,skill}.png`.

### 부품 (manifest `assets` / `groups.card_frame` / `sounds.choice_card` / `components.choice_card`)

| 키 | 원본 | 크기 | 쓰임 |
|---|---|---|---|
| choice_card_gold / red / blue / purple / green (2026-12-12) | `ChipmunkSweepersUI.img/levelUpLayout/card/bg` (226×347) | 339×520(아래 박힌 별을 지우고 색만 바꿔 3배 최근접 → 반으로 줄인 1.5배) | 선택 카드 화면(TarotUI Choice/Pick/Card1~3) 카드 틀. 금 = 하이퍼·경제 축복, 빨강 = 공격 축복·전사, 파랑 = 패시브·생존 축복, 보라 = 액티브, 초록 = 5차. 위 띠 = 이름, 가운데 칸 = 아이콘 96, 큰 칸 = 설명, 아래 = 별 1~3(축복은 효과 등급 `TarotLogic.BlessStars`, 스킬은 별 단계). 호버 = 같은 폴더 `mouseOver` 9슬라이스(`00000001b5003300d71c247a074f87e2`). 그림 `output/ui/choice_card/`, 배치 `.builder-work/choice_card/layout.cjs`. 카드 중심 y = `TarotLogic.CardY` 30. 별 3개 축복 카드는 카드 전체 `Shine`(460×640, 카드 틀 바로 위·글자 아래)에서 원본 `FarmUI.img/BoxResultUI/Effect` 9장을 카드 모양으로 다시 짠 반짝임(`fx_card_shine_tall`, 빛 훑기·테두리는 카드 크기, 별은 카드 둘레, 수정본 SSD `Effect_card/`)을 불투명도 `CardShineAlpha` 0.45로 `CardShineGap` 1초마다 다시 재생(끊김 없이 계속). 카드가 처음 나올 때의 등급 공개 이펙트(`FxReveal`·`FxGet`)는 이 화면에서 뺐다(`TarotLogic.CardRevealFx` false, 2026-12-12 사용자 요청) |
| card_frame_gold / green / blue / purple / red | `UIWindow2.img/characterCard/CardBackgrnd/0·1·2·3·5` | 419×576(원본 3.64배, LANCZOS 로 미리 확대해 업로드) | 2026-12-25부터 쓰는 화면이 없다(마법의 서 직업 카드는 원본 유니온 카드 틀로 바뀜 — `UI-Design-System.md` 9절 MagicBookUI). 4번(장착중 글자)은 쓰지 않음 |
| title_limitbreak | `UIWindow8.img/mapleReplay/Book1/effecttitle/loop/0`(영어만 교체) | 621×111 → 화면 1056×189(1.7배) | 화면 제목 한 장(한·영 공통, 스킬 강화 화면도 같은 제목) |
| card_glow_blue | `UIWeaponQuest.img/DestinyWeaponQuest/categories/0/glow` 확대 | 1900×900 표시, 알파 1 | 카드 뒤 은은한 파란 빛(카드보다 먼저 그림) |
| icon_glow_white | 같은 빛을 흰색으로 | 300×300 | 아이콘 뒤 흰 빛 원판 |
| 별 / NEW / 금빛 테두리 / 칩 | 키트 `star_full·star_empty` / `new` / `grade_unique`(UIScale 2 로 두껍게) / `panel_dark`+`select_ring` | — | 별 3칸, 새 스킬, 마우스 올림 테두리, 칩 |

종류 → 틀 색: **패시브 파랑 / 액티브 보라 / 하이퍼 금 / 5차 초록**, 빨강은 특별 카드 예비(로직 `CardFrameRed`). 종류는 색으로만 구분하고 종류 글자("액티브"·"직업"·"3차")는 쓰지 않는다. 꼭 필요한 정보는 툴팁.

### 배치 (1920×1080, 화면 좌표)

- 덮개: 화면 전체 검정, 알파 0.8(뒤 전투 화면이 어둡게 비침). 그 위에 파란 빛.
- 제목 중심 y 400. 바로 아래 칩 줄 y 268(높이 52, 차콜 판 + 파란 테두리, Maple 24 흰 글자): [부제 360][남은 선택 200], 남은 선택이 없으면 부제 칩만 가운데.
- 카드 3장 가로, 간격 44(중심 x ±463), 중심 y −65. 2장이면 가운데 기준으로 다시 정렬. 오른쪽 위 금지 영역(x≥740, y≥410)과 겹치지 않는다. 다시 뽑기 버튼은 카드 아래 y −395.
- 카드 안(원본 158px 높이 기준 y 를 576/158 배로 환산): 아이콘 중심 y≈54 → 160×160(원본 32px × 5) + 뒤에 흰 빛 원판 / 별 y≈99 / **첫째 띠 = 이름**(y112~128, Maple 흰 글자 + 검정 외곽선) / **둘째 띠 = 설명**(y130~148, 흰 글자, BestFit 14~24, 두 줄까지) / NEW 오른쪽 위. 글자 폭은 카드폭 −120(299).

### 연출 (`_MainPanelLogic:UiRiseIn(entity, delay, dist, dur)`)

- 열리면 제목 → 칩(0.06초 뒤) → 카드(0.2초부터 0.09초 간격)가 **아래 40px 에서 0.35초 동안 올라오며 알파 0→1**. 올라올 대상에는 CanvasGroup 을 붙인다. 위치는 부르기 직전 anchoredPosition 이 제자리다.
- 마우스 올린 카드: 16px 뜸(로직 OnUpdate 에서 부드럽게, `UiRiseActive` 중에는 건드리지 않음) + 금빛 테두리 `Sel` 의 `UiPulse`. 버튼 Transition 은 None(틀 그림 교체 없음).
- 카드 공개 = 기존 `RevealCard`(등급 공개 이펙트), 고름 = 기존 `fx_burst`/`fx_levelup`(루트 노드).
- 공용 반짝임(Glint, 40프레임)은 원본 틀 위에서 '+' 잔상처럼 보여 이 화면에서는 끈다.

### 사운드 (`sounds.choice_card`, 볼륨 0.35~0.6)

화면 열림 `45b40b9c2f08483eb54896e958ebd975`(0.55, 종이 펼침) / 카드 등장(장마다) `a67355e4eb7a42f9a7578489dfc32a5f`(0.35, 종이 바스락) / 마우스 올림 `159bf70a74634bfc8e91a29e527a4be5`(0.4) / 고름 `d1dff9bc09ac4f4d8ac3d00ca946b539`(0.6, 클릭음 없이 단독). 2026-12-05: 예전 열림·등장·고름 소리는 몬스터 분류 소리라 교체. 재생은 `[VRF] tarot sfx …` 로그로 확인. MSW 검색 색인에 원본 파일 이름이 없어, 원본 UI.img 소리와 길이·느낌이 가까운 것으로 골랐다.

### 새 선택 화면을 만들 때

1. 같은 구조(덮개 → 빛 → 제목 → 칩 줄 → 카드)로 만들고 카드 틀은 `card_frame_*` 를 Simple·PreserveSprite None·Color 흰색으로 쓴다(9-slice 아님, 419×576 그대로).
2. 카드 내용 좌표는 위 환산식 그대로. 종류 글자 대신 틀 색.
3. 열림은 `UiRiseIn`, 호버는 띄움 + `UiPulse`, 소리 4종은 위 RUID 재사용.

## 12. 전투 HUD 오토 토글·보상 상자 (2026-12-01)

| 부품 | 원본 | 크기 | 쓰임 |
|---|---|---|---|
| auto_pill on/off | `StoryUI.img/directionskipUI/0/button_auto` checked·normal (수정 없음, "AUTO" 글자 포함) | 원본 83×27 → 표시 166×54(2배), 터치 Hit 184×88 | (fix2) 새 UI 그룹 `ui/AutoHUD.ui`(GroupOrder 17, 돌파 선택 16 보다 위라 카드 화면에서도 눌림)의 `AutoBtn`, 오른쪽 아래 앵커 · 구성원 HUD(높이 170) 위 10 · 오른쪽 20(좁은 화면은 EdgeShift 만큼 안쪽). 켜짐/꺼짐은 `BattleHUDLogic.UpdateAuto` 가 ImageRUID 만 바꿈, 눌림·호버는 ButtonComponent ColorTint(눌림 0.72). 글자 컴포넌트는 끔. RUID `output/ui/auto_button/manifest.json` |
| reward_chest 4상태 | `IdleStoryUI.img/battle/ui/button_especia` normal·mouseOver·pressed·disabled (수정 없음) | 원본 36×37 → 72×74(2배), Hit 88 | BattleHUD `RewardBtn`(fix2: 왼쪽 위 중단 버튼 바로 오른쪽 x 96). 돌파·카드 선택 화면이 뜨면 보상 창은 자동으로 닫힘. 얻은 보상이 없으면 disabled 그림 + 입력 차단, 있으면 오른쪽 위 kit reddot 배지에 종류 수. RUID `output/ui/reward_chest/manifest.json`(items_x2) |
| RewardBox | kit window_light + closeX + slot 88 × 8(4×2) | 432×284, 상자 아래 | 이번 런 획득 보상: 아이콘 + 수량만, 이름은 툴팁. 항목·아이콘·값은 결과 창과 같은 `ResultPopupLogic.RunRewardItems`(TowerRunManager Sync 누적값 RunGoldMeso·RunDiamonds·RunFeathers·RunScrolls/RunScrollExp·RunCubes·RunFreeCubes·BossResult). 값 묶음이 바뀔 때만 다시 만든다. 열려 있어도 전투는 계속 |

## 13. 잠재 줄 등급 점·장비 단계 표식 (2026-12-01)

- 잠재 줄 앞 `Dot`(20×20): `UIToolTip.img/Item/Equip/textIcon/potential/detail/{rare,epic,unique,legendary}` 2배. "[에픽]" 같은 등급 글자 대신 쓴다(`SlotUILogic.SetLineDot`).
- 장비 칸 왼쪽 위 `TierBadge`: §3 장비 칸 행 참고. 원본 `IdleStoryUI.img/ItemIcon/grade` 배지(수정본, SSD `grade_tier/`).

## 14. fix2 규격 (2026-12-01)

| 항목 | 규격 |
|---|---|
| 장비 아이콘 배율 | 칸(프레임)은 그대로, 칸 안 `Mask`(아이콘 보이는 영역)를 1.2배. 칸 안쪽 6px 를 넘으면 그 칸만 줄임: 인형 칸 88→106(칸 132), 큰 칸 129→155(190), 뽑기 큰 칸 154→185(220), 뽑기 결과 133→158(170, 1.19배), 보유 격자 78→88(100, 1.13배), 합성 칸 75→84(96, 1.12배). 원본 48px 아이콘의 2배 업로드본(96)을 Mask 크기로 채우므로 정수 배율은 아니다(이전과 같음) |
| 입장 배수 화살표 | 키트 arrow 를 원본 26×16 의 4배(104×64)로 다시 올림(`kit_arrow_left4/right4`, 4상태). [◀ 6 입장 208 6 ▶] 폭 428, 가운데 740 |
| 잠재 [큐브 사용]·[유지]·[적용] | 높이 60(공용 버튼 9-slice 위아래 12 유지), [큐브 사용] 폭 280. 큐브 카드 줄과 19 띄움 |
| 지역 선택 오른쪽 판 | 배너 아래 구역 카드 3장(`detailPanel/Cards`): [등장 몬스터 560] [보상 600] / [별(10·20·30 스테이지 도달) 1176]. 카드 = kit panel_inner + 차콜 머리띠 36(흰 Maple 22 제목, 안쪽 14). 보상 카드는 가운데 세로선, 왼쪽 클리어·오른쪽 획득 가능(회색 18 소제목). 보스 탭에서는 카드 숨김(BossSelectLogic.RegionOnly) |
| 구역 누적 보상 상자 | ★10·20·30 = 원본 알리샤의 반지 상자 파랑·보라·황금 2배(`output/ui/stage_chest/manifest.json`). 미도달 회색 틴트 + 자물쇠, 수령 가능 원래 색 + 알림 펄스, 수령 완료 반투명 + 체크 |
| 돌파 선택 | 제목 아래 안내 칩 줄([부제][남은 선택])은 모든 모드에서 숨김 |


## 15. 지역 선택(스테이지 진입) 두 판 구성 (2026-12-01 stage3)

아래 '구역 누적 보상' 판(`sectionRewards`)과 그 옆 입장 자리를 없애고, 재화 줄 아래 ~ 하단 메뉴 위(y 430 ~ −444, 높이 874)를 왼쪽·오른쪽 두 판만 쓴다. 빌드: `.builder-work/layout_tier/build_stage3.cjs`.

| 항목 | 규격 |
|---|---|
| 왼쪽 판(`listPanel`) | 660×874. 탭·구역 줄은 그대로. 목록(`ListView`) 580×640, 줄 간격 64(줄 58 + 틈 6), 이름 Maple 27, 별 32, 상태 아이콘 38. 10칸이 스크롤 없이 다 보임(로직 `RowH 64`, `ViewH 640`). [현재 도전 지역으로]는 판 맨 아래 |
| 오른쪽 판(`detailPanel`) | 1224×874. 배너(214~414) → [등장 몬스터 560×200][보상 600×200](202~2) → [별 1176×270](−10~−280) → 맨 아래 띠(`Cards/Strip` 1176×140, −292~−432) |
| 맨 아래 띠 왼쪽 = 누적 보상 | 별+"n / 30"(`sectionCountPill`), 막대 268×20, 잠깐 메시지(`sectionHint` 17), 상자 3개 108×104 간격 116. 제목 글자(`sectionTitle`)는 숨김 — 탭 전환 목록에서도 뺐다 |
| 맨 아래 띠 오른쪽 = 입장 | [◀ 입장 ▶] 폭 428(입장 208×80 = 공용 버튼 높이, 화살표 104×64), 아래 에너지 한 줄 428×36: 번개 아이콘 + "3 소모 · 27/30 · 02:40"(왼쪽 정렬 21) |
| 보스 탭 | [도전] 420×80·입장권 줄 428×36을 입장·에너지 줄과 같은 자리로 |

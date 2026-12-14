# 2026-12-15 통합 테스트: 닉네임·랭킹·특성 빌드·층 장비

- 근거 문서: [20261215-Nickname.md](20261215-Nickname.md), [20261215-Ranking.md](20261215-Ranking.md)(9-7 포함), [20261215-Talent-Build.md](20261215-Talent-Build.md)(8, 8-2, 8-3), [20261215-Floor-Gear.md](20261215-Floor-Gear.md)
- 환경: Maker play(02:41~02:55, 02:56에 한 번 더). refresh 뒤 빌드 오류 0건(경고 116건은 기존 것).
- 방법: 네 시스템을 모두 켠 채 실제 입장(`LobbyManager:RequestPlayMul(1,1)`) → 판 진행 → 포기 → 로비. UI 버튼은 MCP로 못 눌러 `NicknameUILogic`·`TarotLogic` 함수를 직접 불렀고, 보물·붉은 포탈은 실제 마우스 클릭으로 골랐다.
- 스크린샷: `output/verification/integrated_1215/` (01~21)
- 코드는 고치지 않았다.

## 실패 목록

| # | 항목 | 결과 | 근거 |
|---|---|---|---|
| F1 | 닉네임 창 버튼 글자 | **실패** | "다음·확인·다시·좋아요·시작" 글자가 한 글자씩 세로로 깨진다(01, 02, 03, 21). 두 번째 play에서도 같다 |
| F2 | 팝업 뒤 화면 딤 | **실패** | 닉네임 창·출석 팝업·랭킹 창 모두 뒤 화면이 어두워지지 않는다(01, 04, 05, 18, 21) |

### F1. 닉네임 창 버튼 글자가 세로로 깨짐

- 재현: 닉네임이 없는 계정으로 play → 로비에 닉네임 창이 뜨면 "다음" 버튼을 본다. 단계마다 나오는 버튼(확인·다시·좋아요·시작)도 같다.
- 로그·값: 실행 중 `Next/Labels`, `Front`, `Glow`의 `RectSize`가 (0, 0)이다. 글자 칸 너비가 0이라 한 글자마다 줄이 바뀐다.
- 추정 원인: 메모리 "꺼진 창 버튼 글자 깨짐"과 같은 현상이다. 처음에 꺼진 창 안의 늘림(stretch) `Labels`는 크기가 0으로 잡힌다. 01:36 개발 당시 스크린샷(`output/preview/nickname/06_dim_after_rebuild.png`)에서는 한 줄로 정상이었고, 02:36 랭킹 개발자의 `fix_nickname_top.png`에서는 이미 깨져 있다. 그 사이 랭킹 9-7 작업(`MainPanelLogic.PopupFront`의 그룹 순서 이동)이나 `dims_fill.cjs` 재빌드로 생긴 회귀로 보인다.
- 관련 파일: `ui/NicknameUI.ui`, `.builder-work/nickname/build_NicknameUI.cjs`(버튼 `kit.button short`), `.builder-work/popup_order/dims_fill.cjs`, `RootDesk/MyDesk/Tower/MainPanelLogic.mlua`(PopupFront/PopupPinTop)
- 고칠 방향(참고): 버튼 `Labels`를 늘림 대신 고정 크기로 두거나, 창을 켠 뒤 글자 칸 크기를 다시 맞춘다.

### F2. 팝업 뒤 화면 전체 딤이 보이지 않음

- 재현: 위와 같이 닉네임 창이 뜬 화면, 또는 로비에서 트로피 칸을 눌러 랭킹 창을 연 화면을 본다. 하단 탭·재화 줄이 그대로 밝다.
- 로그·값: 닉네임 창 `Dim`은 Enable=true, 색 검정 알파 0.6, `ImageRUID`=fill_white(6279aa94…), RaycastTarget=true인데 화면에 그려지지 않는다. 실행 중 `ImageRUID`를 ""로 바꾸고 껐다 켜도 그대로였다(01b).
- 추정 원인: 01:42에는 `ImageRUID ""`로 딤이 보였다. 이후 `dims_fill.cjs`가 딤 28곳을 fill_white로 바꾼 뒤 안 보인다. 9-7 문서에는 랭킹 딤이 통과로 적혀 있지만 지금은 안 보인다. 딤 엔티티의 크기(늘림 크기 0, F1과 같은 원인일 수 있음)나 그룹 순서 이동 뒤 그리기 순서를 먼저 확인할 것.
- 관련 파일: `.builder-work/popup_order/dims_fill.cjs`, `ui/NicknameUI.ui`, `ui/AttendanceUI.ui`, 랭킹 창 `.ui`, `RootDesk/MyDesk/Tower/MainPanelLogic.mlua`

## 테스트 결과

| # | 완료 조건 | 결과 | 근거 |
|---|---|---|---|
| 1 | 빈 계정 첫 입장 → 닉네임 창이 맨 위 | 통과 | 02:41:51 `nick ui open`, 그룹 순서 맨 끝이 NicknameUI(01) |
| 2 | 이름 입력·저장 | 통과 | OnOk code=ok → OnYes → 서버 `nick reply ok set:통합시험` → 환영 단계, 로비 이름 칸이 바로 "통합시험"(03) |
| 3 | 닉네임 창 다음에 출석 팝업 | 통과 | 창을 닫은 뒤 02:44:17 `attend auto popup check can=true`, 출석 팝업이 뒤이어 뜸(04) |
| 4 | 로비 트로피 칸·랭킹 창 | 통과 | 트로피 칸 "1위" 배지, 창에 이름 "통합시험"으로 기록 표시(05) |
| 5 | 특성 설정(운명·재물·협공·탐험) | 통과 | 판 시작 talent run data: BlessFour, Reroll=4, RerollOne=1, BlessDouble=1, FreeReroll=4, Compound=1, OpenSale=4, TreasurePortal=45, TrialMore=1, BlessExtraStage 등 |
| 6 | 축복 4장 | 통과 | 첫 축복 4장(06), 다시 뽑기 횟수 표시 |
| 7 | 한 장 바꾸기 | 통과 | slot2 `Sacrifice->Quiver left=4`(07) |
| 8 | 축복의 손(2장 고르기) | 통과 | 첫 선택 뒤 남은 3장에서 한 번 더 고름(08), bless taken 2회 |
| 9 | 덤(무료 리롤) | 통과 | 리롤 4번 무료(메소 그대로), 그다음 비용 1(흥정꾼 −1 반영) |
| 10 | 개업 할인 | 통과 | 첫 진열 카드 가격 0, 장비 S01을 사도 메소 그대로 |
| 11 | 상점 장비 카드 등장·구매·HUD 칸 | 통과 | S01 구매 → gear=,,S01:1, HUD 3번째 칸 아이콘(09). W09·A06까지 3칸 모두(13) |
| 12 | 갈림길 보물 포탈 | 통과 | 정예 5 뒤 portals=shop,deal,mystery,chest, `talent treasure portal p=45 hit=true`, 마우스 클릭으로 선택 → 보물 3택(11, 12) |
| 13 | 복리 이자 상한 | 통과 | 상한 20(메소 51→+5, 104→+10), 이후 30 |
| 14 | 스테이지 입장마다 랭킹 기록 갱신 | 통과 | `rank reach p=102…106`, 매번 `rank flush ok` |
| 15 | 1차-B 붉은 길 개척(17스테이지) | 통과(디버그) | Stage=17로 갈림길 → normal,trial(14), 붉은 포탈 클릭 → trial=true |
| 16 | 1차-B 축복 한 번 더(21스테이지) | 통과(디버그) | Stage=21, 웨이브 0에서 축복 제안, 4장(15) |
| 17 | 판 종료 → 결과 화면 | 통과 | 포기 → "도전 실패"(16), 로비 복귀(17) |
| 18 | 다음 판 시작 때 장비 칸 비움 | 통과 | 02:53:17 `gear clear why=run`, FloorGear=",,", HUD 빈 칸 3개(20) |
| 19 | 랭킹 창에 내 기록·시각 | 통과 | 로비에서 창 열기 → "1 통합시험 1-18 02:50", 아래 내 줄도 같음(18) |
| 20 | 같은 기록 재도달 시 시각 유지 | 통과 | `rank same p, keep time p=118` |
| 21 | 특성 없는 판 회귀 | 통과 | 축복 3장(19), Rerolls=0, 무료 리롤 0, 리롤 2, 레벨업 4, 카드 가격 1, 이자 상한 10(메소 150 → 이자 10) |
| 22 | 오류 로그 | 통과 | `attempt to` 0건. `LEA-2007` 1건은 내가 보낸 시험 스크립트(로비에서 탑 맵 조회). 그 밖에 기존 경고 `LWA-3008`(ATTACK 상태 중복)·`LWA-3048`(PlayerNickname 컴포넌트 중복 추가) |
| 23 | 닉네임 창 버튼 글자 | **실패 → 수정됨** | F1, 아래 수정 기록 |
| 24 | 팝업 딤 | **실패 → 수정됨** | F2, 아래 수정 기록 |

## 축복 카드 4장 배치 판단

- 판단: **개선 권장**(막을 정도는 아님).
- 4장일 때 카드 묶음이 오른쪽으로 치우친다(1400 너비 기준 왼쪽 카드 x≈245, 오른쪽 끝 여백 약 82). 왼쪽 파티 칸을 피한 결과라 겹침은 없다.
- 어색한 점은 아래 "다시 뽑기" 버튼이 화면 가운데(x≈700)에 있어 카드 묶음 가운데(x≈782)와 어긋나 보이는 것이다. 버튼을 카드 묶음 가운데에 맞추거나 4장일 때 카드 간격을 조금 줄여 가운데로 당기는 쪽을 권한다.
- 3장일 때(19)는 가운데 정렬로 자연스럽다.
- 스크린샷: 06_bless4_first, 07_bless4_swap_one, 15_bless_extra_s21

## 그 밖의 관찰(작은 기록)

- 정예 5 클리어 진열에 장비 카드가 2장(방패·무기) 함께 나왔다. 정예 보장 1장 + 자연 등장 1장으로 보이며, MaxPerRoll 1과 별개로 겹칠 수 있다. 의도와 맞는지 기획 확인 필요.
- 보물 상자 카드의 상자 아이콘이 아이콘 칸 가운데보다 아래로 내려가 있다(11). 기존 화면일 수 있다.
- 갈림길 4번째 포탈(보물)이 화면 오른쪽 끝에 가깝다(약 x 1838/1920, 10).
- 닉네임 입력 칸에 스크립트로 넣은 글자는 화면에 보이지 않았다(0/8 표시). 실제 키보드 입력이 아니어서 생긴 것으로 보이며 저장 값은 정상이었다.
- 결과 화면(16)에서 HUD 장비 칸은 가려진다(정상으로 판단).

## 원상 복구

- 특성: `DebugTalentRestore("v=1;n=Affliction12:3,Affliction21:3")` → code=0 ok
- 닉네임: `DebugClearNick()` 완료. 다음 play에서 닉네임 창이 다시 뜨는 것 확인(21)
- 랭킹: `DebugClearToday()` code=0. 테스트 전부터 있던 오늘 기록(p=105, 1-5 02:17) 1건도 함께 지워졌다(되돌릴 수 없음)
- 금색 메소: 첫 판에서 +250 저장됨 → 250 빼고 저장(869,420 → 869,170)
- 경험의 서: 정예 보상 +2 → 2 빼서 저장(9293 → 9291)
- 에너지: 두 판에 10 소모 → 10 지급(7 → 17). 시작 16에서 시험 중 자연 충전 1이 더해져 17
- 출석은 받지 않았다. 두 판 모두 포기 전에 디버그 판으로 바꿔 정산(최고층·계정 경험치·임무)은 저장되지 않았다
- 남은 차이: 위 오늘 랭킹 기록 1건 삭제 외에는 없음

## 수정 기록 (2026-12-15 03:00~03:12, 개발자)

| 항목 | 원인 | 고친 파일 | 재확인 결과 |
|---|---|---|---|
| F1 닉네임 창 버튼 글자 세로 깨짐 | 공용 버튼 키트(`kit.button`)의 `Labels`·`Labels/Front`·`Labels/Glow`가 부모를 꽉 채우는 늘림(stretch)이라, 처음 꺼진 창(닉네임 창 Root는 시작 때 꺼짐) 안에서 실행 중 크기가 0×0(닉네임) 또는 2배(출석 560×160, 퀘스트 320×160)로 잡혔다. 파일 값은 정상. 팝업 앞으로 옮기기(PopupFront)는 원인이 아님(SetSiblingIndex는 크기를 바꾸지 않음, 실측) | `.claude/skills/msw-ui-system/scripts/ui_kit.cjs`(버튼 글자를 버튼 크기 고정·가운데 앵커로), `.builder-work/integrated_fix/fix_button_labels.cjs --write`로 기존 6개 창 51곳 고정 크기로: AttendanceUI 3, EnergyShopUI 3, NicknameUI 15, QuestUI 9, StarRewardUI 15, TarotUI 6(재실행 0곳) | 실행 중 Labels 크기 닉네임 160×80, 출석 280×80, 퀘스트 160×80, 별 보상 280×80, 에너지 상점 280×80. 닉네임 창 "다음"·"다시/좋아요" 한 줄(`fix_nick_btn_before.png` → `fix_nick_btn_after_step1.png`, `fix_nick_btn_after_step3.png`) |
| F2 팝업 딤 | 딤은 원래 그려지고 있었다(밝기 측정: 딤 없음 벽 159 → 닉네임 63, 출석 71, 랭킹 79). 실제 문제는 **하단 탭이 딤 위로 올라온 것**(탭 칸 밝기 120, 덮이면 50대). 팝업을 연 뒤 하단 탭 엔티티가 다시 켜지면(닉네임 저장 뒤 탭 칸 해금·표시 변경 등) 그 엔티티가 팝업 위에 그려진다. 같은 자리로 SetSiblingIndex 해도 안 고쳐지고, 0으로 뺐다가 다시 맨 뒤로 올려야 고쳐진다(실측) | `MainPanelLogic.mlua`: PopupFront가 연 순서를 기록, 새 `PopupResort()`(열린 팝업 그룹을 연 순서대로 0→맨 뒤로 다시 올리고 항상 위 그룹도 다시 올림)·`PopupResortTick`(0.5초마다). `MainNavUILogic.mlua`: 하단 탭 배치(ApplyLayout)·탭 바 다시 켜짐 때 `PopupResort()`. 딤 그림: TarotUI/Dim 만 옛 기본 그림이라 `fill_white`로 교체(`dims_fill.cjs`) | 출석 자동 팝업: 벽 71, 탭 54. 하단 탭 바를 껐다 켜도 탭 54 유지. 랭킹: 벽 79, 탭 59(`fix_dim_attend_before/after.png`, `fix_dim_ranking_before/after.png`) |
| 축복 4장 배치 | 4장일 때 카드 묶음은 오른쪽(파티 칸 피함)인데 "다시 뽑기"는 화면 가운데 | `TarotLogic.mlua`: 4장 간격 380→365, 묶음 이동 115→95, "다시 뽑기" 가로 위치 = 원래 자리 + 묶음 이동(3장 이하는 0 → 그대로) | `[VRF] tarot layout cards=4 gap=365 shift=95 rerollX=95`, 3장 `gap=463 shift=0 rerollX=0`. 버튼이 카드 묶음 가운데(`fix_bless4_before.png` → `fix_bless4_after.png`) |
| 정예 클리어 장비 카드 2장 | 정예 보장 카드가 늘 맨 오른쪽 칸에 들어가서, 자연 등장한 장비 카드와 합쳐 2장 | `TowerRunManager.mlua` FloorGearStageClear: 이번 진열에 자연 장비 카드가 있으면(잠금·황금 칸 제외) 그 칸을 먼저 정예 보장 카드로 바꾼다 | 2번 칸에 자연 장비 카드를 넣고 정예 클리어 → `gear elite card slot=2`, 진열 장비 카드 1장 |
| 보물 상자 아이콘 아래로 쏠림 | 닫힌 상자 그림(192 캔버스)의 실제 그림이 가운데보다 40px 아래 | `TarotLogic.mlua`: 상자 카드만 `_IconLogic:Set` + 아이콘 위로 46·오른쪽 3(`ChestIconLift`·`ChestIconShiftX`), 일반 카드·열린 보상으로 바뀌면 원래 자리 | 상자 3장 모두 아이콘 칸 가운데(`fix_chest_icon_after.png`, 전 = `11_chest_portal.png`) |
| 갈림길 4번째 포탈 오른쪽 끝 | 포탈이 자리(3개)보다 많으면 마지막 자리를 3.6+0.2+0.1=3.9까지 넓혀 화면 끝(1838/1920) | `TowerRunManager.mlua` PlaceRoutePortals: 4개 이상이면 오른쪽 끝 `PortalCrowdLastX`=3.35, 왼쪽을 `PortalCrowdLeft`=1.0만큼 더 씀 | 포탈 x = −0.20, 0.98, 2.17, 3.35. 4번째가 화면 약 1712/1920(`fix_route_portal4_before.png` → `fix_route_portal4_after.png`) |

- 빌드 오류 0(`maker_build_logs` error 0). 실행 중 `attempt to` 0건, `LEA-` 는 02:52 내 시험 스크립트 1건뿐(게임 코드 0).
- 원상 복구: 닉네임은 서버 메모리에만 임시로 넣고 저장 안 함(play 종료로 사라짐). 특성은 건드리지 않음(넓은 축복은 판 메모리 `debugBonus`로만). 입장 에너지 5 소모 → 5 지급(14 → 19, 시작 값과 같음). 디버그 판이라 판 보상 저장 없음. 랭킹·재화 변경 없음.

## 최종 회귀(05시)

- 실행: 2026-12-15 03:40~03:52, 테스트 에이전트. stop 상태에서 refresh → 10초 → `maker_build_logs` error 0 → play. 로그는 지우지 않음(maker_clear_logs 안 씀). 코드는 고치지 않음.
- 방법: 닉네임 없는 계정 그대로 play → 닉네임 창 단계(`SetStep`)를 직접 넘김(저장 안 함) → 로비 팝업을 하나씩 열어 스크린샷·밝기 측정 → 특성을 `DebugTalentSet`으로 바꾸고 텔레포트로 판 진입(에너지 안 씀), 진입 직후 `_T.debugRun = true`(보상·랭킹·금색 메소 저장 막음) → 특성 비운 판 한 번 → 특성 원문 복원 → 로비 특성 창.
- 딤 판단 기준(1400 너비 스크린샷 평균 밝기): 팝업 없는 로비 벽 158·하단 탭 121(`final_12_lobby_no_popup.png`). 딤이 덮이면 벽 63~79, 탭 49~60.
- 스크린샷: `output/verification/integrated_1215/final_*.png`

### 실패

| # | 항목 | 결과 | 근거 |
|---|---|---|---|
| R1 | 별 보상 창(누적 별 보상) 틀 | **실패** → 수정됨(아래 "R1 수정 기록") | 창 틀(`/ui/StarRewardUI/Root/Frame`)이 실행 중 크기 0×0이라 흰 안쪽 판·제목 줄이 사라지고 줄 4개가 틀 밖으로 삐져나온다. 제목 "누적 별 보상"은 "누" 한 글자만 보이고 닫기 X가 줄 사이에 끼인다(`final_09_star_reward.png` 로비에서 직접 열기, `final_10_star_reward_from_stage.png` 스테이지 선택창에서 여는 실제 경로). 12-13 커밋 때 스크린샷(`output/verification/stage_select/star_popup_2_open.png`)은 정상 |

#### R1 재현·근거
- 재현: play → 로비 → 플레이(스테이지 선택) → 왼쪽 위 별 상자 칸(누적 별 보상) 클릭. 또는 클라이언트에서 `_StarRewardLogic:Open()`.
- 실행 중 값: `Root` 900×640, `Frame` 앵커 늘림(0,0)~(1,1)인데 `OffsetMin=(450,320)`·`OffsetMax=(-450,-320)` → 크기 (0,0). `Frame`을 껐다 켜도 그대로. 파일 값은 HEAD·지금 모두 늘림 + 오프셋 0 + 저장된 `RectSize` 0(빌더 `UIBuilder.read`로 비교, 같음).
- 같은 창의 "모두 받기" 버튼 글자 칸은 280×80으로 정상(이번 F1 수정 효과).
- 추정 원인: F1(버튼 글자 칸)과 같은 계열 — "처음 꺼진 창 안 늘림 엔티티의 실행 중 크기가 0으로 잡힘". F1 수정은 `Labels`·`Front`·`Glow`만 고정 크기로 바꿔서 창 틀(`Frame`)은 남았다. 실행 중 오프셋이 정확히 부모 크기의 절반이라, 파일에 저장된 `RectSize`(0,0)가 실행 중 적용된 모양이다. 12-13에는 정상이었으므로 그 사이 바뀐 것(팝업 그룹 순서 이동 `PopupFront`, 0.5초마다 `PopupResort`의 `SetSiblingIndex(0→9999)` 포함)을 먼저 의심할 것.
- 고칠 방향(참고): `StarRewardUI/Root/Frame`을 가운데 앵커 900×640 고정 크기로(빌더). 다른 창에서 "늘림 + 저장 RectSize 0"인 틀·판을 같은 방식으로 찾아 점검(`fix_button_labels.cjs`를 Labels 밖으로 넓히기).
- 관련 파일: `ui/StarRewardUI.ui`, `RootDesk/MyDesk/Lobby/StarRewardLogic.mlua`(`Open`), `RootDesk/MyDesk/Tower/MainPanelLogic.mlua`(`PopupOpen`·`PopupFront`·`PopupResort`), `.builder-work/integrated_fix/fix_button_labels.cjs`

### 통과/실패 표

| # | 확인 항목 | 결과 | 근거 |
|---|---|---|---|
| 1 | 닉네임 창 버튼 글자 한 줄(다음·확인·다시·좋아요·시작) | 통과 | `final_01_nick_first.png`, `final_02_nick_step2.png`, `final_03_nick_step3.png`, `final_04_nick_step4.png` |
| 2 | 닉네임 창 딤 + 하단 탭이 딤 아래 | 통과 | 벽 63·탭 49(기준 158·121) |
| 3 | 출석 팝업 딤·탭, "받기" 글자 | 통과 | 벽 71·탭 55, 한 줄(`final_05_attend.png`). 받지 않고 닫음 |
| 4 | 랭킹 창 딤·탭 | 통과 | 벽 79·탭 60(`final_06_ranking.png`) |
| 5 | 임무 창 딤·탭, "받기" 글자 | 통과 | 벽 71·탭 55, 6개 버튼 한 줄(`final_07_mission.png`) |
| 6 | 퀘스트(요정 네리) 창 딤·탭, "이전·다음" 글자 | 통과 | 벽 79·탭 60(`final_08_quest.png`). 퀘스트 카드 단계 버튼은 수락이 저장돼서 열지 않음(미확인) |
| 7 | 별 보상 창 딤·탭, "모두 받기" 글자 | 글자·딤 통과 / **창 틀 실패(R1)** | 벽 71·탭 55, "모두 받기" 한 줄 280×80. 틀은 위 R1 |
| 8 | 에너지 상점 딤·탭, "구매" 글자 | 통과 | 벽 71·탭 55(`final_11_energy_shop.png`) |
| 9 | 축복 4장 배치·"다시 뽑기" 위치 | 통과 | 카드 묶음 가운데 x≈767, 버튼 가운데 ≈768(1400 기준, `final_13_bless4_power.png`). 2장째 고르기(3장)는 가운데 정렬·버튼 x≈700(`final_14_bless_second_pick.png`) |
| 10 | 축복 카드 강화 수치(초록)·정수 반올림 | 통과 | 축복 강화 3(+60%): 분노 15→**24%**, 주사위 수입 3→**5**(4.8 반올림), 샘 7.5→**12%**, 흥정꾼 −1 흰색(제외). 고른 뒤 `Bonus("StageMeso")` 0→5, `Bonus("AtkPct")` 10→34(+24) |
| 11 | 핵심 특성 배너 | 통과 | `talent core banner n=3`, 첫 전투에 "해방" 낮은 배너(`final_15_core_banner.png`), 클라이언트 `rule banner 축복의 손 compact=true`(03:46:06)까지 차례로 |
| 12 | 새 규칙 칸 효과 값 | 통과 | 쿨타임 감각 3 `Bonus("CritCd")`=0.15, 가시 3 `Thorns`=30, 치명 회복 3 `CritHeal`=1.5, 장비 감정 3 `FloorGearEpic`=15·`FloorGearEpicAdd()`=15.0. (`talent run data` 로그 글자에는 CritCd=0.2로 찍힘 — 로그 표시 반올림으로 보임, 실제 값 0.15) |
| 13 | 특성 창 금색 규칙 테두리 | 통과 | 특수 탭 R 칸·5단에 얇은 금색 테두리, 잠긴 칸은 흐리게(`final_19_engrave_util.png`) |
| 14 | 루트 이름 툴팁 위치 | 통과 | 재물 이름 아래쪽에 뜨고 탭 줄(공격·방어·특수)을 가리지 않음(`final_20_route_tip.png`) |
| 15 | 정예 진열 장비 카드 1장 | 통과 | 자연 진행 정예 5 클리어: `gear elite card slot=5`, 진열 장비 1장(`final_16_elite_shop.png`). 2번 칸에 자연 장비 카드를 넣고 `FloorGearStageClear(false)` → 2번 칸이 정예 카드로 바뀌고 장비 1장 |
| 16 | 4번째 포탈 위치 | 통과 | `portals 1:shop@-0.20 2:deal@0.98 3:mystery@2.17 4:chest@3.35`, 화면 약 1714/1920(`final_16_elite_shop.png`) |
| 17 | 보물 상자 아이콘 가운데 | 통과 | 상자 3장 모두 아이콘 칸 가운데(`final_17_chest.png`) |
| 18 | 특성 없는 판 회귀 | 통과 | 축복 3장·초록 없음·다시 뽑기 없음(`Rerolls=0`, `final_18_notalent_bless3.png`), `BlessPowerNow=0`, 핵심 배너 "", 리롤 2·레벨업 4·카드 가격 1, 메소 150에서 클리어 → `base=5 interest=10 cap=10` |
| 19 | 빌드 오류 | 통과 | refresh 뒤 `maker_build_logs` error 0 |
| 20 | 실행 로그 `attempt to`·`LEA-` | 통과 | `attempt to` 0건. `LEA-`는 02:52 이전 세션 시험 스크립트 1건뿐(게임 코드 0) |
| 21 | PopupResort 경고·성능 로그 | 통과(로그 기준) | 새 경고 없음. 이번 play의 경고는 기존 `LWA-3048`(PlayerNickname 중복 추가)·`LWA-3008`(ATTACK 중복)뿐. 프레임 시간은 측정하지 않음 |

### 그 밖의 관찰
- 두 번째로 텔레포트해 들어간 판(특성 없는 판) 첫 화면 위쪽 제목이 앞 판의 "1-5 메이플 아일랜드 (정예)"로 남아 있었다(실제 1-1, `final_18_notalent_bless3.png`). 텔레포트로 판을 바로 다시 연 디버그 경로에서만 본 것이라 실제 입장 경로에서도 나는지는 미확인.
- 퀘스트 대사 "같은 장비를 모으면 합성해서 더 높은 단계로…"(`final_08_quest.png`)는 지금 규칙(장비 = 판 안 층 장비)과 맞는지 기획 확인 권장.
- 랭킹 창에는 03:09 개발자 시험 기록(1-1) 1건이 있다. 이번 테스트는 `rank same p, keep time p=101`만 나와 기록을 바꾸지 않았고, 다른 기록까지 지우는 `DebugClearToday`는 쓰지 않았다.

### 원상 복구
- 특성: `DebugTalentRestore("v=1;n=Affliction12:3,Affliction21:3")` → `talent debug restore code=0 ok=true`, 다시 읽은 원문 `v=1;n=Affliction12:3,Affliction21:3`
- 닉네임: 저장 안 함(클라이언트 로컬 값 "임시"만, play 종료로 사라짐)
- 랭킹: 변경 없음(위 관찰). 금색 메소·경험의 서·큐브: 판 진입 직후 `debugRun=true`로 저장 없음(03:45 이후 `debugRun=false` 로그 0건)
- 에너지·재화: 텔레포트 진입이라 소모 없음. 에너지 22→23은 자연 충전. 메소 869,170·다이아 16,405·레드 다이아 1,900 그대로. 출석 보상·에너지 구매 안 함
- Maker: stop 완료(save 안 함)

## R1 수정 기록(05시 이후, 개발자)

- **근본 원인**: `PopupFront`·`PopupResort`와 무관하다. play 직후 창을 한 번도 열기 전(`PopupOpen`·`SetSiblingIndex` 호출 전)에 이미 `/ui/StarRewardUI/Root/Frame`이 크기 0(`OffsetMin=(450,320)`·`OffsetMax=(-450,-320)`)이었다(실측: 시작 → 켜기 → `PopupFront` → 위치 이동 네 단계 모두 같은 0). 파일에 늘림 앵커 + **저장된 `RectSize` 0**으로 들어 있으면 엔진이 그 저장 크기로 오프셋을 다시 잡는다. 12-13엔 정상으로 보였던 이유는 확인하지 못함(파일 값은 HEAD와 같음).
- **점검**: 모든 UI 파일에서 "늘림 앵커인데 저장 `RectSize`가 부모 크기로 계산한 크기와 다른" 엔티티를 빌더로 찾았다(`.builder-work/integrated_fix/scan_stretch_zero.cjs`, 읽기 전용). 실행 중 값으로도 확인.
  - `StarRewardUI/Root/Frame` 0×0(기대 900×640) — 팝업, 수정
  - `BattleHUD/AbyssFog` 0×0(기대 1920×1080) — 심연 판 가장자리 안개(실행 중에도 0×0), 같은 문제라 함께 수정
  - `LobbyUI/.../Panorama/Sky` 저장 1328×646(기대 1328×590) — 켜진 채 시작하는 로비 그림이고 0이 아니라 그대로 둠
  - `PopupOpen`으로 여는 다른 팝업(출석·임무·퀘스트·랭킹·에너지 상점·계정·닉네임 등)의 틀·판에는 해당 없음
- **수정**: `.builder-work/integrated_fix/fix_stretch_zero.cjs --write`(멱등) — 위 두 엔티티를 가운데 앵커 고정 크기(900×640, 1920×1080, 피벗 0.5)로 바꿈.
- **덤(판 제목)**: 실제 입장 경로에서도 생긴다. 제목(`FloorTitle`)은 `SpawnMonster`에서 축복·보물 제안(`MaybeOfferBless`·`MaybeOfferTreasure`) **뒤**에 만들어져, 판 시작 직후 축복 화면에선 앞 판 제목이 남았다(같은 play에서 두 번째 판부터). 제목 만들기를 `TowerRunManager.UpdateRunTitle()`로 묶고 `SpawnMonster` 맨 앞에서 부르게 함.
- **확인(05:07~05:09)**: stop → refresh → 10초 → `maker_build_logs` error 0 → play.
  - 실행 중 `Frame` 900×640·`OffsetMin=(-450,-320)`, `AbyssFog` 1920×1080
  - 별 보상 창 정상(제목 줄·흰 안쪽·줄 4개가 틀 안, 닫기 X 오른쪽 위), 딤 밝기 벽 70·탭 55: `fix3_01_star_reward.png`
  - 다른 팝업 재확인: 임무 `fix3_02_mission.png`, 에너지 상점 `fix3_03_energy_shop.png`, 랭킹 `fix3_04_ranking.png`(뒤의 출석 창은 닉네임을 로컬로 넣자 자동으로 뜬 것, 받지 않고 닫음)
  - 판 제목: 서버에서 제목을 `1층 메이플 아일랜드  스테이지 5/30 (정예)`로 넣고 `DebugStartFloor(1)` → 축복 화면(BLESS)에서 `1층 메이플 아일랜드  스테이지 1/30`, 화면 "1-1 메이플 아일랜드": `fix3_05_run_title_reset.png`
  - 로그: 게임 코드 `attempt to`·`LEA-` 0건(05:08:49 `LEA-3005`는 시험 스크립트가 플레이어를 못 찾아 낸 것)
- **원상 복구**: 닉네임은 클라이언트 로컬 값 "임시"만(저장 안 함). 탑 진입은 텔레포트라 에너지 소모 없음, 진입 직후 `debugRun=true` + 디버그 판. 랭킹 `rank same p, keep time p=101`(변경 없음). 재화·특성 손대지 않음. 출석·에너지 구매 안 함. Maker stop(save 안 함).

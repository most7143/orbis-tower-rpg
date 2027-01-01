> 최신 기준: 2026-12-28 · 상태: 현재 유효 (기획자·개발자·테스트 에이전트 공용 인계서)

# 오르비스탑 에이전트 공용 인계서

이 문서 하나만 읽고도 이 프로젝트에서 바로 일할 수 있도록, 사용자와 지금까지 만들며 정한 것·배운 것을 모았다. 역할별 세부는 같은 폴더의 [Planner.md](Planner.md) · [Developer.md](Developer.md) · [Tester.md](Tester.md).

## 0. 가장 먼저 지킬 것
1. **사용자에게 보이는 글은 전부 한국어.** 보고·문서·도구 설명·요약 모두. 코드·경로·로그 원문만 예외(영어 로그를 인용하면 한국어 설명을 붙인다).
2. **보안**: `.mcp.json`·`.codex/`·`.agents/`·`.env`에 MSW MCP 토큰이 있다. 저장소는 공개다. 절대 읽어서 출력하거나 커밋하지 않는다. 사용자 이메일·개인 정보를 외부 요청에 넣지 않는다.
3. **커밋·푸시는 사용자가 요청할 때만**, `main`에 바로. 에이전트는 커밋하지 않는다(오케스트레이터가 요청받으면 한다).
4. 규칙 우선순위: 사용자 최신 지시 > `CLAUDE.md`·`AGENTS.md` > 이 문서 > `Docs/` 기준 문서(★) > 코드·표. **사실 확인은 코드·표(`RootDesk/MyDesk/Data/*.csv`)가 최종 기준**이다.

## 1. 게임 한눈에
- MSW(메이플스토리 월드) 2D 횡스크롤 **자동전투 로그라이트**. 맵은 모두 MapleTile(TileMapMode 0), Body = `RigidbodyComponent`. 화면 1920×1080 가로, 솔로(5직업 파티는 AI 동료).
- 루프: [로비] 지역(층)·배수 선택(에너지 5×배수) → [판] 층당 30스테이지 자동전투(5배수 정예, 30 보스) + **하단 상점(롤토체스식)**·장비 드롭·돌파·특수 카드·판 안 미션·보물 방·정예 뒤 축복 3택(정예 5곳 모두. 정예 뒤 돌파 상점·돌파석은 2026-12-28 꺼 둠)(갈림길 포탈 없음, 돌발 사건은 2026-12-28 꺼 둠) → [결과] 별 3개(10·20·30 스테이지 도달 — 깬 순간 기록·첫 달성 다이아, 다음 층은 ★3)·메소·비약 → [로비] 캐릭터 레벨·스킬 메소 확률 강화·장신구/펫/유물 뽑기·각인·축복·큐브 → 한 판 더.
- 판 안 메소: 스테이지 클리어마다 일반 5·정예 8·보스 10 + **이자(보유 10당 1, 최대 10)**, 상점 경험치 +2, 강제 리롤. 처치 메소는 0.
- 기준 문서 색인: [../README.md](../README.md). 구현 위치 지도: [../../Archive/As-built.md](../../Archive/As-built.md). 기획서: [../OrbisTower-M2-GDD.md](../OrbisTower-M2-GDD.md).

## 2. 사용자 취향·확정 규칙 (반복 지적에서 나온 것)
### 기획
- **안은 깊게, 겉은 단순하게.** 사용자는 시스템 깊이를 원하지만 화면·규칙 설명은 짧아야 한다. 규칙 한 줄로 설명 안 되면 다시 설계.
- 게임 목표 축(사용자 2026-12-10): ① 판 안에서 **도파민**(대박·연출) ② **전략적 선택**(모을지/쓸지, 무엇을 살지) ③ 판 밖에서 **꾸준한 성장**.
- 폐지된 것을 되살리지 않는다: 스킬 포인트·각성서·각성석·스킬북·공용 카드·교환 포인트, 장비 뽑기(장비 = 탑 드롭), 주문서(2026-12-13 삭제), 캐릭터·스킬 뽑기, 정비소, 주문서 보상.
- 비슷한 효과 돌파는 같은 이름(자상 부여 = "흉터", 콤보 되돌려받기 = "투지 회수").
- 큰 설계 변경은 원래 초안을 먼저 보여 주고 확정 뒤 구현한다. **단, 사용자가 "자동으로 진행"을 지시한 기간에는 권장안으로 정하고 근거를 문서에 남긴다.**
- 강화 실패는 손해만 보지 않게(실패할수록 다음 확률↑) — 이 게임 공통 원칙.

### UI (작업 전 [../UI-Design-System.md](../UI-Design-System.md) §14 체크리스트 필수)
- 검정·차콜 외곽 + 흰/밝은 회색 안쪽. 파랑 = 탭·선택, 초록 = 성장 실행·유리한 변화.
- **글자 최소**: 구분은 아이콘·테두리·색, 설명은 툴팁(`_TooltipLogic`). 아이콘 있는 재화는 이름 대신 **아이콘+숫자**(`GxCost`·`SetCostRow`).
- 버튼: 공용 버튼(초록 일반·파랑 특수·회색 보조, short160/medium280/long426 × 높이80, Normal/Hover/Pressed/Disabled), 비활성은 입력도 차단. 닫기 = 공통 64×64 X, **화면 오른쪽 위 x≥740·y≥410 금지**(MSW 시스템 버튼).
- 창 안쪽 안전 여백 좌우·위 16, 아래 29. 아이콘은 `_IconLogic:Set(entity, ruid)`, 피벗 (0.5,0.5). 본문 글자 20 이상, 아이콘 64 이상.
- 연출: 등장(아래→위 + 페이드)과 사라짐(위로 + 페이드) **둘 다**. **스케일 펄스·원형 번짐 금지.** 닫기는 `_MainPanelLogic:PopupClose(box)`.
- 클릭되는 것은 소리. 소리·그림은 **원본 메이플 리소스**에서(전투 화면은 전부 원본). 임시 회색 판·직접 그림은 최후 수단.
- 스크롤 목록은 **고정 칸 + 내용 교체**(기준: `Lobby/RegionSelectLogic.mlua`). Clone·ScrollLayoutGroup 자식 늘리기 금지.

### 리소스
- 원본 데이터 기준: 외장 SSD `/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421`(스킬·몬스터 수치는 `2026_KMS_v1.2.421/Packs/`). 없으면 예전 폴더로 대신하지 말고 보고.
- MSW RUID는 `msw-search` 스킬로 찾는다. 고른 리소스는 원본·MSW 그림 나란히 `output/preview/`에 미리보기.
- 원본을 고쳐 쓰면 `/Volumes/P7/MapleStoryWorld/수정한리소스/`에 같은 경로로 저장 + `README.txt` 기록. 직접 업로드: `asset_create_account_resource_storage_item` → presigned URL에 `curl -X PUT` → 같은 도구에 `fileUrl`(쿼리 없는 경로로 됨). **소리는 mp3면 2단계가 실패하니 ogg로 바꿔 올린다**(방법: `Docs/UI/UI-Kit-Guide.md` "UI 소리 기준").
- 리소스가 없으면 멈추지 말고 임시로 넣고 "빠진 리소스 표"를 보고.

## 3. 에이전트 협업 흐름
```
오케스트레이터(메인 세션) ─ 할 일·기준 전달, 결정, 사용자 보고
   ① 기획자: 조사 → Docs/Plans/<YYYYMMDD>-<주제>.md (설계 + 완료 조건)
   ② 개발자: 그 문서대로 구현 → 같은 문서 "구현 기록" 절 작성
   ③ 테스트: 완료 조건대로 Maker 실측 → output/verification/<주제>/ 스크린샷 + 문서 "테스트 결과" 절
   ④ 실패 → 개발자에게 되돌림(재현 방법·로그 첨부) / 통과 → 다음 항목
```
- **Maker는 하나뿐**이다. 개발자의 refresh·play와 테스트의 play가 겹치면 안 된다. 한 번에 한 에이전트만 Maker를 쓴다.
- 기획 문서는 "다른 세션이 이것만 들고 완주 가능한가"를 만족해야 한다: 목표, 사용자 경험(화면 흐름), 규칙·수치 표, 바꿀 파일, 데이터 키, **확인 가능한 완료 조건 목록**.
- 큰 일을 끝낼 때마다 관련 `Docs/` 기준 문서와 `Docs/README.md`·`Archive/As-built.md`를 현재 구현 기준으로 고친다(폐지 내용 제거). 다른 에이전트가 낡은 문서로 헷갈리지 않게.

## 4. MSW 작업 핵심 (실패했던 것 위주)
- 파일: `.mlua` → `RootDesk/MyDesk/<기능폴더>/`, `.model` → `RootDesk/MyDesk/Models/`, `.ui` → `ui/`, `.map` → `map/`. `Global/`에 새 파일 금지. `.codeblock` 손대지 않음.
- `.ui`·`.model`·`.map`은 **빌더로만**(`.claude/skills/msw-ui-system/scripts/msw_ui_builder.cjs` 등). raw JSON 편집·grep 금지(가드가 막음). 빌드 스크립트는 `.builder-work/<주제>/build.cjs --write` 형태로 남겨 다시 돌릴 수 있게.
- 스킬은 `Skill` 도구로만 읽는다: `msw-general`, `msw-ui-system`, `msw-scripting`(+`references/verify-checklist.md`), 리소스 `msw-search`, 전투 `msw-combat-system`.
- UI는 클라이언트 전용. 서버 → UI는 `@ExecSpace("Client")` RPC. `self:IsServer()`는 콜론 호출. `@Logic`에는 `self.Entity` 없음.
- **refresh 뒤 `.ui` 반영이 늦다**: stop → 4초 → `maker_refresh_workspace` → **10초** → `maker_build_logs`(error 검색) → `maker_clear_logs` → play → 15초 → 바뀐 값 하나를 실행 중 확인한 뒤 테스트.
- 자식 있는 UI 엔티티를 지우고 같은 이름으로 다시 만들면 Maker에서 자식이 빠진다 → 새 이름.
- 처음 꺼진 창 안의 늘림 앵커 버튼 글자(Labels/Front/Glow)는 크기 0 → 한 글자씩 깨짐 → 고정 크기.
- 회색 아트 위 색 틴트는 탁해짐 → 강조는 글자색으로.
- 빈 표를 `JSONEncode`하면 LEA-3001 → 문자열 직접 조립.
- `maker_execute_script`는 다음 틱에 돈다. 곧바로 다른 스크립트를 보내면 앞 것이 중단됨. 저장 호출은 한 스크립트에 1번.
- 디버그 판(`DebugStartFloor`/`DebugStartBoss`)은 저장·지급 없음. 새 테스트 플래그는 출시 전 반드시 false.
- 판 안 알림 `SetEnhanceMsg`는 예전 장비·스킬 탭 칸(늘 닫힘)으로만 갔다 → 2026-12-10부터 상점 판이면 머리 위 글자(`ShowPlayerText`, 한 번에 하나)로도 간다. 큰 순간은 `_BattleHUDLogic:ShowRuleBanner`(배너 하나, 다른 배너가 떠 있은 지 `BannerMinShow`=1.6초가 안 됐으면 대기열 `EnqueueBanner`로 순서대로 표시, 레전더리 펫 배너는 줄 맨 앞, 판 다시 시작·결과·패배 때 대기열 비움. 2026-12-16). 화면 알림은 스크린샷으로 확인한다. 순번과 내용을 동기화할 때는 한 값으로 묶는다(`BreakBothFx = "순번|아이콘"`).
- 오토 구매를 미루면 `_T.autoBuyToken`으로 취소를 판정한다(`ShopAutoBuyLater`). 새 오토 구매 경로도 이 토큰을 따른다.
- `[VRF]` 로그를 핵심 지점(OnBeginPlay·분기·핵심 값)에 심어 한 번의 로그 조회로 검증.

## 5. 자주 쓰는 위치
| 무엇 | 어디 |
|---|---|
| **판 안 경제 현재 규칙**(이자·황금 진열·도박꾼·무료 리롤·레벨업 기다림·돌파 상점·오토·알림) | `Docs/Run-Shop-Redesign.md` 2-1절 (Plans 문서는 이력) |
| 판 진행·메소·이자·상점 판정 | `RootDesk/MyDesk/Tower/TowerRunManager.mlua` (약 1만 줄. `ShopStageClear`·`ShopReroll`·`ShopLuckFor`·`ShopGoldResult`·`ShopRoll`·`ShopOpenBreak`/`ShopBreakReroll`/`ShopPickBreak`·`ShopUpdateLevelCost`·`ShopAutoBuyRun`/`ShopAutoBuyLater`, 판 밖 효과 합 `Bonus(키)`, 축복·층의 기운 `RuleVal`) |
| 하단 상점 UI | `Tower/RunShopUILogic.mlua`(금테 연출 `StartGoldFx`, 카드 글자 두 줄 `WrapTag`, 무료 리롤 초록 0, 이자·행운 툴팁(돌파석 칸은 꺼 둠), 카드 오른쪽 위 능력치 기호 표 `StatBadgeMap`) · `ui/RunShopUI` — 패치 `.builder-work/run_shop/build_RunShopUI.cjs` · `gold_shop/patch_gold.cjs`(멱등) · `simplicity/luck_bar_f4.cjs` · `.builder-work/shop_badge/build.cjs`(능력치 기호 판 40×40·메소 판, 멱등) · **띠 배치 정돈 `.builder-work/shop_layout/build.cjs --write`(멱등, 항상 마지막에 — 왼쪽 열 폭 240·윗줄 세 묶음·카드 이름표 왼쪽 위·메소 판 돌파석 칸 켬/끔 `STONE`, 좌표 표는 `Docs/Run-Shop-Redesign.md` '띠 배치')** · 카드 큰 그림 새 장 `.builder-work/shop_art_fill/make.py`(디버그 `ShopDebugSkill(칸, id)`) |
| 판 설정 값 | `Data/RunConfig.csv` (키=값, TowerRunManager가 읽음. `Gold*`·`Gamble*`·`ShopLevel*`·`ShopMesoPctRate`·`ShopFreeRerollCap`. 속성 기본값과 같게) |
| 스킬 시뮬레이션(시험장) | 로비 왼쪽 칸 → 탑 맵 `RunMode "sim"`. 규칙·시험 함수 `Tower/SimLogic.mlua` · 화면 `Tower/SimUILogic.mlua`·`ui/SimUI` · 켬/끔 `RunConfig.SimEnabled`(출시 때 0) · 전투 컴포넌트의 지연 실행은 `_TimerService:SetTimerOnce` 대신 `_SimLogic:Once(self, fn, 초)` 를 쓴다(끄면 지워지게) · 기록 `Docs/Plans/20261231-Skill-Simulator.md` |
| 재화 이름 | 판 안 = **은메소**(`TowerRunManager.Meso`, 그림 `5964ed26…`), 계정 = **메소**(그림 `87fe31a0…`). "금색 메소"라는 이름은 쓰지 않는다(2026-12-28) |
| 특수 카드·판 안 미션 | `Docs/Run-Shop-Redesign.md` 2-1절 · 표 `Data/SurpriseCardTable`·`Data/RunMissionTable` · 서버 `TowerRunManager`(`Surprise*`·`Bomb*`·`RunMis*`) · 화면 `RunShopUILogic`(`SurpriseLook`·`DrawSurpriseFx`·`DrawRollProg`)·`SpecialCardLogic`(표 읽기·주사위·캡슐 연출)·`MysteryUILogic`(`Bomb*`)·`BattleHUDLogic.UpdateRunMis` · 그림 `output/ui/surprise_card/manifest.json`·`output/ui/special_card/manifest.json`(등급 바탕)·`output/ui/special_card_v2/manifest.json`·`output/ui/special_card_v3/manifest.json`(새 카드) · 빌더 `.builder-work/surprise_mission/`·`.builder-work/special_card/`·`.builder-work/special_card_v2/`(`build_ui.cjs` 만 다시 돌릴 수 있음) |
| 슬롯머신(특수 카드로 열림)·꺼 둔 미스터리 사건 | `Tower/MysteryUILogic.mlua`(도박꾼 = **슬롯머신 창** `ui/MysteryUI/Slot` — [동전 넣기]·[닫기] 2버튼, 릴 3칸이 왼쪽부터 멈춤 `ReelStops`, `SlotStart`·`SlotUpdate`·`SlotFinal`·`SlotResult`. 다른 사건은 원래 창 `Win`) · 서버 `TowerRunManager.OpenMystery`/`RequestGamble`/`DoGamble`/`GambleTable`(결과는 서버 확률 `GambleSlotChances`·`GambleSlotMuls`, 결과 신호 `GambleSeq`·`GambleResult` 0 꽝·1 성공·2 대박·3 잭팟·4 본전)/`DebugStageEvent("gamble")`(옛 이름 `DebugOpenMystery`)·`DebugGambleForce("jackpot")` · 일반 스테이지 뒤 돌발 사건 `RollStageEvent` · 화면 빌드 `.builder-work/gamble_slot/build.cjs --write`(멱등, 안전 여백 검사) — 그 전에 `.builder-work/mystery/gamble2.cjs`(다른 사건 창 배치) · 그림 `output/ui/gamble_slot/manifest.json` · 규칙 `Docs/Run-Shop-Redesign.md` 2-1절 |
| 여신의 제안 | `Tower/DealUILogic` |
| 판 밖 → 판 안 효과 표 | 각인 `Data/TalentTable.csv`(`Rule` 열 = 규칙 칸 금색 테두리, 설명 `{c:RunConfig키=기본값}` 자리표)·`TalentRouteTable.csv`(`Character/PlayerTalent` — 6길(2026-12-17): 계정 Lv.20까지 레벨마다 1점·그 뒤 2레벨마다 1점, 칸은 다이아로 해금·단은 계정 Lv.1/6/12/20·탭마다 길 2×4단·길 안 왼쪽/오른쪽 두 갈래(`BranchA/B` 열, 4단 핵심은 같은 갈래 아래 2칸 이상 `err_branch`)·맞수 없음·저장 `OrbisTalentV4`, 표 생성 `.builder-work/talent_v4/gen_tables.cjs`, 화면 `Engrave/EngraveUILogic`, 빌드 `.builder-work/talent_v4/build.cjs`) · 슬롯 단계 `Data/SlotMilestoneTable.csv`(`PlayerGear.MileData`, 1칸 장비 단계 기준) · 은총 `GraceOptionTable.csv` · 유물 `RelicTable.csv` · 펫 `PetTable.csv`(`PlayerPet`, `PetEffect`) · 계정 레벨 `Account/AccountRules.mlua` |
| **판 밖 공격력 = 축별 곱**(2026-12-22) | 공용 식 `Account/PowerCalc.mlua`(`OutMulOf`·`AxisMul`·`Calc`). 판 안 `TowerRunManager.ActorAtk`·`OutAxes` = `A0` × (1 + 판 안 %) × Π 7축(장비·장신구·유물·축복·특성·펫·레벨 효과) (1 + `OutAxisRate` 0.42 × 축 안 `AtkPct`/100, 레벨 효과 축만 1.0). 새 판 밖 공격력 출처는 축에 넣어야 로비 전투력과 판 안 피해가 같다. 디버그 `DebugAtkSplit()`(탑), `DebugPowerDump()`(로비 `PlayerRoster`). 기록 `Docs/Plans/20261222-Growth-Feel.md`, 키 뜻 `Docs/Plans/20261212-Effect-Key-Unify.md` 3절 |
| 파티 전투력 판·전직 띠 | 값 `PlayerRoster.PartyPower`·`PowerData`(로비 맵에서만 0.5초마다) · 화면 `UI/PowerUILogic` + `ui/PowerUI`(강화창 초록 빛 판 C안, ▲N/▼N, 빌드 `.builder-work/power_ui_c/build_PowerUI.cjs --write`, 리소스 `output/ui/power_plate_c/`) · 전직 `PlayerRoster.PushTierUp` → `Account/LevelUpUILogic` `TierRow` · 캐릭터 공격력 식 `PlayerRoster.CharStat`(`Docs/Character-Skill-System.md`) |
| **공통 등급 사다리**(일반·레어·에픽·유니크·레전더리 이름·색, 스킬 제외, 초월 없음) | `Docs/UI-Design-System.md` 3-1절 · 기록 `Docs/Plans/20261212-Grade-Unify.md` |
| **효과 키 기준표**(같은 뜻은 한 키: EliteDmg·MesoPct·ClearHeal·CdReduce·Crit·Acc, 남긴 비슷한 키와 이유) | `Docs/Plans/20261212-Effect-Key-Unify.md` |
| **판 안 장비**(화면 이름 **탑 장비**. 카드 `gear` → 파티 공용 3칸 어깨 장식·벨트·신발, 같은 장비 강화 +1(최대 +2)·윗등급/같은 등급 교체·낮은 등급과 풀강은 진열 제외, 판이 끝나면 비움. **4단계(판 밖)**: 유니크·레전더리는 탑의 열쇠 뽑기(유물과 같은 뽑기, 절반이 탑 장비)에서 해금하고 부위마다 유니크 1·레전더리 1을 편성(안 고르면 자동)한 것만 판 상점에 나옴 · 39종 판 밖 레벨 0~10(같은 장비가 또 나오면 조각이 쌓여 저절로 오름, 판 안 수치 × (1 + 0.046 × 레벨), 가속만 지속 시간에 곱함) · 규칙 `Tower/RunGearRules`, 계정 값 `PlayerEngrave` `RunGear*`(유물 저장에 함께), 판 `FloorGearAllowed`·`FloorGearOutMul`, 도감·편성 화면 `Lobby/RunGearUILogic`(성장 > 유물 > [탑 장비]), 디버그 `PlayerEngrave.DebugRunGear*`·`TowerRunManager.DebugRunGearAll(레벨)` — 호출 글은 `Docs/Plans/20261226-Run-Gear-V2.md` 3.5절. 2026-12-26~27 개편 1~3단계: 일반·레어·에픽·**유니크**·**레전더리**(레전더리 12종은 표 `Proc` 열 + 원본 이펙트 — 용의 힘·불새·원소 폭주·과열·수호 골렘·빙결 갑주·결속·역전·폭풍 구름·유성·가속·메아리, 서버 묶음 '판 안 장비 3단계' `FloorGearTickLegend`·`FloorGearOnCast`·`FloorGearGolemTake`·`FloorGearBindShare`·`FloorGearAtkPct`·`FloorGearCdMul`·`FloorGearVisSync`/`VisClear`, 소환수는 엔티티 없이 붙인 반복 이펙트, 이펙트 RUID 는 속성 `GearFx*`. 유니크 9종은 표 `Proc` 열의 부가 효과 — 화염·맹독·연타·서리·가시 덩굴·궁지·돌격·추격·선봉, 서버 `FloorGearOnHit`·`FloorGearOnStruck`·`FloorGearOnKill`·`FloorGearTick`)) | 서버 `TowerRunManager.FloorGear*`(`FloorGearLoad`·`FloorGearCard`·`FloorGearPickTier`·`FloorGearMode`·`FloorGearBuy`·`FloorGearSweep`·`FloorGearRecalc`·`FloorGearClear`·`FloorGearStageClear`·`FloorGearAutoScore`, 디버그 `DebugFloorGear(id, 강화)`·`DebugFloorGearBuy(id)`·`DebugFloorGearRoll(n)`·`DebugFloorGearStage()`·`DebugFloorGearProc()`(효과·주기·골렘·지속 이펙트 한 줄)·`ShopDebugPut(칸, "gear", 등급)`) · 표 `Data/FloorGearTable.csv`(39행, Grade 0 일반·1 레어·2 에픽·3 유니크·4 레전더리) · 설정 `RunConfig` `FloorGear*` · HUD `Tower/FloorGearHUDLogic.mlua`(표 정의·효과 글·툴팁도 상점 카드와 같이 씀. 손으로 산 장비는 다른 카드와 같은 빛 구슬이 그 부위 칸으로 날아가 닿을 때 칸이 바뀐다 — `FlyFromCard`·`FlyArrive`, 구슬 `ui/FlyFxUI/Orb4~6`) · 칸 `ui/BattleHUD/GearSlots` 빌드 `.builder-work/floor_gear/build.cjs` → `.builder-work/run_gear_v2/build.cjs --write`(멱등) → 빈 칸 판 + 글자 그림 `.builder-work/gear_slot_label/build.cjs --write`(멱등, `FloorGearHUDLogic.EmptyRUID`·`EmptyLabelRUIDs`) → 차콜 판 + 등급 색 얇은 테두리(C안, 2026-12-28) `.builder-work/gear_slot_c/build.cjs --write`(멱등, 항상 마지막에) · 아이콘·이펙트 클립 `output/ui/run_gear_v2/manifest.json`(이펙트 만들기 `.builder-work/run_gear_v2/make_fx.py`) · 기록 `Docs/Plans/20261226-Run-Gear-V2.md`(옛 기록 `20261215-Floor-Gear.md`) |
| **별 = 구간 도달**(2026-12-27. ★1·★2·★3 = 10·20·30 스테이지 클리어, 깬 순간 기록·첫 달성 보상(다이아만, 층 첫 클리어 보상 없음), 구간 계단 난이도, 누적 별 상자 = 다이아 600 + 상자별 추가 보상 1종) | 서버 `TowerRunManager.StarCheckpoint`·`StarSegMul`·`StarOfStage` · 기록 `PlayerEngrave.RecordStarLevel`·`StarLevel`(저장 `OrbisStar` v2, 값 1·3·7) · 설정 `RunConfig` `StarStages`·`StarSegHpMul`·`StarSegAtkMul`·`StarFirstDia`·`StarFirstDiaPerFloor`·`StarChestDia`·`StarChestExtra`·`StarChestExtraLoopFrom`·`StarChestSwap` · 상자 규칙·지급 `PlayerEngrave.StarChestReward`·`ClaimStarUpTo` · 화면 `Tower/ResultPopupLogic`·`Lobby/RegionSelectLogic`·`Lobby/StarRewardLogic` · 디버그 `DebugClearStage(n)`·`PlayerEngrave.DebugStarSet(층, 별)`·`DebugStarChest(별 수, 받은 상자 수)`·`DebugStarOldSave(json)` · 기록 `Docs/Plans/20261227-Star-Checkpoints.md` |
| 판 안 알림·배너 | 머리 위 글자 `TowerRunManager.SetEnhanceMsg`(상점 판이면 `ShowPlayerText`) · 큰 순간 `Tower/BattleHUDLogic.ShowRuleBanner`(설명 없으면 낮은 배너 `SetBannerCompact`, 대기열 `EnqueueBanner`/`DrainBanners`, 바탕 차콜 panel_outer + 흰 글자 + 윗줄 Edge 초록=펫·금색=핵심 특성) |
| 스테이지 진행·정예 뒤 축복·돌발 사건 (정예 뒤 돌파 상점과 돌파석은 2026-12-28 꺼 둠: RunConfig `BookEnabled`·`StoneEnabled` 0, 코드·화면은 남김 — 이 줄의 돌파 상점 함수들은 지금 호출되지 않는다) | `Docs/Stage-Route-Portal-Design.md` · `TowerRunManager`(`PlanAfterStage`·`AfterRewards`·`OpenBook`·`RollStageEvent`·`GoNextStage`) · `Tower/RunShopUILogic.mlua`(`UpdateBook`·캐릭터 카드 고르기 `DrawPick`·`BookPickChar`·고른 캐릭터 칩 `UpdateBookPicked`, 서버 `RequestBookPick`·`DoBookPick` — 고르면 그 돌파 상점 동안 고정) · 화면 패치 `.builder-work/route_removal/build.cjs` → `.builder-work/book_pick/build.cjs`. 갈림길 포탈은 폐지(`Tower/TowerPortal.mlua` 는 펫 그림 전용) |
| 돌파·스킬 (공통 8종·전용 패시브 20개·묶음 함수 = `Tower/BreakLogic`, 고유 7·8번과 교체 15개 = `Tower/BreakNewLogic`, 설계 `Docs/Plans/20261230-Break-Expansion.md`) | `Data/SkillBreakTable.csv` · `CharSkillPoolTable.csv` · `SkillBuildTable.csv` |
| 전투 직업 | `Tower/HeroCombat` · `BishopCombat` · `JobCombat` |
| 카드 팝업(축복·보물 상자·돌파 선택 — 모두 새 카드 `Choice/BlessPick` + 위쪽 제목 `NewHeads`, 2026-12-27) | `Tarot/TarotLogic.mlua` (상점 판의 돌파 = 같은 스킬 카드 3장을 모으면 뜨는 **큰 붉은 돌파 카드**(2026-12-28, `RunConfig.BreakPickBig` 1 · 전투 중이면 스테이지 클리어 뒤 · 서버 `BigBreakQueue`·`BigBreakOpenNext`·`BigBreakPick` · 화면 `FillBreakCard`·`SetBreakBuild`(카드 = 빌드 아이콘·빌드 이름(타입)·보유 점)·`SetBreakHead`(제목 = 스킬 아이콘 + "〈스킬〉 돌파"), 이펙트 창 구성은 `BreakCardFx` 로 꺼 둠 · 바로 띄우기 `DebugBreakPick("H08")` · 0 이면 옛 하단 띠 방식. 규칙 = `Docs/Run-Shop-Redesign.md` "돌파 선택" 절, 카드 모양 = `Docs/UI-Design-System.md` 9절) · 보물 상자 바로 띄우기 `DebugOfferTreasure("meso,gear,heal")` · 축복 20종·시점(정예 5·10·15·20·25 클리어 뒤, 2026-12-28~ `BlessAfterStages`)·효과 키 = `Docs/Plans/20261225-Bless-20.md` · 전투 화면 고른 축복 줄(`BattleHUD` `Members/BlessRow`, 서버 `BlessOwned`, `BattleHUDLogic.UpdateBlessRow`) = 같은 문서 4-1절 · 이로운·해로운 효과 아이콘은 숨김(`GoddessStatusUILogic.ShowStatus` false) |
| 툴팁·아이콘·소리 | `Tooltip/TooltipLogic` · `UI/IconLogic` · `Game/UISoundLogic`(소리 키 표 = `Docs/UI/UI-Kit-Guide.md` "UI 소리 기준") |
| 상점 튜토리얼(새 유저 첫 판, 몬스터 등장 전 상점 띠 설명 3걸음) | 서버 `TowerRunManager.ShopTutNeed`/`ShopTutBegin`/`ShopTutEnd`/`RequestShopTutDone`(`ShopTutOn`, `RunConfig ShopTutTimeout`) · 화면 `Quest/EquipTutorialLogic.mlua`(걸음 21~23, `ShopTutTargets`) · 저장 `PlayerQuest.TutShop` · 디버그 `DebugShopTut()` · 문서 `Docs/Quest-System-Design.md` "상점 튜토리얼" |
| 닉네임(첫 입장 이름·랭킹 이름 읽기) | `Account/PlayerNickname.mlua`(`Nick`, 디버그 `DebugClearNick`) · `Account/NicknameLogic.mlua`(규칙·`GetNameAndWait`) · `Account/NicknameUILogic.mlua` · 기록 `Docs/Plans/20261215-Nickname.md` |
| 디버그 판·값 주입 | `DebugStartFloor(1)`·`PickBless(1)`·`DebugGiveBless("축복Id")`(전투·정비 중 바로 지급)·`DebugOfferBless()`(정비 중 축복 3택)·`DebugGod(true)`·`ShopDebugPut`. `DebugSetBonus`는 **다음 틱**에 들어가니 다음 스크립트에서 확인하거나 `_T.debugBonus`에 직접. 각 Plans 문서 "디버그 방법" 절 |
| 결과 보고 스크린샷 | `output/verification/<주제>/` |
| 미리보기 | `output/preview/` |

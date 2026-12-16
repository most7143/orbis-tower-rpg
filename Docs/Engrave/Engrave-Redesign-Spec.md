> 최신 기준: 2026-12-16 · 상태: 현재 유효 — **특성 4차 개편**([../Plans/20261216-Talent-V4-Branch.md](../Plans/20261216-Talent-V4-Branch.md)) 구현·Maker 확인 기준. 탭 3 × **길 3** × 4단 × 칸 2 = **72칸**, 길 안 **왼쪽 = 갈래 A, 오른쪽 = 갈래 B**(상반되는 두 방향), **4단 핵심은 같은 갈래 1~3단에 2칸 이상**, 계정 레벨 2마다 1점, 맞수 규칙 없음, 저장 키 `OrbisTalentV3`. 칸 이름·아이콘은 임시(설계 7절 표). 실제 효과는 `Data/TalentTable.csv`·`TalentRouteTable.csv`(`Character/PlayerTalent`)가 기준이고, `Data/EngraveTable.csv`(`Engrave/PlayerEngrave`)는 옛 각인 표. 판 안 효과가 어떻게 쓰이는지는 [../Run-Shop-Redesign.md](../Run-Shop-Redesign.md) 2-1절. 특성 해금 5층. 상태이상 엔진은 [../Plans/20261216-Status-Talent-V3.md](../Plans/20261216-Status-Talent-V3.md) A절.

# 특성(각인) 기준 (사용자 확정 2026-11-22, 2026-12-15 개편, 2026-12-16 3차·4차 개편)

용어: 코드·표 이름은 `각인`(`PlayerTalent`, `TalentTable`, 화면 `EngraveUI`)이고, 문서·화면의 새 이름은 **특성**이다. 둘은 같은 것이다. "루트"는 **길**, 길 안 왼쪽·오른쪽 열은 **갈래**라 부른다(표 열 이름 `Route`·`Col`은 그대로).

## 한 줄 규칙
"왼쪽과 오른쪽은 서로 다른 길, 핵심은 아래에서 더 많이 고른 쪽만 열린다." 단마다 둘 중 하나만 찍고(4단 포함), 4단 핵심 칸이 그 판의 플레이 방식을 정한다.

## 사용자 확정
- 성장창 각인 탭 왼쪽 영역 안에 **공격 / 방어 / 특수** 탭. 탭마다 **길 3개**(2026-12-16 4차).
- 길 하나 안에 **상반되는 두 갈래**: 예 공격 탭 상태이상 길 = 왼쪽 **지속 피해** / 오른쪽 **디버프**.
- 점수: **계정 레벨 몇 레벨마다 1점**(권장 2레벨 — `PlayerTalent.LvPerPoint`).
- 초기화: **항상 무료**(탭별·전체).
- 상태이상 길은 상태이상을 **부여하지 않고 강화**한다(부여는 직업 스킬·돌파).

## 공통 규칙
- 탭 3(공격 Atk / 방어 Def / 특수 Util) × 길 3 × 4단 × 칸 2. 1~3단 칸 최대 3레벨, 4단(핵심) 칸 1레벨. 짝 규칙으로 길당 최대 10점(전부 90점).
- 해금: 그 길에서 **그 단보다 아래 단에 쓴 점수** 2단 3 · 3단 6 · 4단 9(`err_tier`).
- **짝 규칙**: 같은 단 두 칸 중 하나만(`err_pair`).
- **갈래 핵심 규칙**: 4단 칸은 **같은 열(같은 갈래) 1~3단 중 `BranchNeed`(2)칸 이상**에 점수가 있어야 열린다(`err_branch`, 문구 "핵심은 같은 쪽 칸을 아래에 2개 이상 찍어야 열려요"). 4단 자체가 아래 9점을 요구하므로 4단이 열린 길에서는 항상 한쪽 핵심만 고를 수 있다. 순수(3:0)·혼합(2:1) 모두 같은 핵심. 판정 순서 `err_node` → `err_tier` → `err_branch`.
- 길 사이 맞수 규칙은 없다(3차의 `Rival`·`err_rival` 삭제).
- 길 보너스: 그 길 점수 합 4 · 7 · 10에서 자동 적용(갈래와 무관, `TalentRouteTable`, 열 이름은 Key5/Key10/Key15 그대로, 필요 점수는 `PlayerTalent.BonusNeed`·`EngraveUILogic.BonusNeed` "4,7,10").
- 총 점수: `PlayerTalent:TotalPoints()` = floor(`PlayerEngrave.AccountLevel` ÷ `LvPerPoint`)(계정 불러오기 전 0). 쓴 점수가 총점보다 많아도 판에는 그대로 반영하고 레벨업만 막는다. 계정 레벨업 띠에 점수가 늘면 특성 아이콘 + "+N"(`LevelUpUILogic.LayoutTalent`).
- 저장: `OrbisTalentV3` = `v=3;n=Id:레벨,...`. 옛 `OrbisTalentV1`·`V2`는 읽지도 지우지도 않는다(4차 때 모두 0점부터). 표에 없는 칸·모르는 키는 원문 보존(`unknownNodes`). 불러올 때 `PruneLevels`가 짝 위반(2번 칸, `refund pair`)과 해금·갈래가 깨진 칸(`refund locked node`)을 0으로 돌려 환급한다. 칸을 찍으면 2초 모아 저장, 초기화·창 닫기는 바로 저장.
- 판 반영: 판 시작 때 `PlayerTalent:TalentRunData()` → `TowerRunManager._T.talent`(키별 합)로 고정, `Bonus(키)`로 읽는다. 상태이상 키(`DotLv`·`HexLv`·`StatusLv`·`DotSpread` 등, `PlayerTalent.StatusKeys`)는 `TalentRunData().status`에 복사본(로그 `[VRF] talent status ...`).

## 길·갈래·칸 (Id = `길_단_칸`, 예 `Status_4_1`)
칸 72개의 이름·키·수치·설명은 설계 7절 표 = `Data/TalentTable.csv`(생성 `.builder-work/talent_v4/gen_tables.cjs --write`, 아이콘 RUID 직접 기입). 칸 열 `Col` 1 = 갈래 A(왼쪽), 2 = 갈래 B(오른쪽). 갈래 이름·설명은 `TalentRouteTable`의 `BranchA,BranchB,DescA,DescB`. 화면에서는 표 `Rule` 열이 1인 칸에 금색 얇은 테두리.

| 탭 | 길 `Route` | 갈래 A (왼쪽) → 핵심 | 갈래 B (오른쪽) → 핵심 | 길 보너스 4 / 7 / 10 |
|---|---|---|---|---|
| 공격 | 상태이상 `Status` | 지속 피해 → 역병 전이 `DotSpread` | 디버프 → 약점 간파 `HexMulti` | 상태이상 걸린 적 피해 4% / 상태이상 레벨 +1 `StatusLv` / 상태이상 걸린 적 피해 8% |
| 공격 | 타격 `Strike` | 빠른 손 → 폭풍 해방 `UltReset` | 한 방 → 그림자 암살 `FirstCrit` | 스킬 피해 4% / 궁극기 충전 10% / 방어율 무시 5% |
| 공격 | 사냥감 `Prey` | 무리 → 연쇄 처치 `KillSplash` | 거물 → 최후의 일타 `FinalDouble` | 발동 확률 2%p / 기본 공격 피해 6% / 공격력 3% |
| 방어 | 생존 `Guard` | 버티기 → 응징의 갑옷 `Thorns` | 피하기 → 그림자 반격 `EvadeCounter` | 정예·보스 받는 피해 −3% / 체력 50%↑ 받는 피해 −3% / 피해 무효 3% |
| 방어 | 회복 `Recover` | 흡혈 → 어둠의 치유 `CritHeal` | 방벽 → 축복의 방벽 `HitShield` | 체력 4% / 받는 회복 10% / 받는 피해 −2% |
| 방어 | 동료 `Party` | 합동 → 세 영웅의 맹세 `Trinity` | 결사 → 꺾이지 않는 의지 `LastStand` | 궁극기 충전 5% / 공격력 3% / 스킬 피해 5% |
| 특수 | 재물 `Wealth` | 모으기 → 복리 금고 `Compound` | 걸기 → 벼랑 끝 광기 `EdgeGold` | 판 시작 메소 +2 / 클리어 메소 +1 / 금색 메소 10% |
| 특수 | 운명 `Fate` | 풍요 → 축복의 손 `BlessDouble` | 안목 → 넓은 축복 `BlessFour` | 다시 뽑기 +1 `Reroll` / 금빛 축복 34% `BlessGold` / 돌파 메소 +1 |
| 특수 | 탐험 `Explore` | 보물 → 욕심쟁이 `TreasureTwo` | 장사 → 개업 대박 `OpenSale` | 무료 리롤 5% / 여신 효과 10% / 보물 포탈 30% `TreasurePortal` |

- 4차에서 새로 코드가 붙은 키: `StatusLv`(`StatusLogic.FinalLv`, 모든 상태이상 레벨 +v), `DotSpread`(`StatusLogic.OnMonsterDeath`, 쓰러질 때 남은 화상·출혈·독을 가장 가까운 적에게 같은 레벨로, 옮긴 것은 다시 안 옮음, `[VRF] status dot spread`), `KillSplash`(`TowerRunManager.KillSplashFrom`, 처치 때 가장 가까운 적에게 처치한 캐릭터 공격력 v% 범위 피해, 그 피해로 쓰러져도 연쇄 없음, `[VRF] talent kill splash`).
- 4차에서 특성 칸에서 빠진 것(설계 8절): 종류별 레벨 칸(화상·독·출혈·둔화… 레벨)은 갈래 전체 레벨(`DotLv`·`HexLv`)로 합침, 동료 길 앞줄·뒷줄(`FrontLine`·`BackLine`), 붉은 길(`TrialMore`·`TrialMesoUp`), 쿨타임 감각 `CritCd`. 키의 코드는 남겨 축복·유물·층 장비가 쓸 수 있다.

### 규칙 칸이 하는 일 (효과 키 → 코드)
모두 `TowerRunManager`의 `Talent*` 함수 묶음(`TalentLoadConfig`~`TalentBlessReroll`)에서 처리하고, 수치 손잡이는 `RunConfig.csv`(같은 이름 속성 기본값과 같음). 칸 이름·위치는 `TalentTable.csv`를 본다(아래 이름은 효과 이름). `Reroll`·`BlessGold`·`TreasurePortal`은 4차에서 길 보너스로 옮겼다.

| 칸 · 키 | 규칙 | 손잡이 |
|---|---|---|
| 재추첨 `Reroll` | 판 시작 `Rerolls` 횟수. **축복 카드(BLESS)와 돌파 상점이 함께 쓴다.** 축복에서 쓰면 지금 카드를 빼고 같은 장 수(3 또는 4)로 새로 뽑는다(`TalentBlessReroll` → `OfferBless`) | — |
| 한 장 바꾸기 `RerollOne` | `Rerolls` += v, 그리고 v > 0 이면(`RerollOneOn`) 축복 카드마다 오른쪽 아래에 작은 리롤 버튼(`CardN/Swap`). 누르면 다시 뽑기 1회로 그 카드만 새 축복(보인 카드·고른 축복 제외, `RequestRerollOne`), 그 카드만 위로 사라졌다 다시 올라온다. 횟수 0이면 비활성 그림 + 입력 차단 | — |
| 넓은 축복 `BlessFour` | 축복 카드를 낼 때마다 v% 확률로 4장(100 이상 확정, `OfferBless`). 4장이면 카드 간격 380 + 오른쪽으로 115 밀기(3장 이하는 463 그대로). 다시 뽑기는 장 수 유지 | `BlessFourCards` 4 |
| 덤 `FreeReroll` | 상점 판 시작에 무료 리롤 n회(`ShopFreeLeft`). 남아 있으면 리롤 가격 칸이 초록 0, 메소가 모자라도 리롤 가능. 황금 진열 k에 센다 | — |
| 깨달음 `BreakBoth` | 돌파 상점에서 확률로 두 장 모두(기존 키) | — |
| 축복 한 번 더 `BlessExtraStage` | 판마다 한 번 굴려 당첨이면 21스테이지 첫 몬스터 전에 축복 3택(100 이상 확정) | `BlessExtraStageNo` 21 |
| 금빛 축복 `BlessGold` | 축복을 고를 때마다 확률로 다음 스테이지 클리어 진열이 황금(돌파 상점 중이면 그다음) | — |
| 축복 강화 `BlessPower` | 고른 축복 수치 × (1 + v/100), `RerollCut` 제외 | — |
| 축복의 손 `BlessDouble` | 축복 3택에서 한 장 고르면 남은 카드로 한 장 더(사이에 다시 뽑기 가능), 배너 두 번. 물음표(우물) 축복에는 적용 안 함 | — |
| 개업 할인 `OpenSale` | 판에서 처음 사는 카드 n장 가격 −1(최소 0, 돌파·저금통 깨기 제외). 할인 가격은 카드에 초록 | `OpenSaleCut` 1 |
| 복리 `Compound` | 이자 상한 × 2(`TalentInterestCap`), 클리어 기본 메소 −2 | `CompoundCapMul` 2 · `CompoundMesoCut` 2 |
| 희생의 각오 `LowHpAtk` | 체력 50% 이하 공격력(축복 '희생의 각오'와 같은 이름·키·아이콘) | — |
| 피의 대가 `BloodPrice` | 클리어 메소 +v, 클리어 회복 −v×5%p | `BloodHealPer` 5 |
| 치유사 동행 `HealerAlly` · 결사대 `NoHealer` | 편성에 비숍이 있으면 `ClearHeal` += 치유사 동행, 없으면 `AtkPct` += 결사대 | — |
| 연계 `LinkDmg` | 다른 구성원의 스킬(지속 피해 제외)이 적중한 뒤 n초 안에 적중한 스킬의 최종 피해 × (1 + v/100) (`TalentLinkDmg`, `FinalDouble` 안) | `TalentLinkSec` 2 |
| 합동 훈련 `EvenGrowth` · 삼위일체 `Trinity` | 돌파할 때마다(`MarkBreakTaken`) 구성원별 돌파 수를 세어, 돌파한 구성원 1명당 `AtkPct` += 합동 훈련, 세 명 모두면 `AtkPct`·`UltGainPct` += 삼위일체 + 낮은 배너 "삼위일체" 한 번 (`TalentBreakNote`) | — |
| 보물 지도 `TreasureExtra` | 층마다 한 번 굴려 당첨이면 `TreasureStages`(9·16) 중 그 층 보물 방이 아닌 스테이지도 보물 방(`TalentTreasureMap`, HUD 진행 칸 금색 `TreasureMapStage`) | — |
| 보물 포탈 `TreasurePortal` | 정예 뒤 갈림길(상점·도박꾼·물음표)에 확률로 금빛 물음표 포탈 `chest` 추가 → 전투 없이 그 자리에서 보물 상자 3택, 끝나면 다음 스테이지로 (`TalentRouteKinds`·`TalentEnterChestRoom`). 포탈 4개면 첫 자리를 왼쪽으로 0.6 당기고 포탈 그림·터치 폭을 `PortalCrowdScale`(0.82)로 줄여 겹치지 않게. 오토 진행은 보물 포탈을 일반보다 먼저 고른다 | — |
| 욕심쟁이 `TreasureTwo` | 보물 상자 보상을 받은 뒤 남은 두 상자(열린 채 — 보상 그림·이름이 보임, `chestopen`)에서 한 번 더 고른다, 안내 "욕심쟁이!" (`TalentTreasureKeep`·`TalentTreasureAgain`) | — |
| 치명 회복 `CritHeal` | 치명타마다 최대 체력 v% 회복(`OnPlayerCrit`, 돌파 '치명 회복'과 같은 이름·키) | — |
| 가시 `Thorns` | 받은 피해의 v% 반사(피격 처리, 옛 각인 '가시'와 같은 이름·키·아이콘) | — |
| 장비 감정 `FloorGearEpic` | 층 장비 카드만의 높은 등급 %p(`FloorGearEpicAdd` = 이 값 + 10층마다 `FloorGearEpicPerTen`). 보물 지도(보물 방) ↔ 장비 감정(상점 장비) 짝 | — |
| 아슬아슬 `EdgeGold` | 메인 캐릭터가 쓰러지지 않은 채 체력 30% 이하로 스테이지를 깨면 그 클리어 진열 황금 + 낮은 배너 "아슬아슬" | `EdgeHpPct` 30 |

### 칸 Id
4차 개편부터 Id는 `길_단_칸`(예 `Status_1_1`, `Explore_4_2`)이고 저장 키도 새것(`OrbisTalentV3`)이라 3차 Id(`Dot_1_1` 등)·2차 Id(`Destroy11`·`Break5R` 등)는 새 저장에 나오지 않는다. 같은 V3 저장 안에서 칸의 효과를 크게 바꾸면 옛 레벨이 되살아나니, 그럴 때는 새 Id를 쓴다.

### 그 밖의 효과 연결
- 재물·운명·탐험 길의 숫자 칸은 하단 상점 판 경제 효과다: 다시 굴리기 = 돌파 상점 리롤 버튼(가격 0, `Rerolls` 1) · 무료 리롤 `ShopDiscount`(상한 `ShopFreeRerollCap` 50%) · 높은 등급 `ShopEpic` · 돌발 미션 `MysteryUp`.
- 금색 메소(아웃게임 재화)는 재물 길 10점 보너스 `GoldMesoPct`로 늘린다(`TowerRunManager.GiveGoldMeso`).
- 지속 피해·디버프 갈래는 상태이상을 걸지 않고 레벨·시간·피해만 올린다(부여는 스킬·돌파).
- 최후의 저항('꺾이지 않는 의지')은 메인 캐릭터만.

## 화면
- 성장창 각인 탭(`ui/EngraveUI` + `EngraveUILogic`): 탭 3 · **길 3열**(`Left/Route1~3`, 너비 360, x −724.32 / −346.32 / 31.68) · **4단** 트리(짝 ±90, 단 y 51.9 / −98.1 / −248.1 / −398.1). 3차의 `Route4`·맞수 사슬 `Left/Rival1·2`와 옛 `Node_5_1`·`Link4`는 지우지 않고 꺼 둠(같은 경로 재생성 금지). 빌드 `.builder-work/talent_v4/build.cjs --write`(멱등, UIBuilder만, 안전 여백 검사). 오른쪽에 선택 칸 설명·현재/다음 값·잠김 사유, 길 투자·보너스, 무료 초기화.
- **갈래 이름**: 길 머리 보너스 칩 아래, 왼쪽·오른쪽 열 위에 `RouteN/BranchA`·`BranchB`(글자 크기 20). 그 열 1~3단에 2칸 이상 찍히면 초록(`TextGood`), 아니면 회색(`TextSub`). 위 투명 버튼 `BranchAHit`·`BranchBHit` → 툴팁(갈래 이름 / 갈래 설명 / "핵심: 〈4단 칸〉 — 아래 2칸 이상").
- 갈래 때문에만 잠긴 핵심 칸은 잠금 덮개(글자 없음), 오른쪽 상세에 `err_branch` 문구 + "(현재 N칸)". 단 해금으로 잠긴 칸은 덮개 글자 "아래 N점".
- 점수 칸: `Right/PointsBox` "남은 점수 / 총 N", 위 투명 버튼 `Right/PointsBox/Hit` 툴팁 "계정 Lv 2마다 1점 · 다음 점수 Lv.N".
- 길 이름 툴팁: 이름 위 투명 버튼 `RouteN/NameHit` → 길 설명 + "왼쪽 〈A〉 / 오른쪽 〈B〉" + 4단 두 칸.
- 규칙 칸 표시: 칸마다 `RuleRing`(키트 `grade_unique` 얇은 금색). 표 `Rule`=1이면 켜고, 잠김·짝에 막힘이면 알파 0.45.
- 칸 설명의 설정값 자리표 `{c:키=기본값}`: `EngraveUILogic.ConfigText`가 `RunConfig` 값으로 바꾼다.
- 칸 아이콘은 임시(설계 7절 "아이콘" 열, 탭 안 중복 없음), `_IconLogic:Set`으로 넣는다. 계정 레벨업 띠의 특성 아이콘도 임시(`ui/LevelUpUI/Root/Band/Rewards/TalentIcon`).
- 판 안: 판 시작 첫 전투에 찍은 핵심 칸이 낮은 배너로 차례로 뜬다(`TalentCoreBanner` → `BattleHUDLogic`, 최대 4개).
- 확인 스크린샷: `output/verification/talent_v4/`.

## 후속 후보
칸 이름·아이콘 정식화, 핵심 조건 칸 수(`BranchNeed`)·몰입 보너스(설계 9절 손잡이) 조절, 동료 길 축 재검토(설계 13절).

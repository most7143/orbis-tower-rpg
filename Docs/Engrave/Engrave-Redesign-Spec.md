> 최신 기준: 2026-12-17 · 상태: 현재 유효 — **특성 5차(6길)**([../Plans/20261216-Talent-V4-Branch.md](../Plans/20261216-Talent-V4-Branch.md) 끝 "6길로 줄이기" 변경 기록) 구현·Maker 확인 기준. 탭 3 × **길 2** × 4단 × 칸 2 = **48칸**, 길 안 **왼쪽 = 갈래 A, 오른쪽 = 갈래 B**(상반되는 두 방향), **4단 핵심은 같은 갈래 1~3단에 2칸 이상**, 계정 레벨 2마다 1점, 맞수 규칙 없음, 저장 키 `OrbisTalentV4`. 칸 이름·아이콘은 임시(설계 7절 표). 실제 효과는 `Data/TalentTable.csv`·`TalentRouteTable.csv`(`Character/PlayerTalent`)가 기준이고, `Data/EngraveTable.csv`(`Engrave/PlayerEngrave`)는 옛 각인 표. 판 안 효과가 어떻게 쓰이는지는 [../Run-Shop-Redesign.md](../Run-Shop-Redesign.md) 2-1절. 특성 해금 5층. 상태이상 엔진은 [../Plans/20261216-Status-Talent-V3.md](../Plans/20261216-Status-Talent-V3.md) A절.

# 특성(각인) 기준 (사용자 확정 2026-11-22, 2026-12-15 개편, 2026-12-16 3차·4차 개편, 2026-12-17 6길)

용어: 코드·표 이름은 `각인`(`PlayerTalent`, `TalentTable`, 화면 `EngraveUI`)이고, 문서·화면의 새 이름은 **특성**이다. 둘은 같은 것이다. "루트"는 **길**, 길 안 왼쪽·오른쪽 열은 **갈래**라 부른다(표 열 이름 `Route`·`Col`은 그대로).

## 한 줄 규칙
"왼쪽과 오른쪽은 서로 다른 길, 핵심은 아래에서 더 많이 고른 쪽만 열린다." 단마다 둘 중 하나만 찍고(4단 포함), 4단 핵심 칸이 그 판의 플레이 방식을 정한다.

## 사용자 확정
- 성장창 각인 탭 왼쪽 영역 안에 **공격 / 방어 / 특수** 탭. 탭마다 **길 2개**(2026-12-17, 4차의 3개에서 줄임).
- 길 하나 안에 **상반되는 두 갈래**: 예 공격 탭 상태이상 길 = 왼쪽 **지속 피해** / 오른쪽 **디버프**.
- 점수: **계정 레벨 몇 레벨마다 1점**(권장 2레벨 — `PlayerTalent.LvPerPoint`).
- 초기화: **항상 무료**(탭별·전체).
- 상태이상 길은 상태이상을 **부여하지 않고 강화**한다(부여는 직업 스킬·돌파).

## 공통 규칙
- 탭 3(공격 Atk / 방어 Def / 특수 Util) × 길 2 × 4단 × 칸 2. 1~3단 칸 최대 3레벨, 4단(핵심) 칸 1레벨. 짝 규칙으로 길당 최대 10점(전부 60점, 포인트 최대 48점).
- 해금: 그 길에서 **그 단보다 아래 단에 쓴 점수** 2단 3 · 3단 6 · 4단 9(`err_tier`).
- **짝 규칙**: 같은 단 두 칸 중 하나만(`err_pair`).
- **갈래 핵심 규칙**: 4단 칸은 **같은 열(같은 갈래) 1~3단 중 `BranchNeed`(2)칸 이상**에 점수가 있어야 열린다(`err_branch`, 문구 "핵심은 같은 쪽 칸을 아래에 2개 이상 찍어야 열려요"). 4단 자체가 아래 9점을 요구하므로 4단이 열린 길에서는 항상 한쪽 핵심만 고를 수 있다. 순수(3:0)·혼합(2:1) 모두 같은 핵심. 판정 순서 `err_node` → `err_tier` → `err_branch`.
- 길 사이 맞수 규칙은 없다(3차의 `Rival`·`err_rival` 삭제).
- 길 보너스: 그 길 점수 합 4 · 7 · 10에서 자동 적용(갈래와 무관, `TalentRouteTable`, 열 이름은 Key5/Key10/Key15 그대로, 필요 점수는 `PlayerTalent.BonusNeed`·`EngraveUILogic.BonusNeed` "4,7,10").
- 총 점수: `PlayerTalent:TotalPoints()` = floor(`PlayerEngrave.AccountLevel` ÷ `LvPerPoint`)(계정 불러오기 전 0). 쓴 점수가 총점보다 많아도 판에는 그대로 반영하고 레벨업만 막는다. 계정 레벨업 띠에 점수가 늘면 특성 아이콘 + "+N"(`LevelUpUILogic.LayoutTalent`).
- 저장: `OrbisTalentV4` = `v=3;n=Id:레벨,...`. 옛 `OrbisTalentV1`·`V2`·`V3`은 읽지도 지우지도 않는다(4차·6길 개편 때마다 모두 0점부터). 표에 없는 칸·모르는 키는 원문 보존(`unknownNodes`). 불러올 때 `PruneLevels`가 짝 위반(2번 칸, `refund pair`)과 해금·갈래가 깨진 칸(`refund locked node`)을 0으로 돌려 환급한다. 칸을 찍으면 2초 모아 저장, 초기화·창 닫기는 바로 저장.
- 판 반영: 판 시작 때 `PlayerTalent:TalentRunData()` → `TowerRunManager._T.talent`(키별 합)로 고정, `Bonus(키)`로 읽는다. 상태이상 키(`DotLv`·`HexLv`·`StatusLv`·`DotSpread` 등, `PlayerTalent.StatusKeys`)는 `TalentRunData().status`에 복사본(로그 `[VRF] talent status ...`).

## 길·갈래·칸 (Id = `길_단_칸`, 예 `Status_4_1`)
칸 48개의 이름·키·수치·설명은 `Data/TalentTable.csv`(생성 `.builder-work/talent_v5/gen_tables.cjs --write`, 아이콘 RUID 직접 기입)가 기준이다. 칸 열 `Col` 1 = 갈래 A(왼쪽), 2 = 갈래 B(오른쪽). 갈래 이름·설명은 `TalentRouteTable`의 `BranchA,BranchB,DescA,DescB`. 화면에서는 표 `Rule` 열이 1인 칸에 금색 얇은 테두리.

| 탭 | 길 `Route` | 갈래 A (왼쪽) → 핵심 | 갈래 B (오른쪽) → 핵심 | 길 보너스 4 / 7 / 10 |
|---|---|---|---|---|
| 공격 | 상태이상 `Status` | 지속 피해 → 역병 전이 `DotSpread` | 디버프 → 죽음의 표식 `HexBurst` | 상태이상 걸린 적 피해 4% / 상태이상 레벨 +1 `StatusLv` / 상태이상 걸린 적 피해 8% |
| 공격 | 전투 `Combat` | 휩쓸기(잡몹 사냥 → 넓게 휩쓸기 → 회오리 일격) → 되감기 `CastRefund` | 일점 집중(거인 사냥 → 고독한 사냥 → 반토막 범위) → 넘치는 급소 `CritOverflow` | 공격 속도 4% `Speed` / 치명타 확률 4%p `Crit` / 공격력 3% |
| 방어 | 생존 `Guard` | 버티기 → 응징의 갑옷 `Thorns` | 피하기 → 그림자 반격 `EvadeCounter` | 정예·보스 받는 피해 −3% / 체력 50%↑ 받는 피해 −3% / 피해 무효 3% |
| 방어 | 회복 `Recover` | 흡혈 → 어둠의 치유 `CritHeal` | 방벽 → 축복의 방벽 `HitShield` | 체력 4% / 받는 회복 10% / 받는 피해 −2% |
| 특수 | 재물 `Wealth` | 모으기 → 복리 금고 `Compound` | 걸기 → 벼랑 끝 광기 `EdgeGold` | 판 시작 메소 +2 / 클리어 메소 +1 / 금색 메소 10% |
| 특수 | 운명 `Fate` | 풍요 → 축복의 손 `BlessDouble` | 안목 → 넓은 축복 `BlessFour` | 다시 뽑기 +1 `Reroll` / 금빛 축복 34% `BlessGold` / 돌파 메소 +1 |

- 4차에서 새로 코드가 붙은 키: `StatusLv`(`StatusLogic.FinalLv`, 모든 상태이상 레벨 +v), `DotSpread`(`StatusLogic.OnMonsterDeath`, 쓰러질 때 남은 화상·출혈·독을 가장 가까운 적에게 같은 레벨로, 옮긴 것은 다시 안 옮음, `[VRF] status dot spread`), `KillSplash`(`TowerRunManager.KillSplashFrom`, 처치 때 가장 가까운 적에게 처치한 캐릭터 공격력 v% 범위 피해, 그 피해로 쓰러져도 연쇄 없음, `[VRF] talent kill splash`).
- 4차에서 특성 칸에서 빠진 것(설계 8절): 종류별 레벨 칸(화상·독·출혈·둔화… 레벨)은 갈래 전체 레벨(`DotLv`·`HexLv`)로 합침, 동료 길 앞줄·뒷줄(`FrontLine`·`BackLine`), 붉은 길(`TrialMore`·`TrialMesoUp`), 쿨타임 감각 `CritCd`. 키의 코드는 남겨 축복·유물·층 장비가 쓸 수 있다.
- 6길 개편(2026-12-17)에서 빠진 것: 동료 길 전체(`LinkDmg`·`NoHealer`·`HealerAlly`·`LowHpAtk`·`EvenGrowth`·`LowHpReduce`·`Trinity`·`LastStand`), 탐험 길 전체(`MysteryUp`·`ShopXpUp`·`MysteryGain`·`ShopEpic`·`TreasureExtra`·`FloorGearEpic`·`TreasureTwo`·`OpenSale`, 보너스 `ShopDiscount`·`GoddessUp`·`TreasurePortal`), 옛 타격·사냥감 칸 중 `Speed`·`Crit`(전투 길 보너스로 옮김)·`DoubleHit`·`CritDmg`·`CdReduce`·`FirstHitDmg`·`AoeDmg`·`SingleDmg`. 키의 코드는 남겨 축복·유물·층 장비가 쓸 수 있다.

### 규칙 칸이 하는 일 (효과 키 → 코드)
모두 `TowerRunManager`의 `Talent*` 함수 묶음(`TalentLoadConfig`~`TalentBlessReroll`)에서 처리하고, 수치 손잡이는 `RunConfig.csv`(같은 이름 속성 기본값과 같음). 칸 이름·위치는 `TalentTable.csv`를 본다(아래 이름은 효과 이름). `Reroll`·`BlessGold`·`TreasurePortal`은 4차에서 길 보너스로 옮겼다.

| 칸 · 키 | 규칙 | 손잡이 |
|---|---|---|
| 재추첨 `Reroll` | 판 시작 `Rerolls` 횟수. **축복 카드(BLESS)와 돌파 상점이 함께 쓴다.** 축복에서 쓰면 지금 카드를 빼고 같은 장 수(3 또는 4)로 새로 뽑는다(`TalentBlessReroll` → `OfferBless`) | — |
| 한 장 바꾸기 `RerollOne` | `Rerolls` += v, 그리고 v > 0 이면(`RerollOneOn`) 축복 카드마다 오른쪽 아래에 작은 리롤 버튼(`CardN/Swap`). 누르면 다시 뽑기 1회로 그 카드만 새 축복(보인 카드·고른 축복 제외, `RequestRerollOne`), 그 카드만 위로 사라졌다 다시 올라온다. 횟수 0이면 비활성 그림 + 입력 차단 | — |
| 넓은 축복 `BlessFour` | 축복 카드를 낼 때마다 v% 확률로 4장(100 이상 확정, `OfferBless`). 4장이면 카드 간격 380 + 오른쪽으로 115 밀기(3장 이하는 463 그대로). 다시 뽑기는 장 수 유지 | `BlessFourCards` 4 |
| 덤 `FreeReroll` | 상점 판 시작에 무료 리롤 n회(`ShopFreeLeft`). 남아 있으면 리롤 가격 칸이 초록 0, 메소가 모자라도 리롤 가능. 황금 진열 k에 센다 | — |
| 깨달음 `BreakBoth` | 돌파 카드를 고를 때 확률로 다른 카드 한 장 더(기존 키) | — |
| 축복 한 번 더 `BlessExtraStage` | 판마다 한 번 굴려 당첨이면 20스테이지(정예)를 클리어한 직후 축복 3택(100 이상 확정. 2026-12-25: 축복 시점이 정예 클리어 뒤로 바뀌며 21 시작 전 → 20 클리어 뒤) | `BlessExtraStageNo` 20 |
| 운명 길 보너스 `BlessMeso` | 축복을 고를 때마다 34% 확률로 은메소 +5 (2026-12-31, 꺼진 황금 진열 효과 `BlessGold` 대신) | `BlessMesoGain` 5 |
| 축복 강화 `BlessPower` | 고른 축복 수치 × (1 + v/100). 제외(`BlessNoPowerKeys`): 가격 감소 `RerollCut`·지속 초 `OpenAtkSec`·스테이지 수 `NoInterestStages`·대가(`DmgTaken`·`CoinAtkDown`) | — |
| 축복의 손 `BlessDouble` | 축복 3택에서 한 장 고르면 남은 카드로 한 장 더(사이에 다시 뽑기 가능), 배너 두 번. 물음표(우물) 축복에는 적용 안 함 | — |
| 복리 `Compound` | 이자 상한 × 2(`TalentInterestCap`), 클리어 기본 메소 −2 | `CompoundCapMul` 2 · `CompoundMesoCut` 2 |
| 피의 대가 `BloodPrice` | 클리어 메소 +v, 클리어 회복 −v×5%p | `BloodHealPer` 5 |
| 치명 회복 `CritHeal` | 치명타마다 최대 체력 v% 회복(`OnPlayerCrit`, 돌파 '치명 회복'과 같은 이름·키) | — |
| 가시 `Thorns` | 받은 피해의 v% 반사(피격 처리, 옛 각인 '가시'와 같은 이름·키·아이콘) | — |
| 벼랑 끝 광기 `EdgeMeso` | 메인 캐릭터가 쓰러지지 않은 채 체력 30% 이하로 스테이지를 깨면 은메소 +5 (2026-12-31, 옛 `EdgeGold`) | `EdgeHpPct` 30 |
| 운명의 카드 `SpecialSooner` | 특수 카드가 진열 교체 v번 빨리 나온다(10 → 최소 7, `TowerRunManager.SurpriseEvery`). 리롤 버튼의 진행 표시도 같이 바뀐다 | `SurpriseRollEvery` 10 |
| 세 장의 행운 `TwinSkill` | 스킬 카드를 살 때 2/4/6% 확률로 같은 카드 한 장 더(`TalentTwinSkill`). 덤 카드에는 다시 굴리지 않고, 최대인 전용 패시브는 넘어간다 | — |
| 전투 길 `NormalDmg`·`EliteDmg`·`ExtraTargets`·`FewTargetDmg` | 일반 몬스터 피해 % / 정예·보스 피해 % / 범위 대상 +N마리(`TalentAoeCount`) / 맞은 적 1마리면 +v%, 2마리면 절반(`RelicDamageBonus`) | — |
| 회오리 일격 `BasicAoe` · 반토막 범위 `HalfTargets` | 기본 공격이 주변 v마리에게도 같은 피해(`BasicSplash`, 총 1+v마리) / 범위 대상 수 절반(올림) + 범위 피해 +v% | — |
| 되감기 `CastRefund` · 넘치는 급소 `CritOverflow` | 스킬 시전 뒤 v% 확률로 그 스킬 재사용 대기 절반·쓴 마나 절반 환급(`TryCastRefund`, 우선 시전 제외) / 100% 넘은 치명타 확률 1%p마다 치명타 피해 +1%p(`ActorCritRaw`) | — |

### 칸 Id
4차 개편부터 Id는 `길_단_칸`(예 `Status_1_1`, `Combat_4_2`)이고 6길 개편 때 저장 키도 새것(`OrbisTalentV4`)이라 3차 Id(`Dot_1_1` 등)·2차 Id(`Destroy11`·`Break5R` 등)는 새 저장에 나오지 않는다. 같은 V4 저장 안에서 칸의 효과를 크게 바꾸면 옛 레벨이 되살아나니, 그럴 때는 새 Id를 쓴다.

### 그 밖의 효과 연결
- 재물·운명 길의 숫자 칸은 하단 상점 판 경제 효과다(이자·개업 할인·보물 방·특수 카드·축복·다시 뽑기).
- 금색 메소(아웃게임 재화)는 재물 길 10점 보너스 `GoldMesoPct`로 늘린다(`TowerRunManager.GiveGoldMeso`).
- 지속 피해·디버프 갈래는 상태이상을 걸지 않고 레벨·시간·피해만 올린다(부여는 스킬·돌파).

## 화면
- 성장창 각인 탭(`ui/EngraveUI` + `EngraveUILogic`): 탭 3 · **길 2열**(`Left/Route1~2`, 너비 440, x −586.32 / −106.32) · **4단** 트리(짝 ±90, 단 y 51.9 / −98.1 / −248.1 / −398.1). 4차의 `Route3`, 3차의 `Route4`·맞수 사슬 `Left/Rival1·2`와 옛 `Node_5_1`·`Link4`는 지우지 않고 꺼 둠(같은 경로 재생성 금지). 빌드 `.builder-work/talent_v4/build.cjs --write`(칸 배치) 다음 `.builder-work/talent_v5/build.cjs --write`(2열 위치, 멱등, UIBuilder만, 안전 여백 검사). 오른쪽에 선택 칸 설명·현재/다음 값·잠김 사유, 길 투자·보너스, 무료 초기화.
- **갈래 이름**: 길 머리 보너스 칩 아래, 왼쪽·오른쪽 열 위에 `RouteN/BranchA`·`BranchB`(글자 크기 20). 그 열 1~3단에 2칸 이상 찍히면 초록(`TextGood`), 아니면 회색(`TextSub`). 위 투명 버튼 `BranchAHit`·`BranchBHit` → 툴팁(갈래 이름 / 갈래 설명 / "핵심: 〈4단 칸〉 — 아래 2칸 이상").
- 갈래 때문에만 잠긴 핵심 칸은 잠금 덮개(글자 없음), 오른쪽 상세에 `err_branch` 문구 + "(현재 N칸)". 단 해금으로 잠긴 칸은 덮개 글자 "아래 N점".
- 점수 칸: `Right/PointsBox` "남은 점수 / 총 N", 위 투명 버튼 `Right/PointsBox/Hit` 툴팁 "계정 Lv 2마다 1점 · 다음 점수 Lv.N".
- 길 이름 툴팁: 이름 위 투명 버튼 `RouteN/NameHit` → 길 설명 + "왼쪽 〈A〉 / 오른쪽 〈B〉" + 4단 두 칸.
- 규칙 칸 표시: 칸마다 `RuleRing`(키트 `grade_unique` 얇은 금색). 표 `Rule`=1이면 켜고, 잠김·짝에 막힘이면 알파 0.45.
- 칸 설명의 설정값 자리표 `{c:키=기본값}`: `EngraveUILogic.ConfigText`가 `RunConfig` 값으로 바꾼다.
- 칸 아이콘은 임시(설계 7절 "아이콘" 열, 탭 안 중복 없음), `_IconLogic:Set`으로 넣는다. 계정 레벨업 띠의 특성 아이콘도 임시(`ui/LevelUpUI/Root/Band/Rewards/TalentIcon`).
- 판 안: 판 시작 첫 전투에 찍은 핵심 칸이 낮은 배너로 차례로 뜬다(`TalentCoreBanner` → `BattleHUDLogic`, 최대 4개).
- 확인 스크린샷: `output/verification/talent_v5/`(6길), `output/verification/talent_v4/`(4차).

## 후속 후보
칸 이름·아이콘 정식화, 핵심 조건 칸 수(`BranchNeed`)·몰입 보너스(설계 9절 손잡이) 조절.

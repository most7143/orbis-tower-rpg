> 최신 기준: 2026-12-16 · 상태: 현재 유효 — **특성 3차 개편**([../Plans/20261216-Status-Talent-V3.md](../Plans/20261216-Status-Talent-V3.md) B절) 구현 기준(Maker 확인 대기). 탭 3 × **길 4** × **4단** × 칸 2 = 96칸, **계정 레벨 2마다 1점**, **맞수 길**, 저장 키 `OrbisTalentV2`. 칸 이름·아이콘은 임시(설계 B-4 표). 실제 효과는 `Data/TalentTable.csv`·`TalentRouteTable.csv`(`Character/PlayerTalent`)가 기준이고, `Data/EngraveTable.csv`(`Engrave/PlayerEngrave`)는 옛 각인 표. 판 안 효과가 어떻게 쓰이는지는 [../Run-Shop-Redesign.md](../Run-Shop-Redesign.md) 2-1절. 특성 해금 5층. 상태이상(화상·독·출혈 / 둔화·약화·취약·기절) 엔진은 설계 A절 — 별도 구현.

# 특성(각인) 기준 (사용자 확정 2026-11-22, 2026-12-15 개편, 2026-12-16 3차 개편)

용어: 코드·표 이름은 `각인`(`PlayerTalent`, `TalentTable`, 화면 `EngraveUI`)이고, 문서·화면의 새 이름은 **특성**이다. 둘은 같은 것이다. 3차 개편부터 "루트"를 **길**이라 부른다(표 열 이름 `Route`는 그대로).

## 한 줄 규칙
"특성은 판의 규칙을 하나씩 바꾸는 곳이다. **단마다 둘 중 하나**만 찍고(4단 포함), 같은 탭 **맞수 두 길은 한쪽만 3단 이상**, 길 끝 핵심 칸이 그 판의 플레이 방식을 정한다."

## 사용자 확정
- 성장창 각인 탭 왼쪽 영역 안에 **공격 / 방어 / 특수** 탭. 탭마다 길 4개(맞수 짝 2개).
- 점수: **계정 레벨 몇 레벨마다 1점**(2026-12-16, 권장 2레벨 — `PlayerTalent.LvPerPoint`).
- 초기화: **항상 무료**(탭별·전체).
- 길 안에서 단마다 **둘 중 하나**(4단 포함).
- 상태이상 길은 상태이상을 **부여하지 않고 강화**한다(지속 피해 길 ↔ 디버프 길).

## 공통 규칙
- 탭 3(공격 Atk / 방어 Def / 특수 Util) × 길 4 × 4단 × 칸 2. 1~3단 칸 최대 3레벨, 4단(핵심) 칸 1레벨. 짝 규칙으로 길당 최대 10점(전부 120점).
- 해금: 그 길에서 **그 단보다 아래 단에 쓴 점수** 2단 3 · 3단 6 · 4단 9.
- **맞수 규칙**: 같은 탭 맞수 짝(`TalentRouteTable.Rival`)에서 한 길이 3단 이상(`RivalTier`)에 점수를 가지고 있으면 다른 길의 3단 이상은 잠긴다(`err_rival`, 화면 잠금 덮개 "맞수", 상세 "맞수 길 〈이름〉이 3단 이상에 찍혀 있어요"). 1·2단은 자유. `Rival` 열을 비우면 그 길은 맞수 규칙 없음.
- 길 보너스: 그 길 점수 합 4 · 7 · 10에서 자동 적용(`TalentRouteTable`, 열 이름은 Key5/Key10/Key15 그대로, 필요 점수는 `PlayerTalent.BonusNeed`·`EngraveUILogic.BonusNeed` "4,7,10").
- 총 점수: `PlayerTalent:TotalPoints()` = floor(`PlayerEngrave.AccountLevel` ÷ `LvPerPoint`)(계정 불러오기 전 0). 쓴 점수가 총점보다 많아도 판에는 그대로 반영하고 레벨업만 막는다. 계정 레벨업 띠에 점수가 늘면 특성 아이콘 + "+N"(`LevelUpUILogic.LayoutTalent`).
- 저장: `OrbisTalentV2` = `v=2;n=Id:레벨,...`. 옛 `OrbisTalentV1`은 읽지도 지우지도 않는다(3차 개편 때 모두 0점부터). 표에 없는 칸·모르는 키는 원문 보존(`unknownNodes`). 불러올 때 `FixLocked`가 맞수 위반(나중 Order 길의 3단 이상, 로그 `[VRF] talent refund rival <Id>`)·짝 위반(2번 칸, `refund pair`)·해금 깨진 칸(`refund locked node`)을 0으로 돌려 환급한다. 칸을 찍으면 2초 모아 저장, 초기화·창 닫기는 바로 저장.
- 판 반영: 판 시작 때 `PlayerTalent:TalentRunData()` → `TowerRunManager._T.talent`(키별 합)로 고정, `Bonus(키)`로 읽는다. 상태이상 키(`BurnLv`·`DotLv` 등)도 같은 길로 실리고 `TalentRunData().status`에 복사본(로그 `[VRF] talent status ...`).

## 길·칸 (Id = `길_단_칸`, 예 `Dot_1_1`)
칸 96개의 이름·키·수치·설명은 설계 문서 B-4 표 = `Data/TalentTable.csv`(생성 스크립트 `.builder-work/talent_v3/gen_tables.cjs --write`). 화면에서는 표 `Rule` 열이 1인 칸에 금색 얇은 테두리.

| 탭 | 길 A (Order) | 맞수 길 B | 길 A 보너스 4 / 7 / 10 | 길 B 보너스 4 / 7 / 10 |
|---|---|---|---|---|
| 공격 | 지속 피해 `Dot` (1) | 디버프 `Hex` (2) | 지속 피해 +5% / 지속 피해 레벨 +1 / 지속 피해 +10% | 디버프 시간 +10% / 디버프 레벨 +1 / 디버프 걸린 적 피해 +8% |
| 공격 | 가속 `Haste` (3) | 암살 `Assassin` (4) | 공격 속도 3% / 쿨타임 −3% / 궁극기 충전 10% | 치명타 2%p / 치명타 피해 10%p / 방어율 무시 5% |
| 방어 | 강인 `Tough` (1) | 회피 `Evasion` (2) | 체력 5% / 방어 10% / 받는 피해 −3% | 회피율 3% / 체력 50%↑ 받는 피해 −3% / 피해 무효 3% |
| 방어 | 회복 `Recover` (3) | 협공 `Counter` (4) | 처치 회복 1% / 받는 회복 10% / 흡혈 1% | 궁극기 충전 5% / 공격력 3% / 최종 피해 2배 3%p |
| 특수 | 재물 `Wealth` (1) | 도박 `Gamble` (2) | 판 시작 메소 +2 / 금색 메소 10% / 클리어 메소 +1 | 체력 50%↓ 공격력 10% / 리롤 황금 2%p / 클리어 황금 2%p |
| 특수 | 운명 `Break` (3) | 탐험 `Explore` (4) | 다시 뽑기 +1 / 돌파 선택지 +1 5%p / 돌파 메소 +1 | 무료 리롤 5% / 돌발 미션 5%p / 여신 효과 10% |

- 옛 광기 길은 없어졌다: 전투 칸(처형 `LowHpDmg`·거인 사냥 `EliteDmg`)은 암살로, 판 규칙 칸(피의 거래·도발의 포효·핏빛 전리품·벼랑 끝 광기)은 도박으로, 체력 50%↓ 공격력은 도박 길 보너스로.
- 옛 상태이상 길(부여형: 점화·불씨·긴 불길·연소 폭발·역병)은 지속 피해·디버프 두 길(강화형)로 바뀌었다. 특성에서 없어진 키: `StatusChance`·`BurnPct`·`StatusTime`·`BurnBurst`·`BurnVuln`·`StatusDmg`(유물 `StatusDmg`는 남음). → 옛 각인 화상(`TowerRunManager.TryTalentBurn`)은 확률 0이라 더 이상 터지지 않는다(코드 삭제는 상태이상 개발 때).
- **새 효과 키 18개**(코드 처리는 상태이상 엔진·`TowerRunManager` 몫, 아직 0 효과): `BurnLv` `PoisonLv` `BleedLv` `PoisonMax` `DotTimePct` `BurnNova` `PoisonSpread` `SlowLv` `WeakLv` `VulnLv` `StunLv` `HexDmg` `HexTimePct` `HexMulti` `HexBoss` `DotLv` `HexLv` `EvadeHeal`. 나머지 키는 모두 기존 `Bonus` 키.

### 규칙 칸이 하는 일 (효과 키 → 코드)
모두 `TowerRunManager`의 `Talent*` 함수 묶음(`TalentLoadConfig`~`TalentBlessReroll`)에서 처리하고, 수치 손잡이는 `RunConfig.csv`(같은 이름 속성 기본값과 같음). 아래 칸 이름은 2차 때 이름이고 3차 임시 이름·위치는 `TalentTable.csv`를 본다(키는 같음: 예 쿨타임 감각 → 가속 4단 '질풍 가속' `CritCd` 0.15, 가시 → 강인 4단 '응징의 갑옷' `Thorns` 30, 희생의 각오 → 도박 길 4점 보너스 `LowHpAtk`, 피의 대가·붉은 길 개척·붉은 전리품·아슬아슬 → 도박 길).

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
| 붉은 길 개척 `TrialMore` | 붉은 길 갈림길(7·13 뒤)에 17 → 22 → 27 뒤를 레벨 수만큼 더(다음이 일반 스테이지일 때) | `TrialMoreStages` 17\|22\|27 |
| 붉은 전리품 `TrialMesoUp` | 붉은 길 클리어 메소 배율 2 → 2 + v/100(내림) | — |
| 선봉 `FrontLine` · 후열 `BackLine` | 판 시작 편성(메인+동료 2)에서 사거리 1 이하 직업(히어로·바이퍼)이 2명이면 `DmgReduce` += 선봉, 그 밖(비숍·나이트로드·보우마스터)이 2명 이상이면 `Crit` += 후열 (`TalentPartyApply`) | `TalentMeleeRange` 1 |
| 치유사 동행 `HealerAlly` · 결사대 `NoHealer` | 편성에 비숍이 있으면 `ClearHeal` += 치유사 동행, 없으면 `AtkPct` += 결사대 | — |
| 연계 `LinkDmg` | 다른 구성원의 스킬(지속 피해 제외)이 적중한 뒤 n초 안에 적중한 스킬의 최종 피해 × (1 + v/100) (`TalentLinkDmg`, `FinalDouble` 안) | `TalentLinkSec` 2 |
| 합동 훈련 `EvenGrowth` · 삼위일체 `Trinity` | 돌파할 때마다(`MarkBreakTaken`) 구성원별 돌파 수를 세어, 돌파한 구성원 1명당 `AtkPct` += 합동 훈련, 세 명 모두면 `AtkPct`·`UltGainPct` += 삼위일체 + 낮은 배너 "삼위일체" 한 번 (`TalentBreakNote`) | — |
| 보물 지도 `TreasureExtra` | 층마다 한 번 굴려 당첨이면 `TreasureStages`(9·16) 중 그 층 보물 방이 아닌 스테이지도 보물 방(`TalentTreasureMap`, HUD 진행 칸 금색 `TreasureMapStage`) | — |
| 보물 포탈 `TreasurePortal` | 정예 뒤 갈림길(상점·도박꾼·물음표)에 확률로 금빛 물음표 포탈 `chest` 추가 → 전투 없이 그 자리에서 보물 상자 3택, 끝나면 다음 스테이지로 (`TalentRouteKinds`·`TalentEnterChestRoom`). 포탈 4개면 첫 자리를 왼쪽으로 0.6 당기고 포탈 그림·터치 폭을 `PortalCrowdScale`(0.82)로 줄여 겹치지 않게. 오토 진행은 보물 포탈을 일반보다 먼저 고른다 | — |
| 욕심쟁이 `TreasureTwo` | 보물 상자 보상을 받은 뒤 남은 두 상자(열린 채 — 보상 그림·이름이 보임, `chestopen`)에서 한 번 더 고른다, 안내 "욕심쟁이!" (`TalentTreasureKeep`·`TalentTreasureAgain`) | — |
| 쿨타임 감각 `CritCd` | 치명타마다 그 캐릭터 모든 재사용 대기 v초 감소(`OnPlayerCrit` → `ReduceCooldowns`, 돌파 '쿨타임 감각'과 같은 이름·키) | — |
| 치명 회복 `CritHeal` | 치명타마다 최대 체력 v% 회복(`OnPlayerCrit`, 돌파 '치명 회복'과 같은 이름·키) | — |
| 가시 `Thorns` | 받은 피해의 v% 반사(피격 처리, 옛 각인 '가시'와 같은 이름·키·아이콘) | — |
| 장비 감정 `FloorGearEpic` | 층 장비 카드만의 높은 등급 %p(`FloorGearEpicAdd` = 이 값 + 10층마다 `FloorGearEpicPerTen`). 보물 지도(보물 방) ↔ 장비 감정(상점 장비) 짝 | — |
| 아슬아슬 `EdgeGold` | 메인 캐릭터가 쓰러지지 않은 채 체력 30% 이하로 스테이지를 깨면 그 클리어 진열 황금 + 낮은 배너 "아슬아슬" | `EdgeHpPct` 30 |

### 칸 Id
3차 개편부터 Id는 `길_단_칸`(예 `Dot_1_1`, `Explore_4_2`)이고 저장 키도 새것(`OrbisTalentV2`)이라 옛 Id(`Destroy11`·`Break5R` 등)는 새 저장에 나오지 않는다. 같은 V2 저장 안에서 칸의 효과를 크게 바꾸면 옛 레벨이 되살아나니, 그럴 때는 새 Id를 쓴다.

빠진 효과 중 키가 다른 곳에 남은 것: `GoldStageUp`(장갑 단계·펫), `GoldLuck`·`ExtraPick`·`BreakMeso`(은총·유물·루트 보너스 등), `Mastery`·`Crit`·`AtkPct`(다른 효과). 2차에서 반격 루트가 빠져 `Evade`·`Bulwark`·`HitNullify`·`EvadeCounter`(회피·철벽·공격 무효·응수, 가시 `Thorns`는 다듬기에서 강인 4단으로 돌아옴)와 `MysteryLuck`(행운아)은 특성에서 나오지 않는다(코드·펫·직업 효과 쪽 키는 그대로). 3차에서 넓은 시야 `SkillKindUp`도 특성에서 빠졌다.

### 그 밖의 효과 연결
- 재물·운명·탐험 길의 숫자 칸은 하단 상점 판 경제 효과다: 다시 굴리기 = 돌파 상점 리롤 버튼(가격 0, `Rerolls` 1) · 무료 리롤 `ShopDiscount`(상한 `ShopFreeRerollCap` 50%) · 높은 등급 `ShopEpic` · 돌발 미션 `MysteryUp`.
- 금색 메소(아웃게임 재화)는 재물 3단 '금빛 손길'과 10점 보너스 `GoldMesoPct`로 늘린다(`TowerRunManager.GiveGoldMeso`).
- 지속 피해·디버프 길은 상태이상을 걸지 않고 레벨·시간·피해만 올린다(부여는 스킬·돌파, 설계 A-4).
- 최후의 저항('꺾이지 않는 의지')은 메인 캐릭터만.

## 화면
- 성장창 각인 탭(`ui/EngraveUI` + `EngraveUILogic`): 탭 3 · **길 4열**(`Left/Route1~4`, 너비 268·간격 286) · **4단** 트리(칸 104, 짝 ±70, 단 간격 150). 옛 5단 `Node_5_1`·`Link4`는 지우지 않고 꺼 둠. 빌드 `.builder-work/talent_v3/build.cjs --write`(멱등, Route3을 Route4로 복사 + 배치 + 안전 여백 검사). 오른쪽에 선택 칸 설명·현재/다음 값, 길 투자·보너스, 무료 초기화.
- 맞수 표시: 길 1·2 사이와 3·4 사이 이름 줄에 사슬(임시 잠금 그림) `Left/Rival1`·`Rival2`. 평소 회색, 한쪽이 3단 이상에 찍혀 있으면 빨강. 누르거나 올리면 툴팁 "맞수: A · B / 3단부터 한쪽만". 맞수로 잠긴 칸은 잠금 덮개 글자 "맞수".
- 점수 칸: `Right/PointsBox` "남은 점수 / 총 N", 위 투명 버튼 `Right/PointsBox/Hit` 툴팁 "계정 Lv 2마다 1점 · 다음 점수 Lv.N".
- 길 이름 툴팁: 이름 위 투명 버튼 `RouteN/NameHit`(256×44) → 길 설명 + 4단 두 칸 + 맞수 길.
- 규칙 칸 표시: 칸마다 `RuleRing`(키트 `grade_unique` 얇은 금색, 칸 크기 104). 표 `Rule`=1이면 켜고, 잠김·짝에 막힘이면 알파 0.45. (옛 빌드 `.builder-work/talent_polish/build.cjs`는 길 3개 시절 것 — 다시 돌리지 않는다)
- 칸 설명의 설정값 자리표 `{c:키=기본값}`: `EngraveUILogic.ConfigText`가 `RunConfig` 값으로 바꾼다.
- 칸 아이콘은 임시로 옛 칸 아이콘 재사용(설계 B-4 "아이콘" 열). 계정 레벨업 띠의 특성 아이콘도 임시(`ui/LevelUpUI/Root/Band/Rewards/TalentIcon`, 빌드 `.builder-work/talent_v3/levelup.cjs --write`).
- 판 안: 판 시작 첫 전투에 찍은 핵심 칸이 낮은 배너로 차례로 뜬다(`TalentCoreBanner` → `BattleHUDLogic`). 지금은 앞 3개(설계는 4개 — `TowerRunManager.TalentCoreBannerSend` 수정 대기).

## 후속 후보
칸 이름·아이콘 정식화(설계 12Route 문서 원칙), 상태이상 엔진 연결(설계 A절), 핵심 배너 4개, 회피 '한숨 돌리기'(`EvadeHeal`) 처리, 출발 선물(`StartLevel`) 규칙 칸 자리.

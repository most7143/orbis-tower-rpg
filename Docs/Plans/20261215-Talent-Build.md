> 작성: 2026-12-15 기획자 에이전트 · 상태: 착수 지시서 (사용자 자동 진행 지시 기간, 권장안으로 확정하고 근거를 남김)
> 관련: [../Engrave/Engrave-Redesign-Spec.md](../Engrave/Engrave-Redesign-Spec.md)(현재 특성 트리 기준) · [../Run-Shop-Redesign.md](../Run-Shop-Redesign.md) 2-1절(판 안 경제) · [../Stage-Route-Portal-Design.md](../Stage-Route-Portal-Design.md) · 같은 밤 설계 중 `Docs/Plans/20261215-Floor-Gear.md`(의존하지 않음)

# 특성(각인) 개편: "빌드를 만드는 특성"을 메인 재미로

## 0. 사용자 요구 (원문 요약)
- 특성 시스템을 게임의 **메인 재미**로 한다. 빌드를 짤 수 있는 기틀이 있어야 한다.
- 예: **스테이지 시작 카드 선택(축복 3택)에 리롤을 주는 특성** 같은 것.

용어: 코드·표 이름은 `각인`(`PlayerTalent`, `TalentTable`)이고 화면·문서의 새 이름은 **특성**이다. 이 문서에서 둘은 같은 것이다. 코드 이름은 바꾸지 않는다.

## 1. 목표와 설계 렌즈

**한 줄 규칙**: "특성은 숫자를 올리는 곳이 아니라 **판의 규칙을 하나씩 바꾸는 곳**이다. 단마다 둘 중 하나만 찍고(기존 짝 규칙), 루트 끝 핵심 칸 하나가 그 판의 플레이 방식을 정한다."

| 렌즈 | 답 |
|---|---|
| 도파민 | 핵심 칸 셋이 모두 **황금 진열·축복 두 장·붉은 길 대박** 같은 기존 대박 연출로 이어진다. "체력 30% 이하로 버티고 클리어 → 황금 진열 확정"(아슬아슬)처럼 위험을 넘긴 순간에 터지게 했다. |
| 전략적 선택 | 판 밖: 단마다 **숫자 칸 vs 규칙 칸** 중 하나(짝 규칙 그대로), 포인트(최고 층 수)가 모자라 핵심 칸은 1~2개만 → 빌드가 갈린다. 판 안: 축복 다시 뽑기를 지금 쓸지 돌파 상점에 남길지, 복리로 모을지 쓸지, 체력을 회복할지 메소를 받을지(피의 대가). 답이 상황마다 바뀐다. |
| 꾸준한 성장 | 포인트 = 클리어한 최고 층 수(그대로). 층을 하나 깰 때마다 새 규칙 칸 하나가 열린다. 매 판 결과가 다음 특성 선택으로 이어진다. |
| 깊지만 단순 | 새 화면·새 재화 없음. 기존 특성 창(`EngraveUI`)과 표 두 개(`TalentTable`·`TalentRouteTable`)만 바뀐다. 판 안 UI 변화는 **축복 카드 화면의 다시 뽑기 버튼 표시**와 **상점 가격 칸의 초록 숫자** 두 군데뿐. |

## 2. 사례 조사

| 게임 · 시스템 | 규칙 한 줄 | 재미 포인트 | 우리 게임에 옮기면 | 출처 |
|---|---|---|---|---|
| Hades · 밤의 거울(Mirror of Night) | 영구 특성마다 **두 갈래 중 하나만** 켤 수 있다(죽음 저항 ↔ 완고한 저항). '운명의 설득'은 축복 선택지를 바꾸는 주사위를 준다. | 선택지 자체를 조작하는 특성이 "내가 원하는 빌드"를 만들 확률을 올린다. 양자택일이 빌드 정체성을 만든다. | 이미 있는 **짝 규칙**(단마다 둘 중 하나)을 "숫자 vs 규칙" 대결로 쓴다. 운명의 설득 → **재추첨이 축복 3택에도 적용**. | [fextralife](https://hades.wiki.fextralife.com/Mirror+of+the+Night), [primagames](https://primagames.com/gaming/hades-guide-mirror-of-night-upgrades-fated-list-of-prophecies) |
| Hades · 운명의 권위(Fated Authority) | 다음 방 보상 종류를 주사위로 바꾼다. | 길(보상) 조작. | 2차: 갈림길에 보물 포탈을 더하는 '보물 지도'. | 같은 출처 |
| Vampire Survivors · 파워업(리롤·건너뛰기·추방) | 영구 강화로 레벨업 선택지 다시 뽑기·건너뛰기·풀에서 영구 제외 횟수를 산다. | 운을 "횟수"라는 자원으로 관리. 아끼다 결정적일 때 쓴다. | **다시 뽑기 횟수 하나(`Rerolls`)를 축복·돌파 상점이 함께 쓴다** → 언제 쓸지가 선택. | [altema 리롤](https://altema.jp/vampiresurvivors/reroll), [primagames 추방](https://primagames.com/tips/how-banish-works-in-vampire-survivors-explained) |
| Teamfight Tactics · 증강 리롤 | 증강 3택을 (세트에 따라) 판당 1번 또는 칸마다 1번 다시 뽑는다. | 3택 다시 뽑기는 오토배틀러에서 검증된 긴장 장치. | 축복 3택 다시 뽑기의 근거. 칸 하나만 다시 뽑기는 UI가 늘어 2차 후보. | [pcgamesn](https://www.pcgamesn.com/teamfight-tactics/tft-patch-13-3-hero-augments-rerolls), [LoL 위키](https://leagueoflegends.fandom.com/wiki/Augment_(Teamfight_Tactics)) |
| Balatro · 바우처 | 상점에서 사는 영구(그 판) 규칙 카드: 모든 카드 25% 할인 → 상위 바우처 50% 할인 등. | 숫자가 아니라 "상점 규칙"이 바뀌어 운영이 달라진다. | **개업 할인**(첫 카드 n장 −1), **덤**(무료 리롤 n회)처럼 상점 규칙을 바꾸는 특성. | [gameranx](https://gameranx.com/features/id/496552/article/balatro-every-voucher-explained/) |
| Rogue Legacy 2 · 영지 강화(건축가) | 영지 강화 중 일부는 능력치가 아니라 규칙(건축가: 성 구조 고정, 대신 금화 일부 떼감)을 바꾼다. | 대가가 붙은 규칙 변경이 기억에 남는다. | **복리**(이자 상한 2배, 대신 클리어 메소 −2), **피의 대가**(회복 대신 메소). | [Xbox Wire](https://news.xbox.com/en-us/2022/04/29/rogue-legacy-2-tips-and-tricks/), [gamersheroes](https://www.gamersheroes.com/game-guides/rogue-legacy-2-castle-upgrades-guide/) |
| Slay the Spire · 니오우의 축복 | 판 시작에 축복 몇 개 중 하나. 일부는 대가(최대 체력 감소 등)가 붙은 강한 보상. StS2는 카드 보상 다시 뽑기를 주는 고대 존재가 있다. | 판 시작 선택이 판 방향을 정한다. | 우리 **축복 3택**이 같은 자리. 특성으로 횟수(21스테이지 한 번 더)·장수(두 장 고르기)·세기(축복 강화)를 바꾼다. | [StS 위키 Neow](https://slaythespire.wiki.gg/wiki/Neow), [mobalytics StS2](https://mobalytics.gg/slay-the-spire-2/guides/ancients) |
| 로스트아크 · 각인(원한·저주받은 인형) | 피해 증가 대신 받는 피해 증가·회복 감소 같은 **대가 각인**. | 위험 감수형 빌드의 대표 사례. 단, 대가가 사실상 필수가 되면 선택이 사라진다는 비판도 있다. | **광기 루트**(희생의 각오·피의 대가·아슬아슬). 대가는 숫자 손잡이로 두어 필수가 되지 않게 조절. | [fextralife 원한](https://lostark.wiki.fextralife.com/Grudge), [invenglobal](https://www.invenglobal.com/articles/17112/is-the-grudge-engraving-really-mandatory-in-lost-ark-raids) |
| 디아블로 4 · 정복자 보드 | 보드마다 전설 노드 하나가 빌드 주제를 정하고, 그 앞의 희귀 노드들이 받친다. | "끝 노드 = 정체성" 구조. | 루트 5단 **핵심 칸 = 그 루트의 규칙 하나**, 1~4단은 그걸 받친다. | [maxroll](https://maxroll.gg/d4/resources/paragon-boards), [gamespot](https://Gamespot.Com/articles/diablo-4-paragon-board-glyphs-guide/1100-6514819/) |
| Dead Cells · 세 가지 두루마리(잔혹·전술·생존) | 판 안 강화를 세 색 중 어디에 몰지 고른다. 한 색에 몰수록 그 색 무기가 강해진다. | 소수의 축이 뚜렷한 플레이 차이를 만든다. | 빌드 축을 **3~4개로 좁게**: 운명(카드 조작)·재물(경제)·광기(위험), 2차 협공(직업 시너지). | [gamepressure](https://www.gamepressure.com/dead-cells/how-to-easily-get-a-good-build/zfb35e) |

조사 결론
1. 메인 재미가 되는 영구 성장은 **선택지 조작(다시 뽑기·장수·횟수)** 과 **대가 붙은 규칙**이 핵심이다(Hades·VS·Balatro·로스트아크).
2. 양자택일(Hades)과 끝 노드 정체성(디아블로 4)은 이미 우리 트리에 **짝 규칙·5단 핵심 칸**으로 있다. 구조는 그대로 두고 **칸 내용만** 바꾸면 된다.

## 3. 후보 비교 → 권장안

| 안 | 내용 | 장점 | 단점 |
|---|---|---|---|
| A. 숫자만 조정 | 지금 트리 유지, 수치만 올림 | 일 적음 | 요구(규칙 바꾸는 특성) 불충족 |
| B. 트리 전면 재구성 | 탭·루트·포인트 규칙을 새로(예: 축 4탭) | 자유도 최대 | UI 재제작, 저장 변환, 오늘 밤 불가 |
| **C. 틀 유지 + 루트 교체 (권장)** | 탭 3 × 루트 3 × 5단·짝 규칙·포인트 규칙·저장 키 그대로. **루트 4개를 "규칙 루트"로** 바꾸고, 단마다 "숫자 칸 vs 규칙 칸" 짝을 만든다 | 특성 창 배치 변경 없음, 저장 호환(칸 Id만 바꾸면 자동 환급), 오늘 밤 1차 가능 | 전투 루트(상태이상·가속·강인·회복)는 숫자 위주로 남음 → 2차에서 정리 |

**권장: C.** 근거: (1) 짝 규칙(2026-11-29)이 이미 Hades식 양자택일이라 그대로 "숫자 vs 규칙"이 된다. (2) 포인트가 최고 층 수(현재 최대 약 25~30)라 핵심 칸(루트 12점 필요)은 1~2개만 찍힌다 → 핵심 칸이 곧 빌드 정체성. (3) `PlayerTalent.Decode`는 표에 없는 칸 Id를 `unknownNodes`로 보관만 하고 사용 포인트(`TabPoints`)에 세지 않으므로 **칸 Id를 바꾸면 별도 코드 없이 포인트가 돌아온다**.

## 4. 권장안 상세

### 4-1. 빌드 축 (1차 3개 + 2차 1개)

| 축 | 루트(탭) | 플레이가 어떻게 달라지나 | 핵심 칸(5단) |
|---|---|---|---|
| **운명 — 카드 조작** | 돌파 루트 자리(특수) → 이름 '운명' | 축복 3택·돌파 상점을 다시 뽑고, 축복을 더 자주·더 세게·더 많이 받는다. "고르는 재미" 빌드. | **축복의 손**: 축복 3택에서 2장을 고른다 |
| **재물 — 운·경제** | 재화 루트(특수) → 이름 '재물' | 판 초반 할인으로 빨리 굴리고, 핵심 칸이면 이자를 두 배로 모은다. "모을까 쓸까" 빌드. | **복리**: 이자 상한 2배, 대신 클리어 기본 메소 −2 |
| **광기 — 위험 감수** | 파괴 루트 자리(공격) → 이름 '광기' | 체력이 낮을수록 강하고, 붉은 길을 더 자주·더 비싸게 탄다. 아슬아슬하게 깨면 대박. | **아슬아슬**: 메인 캐릭터가 쓰러지지 않고 체력 30% 이하로 스테이지를 깨면 그 클리어 진열이 황금 |
| 협공 — 직업 시너지 (2차) | 반격 루트 자리(방어) → 이름 '협공', 탭 이름 '방어 → 파티' | 대표 직업 몰빵 vs 세 직업 고루. | 삼위일체(7절) |

나머지 루트(상태이상·가속·강인·회복·탐험)는 1차에 그대로 둔다. 탐험은 2차에 규칙 칸으로 바꾼다(7절).

### 4-2. 칸 표 (1차) — 굵은 칸이 새 규칙 칸

규칙: 칸 수치 = 레벨당 수치 × 레벨, 1~4단 칸 최대 3레벨, 5단 1레벨. **바뀐 칸은 새 Id(옛 Id + `R`)**, 그대로인 칸은 옛 Id 유지. 옛 Id는 앞으로 다른 효과에 **다시 쓰지 않는다**(저장에 보관된 옛 레벨이 되살아남).

**운명** (Route `Break` 유지, 이름 '운명', 설명 "다시 뽑기·축복")
| 단 | 칸 1 (Col 1) | 칸 2 (Col 2) |
|---|---|---|
| 1 | `Break11` 재추첨 — `Reroll` 1/레벨: 다시 뽑기 +{v}회 (**이제 축복 3택에도 쓰임**, Id 유지·설명만 변경) | **`Break12R` 덤** — `FreeReroll` 2/레벨: 판 시작 무료 리롤 {v}회 |
| 2 | **`Break21R` 깨달음** — `BreakBoth` 5/레벨: 돌파 상점에서 {v}% 확률로 두 장 모두 (기존 키, 코드 변경 없음) | **`Break22R` 축복 한 번 더** — `BlessExtraStage` 34/레벨: 21스테이지에도 {v}% 확률로 축복 3택 (100 이상 확정) |
| 3 | **`Break31R` 금빛 축복** — `BlessGold` 34/레벨: 축복을 고르면 {v}% 확률로 다음 클리어 진열이 황금 | `Break32` 넓은 시야 — `SkillKindUp` 5/레벨 (유지) |
| 4 | `Break41` 다시 보기 — `Reroll` 1/레벨 (유지, 설명은 재추첨과 같게) | **`Break42R` 축복 강화** — `BlessPower` 20/레벨: 축복 효과 +{v}% |
| 5 | **`Break5R` 축복의 손** — `BlessDouble` 1: 축복 3택에서 2장을 고른다 | |

**재물** (Route `Wealth`, 이름 '재물')
| 단 | 칸 1 | 칸 2 |
|---|---|---|
| 1 | `Wealth11` 알뜰 — `InterestMax` 1 (유지) | `Wealth12` 시작 자금 — `StartMeso` 2 (유지) |
| 2 | `Wealth21` 저금 습관 — `PiggyGrowUp` 1 (유지) | **`Wealth22R` 개업 할인** — `OpenSale` 2/레벨: 판에서 처음 사는 카드 {v}장 가격 −1 (최소 0) |
| 3 | `Wealth31` 큰손 — `StageMeso` 1 (유지) | `Wealth32` 금빛 손길 — `GoldMesoPct` 5 (유지) |
| 4 | `Wealth41` 황금 돼지 — `PiggyBigUp` 2 (유지) | `Wealth42` 도매가 — `ShopXpUp` 1 (유지) |
| 5 | **`Wealth5R` 복리** — `Compound` 1: 이자 상한 2배, 클리어 기본 메소 −2 | |

(옛 `Wealth22` 눈썰미 `GoldStageUp`·`Wealth5` 대박 `GoldLuck`은 특성에서 빠진다. 두 키는 장갑 단계·은총·유물·펫에 남아 계속 쓰인다.)

**광기** (Route `Destroy` 유지, 이름 '광기', 설명 "낮은 체력·붉은 길")
| 단 | 칸 1 | 칸 2 |
|---|---|---|
| 1 | `Destroy11` 날카로움 — `AtkPct` 2 (유지) | **`Destroy12R` 희생의 각오** — `LowHpAtk` 8/레벨: 체력 50% 이하일 때 공격력 +{v}% (축복 '희생의 각오'와 같은 이름·키·아이콘, 코드 변경 없음) |
| 2 | **`Destroy21R` 피의 대가** — `BloodPrice` 1/레벨: 스테이지 클리어 메소 +{v}, 대신 클리어 회복 −{v}×5%p | `Destroy22` 치명 일격 — `CritDmg` 8 (유지) |
| 3 | **`Destroy31R` 붉은 길 개척** — `TrialMore` 1/레벨: 붉은 길 갈림길 +{v}곳 (17 → 22 → 27스테이지 뒤) | `Destroy32` 처형자 — `LowHpDmg` 5 (유지) |
| 4 | `Destroy41` 보스 사냥꾼 — `EliteDmg` 8 (유지) | **`Destroy42R` 붉은 전리품** — `TrialMesoUp` 50/레벨: 붉은 길 클리어 메소 ×2 → ×(2 + {v}/100) |
| 5 | **`Destroy5R` 아슬아슬** — `EdgeGold` 1: 체력 30% 이하로 클리어하면 그 클리어 진열 황금 | |

(옛 `Destroy12` 정밀·`Destroy21` 숙련·`Destroy31` 파괴력·`Destroy42` 무자비·`Destroy5` 섬멸은 빠진다. 섬멸 `FinalDouble` 코드는 남겨 두고 2차 협공 루트 후보.)

루트 보너스(`TalentRouteTable`): 운명·재물은 그대로. 광기는 `AtkPct 3 / LowHpAtk 10 / AtkPct 5`(10점만 바꿈, 라벨 "체력 50% 이하일 때 공격력 +{v}%"). Name·Desc 변경: `Destroy` → 광기 "낮은 체력·붉은 길", `Break` → 운명 "다시 뽑기·축복".

### 4-3. 효과별 규칙·코드 연결 (1차)

모두 `TowerRunManager`에서 `Bonus(키)`로 읽는다(각인 값은 판 시작 때 `_T.talent`에 고정). 새 수치 손잡이는 `RunConfig.csv`에 같은 이름 줄 + 속성 기본값(둘을 같게).

| # | 칸 · 키 | 규칙 | 걸 자리 (함수·상태) | 손잡이 (`RunConfig`) |
|---|---|---|---|---|
| R1 | 재추첨·다시 보기 `Reroll` | 판 시작 `Rerolls = floor(Bonus("Reroll"))`(지금과 같음). **`RunState == "BLESS"`에서도 1회 써서 축복 3장을 다시 뽑는다**(지금 보인 3장은 가능하면 빼고). 돌파 상점 다시 굴리기와 같은 횟수를 나눠 씀. | 서버 `RequestReroll`: 상태 조건에 `BLESS` 추가 → `OfferBless(exclude)`(지금 `ChoiceIds` 1~3을 제외 목록으로, 남은 후보가 3 미만이면 제외 없이). 클라 `TarotLogic.OnReroll`·`UpdateReroll`의 상태 조건에 `BLESS` 추가(버튼·"다시 뽑기 (n)" 그대로) | — |
| R2 | 덤 `FreeReroll` | 판 시작에 무료 리롤 n회. 남아 있으면 리롤 가격 칸이 초록 "0", 쓰면 1 줄어듦. 무료 리롤도 황금 k에 센다. | `ShopBeginRun`에서 `@Sync ShopFreeLeft = floor(Bonus("FreeReroll"))`. `ShopReroll`: 확률 무료 판정 **전에** `ShopFreeLeft > 0`이면 `freeHit = true`, 1 감소, `ShopFreeRerollSeq` +1. `RunShopUILogic.DrawRerollCostColor` 쪽에서 `ShopFreeLeft > 0`이면 가격 "0" 초록 | — |
| R3 | 깨달음 `BreakBoth` | 기존 규칙(돌파 상점에서 확률로 두 장) 그대로 | 코드 변경 없음 | — |
| R4 | 축복 한 번 더 `BlessExtraStage` | 판마다 한 번 굴려, 당첨이면 21스테이지 첫 몬스터 전에 축복 3택 | `MaybeOfferBless`: `BlessStages` 판정에 더해 `self.Stage == BlessExtraStageNo`이고 판에서 처음이면 `RandomDouble()*100 < Bonus("BlessExtraStage")` | `BlessExtraStageNo` 21 |
| R5 | 금빛 축복 `BlessGold` | 축복을 고를 때마다 확률로 **다음 스테이지 클리어 진열이 황금**(이미 황금이면 그대로) | `PickBless` 끝에서 당첨 시 `_T.goldNext = true`. `ShopStageClear`의 `gold` 판정: `gold = gold or (_T.goldNext and ShopBreakSkill == "")`, 쓰면 `_T.goldNext = nil`. `GoldEnabled` 0이면 무시 | — |
| R6 | 축복 강화 `BlessPower` | 고른 축복의 수치 × (1 + v/100). `RerollCut`(정수 가격 감소)은 제외 | `PickBless`의 `Eff1/Eff2` 적용 줄: `v = v * (1 + Bonus("BlessPower")/100)` (`RerollCut` 제외) | — |
| R7 | 축복의 손 `BlessDouble` (핵심) | 축복 3택에서 한 장 고르면 남은 2장이 그대로 남아 **한 장 더** 고른다(그 사이 다시 뽑기 가능 — 새 3장). 축복 배너는 두 번. | `PickBless`: 적용 뒤 `Bonus("BlessDouble") > 0`이고 이번 제안에서 첫 선택이면(`_T.bless.second[Stage]` 없음) → 표시, 고른 칸 `ChoiceIds` 비우기, `ChoiceSeq` +1, `RunState` "BLESS" 유지, `return`(몬스터 생성·길 이동 안 함). 두 번째 선택은 지금 흐름 그대로. 오토(`AutoPickCard`)는 두 번 고름. 보물 상자 축복(`ApplyRandomBless`)에는 적용 안 함 | — |
| R8 | 개업 할인 `OpenSale` | 판에서 처음 사는 카드 n장 가격 −1(최소 0). 저금통 깨기·돌파 카드는 세지 않음 | `ShopBeginRun`에서 `@Sync ShopSaleLeft = floor(Bonus("OpenSale"))`. `ShopBuy`: 가격 `cost = max(0, c.cost - OpenSaleCut)`(남았을 때), 메소 판정도 이 값, 사면 1 감소. `RunShopUILogic.DrawCard`(가격 글자·살 수 있음 판정, 1025·1083줄 근처)와 `TryFailCard`(336줄)가 같은 할인 가격을 쓰고 할인 중이면 가격 글자 초록 | `OpenSaleCut` 1 |
| R9 | 복리 `Compound` (핵심) | 이자 상한 ×2(예: 10 → 20, 보유 200까지 셈), 대신 클리어 기본 메소 −2(최소 0) | 이자 상한 계산을 새 함수 `ShopInterestCap()` 하나로 모아 `ShopStageClear`와 `ShopUpdateInterestCap`이 함께 쓴다: `(ShopInterestMax + Bonus("InterestMax")) × (Compound면 CompoundCapMul)`. `ShopStageClear`의 `base`에 `- CompoundMesoCut` | `CompoundCapMul` 2 · `CompoundMesoCut` 2 |
| R10 | 희생의 각오 `LowHpAtk` | 기존 키(축복과 같음) | 코드 변경 없음(3440·10087줄에서 이미 읽음) | — |
| R11 | 피의 대가 `BloodPrice` | 클리어 메소 +v, 클리어 회복 −v×5%p(최소 0) | 스테이지 끝 블록(`OnUpdate` 안, "stage clear heal" 로그 근처 9668줄): `healPct -= BloodHealPer * Bonus("BloodPrice")`. `ShopStageClear`의 `base += floor(Bonus("BloodPrice"))` | `BloodHealPer` 5 |
| R12 | 붉은 길 개척 `TrialMore` | 붉은 길 갈림길이 `TrialAfter`(7·13) 외에 앞에서부터 v곳 더 | `OfferRoute`의 `TrialAfter` 반복에 `TrialMoreStages` 앞 `floor(Bonus("TrialMore"))`개를 더해 판정(다음이 일반 스테이지일 때만 열리는 지금 조건 그대로) | `TrialMoreStages` "17,22,27" |
| R13 | 붉은 전리품 `TrialMesoUp` | 붉은 길 클리어 메소 배율 2 → 2 + v/100 (내림) | `ShopStageClear`: `if self.TrialStage then base = math.floor(base * (2 + Bonus("TrialMesoUp")/100)) end` | — |
| R14 | 아슬아슬 `EdgeGold` (핵심) | 메인 캐릭터가 쓰러지지 않은 채 체력 `EdgeHpPct`% 이하로 스테이지를 깨면 그 클리어 진열이 황금(횟수 제한 없음). 배너 "아슬아슬"(설명 없는 낮은 배너) | 스테이지 끝 블록에서 `ReviveDowned`·회복 **전에** `_T.edgeClear = Bonus("EdgeGold") > 0 and not IsDown(메인) and PlayerHp <= PlayerMaxHp * EdgeHpPct/100`. `ShopStageClear`의 `gold`에 `or _T.edgeClear`(돌파 상점 중 제외), 당첨이면 `_BattleHUDLogic:ShowRuleBanner` 낮은 배너 + 기존 황금 연출 | `EdgeHpPct` 30 |

**판 안 수치 감(기대값, 처음 값)**
- 클리어 무료 진열 황금 기본 확률은 1%(+장갑 등). 금빛 축복 3레벨 = 축복 2회(1·11) → 판당 황금 2번 확정, 축복 한 번 더·축복의 손과 겹치면 최대 6번.
- 아슬아슬: 클리어 회복이 15%라 체력이 낮게 유지되기 쉬운 정예·후반 구간에서 판당 2~5번 예상. 너무 자주면 `EdgeHpPct` 30 → 20.
- 복리: 클리어 수입이 약 5~10 + 이자라 모으기만 하면 15스테이지 전후에 200에 닿는다 → 이자 20/스테이지. 대신 그동안 카드를 덜 사서 전투가 약하다. 너무 세면 `CompoundCapMul` 1.5.
- 덤 3레벨 6회 = 12메소(리롤 2) 상당, 개업 할인 3레벨 6장 = 6메소 상당. 시작 메소 5와 비교해 판 초반 템포를 바꾸는 크기.

### 4-4. 화면 (배치 변경 없음)
- **특성 창**: `ui/EngraveUI` + `EngraveUILogic` 그대로. 루트 이름·칸 이름·설명·아이콘은 표에서 읽으므로 표만 바뀐다. 규칙 칸을 숫자 칸과 구분하는 것은 **칸 테두리 색**(규칙 칸 = 파랑 선택 계열이 아닌 **금색 테두리 하나**)으로만 — 1차는 선택 사항, 시간이 없으면 생략.
- **축복 카드 화면**: `TarotLogic`의 기존 다시 뽑기 버튼(`rerollBtn`)이 BLESS에서도 보인다. 글자 "다시 뽑기 (n)" 그대로.
- **하단 상점**: 리롤 가격 칸 초록 "0"(덤), 카드 가격 초록(개업 할인). 새 글자 없음.
- 칸 설명은 오른쪽 상세 영역·툴팁(`_TooltipLogic`)에만. 칸 위에 글자를 늘리지 않는다.

### 4-5. 칸 아이콘 후보 (원본 메이플 스킬 아이콘)
원본 위치: `/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Resources/Skill/_Canvas/<직업>.img/skill/<스킬ID>/icon.png` (이름 확인: `_Strings/Skill.xml`). MSW RUID는 개발자가 `msw-search`로 찾고, 고른 뒤 원본·MSW 썸네일을 나란히 `output/preview/talent_build_icons.png`로 만든다. 못 찾으면 원본 PNG를 올리고, 그것도 안 되면 표의 기존 RUID를 임시로 쓰고 빠진 목록을 보고한다.

| 칸 | 후보 스킬 (ID · 원본 경로) | 이유 |
|---|---|---|
| 덤 | 더블 럭키 다이스-원모어찬스 (5120043 · `512.img/skill/5120043`) | "한 번 더" 주사위 |
| 깨달음 | 기존 `Break5` 아이콘 그대로 (`ccc5ef2e6715474ab1ffc69a8c8561a8`) | 같은 이름·효과 |
| 축복 한 번 더 | 미스틱 도어 (2311002 · `231.img/skill/2311002`) | 다시 열리는 문 |
| 금빛 축복 | 홀리 심볼 (2311003 · `231.img/skill/2311003`) | 금빛 축복 |
| 축복 강화 | 어드밴스드 블레스 (2321005 · `232.img/skill/2321005`) | 축복 강화 |
| 축복의 손 | 프레이 (400021003 · `40002.img/skill/400021003`) | 핵심 칸, 기도 |
| 개업 할인 | 스틸 (4200017 · `420.img/skill/4200017`) | 싸게 얻기 |
| 복리 | 픽 파킷 (4211003 · `421.img/skill/4211003`) | 메소 |
| 희생의 각오 | 축복 '희생의 각오' 아이콘 그대로 (`8a0b0d445b0448eb8265cb123245b38f`, `BlessTable`) | 같은 이름은 같은 그림 |
| 피의 대가 | 리인카네이션 (1320016 · `132.img/skill/1320016`) | 피·대가 |
| 붉은 길 개척 | 인레이지 (1120010 · `112.img/skill/1120010`) | 붉은 분노 |
| 붉은 전리품 | 크리티컬 리인포스 (400031023 · `40003.img/skill/400031023`) | 붉은 보상 |
| 아슬아슬 | 블러드 피스트 (400011038 · `40001.img/skill/400011038`) | 핵심 칸, 벼랑 끝 일격 |

## 5. 구현 범위

### 5-1. 바꿀 파일
| 파일 | 내용 |
|---|---|
| `RootDesk/MyDesk/Data/TalentTable.csv` (+ `.userdataset`은 Maker가 맞춤) | 4-2절 칸 교체(14칸: 새 Id 12 + 설명만 바뀐 `Break11`·`Break41`) |
| `RootDesk/MyDesk/Data/TalentRouteTable.csv` | `Destroy`·`Break` 이름·설명, 광기 10점 보너스 |
| `RootDesk/MyDesk/Data/RunConfig.csv` | `BlessExtraStageNo`·`OpenSaleCut`·`CompoundCapMul`·`CompoundMesoCut`·`BloodHealPer`·`TrialMoreStages`·`EdgeHpPct` |
| `RootDesk/MyDesk/Tower/TowerRunManager.mlua` | 4-3절 표의 함수들. 새 `@Sync`: `ShopFreeLeft`·`ShopSaleLeft`(integer). 새 속성 7개(위 `RunConfig` 키와 같은 이름·기본값). `ShopLoadConfig`(또는 설정 읽는 곳)에서 읽기. 핵심 지점 `[VRF]` 로그 |
| `RootDesk/MyDesk/Tarot/TarotLogic.mlua` | `OnReroll`·`UpdateReroll` 상태 조건에 `BLESS` |
| `RootDesk/MyDesk/Tower/RunShopUILogic.mlua` | 리롤 가격 초록 0(덤), 카드 할인 가격(개업 할인) |
| `RootDesk/MyDesk/Character/PlayerTalent.mlua` | 코드 변경 없음(아래 저장 절 참고). 단, `TalentMsgText` 등 손댈 필요 없음 |
| 문서 | 구현 뒤 `Docs/Engrave/Engrave-Redesign-Spec.md` 루트 표·`Docs/Run-Shop-Redesign.md` 2-1절 키 표·`Docs/README.md`·`Archive/As-built.md` 갱신 |

`.ui` 변경 없음(빌더 작업 없음).

### 5-2. 저장 데이터 (`OrbisTalentV1`) 호환
- 저장 키·형식·포인트 규칙(최고 층 수)·무료 초기화 **그대로**.
- 바뀐 칸은 새 Id라, 옛 Id 레벨은 `Decode`에서 `unknownNodes`로 원문 보관만 되고 사용 포인트에 세지 않는다 → **자동 환급**. 옛 Id가 빠져 위 단 칸이 해금 조건을 잃으면 `FixLocked`가 그 칸도 0으로 돌려 환급한다(로그 `[VRF] talent refund locked node ...`).
- 주의: 옛 Id(`Destroy12`·`Destroy21`·`Destroy31`·`Destroy42`·`Destroy5`·`Break12`·`Break21`·`Break22`·`Break31`·`Break42`·`Break5`·`Wealth22`·`Wealth5`)는 **영구 결번**. 다른 칸에 다시 쓰면 보관된 옛 레벨이 그대로 되살아난다.
- 환급 알림 화면은 만들지 않는다(남은 포인트 숫자가 늘어난 것으로 충분, 글자 최소 원칙). 필요하면 2차.

### 5-3. 구현 순서 (오늘 밤 1차)
1차-A (반드시, 리롤 계열 포함 8개): R1 재추첨(축복) · R2 덤 · R7 축복의 손 · R14 아슬아슬 · R9 복리 · R5 금빛 축복 · R3 깨달음(표만) · R10 희생의 각오(표만)
1차-B (시간 되면, 4개 + UI 2): R4 축복 한 번 더 · R6 축복 강화 · R8 개업 할인(+상점 가격 표시) · R11 피의 대가 · R12 붉은 길 개척 · R13 붉은 전리품

1차-B를 못 하면 **표에 넣지 않는다**(효과 없는 칸을 보이지 않게). 그때 빈 짝 칸은 옛 칸을 임시로 유지(옛 Id 그대로 = 환급 없음)하고 구현 기록에 적는다.

## 6. 완료 조건 (테스터가 Maker에서 확인)

공통 준비: 로비에서 `PlayerTalent:DebugTalentRaw()`로 원문을 받아 두고, 테스트 뒤 `DebugTalentRestore(원문)`으로 되돌린다. 칸 설정은 `DebugTalentSet("Id:레벨,...")`(해금 검사 없음), 판은 `DebugStartFloor(1)`. 디버그 판은 저장·지급 없음. 값 확인은 `[VRF]` 로그(`talent run data` 한 줄에 키=값).

1. **저장 호환**: 옛 칸이 섞인 원문(예: `v=1;n=Destroy11:3,Destroy21:3,Destroy32:1,Break12:2`)을 저장소에 넣고 다시 불러오면 `Destroy21`·`Break12`는 사용 포인트에 세지 않고 원문에 그대로 남는다. `Destroy32`(3단, 아래 단 6점 필요)는 아래 단이 3점뿐이라 `talent refund locked node Destroy32` 로그와 함께 0이 된다 → `TalentSpent` = 3.
2. **특성 창**: 공격 탭 첫 루트 이름이 '광기', 특수 탭 둘째 루트가 '운명'. 새 칸 아이콘·이름이 보이고 짝 규칙(같은 단 다른 칸에 포인트가 있으면 막힘)이 그대로 동작. 스크린샷 `output/verification/talent_build/tree_atk.png`·`tree_util.png`.
3. **R1** `Break11:3` → 판 시작 로그 `rerolls=3`. 1스테이지 축복 3택에 "다시 뽑기 (3)" 버튼이 보이고, 누르면 카드 3장이 바뀌고 `(2)`가 된다. 그 판의 돌파 상점 다시 굴리기 횟수도 같이 줄어 있다. 스크린샷 `bless_reroll_before.png`·`after.png`.
4. **R2** `Break12R:2` → 상점 리롤 가격 칸이 초록 0, 리롤 4번 동안 메소가 줄지 않고 5번째부터 2씩 준다.
5. **R7** `Break5R:1`(+필요 칸) → 축복 3택에서 1장 고르면 2장이 남은 채 다시 고르기 상태(`RunState` BLESS), 두 번째를 고르면 전투 시작. 로그 `bless taken` 2번, 두 축복 효과가 `Bonus`에 모두 들어감.
6. **R14** `Destroy5R:1` → 메인 체력을 30% 이하로 만든 뒤(`maker_execute_script`로 `PlayerHp` 설정) 웨이브를 끝내면(`DebugClearWave`) 클리어 진열이 금테 + 배너 "아슬아슬". 체력 50%면 황금이 아니다(1% 기본 확률 제외 — `GoldStageChance` 0으로 두고 확인).
7. **R9** `Wealth5R:1` → 보유 메소 150으로 클리어 시 이자 15(복리 없으면 10), 일반 스테이지 기본 메소 3(5−2). 이자 칩 상한 표시 20.
8. **R5** `Break31R:3` → 축복을 고른 다음 스테이지 클리어 진열이 금테(`GoldStageChance` 0으로 두고 확인).
9. **R3·R10** 표만: `Break21R:3` → 판 시작 로그 `BreakBoth=15`, `Destroy12R:3` → `LowHpAtk=24`.
10. (1차-B) **R4** `Break22R:3` → `Stage = 21`로 두고 `MaybeOfferBless()` 호출 시 축복 3택이 뜬다. **R6** `Break42R:3` → 분노의 축복을 고르면 `Bonus("AtkPct")`에 24(15×1.6)가 더해진다. **R8** `Wealth22R:1` → 첫 두 장 가격이 1 낮게 초록으로 보이고 그 값으로 사진다. **R11** `Destroy21R:3` → 클리어 회복 로그 `pct=0`(15−15), 기본 메소 +3. **R12** `Destroy31R:1` → 17스테이지 뒤 갈림길에 붉은 길. **R13** `Destroy42R:2` → 붉은 길 일반 클리어 기본 메소 5 × 3 = 15.
11. **회귀**: 특성을 모두 비운 판에서 축복 3택에 다시 뽑기 버튼이 없고(`Rerolls` 0), 상점 가격·이자·황금 확률이 지금과 같다. 빌드 오류 0건(`maker_build_logs`).

## 7. 후속 범위 (2차 이후)
- **탐험 루트 규칙화**: 3단 '축복'(이름이 축복 시스템과 겹침) → **보물 지도** `TreasureExtra`(그 층 보물 방 한 번 더, `TreasureStages`의 다른 값도 보물), 핵심 행운아 → **욕심쟁이** `TreasureTwo`(보물 상자 2개 열기, `PickTreasure`·`GrantTreasure` 뒤 TREASURE로 한 번 더). 정예 뒤 갈림길에 **보물 포탈 추가**(`OfferRoute`의 `{shop, deal, mystery}`에 확률로 `treasure`, 포탈 4개 배치 `PortalXs` 보강). Hades '운명의 권위' 참고.
- **축복 카드 4장**(`ChoiceIds["4"]`, `TarotLogic` 카드 4번째 + `ui` 빌더 작업). TFT식 **카드 한 장만 다시 뽑기**도 같은 작업 때 검토.
- **협공 루트**(반격 자리, 탭 이름 '방어 → 파티'): 전공(1번 칸 직업 스킬 카드 가중치 +%) vs 고른 성장(스킬 배운 구성원 1명당 파티 공격력 +%) / 연계(다른 구성원 스킬 직후 3초 내 내 스킬 피해 +%) / 합동 훈련(돌파 상점에 다른 구성원 돌파 섞임 확률) / 섬멸(`FinalDouble` 재배치) / 핵심 **삼위일체**: 세 구성원이 모두 돌파를 1번 이상 하면 파티 공격력·궁극기 충전 +25%. Dead Cells 색 축 참고.
- **판 안 장비 연결**(`20261215-Floor-Gear.md`가 구현된 뒤): 탐험 2단 '보물 사냥' 짝으로 **장비 감정** `FloorGearUp`(판 안 장비 높은 등급 확률 +%p). 그 시스템은 `Bonus("FloorGearUp")`를 읽기만 하고, 특성 쪽은 키 이름만 정한다 → 서로 의존 없음.
- **특성 해금 층 검토**: 지금 5층(`UnlockTable` Engrave, Q018). 메인 재미라면 3층으로 당기는 안을 사용자에게 묻는다(가이드 퀘스트 순서와 함께).
- 전투 루트(상태이상·가속·강인·회복)의 단마다 "숫자 vs 규칙" 짝 정리.
- 특성 창 규칙 칸 금색 테두리(1차에서 생략했다면).

## 8. 구현 기록
2026-12-15 개발자. 1차-A 8개 + 1차-B 6개 모두 구현.

### 바꾼 파일
- `RootDesk/MyDesk/Tower/TowerRunManager.mlua` — 속성(`BlessExtraStageNo`·`OpenSaleCut`·`CompoundCapMul`·`CompoundMesoCut`·`BloodHealPer`·`TrialMoreStages`·`EdgeHpPct`·`TalentEdgeIcon`, `@Sync ShopFreeLeft`·`ShopSaleLeft`)과 `Talent*` 함수 묶음(`TalentValue` 바로 아래: `TalentLoadConfig`·`TalentRunReset`·`TalentShopBegin`·`TalentInterestCap`·`TalentStageMeso`·`TalentHealCut`·`TalentTrialMul`·`TalentTrialExtra`·`TalentUseFree`·`TalentSaleCost`·`TalentEdgeCheck`·`TalentGoldClaim`·`TalentExtraBless`·`TalentBlessMul`·`TalentBlessGold`·`TalentBlessAgain`·`TalentBlessReroll`). 기존 함수는 호출 한 줄씩만 끼움: `LoadRunConfig` 끝, `RequestReroll`(BLESS 허용), `StartRun`, `MaybeOfferBless`, `OfferBless`(지금 3장 제외), `PickBless`(배율·금빛 축복·축복의 손), 스테이지 끝(아슬아슬 판정·클리어 회복 감소), `OfferRoute`(붉은 길 추가 스테이지), `ShopStageClear`(이자 상한·기본 메소·붉은 길 배율·확정 황금), `ShopUpdateInterestCap`, `ShopBeginRun`, `ShopReroll`(덤), `ShopBuy`(개업 할인).
- `RootDesk/MyDesk/Tarot/TarotLogic.mlua` — 다시 뽑기 버튼·요청을 BLESS 상태에서도(카드 고르는 연출 중엔 막음).
- `RootDesk/MyDesk/Tower/BattleHUDLogic.mlua` — 축복 배너를 줄(`_T.blessBanners`)로 바꿔 축복의 손 두 장이 차례로 뜸.
- `RootDesk/MyDesk/Tower/RunShopUILogic.mlua` — 덤이 남으면 리롤 가격 초록 0·버튼 활성, 개업 할인 카드 가격 초록(`TalentCardCost`·`TalentCostColor`).
- `Data/TalentTable.csv`(13칸 교체, Break11·41 설명), `Data/TalentRouteTable.csv`(광기·운명·재물 이름, 광기 10점 = 희생의 각오 10), `Data/RunConfig.csv`(위 7개 키).
- 화면·맵·모델 파일 변경 없음.

### 문서와 다르게 한 것
- 옛 운명(돌파) 칸 실제 내용이 4절 표와 조금 달랐다(옛 Break12 = 비전서 수집가 등). 자리(Id)는 문서대로 바꿨고 재추첨(Break11)·넓은 시야(Break32)·다시 보기(Break41)만 남았다. 빠진 옛 키(`ExtraPick`·`BreakMeso`·`GoldTripleUp`)는 루트 보너스·다른 출처에서 계속 읽는다.
- 이자 상한 계산을 `TalentInterestCap` 한 곳으로 모음(`ShopInterestCap`은 같은 이름 `@Sync` 속성이 있어 함수 이름을 바꿈).
- 축복 한 번 더: 21스테이지 첫 진입 때 판마다 한 번 굴림(`_T.blessExtraRolled`). 34%/레벨, 100 이상이면 확정.
- 아슬아슬은 메인 캐릭터가 쓰러지지 않은 채일 때만. 배너는 기존 `AccBannerMsg` 낮은 배너 재사용.

### 아이콘
원본 스킬 아이콘의 MSW RUID를 찾아 썼다(미리보기 `output/preview/talent_build/talent_build_icons.png`). 개업 할인(스틸 4200017)은 MSW에 없어 원본 PNG를 올림 → `00000001b7003300b6209f1575a8c8bc`(미리보기 이미지에는 아직 "없음"). 몇 개는 같은 스킬의 옛 그림.

### 알려진 한계
- 오토 구매는 덤·개업 할인을 판단에 넣지 않는다(가격은 맞게 내지만 "무료라서 더 리롤"하지 않음).
- 칸 설명의 30%·×5 같은 수치는 글자에 고정(`RunConfig`를 바꾸면 설명도 손으로 고쳐야 함).
- 축복 카드에 보이는 수치는 기본값(축복 강화 배율 적용 전). 실제 효과에는 배율이 들어간다.
- 테스트 계정은 성장창 탭이 퀘스트 해금으로 잠겨 있어 `_EngraveUILogic:Open()`을 직접 불러 확인했다.

### 확인 (2026-12-15 01:44~01:48, Maker, 디버그 값 사용)
| 항목 | 결과 | 근거 |
|---|---|---|
| 빌드 오류 | 통과 | `maker_build_logs` error 0, 실행 중 `attempt to`·`LEA-` 0 |
| 1 저장 호환 | 통과 | `v=1;n=Destroy11:3,Destroy21:3,Destroy32:1,Break12:2` → `refund locked node Destroy32`, spent=3 |
| 2 특성 창 | 통과 | `output/verification/talent_build/tree_atk.png`·`tree_util.png` (광기·운명·재물, 축복의 손 설명) |
| 3 R1 재추첨 | 통과 | Rerolls 4(3 + 운명 5점), "다시 뽑기 (4)" → 3장 모두 바뀌고 (3). `bless_reroll_before.png`·`bless_reroll_after.png` |
| 4 R2 덤 | 통과 | 무료 2회 뒤 메소 0이라 세 번째 거절, 리롤 가격 0·버튼 활성 `shop_free_sale.png` |
| 5 R7 축복의 손 | 통과 | 첫 선택 뒤 BLESS·2장 남음 `bless_double_second.png`, 두 번째 뒤 FIGHT |
| 6 R14 아슬아슬 | 통과 | hp 546/2733 → `edge gold`, 클라이언트 `rule banner 아슬아슬`, 금테 진열 `edge_gold.png` |
| 7 R9 복리 | 통과 | 상한 (10+3)×2 = 26, `TalentStageMeso(5)` = 6(5 − 2 + 피의 대가 3) |
| 8 R5 금빛 축복 | 통과 | `bless gold p=102 hit=true` → 다음 클리어 `bless gold used`, 그다음 클리어는 황금 아님 |
| 9 R3·R10 | 통과 | 판 시작 `LowHpAtk=34`(24 + 광기 10점 10). 깨달음은 표·키만 |
| 10 1차-B | 통과(함수 값) | R4 21스테이지 `TalentExtraBless` 처음 true·다시 false, R6 배율 1.6, R8 `open sale cost=1->0`, R11 회복 감소 15, R12 `,17,22,27`, R13 배율 3.5 |
| 11 회귀 | 일부 | 특성 없는 판은 따로 돌리지 않음(새 키가 모두 0이면 기존 식과 같게 작성) |
| 원상 복구 | 완료 | 특성 원문 `v=1;n=Affliction12:3,Affliction21:3`로 되돌림(재확인), 닉네임은 원래 없던 상태로 `DebugClearNick` |


## 8-2. 2차 구현 기록
2026-12-15 02시 개발자. 7절 중 **탐험 루트 규칙화**와 **협공 루트**를 구현. 축복 카드 4장·한 장만 다시 뽑기는 미룸(아래).

### 넣은 칸 (새 Id, 옛 Id는 결번)
| 탭·루트 | 칸 Id | 이름 · 효과 키 | 레벨당 | 아이콘(원본 스킬) |
|---|---|---|---|---|
| 방어·협공 1단 | `Counter11R` | 선봉 `FrontLine` — 근거리(히어로·바이퍼) 2명이면 받는 피해 −v% | 2 | 하이퍼 바디 1301007 |
| 〃 | `Counter12R` | 후열 `BackLine` — 원거리 2명 이상이면 치명타 +v%p | 3 | 샤프 아이즈 3121002 |
| 2단 | `Counter21R` | 치유사 동행 `HealerAlly` — 비숍이 있으면 클리어 회복 +v% | 5 | 힐 2301002(원본 업로드) |
| 〃 | `Counter22R` | 결사대 `NoHealer` — 비숍이 없으면 공격력 +v% | 4 | 돌진 1111012 |
| 3단 | `Counter31R` | 연계 `LinkDmg` — 다른 구성원 스킬 적중 2초 안의 스킬 피해 +v% | 5 | 콤비네이션 트레이닝 37110009 |
| 〃 | `Counter32R` | 충전 `UltGainPct` | 5 | (가속 루트 궁극기 충전과 같은 아이콘) |
| 4단 | `Counter41R` | 섬멸 `FinalDouble` (옛 반격 루트 칸 재배치) | 3 | 옛 섬멸 아이콘 |
| 〃 | `Counter42R` | 합동 훈련 `EvenGrowth` — 돌파한 구성원 1명당 공격력 +v% | 2 | 합동 훈련Ⅰ 121000016(원본 업로드) |
| 5단 | `Counter5R` | 삼위일체 `Trinity` — 세 구성원 모두 돌파 1번 이상이면 공격력·궁극기 충전 +25% | 25 | 트리니티 퓨전 400051072 |
| 특수·탐험 3단 | `Explore31R` | 보물 지도 `TreasureExtra` — v% 확률로 그 층 보물 방 한 번 더 | 34 | 보물지도 라이딩 80002361 |
| 4단 | `Explore41R` | 보물 포탈 `TreasurePortal` — 정예 뒤 갈림길에 v% 확률로 보물 포탈 | 15 | 크리스탈 포탈 152001004 |
| 5단 | `Explore5R` | 욕심쟁이 `TreasureTwo` — 보물 상자를 2개 연다 | 1 | 메소 익스플로젼-인핸스 4220045(원본 업로드) |

- 루트 보너스: 협공 5/10/13 = 궁극기 충전 5% / 공격력 3% / 최종 피해 2배 3%p. 탐험은 그대로.
- 결번: `Counter11`·`Counter12`·`Counter21`·`Counter22`·`Counter31`·`Counter32`·`Counter41`·`Counter42`·`Counter5`·`Explore31`·`Explore41`·`Explore5`.
- 아이콘 미리보기: `output/preview/talent_build/2차_icons.png`(원본 SSD 그림 / MSW 그림).

### 바꾼 파일
- `Data/TalentTable.csv`(반격 9칸 → 협공 9칸, 탐험 3칸), `Data/TalentRouteTable.csv`(반격 → 협공 이름·설명·보너스, 탐험 설명), `Data/RunConfig.csv`(`TalentLinkSec` 2, `TalentMeleeRange` 1).
- `Tower/TowerRunManager.mlua` — 속성 `TalentLinkSec`·`TalentMeleeRange`·`TalentTrinityIcon`·`TalentChestPortalRUID`, `@Sync TreasureMapStage`. `TalentRunReset` 아래에 2차 묶음 `TalentTreasureMap`·`TalentRouteKinds`·`TalentEnterChestRoom`·`TalentTreasureKeep`·`TalentTreasureAgain`·`TalentIsMelee`·`TalentPartyApply`·`TalentBreakNote`·`TalentLinkDmg`. 기존 함수엔 한 줄씩: `StartRun`(특성 불러온 뒤 `TalentPartyApply`), `MarkBreakTaken` 끝(`TalentBreakNote`), `FinalDouble`(스킬 배율 뒤 `TalentLinkDmg`), `StageKindFor`(보물 지도), `OfferRoute`(맨 앞 욕심쟁이, 정예 갈림길 `TalentRouteKinds`), `PickTreasure` 타이머(`TalentTreasureKeep`), `LoadChosenStage`(`chest` 분기), `PlaceRoutePortals`(포탈이 자리보다 많으면 넓혀 배치), `TalentLoadConfig`(포탈 그림·이름표 `chest` 추가).
- `Tower/TowerPortal.mlua` — `chest` 포탈 = 물음표 포탈 그림 + 금빛.
- `Tower/BattleHUDLogic.mlua` — 진행 칸 금색에 `TreasureMapStage`도.
- 화면(.ui)·맵·모델 변경 없음.

### 정한 것 (권장안)
- **탭 이름은 '방어' 유지.** 같은 탭의 강인·회복이 방어 루트라 '파티'로 바꾸면 그쪽이 헷갈린다. 협공 루트 이름으로 파티 축을 드러냄. 화면 변경도 필요 없음.
- 근거리 = 직업 사거리 1 이하(히어로·바이퍼, `JobRanges`), 원거리 = 그 밖. 3명 파티는 항상 어느 한쪽이 2명 이상이라 선봉/후열은 "어느 편성으로 갈지"를 미리 정하는 짝이다. 비숍 유무로 치유사 동행/결사대도 같은 방식.
- 빌드 연결: 선봉 ↔ 바이퍼 만충전 철벽·히어로 투지, 후열 ↔ 나이트로드 약점 사냥·보우마스터 만궁, 치유사 동행 ↔ 비숍 성배의 수호, 결사대 ↔ 비숍 없는 딜 편성, 연계 ↔ 연속 재발동·소환검 군단·불새 편대, 합동 훈련·삼위일체 ↔ 세 구성원 돌파 고루(빌드 가중치).
- 연계 시간은 7절 초안 3초 → **2초**(`TalentLinkSec`). 3인 파티 자동 공격이라 3초면 거의 늘 켜짐.
- 7절 초안의 전공/고른 성장은 넣지 않고 선봉/후열·치유사 동행/결사대(편성 규칙)로 바꿈 — "파티 구성에 따라 달라지는 규칙"에 더 직접적.
- 보물 포탈은 전투 없는 갈림길(스테이지 수 안 늘어남): 그 자리에서 보물 상자 3택 → 다음 스테이지로 걸어감. 그림은 물음표 포탈을 금빛으로.
- 욕심쟁이: 첫 상자 보상을 받은 뒤 남은 두 상자 중 하나를 더 고른다(상자 3개 중 2개). 화면 위 "욕심쟁이!" 안내. 3차부터 남은 상자는 열린 채(보상이 보임).
- 섬멸(`FinalDouble`)은 옛 반격 루트에서 그대로 옮겨 4단 짝으로 둠.

### 미룬 것
- **축복 카드 4장 / 한 장만 다시 뽑기**: 3차에서 구현(8-3).
- **특성 해금 층 5층 → 3층: 사용자 확인 필요.** 바꾸지 않음.
- 판 안 장비 연결(`FloorGearUp`)은 층 장비 작업이 끝난 뒤.

### 알려진 한계
- ~~오토 진행(`AutoRoute`)은 보물 포탈을 고르지 않는다~~ → 3차에서 해결(8-3).
- 연계는 지속 피해가 아닌 스킬 적중만 센다(`_T.hitSrc.skill`).
- 합동 훈련·삼위일체는 판 중간에 공격력이 오르므로 `RecalcStats`로 바로 반영(배너는 삼위일체 처음 1번).

### 확인 (2026-12-15 02:05~02:13, Maker, 디버그 값 사용)
테스트 특성: `Counter11R:3,Counter21R:3,Counter31R:3,Counter41R:3,Counter5R:1,Explore11:3,Explore21:3,Explore31R:3,Explore41R:3,Explore5R:1`, 파티 히어로/바이퍼/비숍.

| 항목 | 결과 | 근거 |
|---|---|---|
| 빌드 오류 | 통과 | `maker_build_logs` 오류 0. 실행 중 `attempt to` 0, `LEA-`는 테스트용 메이커 스크립트(`MakerScript`)에서만 4건, 게임 코드 0 |
| 판 반영 | 통과 | `talent run data ... FrontLine=6,HealerAlly=15,LinkDmg=15,TreasureExtra=102,TreasurePortal=45,TreasureTwo=1,Trinity=25 cores=Trinity,TreasureTwo` |
| 선봉·치유사 동행 | 통과 | `talent party jobs=Hero/Viper/Bishop melee=2 ... front=6 ally=15`, `Bonus(DmgReduce)` 9 · `Bonus(ClearHeal)` 20 |
| 후열·결사대 | 통과(값 주입) | 편성을 나이트로드/보우마스터/히어로로 바꿔 `TalentPartyApply` → 치명타 0→9, 공격력 3→15 |
| 연계 | 통과(함수) | 같은 구성원 스킬 → 1000, 다른 구성원 스킬 → 1150, 기본 공격 → 1000 |
| 삼위일체 | 통과(함수) | 히어로·바이퍼 돌파 뒤 공격력 13 그대로, 비숍 돌파 뒤 38(+25), 궁극기 충전 특성 30, 배너 `삼위일체` |
| 보물 지도 | 통과 | `talent treasure map floor=1 p=102 hit=true extra=9`, 9·16 모두 `treasure`, 진행 칸 금색 2칸 `2차_treasure_map_strip.png` |
| 보물 포탈 | 통과 | 정예(5) 클리어 → `route offer ... portals=shop,deal,mystery,chest`(확률 100 주입), 4개 모두 화면 안 `2차_treasure_portal.png` |
| 보물 방 | 통과 | 보물 포탈 → `talent chest room enter stage=5` → `treasure offer floor=1 stage=5` (스테이지 번호 그대로) `2차_chest_room_first.png` |
| 욕심쟁이 | 통과 | 첫 상자 → `treasure two keep left=2` → `treasure two again`, 남은 2개 `2차_treasure_two_second.png` → 두 번째 상자 뒤 다음 스테이지(6) 전투 |
| 특성 창 | 통과 | `2차_tree_def.png`(협공·삼위일체 설명·루트 보너스), `2차_tree_util.png`(탐험·보물 포탈) |
| 저장 호환 | 통과 | `v=1;n=Counter11:3,Counter5:1,Explore5:1,Explore31:3,Explore31R:3,Affliction12:3` 불러오기 → 옛 Id는 포인트에 안 셈, `refund locked node Explore31R`, spent=3 |
| 원상 복구 | 완료 | 특성 원문 `v=1;n=Affliction12:3,Affliction21:3`(재확인), 닉네임 `DebugClearNick`로 빈 상태 |

- 처음 배치(오른쪽으로 넓힘)는 4번째 포탈이 화면 밖(x 4.6)이라 첫 자리를 왼쪽으로 0.5 당기는 방식으로 고침. 물음표·보물 포탈 그림이 조금 겹친다 → 3차에서 포탈 배율 0.82로 해결.

## 8-3. 3차 구현 기록
2026-12-15 02시 개발자. 8-2의 미룬 것(축복 카드 4장·한 장만 다시 뽑기)과 2차 알려진 한계 3가지를 구현.

### 넣은 칸 (새 Id, 옛 Id는 결번)
| 탭·루트 | 칸 Id | 이름 · 효과 키 | 레벨당 | 아이콘(원본 스킬) |
|---|---|---|---|---|
| 특수·운명 3단 | `Break32R` | 넓은 축복 `BlessFour` — 축복 카드가 v% 확률로 4장(100 이상 확정) | 34 | 템페스트 오브 카드-엑스트라 타겟 24120045 (`3886c7f6…`) |
| 4단 | `Break41R` | 한 장 바꾸기 `RerollOne` — 다시 뽑기 +v회, 그리고 축복 카드 한 장만 다시 뽑기 | 1 | 페이트 셔플 24141003 (원본 업로드 `00000001b700…`) |

- 결번: `Break32`(넓은 시야 `SkillKindUp`), `Break41`(다시 보기 `Reroll`). 다시 보기의 +1회는 한 장 바꾸기가 그대로 준다.
- 아이콘 미리보기: `output/preview/talent_build/3차_icons.png`.

### 바꾼 파일
- `Data/TalentTable.csv` 두 줄.
- `Tower/TowerRunManager.mlua` — 속성 `@Sync RerollOneOn`·`@Sync RerollOneSig`·`ChoiceMax` 4·`BlessFourCards` 4·`PortalCrowdScale` 0.82. 새 RPC `RequestRerollOne(slot)`. `StartRun`(Rerolls에 `RerollOne` 더함), `OfferBless`(넓은 축복 굴림, 다시 뽑기는 장 수 유지 `_T.blessKeepN`), `PickBless`·`TalentBlessAgain`·`TalentBlessReroll`·`TalentTreasureKeep`·`TalentTreasureAgain`·`PickTreasure`·`ApplyRandomBless`·`AutoPickCard`의 1~3 반복 → `ChoiceMax`. 욕심쟁이 두 번째 = `ChoiceOpts` `chestopen`. `AutoRoute`는 `chest`를 일반보다 먼저. `PlaceRoutePortals`는 포탈이 자리보다 많으면 첫 자리 −0.6, 끝 +0.3, 포탈 `Crowd` 0.82.
- `Tower/TowerPortal.mlua` — `@Sync Crowd`(그림 배율·터치 폭에 곱함).
- `Tarot/TarotLogic.mlua` — `card4`, `MaxCards` 4, `CardGap4` 380, `CardShift4` 115, `SwapRUIDs`(slot 4상태)·`SwapDisabledAlpha`. 카드 반복 7곳 → `MaxCards`. 새 함수 `GetSwap`·`InitSwapButtons`·`PaintSwap`·`OnCardClick`·`FlushPendingPick`·`OnSwap`·`UpdateSwap`·`ShowTreasureFace`. 카드 클릭은 한 프레임 미뤄 작은 버튼과 겹친 클릭을 버린다.
- `ui/TarotUI.ui` — 빌드 스크립트 `.builder-work/talent_build3/build_tarot.cjs --write`(멱등): `Choice/Pick/Card4`(Card3과 같은 구성, 새 이름), `Card1~4/Swap`(80×80 버튼, 처음 꺼짐) + `Swap/Ic`(상점 리롤 아이콘 56, 피벗 중앙).

### 정한 것 (권장안)
- 4장 특성은 운명 루트 3단(축복 쪽 짝), 한 장 바꾸기는 4단(옛 다시 보기 자리). 둘 다 "축복 카드 고르기"를 판의 핵심 재미로 키우는 칸.
- 4장일 때 카드 크기(UIScale)를 줄이면 카드 위 작은 버튼의 누름 판정이 어긋나(카드가 대신 눌림) 크기는 그대로 두고 간격을 380으로 좁히고 오른쪽으로 115 민다(왼쪽 파티 정보 칸과 안 겹침). 3장 이하는 예전 배치 그대로.
- 작은 리롤 버튼은 카드 안 오른쪽 아래(별 줄 오른쪽). 공용 버튼 그림 대상이 아니라서 공통 `slot_*` 4상태(기본·호버·눌림·비활성) + 상점 리롤 아이콘(상점 리롤 버튼과 같은 모양). 횟수 0이면 비활성 그림·아이콘 알파 0.35·입력 차단(뒤 카드도 눌리지 않음 확인). 소리는 상점 리롤 소리(`reroll`).
- 한 장 바꾸기 연출: 그 카드만 위로 16px 사라짐(0.15초) → 새 카드 아래에서 올라옴. 크기 변화 없음.
- 한 장 바꾸기는 축복 카드에서만(돌파 카드·상점은 그대로). 다시 뽑기 횟수는 전체 다시 뽑기와 같이 쓴다.
- 돌파 카드 4장(펫 쁘띠 초롱·유물 Book3)도 이제 화면에 4번째 카드가 그려진다(같은 `MaxCards` 반복).

### 확인 (2026-12-15 02:27~02:34, Maker, 디버그 값 사용)
테스트 특성: `Break11:3,Break12R:3,Break21R:3,Break22R:3,Break32R:3,Break41R:3`, 닉네임 임시 입력 뒤 삭제.

| 항목 | 결과 | 근거 |
|---|---|---|
| 빌드 오류 | 통과 | `maker_build_logs` 오류 0(경고는 예전 것). 실행 중 `attempt to` 0, `LEA-` 0 |
| 판 반영 | 통과 | `talent run data ... BlessFour=102 ... Reroll=4,RerollOne=3`, `run start ... rerolls=7` |
| 축복 4장 | 통과 | `talent bless four p=102 n=4`, `tarot choice filled cards=4` → `3차_bless4_reroll_one_before.png` |
| 축복 3장 | 통과 | 같은 판에서 3장 제안 → 예전 배치 그대로 `3차_bless3.png` |
| 한 장 바꾸기 | 통과 | 둘째 카드 버튼 클릭 → `talent reroll one slot=2 ...` 둘째 카드만 바뀜, 다시 뽑기 7 → 6, 상태 BLESS 유지 `3차_bless4_reroll_one_after.png` |
| 비활성 | 통과 | `Rerolls` 0 → 버튼 흐림, 눌러도 카드 고르기·리롤 없음 `3차_reroll_one_disabled.png` |
| 욕심쟁이 열린 상자 | 통과 | 첫 상자 → `treasure two keep left=2` → `treasure two again` → 남은 두 상자에 회복의 샘·장비 그림·이름 `3차_treasure_two_open.png` |
| 포탈 4개 | 통과 | 상점·도박꾼·물음표·보물 → 배율 0.86/0.82/0.72/0.72, 물음표·보물 포탈 안 겹침 `3차_portal_four.png` |
| 오토 보물 포탈 | 통과 | `auto route pick=chest index=4` |
| 원상 복구 | 완료 | 특성 원문 `v=1;n=Affliction12:3,Affliction21:3`(`restore ok=true`), 닉네임 `DebugClearNick`로 빈 상태 |

- 처음엔 4장일 때 카드 크기를 0.88로 줄였는데, 작은 버튼을 누르면 카드가 대신 골라져 크기 대신 위치 밀기로 바꿨다.
- 테스트로 로비 입장(`DoPlay`)을 3번 해서 이 계정의 에너지가 조금 줄었다.

### 알려진 한계
- 한 장 바꾸기로 이미 보인 다른 카드와 같은 축복은 나오지 않지만, 바뀐 카드가 있던 자리의 옛 축복은 그 뒤 전체 다시 뽑기에서 다시 나올 수 있다.
- 4장 배치는 화면 가운데에서 오른쪽으로 치우친다(왼쪽 파티 정보 칸을 피하려고). 2026-12-15 통합 테스트 뒤: 4장 간격 365·이동 95로 줄이고 "다시 뽑기" 버튼도 같은 만큼 옮겨 카드 묶음 가운데에 둔다(3장은 그대로). 갈림길 포탈 4개일 때 마지막 포탈은 x 3.35(`PortalCrowdLastX`)까지만, 왼쪽을 1.0 더 쓴다. 보물 상자 카드 아이콘은 칸 가운데로(`ChestIconLift` 46).

## 9. 테스트 결과
(테스터가 작성)

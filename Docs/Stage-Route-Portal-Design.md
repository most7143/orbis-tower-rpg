> 최신 기준: 2026-12-28 · 상태: 현재 구현 기준. **갈림길 포탈은 2026-12-26 폐지, 정예 뒤 돌파 상점과 돌파석(판 안 재화)은 2026-12-28 사용자 확정으로 꺼 두었다**(코드·화면은 남김, 설정 `BookEnabled`·`StoneEnabled` 0). 지금 정예 뒤에는 **축복 3택만** 나온다. 이 문서는 스테이지 진행·클리어 뒤 보상(축복·돌발 사건)을 적고, 2절은 꺼 둔 돌파 상점의 기록이다. 하단 상점 띠 자체는 `Run-Shop-Redesign.md`.

# 층 안 스테이지 진행 · 클리어 뒤 보상 (축복 · 돌발 사건)

## 1. 한 판의 진행

- 한 판 = 한 층 = 스테이지 30개(`StagesPerFloor`). 스테이지마다 웨이브 `WavesPerStage`(4).
- 스테이지 종류는 번호로 정해진다(`StageKindFor`). 고르는 단계는 없다.

| 스테이지 | 종류 | 클리어 뒤 |
|---|---|---|
| 5의 배수(5·10·15·20·25) | 정예 | 아래 일정표 |
| 9·16 중 하나(층마다 무작위, `TreasureStages`) | 보물 방(상자 3개 중 1개) | 바로 다음 스테이지 |
| 30 | 보스 | 층 클리어(결과 화면) |
| 나머지 | 일반 | (예약한 돌파 선택·슬롯머신) → 상점 정비 → 다음 스테이지 |

### 정예 뒤 일정 (포탈 선택 대신 정해진 보상이 자동으로 이어진다)

| 정예 | 보상 |
|---|---|
| 5 · 10 · 15 · 25 | 축복 3택 |
| 20 | 축복 3택 (특성 '한 번 더 축복'이 당첨되면 고른 직후 3택을 한 번 더) |

- "정예를 잡으면 축복" 한 줄 규칙(2026-12-28 사용자 확정). 한 판 축복 5개(특성 당첨 시 6개). 이미 고른 축복은 다시 나오지 않는다(20종 중 5~6개라 후보는 모자라지 않는다).
- 축복 스테이지 = RunConfig `BlessAfterStages`(`5|10|15|20|25`) · `BlessExtraStageNo`(20). 보스전·심연 판에는 없다.
- **돌파 상점은 열리지 않는다**: RunConfig `BookEnabled` 0 (`BookAfterHere` 가 늘 false). `BookAfterStages`(`10|20|25`) 값은 되살릴 때를 위해 남겨 두었다.
- 돌파는 **상점에서 같은 스킬 카드 3장을 모았을 때의 돌파 선택**(무료, `Run-Shop-Redesign.md` "돌파 상점 (같은 스킬 3장마다)")과 돌발 사건(저주받은 제단·여신의 제안)의 돌파 선택으로만 얻는다.

### 상태 순서 (서버 `TowerRunManager.RunState`)

```
FIGHT → (스테이지 끝 정산: 회복·스테이지 보상·상점 메소와 이자, PlanAfterStage 가 일정 판정)
      → [BLESS 축복 3택] → [CHOICE/BREAK 쌓인 카드 선택]
      → [미션 보상 축복 → 돌파 선택 → MYSTERY 슬롯머신 → 폭탄 뒤집기(특수 카드)]
      → SHOPREST 상점 정비(ShopRestSec 3초) → WALK 화면 오른쪽 밖으로 걸어 나감 → FADE → (LoadNextStage) ENTER → FIGHT
```

- 대괄호는 해당할 때만. 순서는 `AfterRewards` 한 곳에서 정한다: (꺼 둔 돌파 상점 `_T.bookPending` — 지금은 늘 false) → (꺼 둔 돌발 사건 `_T.eventPending`) → 슬롯머신(`_T.slotPending`) → 폭탄 뒤집기(`_T.bombPending`) → 상점 정비 → `GoNextStage`. `BOOK` 상태는 지금 나오지 않는다.
- 맵 이동·방 입장은 없다. 축복과 돌발 사건 모두 전투가 끝난 그 자리에서 열린다.
- `ROUTE`·`NONCOMBAT` 상태, 포탈 오브젝트, 포탈로 걸어가 고르는 연출, 마법의 서 방(책 오브젝트 앞으로 걸어가기)은 없다.

## 2. (꺼 둠 · 2026-12-28) 돌파 상점 (마법의 서 · 하단 띠 "LIMIT BREAK")

> **지금은 쓰지 않는다.** 사용자 확정(2026-12-28): "정예 뒤 돌파 상점도 단순하게 — 돌파석은 인게임에서 제거, 정예 처치 = 축복". 코드·화면(`OpenBook`·`BookShop*`·`DoBookPick`·`Root/BookTag`·`Root/BookNav`·캐릭터 고르기 카드)은 지우지 않고 설정으로 껐다.
> - 끈 값: RunConfig `BookEnabled` 0(정예 뒤에 열리지 않음) · `StoneEnabled` 0(돌파석을 주지 않음: 판 시작 `StartStone`, 처치 `DropSkillStone`, 스테이지 클리어 +1 — 보통 판·심연 판) · 화면의 돌파석 칸(`RunShopUI/Root/Left/Mp/Sep`·`SIcon`·`SText`·`SHit`)은 `.builder-work/shop_layout/build.cjs` 의 `STONE = false` 로 꺼 둠, 전투 HUD `Wallet/Stone` 도 `StoneEnabled` 0 이면 숨김.
> - 되살리기: `BookEnabled` 1 · `StoneEnabled` 1(RunConfig 와 `TowerRunManager` 속성 기본값 둘 다) + `build.cjs` 의 `STONE = true` 로 다시 돌리기 + `BlessAfterStages` 를 원하는 값으로.
> - 아래는 꺼 두기 직전 규칙의 기록이다(현행 아님).

- **돌파석**(내부 키 `SkillStone`): 판 안 재화(판이 끝나면 사라짐). 전투 스테이지 클리어마다 1개(보스 포함), 처치 시 일반 3% · 정예 15% · 보스 100% 확률로 1개(`StoneDropNormal/Elite/Boss`). 쓰는 곳은 돌파 상점 하나뿐이다. 보유 수는 하단 상점 띠의 메소 판 안(`RunShopUI/Root/Left/Mp/SIcon`·`SText`, 메소·이자 오른쪽)에 아이콘 + 숫자로 늘 보인다(2026-12-27. 상점 띠가 없는 판에서만 전투 HUD `Wallet/Stone`).
- **열리는 때**: 10·20·25 정예를 깬 직후(축복이 있으면 축복 뒤). 한 판 3번. 파티에 살 수 있는 돌파가 하나도 없으면 열지 않고 넘어간다.
- **화면** (`ui/RunShopUI`, `RunShopUILogic.UpdateBook`·`DrawPick`·`BookPickChar`·`UpdateBookPicked`): 하단 상점 띠가 한 단계 위 상점으로 바뀐다.
  - 전환: 띠 전체가 아래로 36px 내려가며 사라졌다가(0.14초) 금색 모습으로 다시 올라온다(0.2초). 닫을 때도 같은 방식으로 원래 상점으로. 크기 변화·번짐 없음.
  - 띠 바탕은 원래 차콜 그대로. **윗변 선과 카드 테두리만 금색**(런 상점 럭키 등급 금색 `1.00, 0.84, 0.30`), 윗변을 따라 금색 빛 막대가 좌→우로 계속 흐른다. 직업마다 다른 색은 쓰지 않는다.
  - 띠 왼쪽 위(윗변에 걸침): **LIMIT BREAK 금색 이름표**(`Root/BookTag`, 화면 (−560, −325) 246×44).
  - **캐릭터 카드 고르기**(사용자 확정 2026-12-28): 열리면 카드 자리(1~3칸, 가운데 정렬)에 편성 캐릭터 카드가 나온다 — 금테 + 어두운 바탕, 캐릭터 그림(능력치 카드와 같은 그림), 아래 띠에 직업 이름과 돌파 개수 `얻은 / 전체`. 설명 글·값 표시는 없다. 살 돌파가 남지 않은 캐릭터는 어둡게 하고 입력을 막는다. 길게 누르면 툴팁(돌파 개수, "고르면 이번 돌파 상점은 이 캐릭터만").
  - **고르면 고정**: 한 장을 누르면 소리 하나(`success`), 고른 카드는 구매 때처럼 위로 떠오르며 사라지고 나머지는 위로 짧게 사라진 뒤, 그 캐릭터의 돌파 5장이 아래에서 올라온다. 이번 돌파 상점에서는 다른 캐릭터로 바꿀 수 없고(서버가 거절), 다음 돌파 상점에서 다시 고른다.
  - **고른 캐릭터 칩**(`Root/BookPicked`, 띠 위 Root 기준 (−116, 185) 232×72, 초상 `Face` 64 + 직업 이름 `Name`): 고른 뒤에만 보인다. 누를 수 없다. 옛 초상 버튼 묶음(`Root/BookWho/P1~P3`)은 꺼 둔 채 쓰지 않는다.
  - 띠 위 오른쪽 **[출발]**(공용 초록 short, `Root/BookNav/Leave`, 화면 (820, −258)): 띠를 원래대로 돌리고 상점 정비 → 다음 스테이지. 아무것도 안 사도, 캐릭터를 고르기 전에도 누를 수 있다. 시간 제한 없음.
  - 메소 판은 평소와 같다(메소·이자 | 돌파석). 레벨업·행운 막대·위 줄(상점 레벨·확률·잠금)은 숨긴다.
  - 카드 5칸 = 고른 캐릭터가 장착한 스킬들의 **살 수 있는 돌파** 중 무작위 5장(빌드 가중치 `PickBuildWeighted`). 카드 = 금테 + 어두운 바탕, 스킬 그림 · 스킬 이름 칩 · 효과 글 · 돌파 이름 · 돌파석 아이콘 + 값. 누르면 구매·바로 적용, 산 칸은 비고 다시 채우지 않는다. 돌파석이 모자라면 값 빨강 + 입력 차단.
  - 리롤 버튼 = **다시 뽑기**: 돌파석 `BookRerollCost`(1, 오르지 않음)로 고른 캐릭터의 진열을 다른 5장으로. 캐릭터를 고르기 전이거나 남은 돌파가 진열 수 이하면 비활성(입력 차단).
  - 열려 있는 동안 일반 진열·금테·잠금·메소·리롤 값·행운 게이지는 건드리지 않고, 닫으면 그대로 돌아온다(`_T.shopSaved`). 전투 HUD의 상태 줄(`HeroRes`)은 이 동안 숨긴다(고른 캐릭터 칩 자리).
- **값**: 모든 돌파가 같은 값. `값 = min(BookCostMax, BookCostBase + 오름폭 × 이번 판에 산 돌파 수)`, RunConfig `BookCostBase` 4 · `BookCostStep` 2 · `BookCostMax` 12 → 4 · 6 · 8 · 10 · 12 · 12 … 산 수는 파티 공용이고 판 전체에 이어진다(판 시작에 0).
- **판 밖 효과**(지금 표에 이 효과를 주는 행은 없다. 코드만 받는다): `BookRefund` v% = 살 때 확률로 낸 돌파석 전부 반환 / `Book3` v% = 살 때 확률로 그 구매는 값이 오르지 않음 / `BookNoStep` v = 오름폭 −v / `StartStone`·`StoneDrop`·펫 `StoneGainPct` = 돌파석 수급.
- **오토**(`AutoBook`): `AutoDelay` 뒤 먼저 한 명을 고른다 — 파티 전체의 살 수 있는 돌파 중 빌드 가중치로 하나를 뽑아 그 돌파의 주인으로 고정(`DoBookPick`). 그 캐릭터의 진열 카드 중 빌드 가중치로 골라 돌파석이 되는 만큼 산다(다시 뽑기 없음). 그다음 출발.
- **하단 상점 띠가 없는 판**: 띠를 띄울 수 없으니 돌파석이 되는 만큼 빌드 가중치로 바로 사고 넘어간다.
- 서버: `BookAfterHere`·`PlanAfterStage`(일정) · `OpenBook`(열기, 열었으면 true. 캐릭터 고르기 단계로 시작) · `BookShopEnter`·`BookShopFill`·`SyncBookShop`(진열) · `RequestBookPick`/`DoBookPick(번호)`(캐릭터 고르기 = 고정. 이미 골랐으면·살 돌파가 없으면·돌파 상점이 아니면 거절) · `BookShopBuy`·`BookBuy`·`BookShopReroll` · `RequestBookClose`/`CloseBook`(출발, 고른 캐릭터 지움) · `BookShopExit`(띠 복구). 열려 있는 동안 `ShopBreakSkill` = `"@book"`. 로그: `[VRF] book pick offer n=…` · `[VRF] book pick lock slot=… job=…` · `[VRF] book pick deny who=… reason=locked|empty|slot|state`. 화면 로그: `[VRF] book pick cards drawn n=…` · `[VRF] book pick click slot=…`.
- 동기화 값: `BookJob`·`BookWho`(고른 캐릭터. 고르기 전에는 `""`·0) · `BookInfo`(구성원별 얻은·남은 돌파 수 → 캐릭터 카드의 돌파 개수와 비활성 판정) · `BookShop`(띠 1~5칸의 돌파 Id) · `BookCost` · `BookRerollCost` · `BookBuyFx`. 카드 내용은 `ShopCards`(고르기 전에는 5칸 모두 빈 칸).
- 큰 캐릭터 카드 화면(`ui/MagicBookUI`, `MagicBookUILogic`)은 쓰지 않는다(화면 파일은 남아 있고 늘 꺼 둠). 정예·레벨업의 돌파 3장 선택(TarotUI)과 스킬 카드 3장째 돌파 상점은 그대로다.

## 3. 돌발 사건 (물음표 · 여신의 제안 · 붉은 길)

> **돌발 사건 꺼 둠(2026-12-28 사용자 확정)**: 특수 카드(`Run-Shop-Redesign.md` 2-1절)로 대체했다. `RunConfig StageEventEnabled` 0. 코드·화면·표는 남아 있어 1로 바꾸면 아래 규칙대로 되살아난다. 슬롯머신(과 새 창 폭탄 뒤집기)만 특수 카드로 열린다.

- 방으로 들어가지 않는다. **일반 스테이지(정예·보스·보물 아님)를 클리어하면** `StageEventChance`(10)% 로 그 자리에서 창이 뜬다(`RollStageEvent` → `OpenStageEvent`).
- 제한: 한 판 `StageEventMax`(2)번, 사건 사이 `StageEventGap`(3) 스테이지 이상, `StageEventMinStage`(3) 스테이지부터. 직전 사건은 다시 나오지 않는다.
- 기대 횟수(굴릴 수 있는 일반 스테이지 21개 기준 모의 20만 판): 한 판 평균 **1.49번**, 한 번도 안 나올 확률 11%, 두 번 나올 확률 60%.
- 풀 `StageEventPool`(같은 확률, 줄에서 빼면 그 사건은 꺼진다):

| Id | 이름 | 내용 | 창 | 오토 |
|---|---|---|---|---|
| chest | 보물 상자 | 메소 또는 여신의 깃털 | 물음표 창(받기/지나치기) | 받는다 |
| gamble | 도박꾼 | 슬롯머신: 보유 절반(상한 `GambleBetCap`)을 걸고 한 번 돌린다. 잭팟 ×5·대박 ×3·성공 ×2·본전·꽝(확률 `GambleSlotChances`, 규칙은 `Run-Shop-Redesign.md` 2-1절) | 슬롯 창(`MysteryUI/Slot`, [동전 넣기]·[닫기]) | 지나친다 |
| altar | 저주받은 제단 | 최대 체력 −10% 대신 돌파 1번 고르기 | 물음표 창 | 지나친다 |
| fountain | 회복의 샘 | 파티 체력 모두 회복 + 최대 체력 +5% | 물음표 창 | 받는다 |
| merchant | 떠돌이 상인 | 메소를 내고 축복 3장 중 1장 | 물음표 창 | 받는다 |
| pact | 피의 계약 | 공격력 +20%, 최대 체력 −15% | 물음표 창 | 지나친다 |
| well | 소원의 우물 | 메소를 내고 무작위 축복 1개 | 물음표 창 | 받는다 |
| mimic | 수상한 상자 | 50% 큰 메소 / 50% 파티 체력 −25% | 물음표 창 | 지나친다 |
| deal | 여신의 제안 | 천사·악마 제안 중 하나(또는 고르지 않기). **한 층에 1번** | 거래 창(`DealUI`) | 천사 제안에 나쁜 효과가 없으면 받는다 |
| trial | 붉은 길 | 받으면 **다음 스테이지 하나**가 붉은 길: 몬스터 체력·공격 ×`TrialMul`(1.5), 클리어 메소 2배(특성 `TrialMesoUp` 로 증가), 장비 드롭 2배. 다음이 일반 스테이지일 때만 나온다 | 물음표 창 | 맨 앞 구성원 체력 70% 이상이면 받는다 |

- 끝나면 `AfterEvent` → (제단이면 돌파 선택 →) 상점 정비 → 다음 스테이지.
- 정예(축복 스테이지)·보물 방·보스에서는 굴리지 않는다. 보스전·심연 판에도 없다.

## 4. 스테이지 전환 연출

- 상점 정비(`SHOPREST`)가 끝나면 파티가 화면 오른쪽 밖(`OffscreenWalkX` 8)으로 걸어 나가고, 걷기 시작 `OffscreenFadeDelay`(0.9)초 뒤 화면이 어두워진다 → `LoadNextStage`(스테이지 +1, 종류 결정, 붉은 길 적용) → 왼쪽에서 걸어 들어와 전투 시작.
- 보물 방은 상자 보상 뒤 바로 걸어 나간다(특성 '욕심쟁이'면 남은 상자로 한 번 더 고른 뒤).

## 5. 디버그 · 확인 로그

- `DebugOpenBook(돌파석 수)`(꺼 둔 돌파 상점 확인용 — `BookEnabled` 0 이어도 열린다): 돌파석을 맞추고(음수면 그대로) **지금 자리에서** 돌파 상점 띠를 연다. 상점 정비 중(`SHOPREST`)이면 바로 열리고, 그 밖(전투 중 등)에는 이번 스테이지를 클리어한 뒤 열리게 예약된다(보스 스테이지 제외).
- `DebugStageEvent("id")`(옛 이름 `DebugOpenMystery` 도 같음): 돌발 사건을 띄운다. 상점 정비 중이면 바로, 아니면 이번 스테이지 클리어 뒤(정예 뒤에도 뜬다).
- 서버 로그: `[VRF] after stage plan stage=… kind=… bless=… book=… event=…`, `[VRF] stage event roll stage=… roll=… chance=… hit=…`(건너뜀은 `skip count=…`), `[VRF] stage event open id=…`, `[VRF] book open stage=… who=… job=…`, `[VRF] book skip (no break left)`, `[VRF] book strip open who=…`, `[VRF] book shelf new|kept who=… ids=…`, `[VRF] book who=… job=… shown=…`, `[VRF] book buy ok who=… <스킬> <돌파> paid=… stone=… next=…`, `[VRF] book buy fail <돌파> reason=…`, `[VRF] book reroll ok who=… paid=…`, `[VRF] book depart who=… stone=… bought=…`, `[VRF] book strip close why=… back=…`, `[VRF] auto book buy …`·`auto book done bought=… -> depart`, `[VRF] auto mystery id=… take=…`, `[VRF] next stage walk-off next=… done=… trial=…`, `[VRF] stage load <종류> stage=… trial=…`.
- 화면 로그: `[VRF] book strip ui open who=…`, `[VRF] book strip who ui sel=… <직업>:selected|normal|disabled:<남은 수>`, `[VRF] book strip who click n from=…`, `[VRF] book strip depart click …`, `[VRF] book strip ui transition done book=true|false`, `[VRF] book strip ui close`.

## 6. 폐지된 것 (다시 만들지 않는다)

- 갈림길 포탈: 정예 뒤 마법의 서·거래·물음표 포탈 3개, 7·13 스테이지 뒤 평범한 길/붉은 길 포탈, 포탈 누르기 안내, `ROUTE` 상태, `OfferRoute`·`PlaceRoutePortals`·`RequestPortal`·`DoPortal`·`AutoRoute`.
- 마법의 서 방(책 오브젝트·걸어가기), 큰 캐릭터 카드 화면에서 직업 고르기, [뒤로] 버튼, 직업 색 띠.
- 표에 주는 칸이 없던 성장 효과 키 `TreasurePortal`(보물 포탈)·`TrialMore`(붉은 길 개척)와 RunConfig `TrialMoreStages`.
- `towerportal` 모델과 `TowerPortal` 컴포넌트는 펫·펫 스킬 그림 표시에 계속 쓴다(고르는 포탈로는 더 만들지 않는다).
- 정비소(장신구 기계 방)는 2026-12-03 에 이미 없앴다.

## 유물 시스템 (2026-11-21 · 1차 구현)

- 심볼을 **완전히 대체**한다 (층 심볼 효과·획득·영구 능력치 폐지, 성장창 3번 탭 = 유물). 계정 단위 영구 효과.
- **재화는 탑의 열쇠 하나** (화면에는 이름 대신 아이콘 `50c3b884e0e14298916632fcc6c334ce` "낡은 열쇠"로 표시). 층 클리어(보스 처치) 시 `KeyDropChance` 50% 확률로 1개 (`RollFloorKey`).
- **뽑기** (성장창 유물 탭 [1개 사용]/[10개 사용], 열쇠 1개 = 1회): 만렙이 아닌 유물 중 무작위. 처음이면 활성화(Lv1), 중복이면 **보유 개수** +1. 열쇠 부족·전부 만렙이면 버튼 비활성.
- **강화** (보유 개수 소모): 최대 9레벨, 단계별 확률 100/85/70/55/45/35/25/20%, 비용 2/3/4/5/7/9/11/13개, 실패마다 +10%p(성공 시 초기화). 만렙이 되면 **남은 개수만큼 열쇠 반환**, 이후 뽑기에서 제외.
- 효과 = Lv1 값 × (1 + 0.25 × (레벨-1)) → Lv9 = 3배. 데이터: `Data/RelicTable.csv` (24종, 아이콘 = 메이플 캐시 아바타 아이템 `thumbnail://`).
- 저장: `PlayerEngrave` 키 `OrbisRelicV2` {k=열쇠, r="Id:레벨:개수:실패|..."} (예전 시험판 `OrbisRelic`과 형식이 달라 새 키).
- 판 적용: 판 시작 시 `RelicValues()`를 `_T.relic`으로 고정해 `Bonus()`에 더한다. 공격력·공속·크리·크뎀·스킬/기본 피해·정예 피해·최대 체력·피해 감소·처치 메소는 기존 효과 이름 그대로.
  - 신규 연결: `CdReduce`(직업 쿨타임, 2026-12-12 `RelicCd`에서 통일), `RelicMana`(마나 획득), `FarDmg`/`NearDmg`(맨 앞 몬스터 칸), `StatusDmg`(기절·화상·약화·둔화·몬스터 공격력 감소), `SingleDmg`/`AoeDmg`(스킬 대상 수, 대기열 범위 피해는 광역), `DotDmg`/`ElemDmg`(화상 = 지속+불 속성, 스킬 표 Element), `ClearHeal`(스테이지 클리어 회복), `StartStone`, `StoneDrop`, `Book3`(마법의 서 3장), `ShopEpic`(진열대 등급).
  - 한계: 속성은 스킬 표 Element가 몇 개(불·얼음·신성 등)만 채워져 있어 대부분 화상에서만 적용. 지연 타이머로 들어가는 일부 스킬 타격·출혈·중독은 아직 피해 종류 보너스가 붙지 않는다.
- 화면 표시: 미보유 유물 칸은 칸 배경과 같은 카드 이미지를 어둡게(#141A22, 알파 0.55) 반투명으로 덮어 비활성 느낌(`Cell_n/Dim`). 보유 개수(x2) 글자는 칸에 표시하지 않는다. 강화 가능(만렙 전 + 보유 개수 ≥ 필요 개수)한 칸과 강화 버튼에 레드닷(`24734607f77e425d8543a4124bb01fba`, 직접 그려 올린 48×48 스프라이트).
- 구현: `Engrave/PlayerEngrave`(저장·뽑기·강화), `Lobby/RelicUILogic` + `ui/RelicUI`(성장창 3번 탭), `Tower/TowerRunManager`(효과·열쇠), 각 직업 Combat(쿨타임·마나).

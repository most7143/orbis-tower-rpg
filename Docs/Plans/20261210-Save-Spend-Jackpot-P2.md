> 최신 기준: 2026-12-10 · 상태: **구현 기록(이력)** — 현재 기준은 [../Run-Shop-Redesign.md](../Run-Shop-Redesign.md) 2-1절 "판 안 경제"(본문 수치는 계획 당시 값일 수 있음) · 진행: 구현·테스트 완료 · 구현: 개발자 에이전트 · 작성: 기획자 에이전트 · 앞 단계: [20261210-Save-Spend-Jackpot.md](20261210-Save-Spend-Jackpot.md)(1단계, 구현·테스트 완료)
> 최종값과 다른 점: 탐욕 수치 변화 알림은 삭제(툴팁만), 저금통 ×4·메소 비·황금 삼연은 배너로도 보임.

# 모을까, 쓸까, 대박 — 2단계: 모으기 쪽 대박 + 대박의 종류

사용자 요청(2026-12-10 요지): "이번 스테이지에서 돈을 모을지 써야 할지 고민할 수 있어야 하고, 운이 좋으면 대박이 날 수 있어야 함."
1단계에서 **쓰기 쪽 대박**(황금 진열 = 한 스테이지에 몰아 리롤)과 **이자 보이기**를 넣었다. 2단계는 **모으기 쪽 대박**(돼지 저금통), **모으기 = 힘**(탐욕 카드), **대박의 종류**(황금 진열 결과 3갈래), 1단계 다듬기, 판 밖 성장 연결 1개를 넣는다.
사용자가 자는 동안(07시까지) 자동 진행 지시가 있어 모든 결정은 권장안으로 내렸고 근거를 각 절에 적었다.

---

## 0. 현재 사실 (코드·표 재확인, 2026-12-10)

| 항목 | 현재 | 위치 |
|---|---|---|
| 카드 종류 가중치 | `ShopKindWeights = "skill:50,stat:35,item:15"` (속성 기본값. **`RunConfig.csv`에는 줄이 없음**) | `TowerRunManager` 255줄, `ShopLoadConfig`가 `(%a+):([%d%.]+)`로 읽음 → 새 종류 이름 추가 가능 |
| 카드 문자열 | `종류|참조|등급|가격|아이콘|값|대상|이름|설명|그림키|태그|직업이름|직업Id|빌드색|빌드아이콘|빌드이름` | 서버 `ShopParse`, 클라 `RunShopUILogic.Parse` |
| 능력치 카드 | 구성원 1명 + 효과 1종(`ShopStatDefs`: AtkPct 4·Crit 2·HpPct 6 × 등급). 사면 `_T.shopStat[대상][효과] += 값` → `GoddessBonus` 경로 | `ShopRollCard` 끝, `ShopBuy` stat 갈래 |
| 파티 전체 이번 판 효과 | `_T.runBonus[효과]` → `SkillValue` → `Bonus()` (전사의 알약 `AtkBuff`가 이 길을 씀) | `ShopUseItem`, `SkillValue` 2101줄 |
| 황금 진열 | 리롤 k번째 확률 `min(2k, 30)% + Bonus("GoldLuck")`, 클리어 무료 진열 1%. 결과는 한 가지(새로 굴린 칸 전부 등급 +1·가격 1) | `ShopLuckFor`·`ShopReroll`·`ShopStageClear`·`ShopRoll(force, gold)` |
| 황금 스킬 카드 등급 | `ShopRollCard`가 등급 +1을 하지만, 그 등급 스킬이 풀에 없으면 **아래 등급으로 내려감**(1단계 테스트 7번 `skill|V03|1$1`) | `ShopRollCard` skill 갈래 |
| `GoldEnabled=0` | 판정은 건너뛰지만 `_T.rerollsThisStage`는 계속 셈 | `ShopReroll` |
| 행운 툴팁 | 둘째 줄 "이번 스테이지에서 리롤할수록 +2% (최대 30%)"가 툴팁 폭(`TooltipLogic.TextWidth = 440`)에서 꺾임 | `RunShopUILogic.ShowInfoTip` |
| 이자 점 | 메소 칩(200×34) 안 2줄×5, **9px**, 간격 11 | `.builder-work/run_shop/gold_shop/patch_gold.cjs` |
| 오토 구매 | 몰아 리롤 뒤 **살 수 있는 카드는 전부** 점수순으로 산다(금테 +300) | `ShopAutoBuy` |
| 돌발 미션 '절약' | `ShopBuy`의 `MissionNote("buy")`로 실패. 리롤·레벨업은 실패 아님 | `MissionNote` |
| **판 밖 성장 중 상점 판에서 죽어 있는 효과** | 각인 재물 길(`TalentTable` Wealth): '탐욕'·'큰손' `MesoPct`, '대박' `MesoJackpot`(처치 메소 3배)은 **처치 메소가 0인 상점 판에서 효과 없음**. '시작 자금' `StartMeso`도 `ShopBeginRun`이 `Meso`를 덮어써서 효과 없음 | `GiveKillReward` 6288~6297줄, `ShopBeginRun` 10497줄, `TalentTable.csv` |
| 원본 리소스 후보(SSD `String/String.xml`) | '리본돼지 저금통'(아이템 02672281, NPC 9063708), '황금 메소 주머니'(아이템 02024309) | 외장 SSD 확인함 |

---

## 1. 목표와 설계 렌즈 4줄 답

목표: **모으는 사람에게도 대박**이 있어야 "모을까/쓸까"가 진짜 갈림길이 된다. 1단계로 쓰기 빌드(리롤·흥정꾼)가 생겼으니, 2단계는 모으기 빌드(이자·탐욕·저금통)를 같은 무게로 세우고, 대박이 매번 같은 모양이 아니게 한다.

| 렌즈 | 답 |
|---|---|
| 도파민 | ① 저금통을 깰 때 15% 확률로 ×2·×4 배수(최대 160메소)가 숫자로 튀어오름 ② 황금 진열이 가끔 **같은 스킬 3장**(즉시 돌파) 또는 **메소 비 +20**으로 터짐 ③ 탐욕 카드를 든 채 메소 10 문턱을 넘을 때마다 공격력이 오르는 알림. |
| 전략적 선택 | 저금통이 있는 동안 **카드를 사는 순간 저금통이 깨진다** → 진열에 좋은 카드(심지어 금테)가 떠도 "지금 깰까, 더 불릴까". 탐욕은 "메소를 쥐고 있을수록 강함" → 사는 것과 강해지는 것이 부딪힌다. 쓰기 빌드(리롤)와 모으기 빌드(이자·탐욕·저금통) 중 진열·운에 따라 답이 바뀜. |
| 꾸준한 성장 | 상점 판에서 죽어 있던 각인 '대박'(재물 길 5단)을 **황금 진열 확률 +3%p**로 바꿔 1단계 `Bonus("GoldLuck")` 자리를 채운다. 새 재화·새 화면 없음. |
| 깊지만 단순 | 규칙 각 한 줄: "저금통: 스테이지마다 불어나고, 카드를 사거나 누르면 깨진다." / "탐욕: 보유 메소 10당 파티 공격력 +n%." / "황금 진열은 가끔 같은 스킬 3장이나 메소 비가 된다." 새 화면 0, 새 UI 요소 0(카드 칸·툴팁·알림 재사용). |

---

## 2. 사례 근거 (짧게. 상세 표는 1단계 문서 2절)

| 게임 | 규칙 한 줄 | 옮긴 것 |
|---|---|---|
| Slay the Spire '마우 뱅크' | 층마다 골드가 쌓이고, 상점에서 쓰는 순간 효과 끝 | 저금통의 "사면 깨진다" 규칙. 우리는 깨질 때 모인 돈을 **주므로** 손해만 보지 않음(이 게임 공통 원칙: 실패해도 손해만 보지 않게) |
| Backpack Battles 돼지 저금통·부의 상자 | 지금 힘은 없고 나중에 돈 | 저금통이 **카드 칸 하나를 차지**(진열 4칸으로 버팀) = 투자 비용 |
| Balatro '불(Bull)'·'투 더 문' | 보유 돈에 비례해 점수, 이자 추가 | 탐욕 카드(보유 메소 10당 공격력) |
| Super Auto Pets 강아지·티렉스 | 골드를 남기면 강화 | 모으기 = 힘 |
| Balatro 럭키 카드 | 한 번 굴림에 결과가 여러 갈래(배수·돈) | 황금 진열 결과 3갈래, 저금통 배수 3갈래 |

출처는 1단계 문서 2절 표 링크(StS 위키·Backpack Battles 위키·Balatro 정리·SAP 위키). 추가 웹 조사는 하지 않았다(근거가 이미 충분).

---

## 3. 항목별 후보 비교 → 권장안

| 항목 | 후보 | 판정 |
|---|---|---|
| A 저금통이 사는 곳 | ① 메소 칩 옆 새 아이콘 ② **산 카드 칸에 그대로 남음(그 칸은 리롤 안 됨)** ③ 판 밖 표시 | **②** — 새 UI 0, 칸 하나를 차지하는 것 자체가 비용(진열 4칸), 모인 금액을 카드 글자로 보여 줌 |
| A 깨는 조건 | ① 손으로만 ② 카드를 사면 손해(사라짐) ③ **카드를 사면 자동으로 깨져 지급 + 저금통 카드를 눌러도 깨짐** | **③** — "불어나는 조건 = 안 산 스테이지"가 자동으로 지켜지고(사면 깨지므로), 손해가 없고, 규칙 한 줄 |
| B 탐욕 형태 | ① 구성원 1명 ② **파티 전체**(이번 판) | **②** — 메소는 파티 공용이라 직관적. 대신 상한을 둔다 |
| C 결과 다양화 | ① 금테만 ② **금테 77% / 같은 스킬 3장 15% / 메소 비 8%** ③ 5갈래 | **②** — 1단계 7절 안 그대로, 연출은 소리·알림 글자만 다름 |
| E 판 밖 연결 | ① 새 각인 칸 ② 유물 효과 추가 ③ **죽어 있는 각인 '대박'의 효과 키를 바꿈** | **③** — 표 1줄 수정, 코드 0줄(`ShopLuckFor`가 이미 `Bonus("GoldLuck")`를 더함). 기존 저장 레벨 그대로 이어짐 |

---

## 4. 권장안 상세

### 4-A. 돼지 저금통 카드 (모으기 쪽 대박)

**규칙 한 줄: "저금통은 스테이지마다 불어나고, 카드를 사거나 저금통을 누르면 깨진다."**

1. **등장**: 카드 종류 `piggy`(가중치 3). 이번 층 `Stage`가 `PiggyFirstStage`(2) ~ `PiggyLastStage`(24)일 때만, 그리고 **저금통이 이미 있으면 나오지 않음**(동시에 1개). 황금 진열 굴림에서는 나오지 않음(그 칸은 능력치로). 한 진열에 최대 1장.
2. **구매**: 가격 `PiggyCost`(3), 카드 색은 등급 `PiggyTier`(3, 에픽 보라). 사면 **그 칸에 '설치된 저금통'으로 남는다**(모인 메소 0). 저금통을 사는 것도 카드 구매라 '절약' 미션은 실패한다.
3. **설치된 저금통 칸**: 잠긴 칸처럼 리롤·클리어 진열에서 바뀌지 않는다. 잠금 모드로 눌러도 잠금 토글 안 됨. 금테 표시 0.
4. **불어남**: 스테이지 클리어마다(저금통을 산 그 스테이지 다음 클리어부터) `+ (PiggyGrow + PiggyGrowStep × (불어난 횟수))` = 3, 4, 5, 6 … 상한 `PiggyCap`(40). 이자 계산(보유 메소 기준)에는 들어가지 않는다.
5. **깨짐** (둘 중 먼저):
   - 설치된 저금통 카드를 누른다(가격 0, 구매가 아님 → '절약' 미션 영향 없음).
   - 다른 카드(스킬·능력치·소비·탐욕·금테 모두)를 산다. **구매가 먼저 처리되고 그다음 깨진다**(구매 가능 여부는 깨기 전 메소로 판정 — 화면의 "살 수 있음" 표시와 일치).
   - 돌파 카드(무료 선택)는 구매가 아니므로 깨지 않는다.
6. **지급 배수**(깰 때 한 번 굴림): `PiggyBigChance` 3% → ×`PiggyBigMul`(4) / `PiggyMidChance` 12% → ×`PiggyMidMul`(2) / 나머지 85% → ×1. 지급 = 모인 메소 × 배수. 칸은 빈칸이 된다(다음 리롤·클리어에 채워짐).
7. **판이 끝나면** 깨지 않은 저금통은 사라진다(남은 메소와 같음). 24스테이지 이후에는 등장하지 않으니 정리할 시간이 있다.
8. **돌파 상점**: 진열을 맡겨 둘 때 저금통 칸도 그대로 맡겨지고, 돌아오면 모인 금액을 다시 써서 복구한다(맡겨진 동안 스테이지가 끝나도 불어남은 서버 값이라 유지).
9. **오토**: `ShopAutoBuy`는 **저금통 카드를 사지 않는다**(점수 0). 손으로 산 저금통이 있는 채 오토를 켜면 평소처럼 카드를 사고 그때 깨진다(손해 없음). 오토가 저금통을 일부러 누르지는 않는다.

**기대값 (처음 값)**

| 깨기 전 버틴 클리어 수 n | 모인 메소 | 기대 지급(×1.21) | ×4 대박 때 |
|---|---|---|---|
| 1 | 3 | 3.6 | 12 |
| 3 | 12 | 14.5 | 48 |
| 5 | 25 | 30 | 100 |
| 7 이상 | 40(상한) | 48 | 160 |

- 기대 배수 = 0.85 + 0.12×2 + 0.03×4 = **1.21**. 비용: 3메소 + 칸 1개 + "그동안 카드를 못 산다". 5스테이지 버티면 투자 3에 기대 30 — 그러나 5스테이지 동안 힘이 안 늘어 보스·정예에서 위험. 이것이 고민.
- 리롤은 자유라 저금통을 지키면서 황금 진열을 노릴 수는 있다 — 그런데 **금테가 뜨면 사는 순간 깨진다** → "금테 1메소 카드 vs 불어난 저금통"이 1단계와 2단계가 맞물리는 갈림길.
- 1판 등장 빈도: 진열 1회에 저금통이 1장 이상 나올 확률 약 13%(5칸 × 3/107). 저금통이 없는 동안 클리어 진열만 봐도 몇 스테이지 안에 한 번은 보인다. 너무 잦으면 가중치 3 → 1.5.

**화면(카드 칸 재사용, 새 요소 없음)**

| 상태 | 테두리 | 모서리 | 큰 그림 | 키워드 글자(Tags) | 가격 칸 |
|---|---|---|---|---|---|
| 진열(안 산) | 등급 3 색 | 저금통 아이콘 | 저금통 아이콘 확대(`Big`) | `스테이지마다 <노랑>+3↑</노랑>` | 3 |
| 설치됨 | 등급 3 색 + 기존 테두리 빛 점 순회(`New`) | 저금통 아이콘 | 같음 | `<초록>n</초록> 메소` 한 줄(큰 숫자) | 숨김(`CIc` 숨김, 가격 글자 "") |

- 툴팁(설명은 여기만): 진열 "사면 이 칸에 남아 스테이지마다 3, 4, 5…씩 불어난다(최대 40)\n다른 카드를 사거나 누르면 깨진다\n깰 때 12% ×2 · 3% ×4" / 설치됨 "모인 메소 n · 다음 클리어 +g\n누르면 깬다".
- 깨기 연출: 기존 구매 상승 연출(`BuyAnimDur`·`BuyRise`, 위로 + 페이드) 그대로 + 메소 숫자 올라감(`UiCountTo`). 알림 `SetEnhanceMsg`: ×1 "저금통 +n" / ×2 "저금통 ×2! +n" / ×4 "저금통 대박 ×4! +n". 소리: ×1 `meso_get`, ×2 `gold_buy`, ×4 `gold_jackpot` + 상점 띠 금빛(`GoldFlash` 알파 페이드, 1단계 것 재사용). 스케일 펄스·원형 번짐 없음.
- 아이콘: 원본 '리본돼지 저금통'(아이템 02672281) 아이콘을 `msw-search`로 찾는다. 없으면 NPC 9063708 그림, 그래도 없으면 원본 '황금 메소 주머니'(02024309)로 임시 + 빠진 리소스 표. 원본·MSW 비교 그림 `output/preview/piggy_greed_icons.png`.

### 4-B. 탐욕 능력치 카드 (모으기 = 힘)

**규칙 한 줄: "탐욕: 이번 판 동안 보유 메소 10당 파티 공격력 +n%."**

1. 카드 종류 `greed`(가중치 4). 굴린 등급 t를 그대로 쓰고 **n = t × `GreedPer10`(1)** → 1등급 +1%, 5등급 +5% (10메소당). 황금 진열에서도 나오며 그때는 등급 +1·가격 1.
2. 카드 문자열은 **능력치 카드 형식**을 그대로 쓴다: `stat|Greed|t|t|아이콘|n|0|공격|설명||태그||` (대상 0 = 파티 전체, 직업 칩 없음). 모서리 아이콘은 기존 능력치(주문서) 아이콘, 큰 그림 = 원본 '황금 메소 주머니' 아이콘.
3. 여러 장 사면 n이 더해진다(`_T.greedPer`).
4. 효과 = `min(GreedCapPct, greedPer × floor(min(Meso, GreedMesoCap) / 10))` % 파티 공격력. 처음 값 `GreedMesoCap` 100(이자 상한과 같은 문턱), `GreedCapPct` 50.
5. 적용 경로: `_T.runBonus["AtkPct"]`에 **차이만큼 더하고 빼기**(`_T.greedApplied` 기억) → `Bonus("AtkPct")` → 모든 구성원 `ActorAtk`. 값이 바뀔 때만 `RecalcStats()`.
6. 갱신 시점: 서버 함수 `ShopGreedUpdate()`를 `ShopStageClear`(수입 뒤)·`ShopBuy`·`ShopReroll`·`ShopLevelUp`·저금통 깨기·황금 메소 비 뒤에 부르고, 그 밖의 메소 변화(물음표·보물 방 등)에 대비해 `OnUpdate`에서 `_T.greedPer > 0`이고 `Meso ~= _T.greedMesoSeen`일 때만 부른다.
7. 표시: 동기화 `ShopGreedPct`(지금 적용 %). 이자 칩 툴팁에 `탐욕 공격력 <초록>+n%</초록>` 한 줄(탐욕이 있을 때만). 값이 **오를 때만** `SetEnhanceMsg("탐욕 공격력 +n%")`(내릴 때는 조용히). 화면 새 요소 없음.

비교(처음 값): 능력치 카드 AtkPct 1등급 = 구성원 1명 +4%. 탐욕 1등급을 산 뒤 50메소를 쥐면 파티 3명 모두 +5%, 100메소면 +10%. 3등급 탐욕 + 100메소 = +30%(상한 50% 안). 모을수록 강해지지만, 쓰는 순간 약해진다 → 리롤 몰아 쓰기와 정면으로 부딪힘.

### 4-C. 황금 진열 결과 다양화

**규칙 한 줄: "황금 진열은 가끔 같은 스킬 3장이나 메소 비가 된다."**

황금 진열이 열릴 때(리롤 당첨·클리어 무료 진열 당첨 모두) 결과를 한 번 더 굴린다.

| 결과 | 확률(처음 값) | 내용 | 알림 글자 | 마지막 소리 |
|---|---|---|---|---|
| 금테 (1) | 77% | 지금 그대로: 새로 굴린 칸 전부 등급 +1·가격 1 | 황금 진열! | `gold_jackpot` |
| 삼연 (2) | `GoldTripleChance` 15% | 새로 굴린 칸 중 앞 3칸에 **같은 스킬 카드 3장**(금테·가격 1), 나머지 칸은 평소 금테 | 황금 삼연! | `gold_triple`(임시 = 기존 `success` 돌파 소리) |
| 메소 비 (3) | `GoldRainChance` 8% | 평소 금테 + 즉시 메소 +`GoldRainMeso`(20) | 메소 비! +20 | `meso_get` 3번(0.08초 간격) 뒤 `gold_jackpot` |

- 삼연 스킬 고르기: 모든 등급의 `ShopSkillPool(t)`(t = 1~5) 후보 중 **이번에 3장 사면 돌파에 가장 가까운 것**(보유 장수 % 3이 큰 것, 같으면 무작위). 등급 = 그 스킬의 등급. 후보가 없거나 바뀔 칸이 3칸 미만(잠금·저금통)이면 금테(1)로 처리하고 로그에 `fallback`.
- 3장을 모두 사면 `ShopBuySkill`의 기존 규칙대로 3장째(또는 보유 장수에 따라 그 전)에 돌파 상점이 열린다. 남은 장은 맡겨 둔 진열로 돌아온다(기존 동작).
- 기대값: 메소 비는 금테보다 엄격히 좋지만 8%라 드묾. 삼연은 돌파 1회를 3메소에 사는 셈(평소 같은 스킬 3장은 수 스테이지 걸림).
- 동기화 `ShopGoldKind`(1·2·3)를 `ShopGoldSeq` 올리기 **전에** 정한다. 클라는 `StartGoldFx`에서 이 값으로 마지막 소리만 바꾼다(별 소리 5단·카드 등장·금빛 띠는 같음). 색은 모두 6번 금색 — 따로 늘리지 않음.

### 4-D. 1단계 다듬기

| # | 할 일 | 권장안 |
|---|---|---|
| D1 | 황금 스킬 카드 등급 +1 보장 | `ShopRollCard`에서 `_T.goldRoll`이고 종류가 스킬이면 찾는 순서를 바꾼다: 목표 등급 → 위 등급(목표+1 … 5) → 아래 등급(목표−1 … 1). **찾은 스킬 등급이 목표보다 낮으면 그 카드를 목표 등급의 능력치 카드로 바꾼다**(능력치는 모든 등급이 있으므로 "+1"이 값으로 보장됨). 평소 굴림 규칙은 그대로 |
| D2 | `GoldEnabled=0`이면 리롤 수를 세지 않음 | `ShopReroll`에서 `GoldEnabled <= 0`이면 판정도 `_T.rerollsThisStage` 증가도 건너뜀 |
| D3 | 행운 툴팁 줄 꺾임 | 줄을 18자 안으로: `다음 리롤 <노랑>4%</노랑>` / `리롤마다 +2% · 최대 30%` / `스테이지가 끝나면 처음부터` / `황금 카드: 등급 +1 · 가격 1` / `가끔 같은 스킬 3장 · 메소 비`. 툴팁 폭은 건드리지 않음(다른 툴팁 영향). 소수점 처리 `pct()` 유지 |
| D4 | 이자 점이 작음(9px) | `patch_gold.cjs`에서 점 **12px, 간격 13**(2줄×5 → 64×25). 칩 안 배치: `Mp/Text` x −34·폭 46, `Mp/Gain` x 7·폭 32, `Mp/Pips` x 60·크기 64×25. 칩(200×34) 안 위아래 여백 4.5, 오른쪽 여백 8. 스크립트의 안전 검사 `chk` 값도 같이 고친다. 숫자 "150"·"+15"가 잘리면(스크린샷 확인) **칩 높이 34 → 40**으로 늘리고 위 요소와 겹침 검사(`checkSafe`). 꺼진 점 색은 지금보다 조금 밝게(0.30,0.30,0.34)해 빈 칸도 읽히게 |

### 4-E. 판 밖 성장 연결: 각인 '대박' → 황금 진열 행운

- `TalentTable.csv` 줄 `Wealth5`(재물 길 5단, 최대 1레벨): `EffectKey` `MesoJackpot` → **`GoldLuck`**, `PerLv` 10 → **3**, `Desc` → `황금 진열 확률 +{v}%p (리롤마다)`. 이름 '대박'·아이콘 그대로.
- 근거: 상점 판은 처치 메소가 0이라 지금 '대박'(처치 메소 3배)은 **효과가 없다**. 이름이 그대로 맞고, 저장된 각인 레벨이 그대로 이어지며, 코드 변경 0줄(`ShopLuckFor`가 이미 `Bonus("GoldLuck")`을 더함 → k번째 리롤 `min(2k,30)+3`, 최대 33%). 클리어 무료 진열 확률에는 더하지 않는다.
- `GiveKillReward`의 `MesoJackpot` 코드는 줄 효과가 없어도 무해하므로 그대로 둔다.
- 각인 화면은 표의 `Desc`를 읽으므로 글자만 바뀐다(`EngraveUILogic`·`PlayerTalent`는 `EffectKey`를 표에서 읽음 — 확인함).

---

## 5. 구현 범위 (약 4시간)

### 5-0. 권장 순서와 자르는 선

| 순서 | 항목 | 예상 | 넘치면 |
|---|---|---|---|
| 1 | E 각인 표 1줄 | 10분 | — |
| 2 | D1·D2·D3 (서버·클라 코드 몇 줄) | 30분 | — |
| 3 | D4 이자 점 (빌드 스크립트) | 20분 | 칩 높이 변경은 다음으로 |
| 4 | B 탐욕 | 45분 | 툴팁 줄·알림은 다음으로 |
| 5 | C 결과 다양화 | 50분 | 메소 비 소리 3번은 1번으로 |
| 6 | A 저금통 | 80분 | 깨기 배수별 소리·금빛 띠는 다음으로(알림 글자만) |
| 7 | 테스트(한 번의 플레이 묶음) | 40분 | — |

### 5-1. 서버 `RootDesk/MyDesk/Tower/TowerRunManager.mlua`

새 속성 (숫자 키는 `ShopLoadConfig`의 `elseif` 줄 형식으로 읽기):

| 이름 | 기본 | 동기화 | 뜻 |
|---|---|---|---|
| `ShopKindWeights` (기본값 변경) | `"skill:50,stat:35,item:15,greed:4,piggy:3"` | — | 카드 종류 가중치 |
| `GoldTripleChance` / `GoldRainChance` / `GoldRainMeso` | 15 / 8 / 20 | — | 황금 결과 확률(%)·메소 비 양 |
| `ShopGoldKind` | 1 | Sync | 마지막 황금 결과 1 금테·2 삼연·3 메소 비 |
| `GreedPer10` / `GreedMesoCap` / `GreedCapPct` | 1 / 100 / 50 | — | 탐욕 등급당 %(10메소당) / 셀 메소 상한 / 효과 상한 % |
| `ShopGreedPct` | 0 | Sync | 지금 탐욕 공격력 % |
| `PiggyCost` / `PiggyTier` | 3 / 3 | — | 저금통 가격 / 카드 색 등급 |
| `PiggyGrow` / `PiggyGrowStep` / `PiggyCap` | 3 / 1 / 40 | — | 불어나는 양(3,4,5…) / 상한 |
| `PiggyMidChance` / `PiggyMidMul` / `PiggyBigChance` / `PiggyBigMul` | 12 / 2 / 3 / 4 | — | 깰 때 배수 |
| `PiggyFirstStage` / `PiggyLastStage` | 2 / 24 | — | 등장 스테이지 범위 |
| `PiggyIconRUID` / `GreedIconRUID` | (msw-search 결과) | — | 카드 그림 |
| `ShopPiggySlot` / `ShopPiggy` | 0 / 0 | Sync | 설치된 칸(0 = 없음) / 모인 메소 |
| `ShopPiggySeq` / `ShopPiggyMul` | 0 / 1 | Sync | 깰 때마다 +1 / 그때 배수 (클라 소리) |
| `_T.greedPer`·`_T.greedApplied`·`_T.greedMesoSeen`·`_T.piggyGrows` | — | 내부 | |

함수별:

| 함수 | 바꿀 내용 |
|---|---|
| `ShopReset` | `ShopPiggySlot=0`, `ShopPiggy=0`, `_T.piggyGrows=0`, `_T.greedPer=0`, `_T.greedApplied=0`, `ShopGreedPct=0`, `ShopGoldKind=1` (runBonus는 판 시작에 이미 비워짐) |
| `ShopRollCard` | (1) `kind=="greed"` → 능력치 형식 문자열 `stat|Greed|t|t|GreedIconRUID|t×GreedPer10|0|공격|설명||태그||`. (2) `kind=="piggy"` → 조건(4-A 1번) 맞으면 `piggy|Piggy|PiggyTier|PiggyCost|PiggyIconRUID|0|0|돼지 저금통|설명||태그||`, 아니면 `stat`로. 한 진열 1장(`_T.rollUsed["piggy"]`). (3) D1 황금 스킬 찾는 순서 |
| `ShopRoll` | 설치된 저금통 칸(`k == ShopPiggySlot`)은 잠긴 칸처럼 건너뜀(마스크 0). 황금일 때 결과 `ShopGoldKind`에 따라 삼연 처리(4-C) |
| 새 `ShopGoldResult()` | 황금이 열릴 때 결과를 굴려 `ShopGoldKind` 설정 → `ShopRoll(…, true)` 안에서 삼연 배치 / 메소 비면 `Meso += GoldRainMeso`, `RunMeso` 같이, `MesoProcSeq += 1`. 로그 `[VRF] gold kind=1|2|3 skill=.. fallback=..` |
| `ShopGoldOpened` | 알림 글자를 `ShopGoldKind`로(4-C 표) |
| `ShopReroll` | D2. 무료 칸 수 셀 때 저금통 칸 제외. 끝에 `ShopGreedUpdate()` |
| `ShopBuy` | (1) 칸이 설치된 저금통이면 `ShopPiggyBreak()`만 하고 끝(`MissionNote` 안 부름). (2) `piggy` 카드 구매면 `ShopPiggySlot = slot`, `ShopPiggy = 0`, `_T.piggyGrows = 0`, 칸 문자열을 설치 상태(가격 0, 7번째 칸 1)로. (3) `stat`이고 `ref=="Greed"`면 `_T.greedPer += value` 후 `ShopGreedUpdate()`(`_T.shopStat`에 넣지 않음). (4) 그 밖의 카드 구매 처리 뒤 저금통이 있으면 `ShopPiggyBreak()`. 끝에 `ShopGreedUpdate()` |
| 새 `ShopPiggyBreak()` | 배수 굴림 → `Meso += ShopPiggy × mul`, `RunMeso` 같이, `MesoProcSeq += 1`, 칸 비움, `ShopPiggySlot=0`, `ShopPiggy=0`, `ShopPiggyMul=mul`, `ShopPiggySeq += 1`, 알림, `ShopGreedUpdate()`. 로그 `[VRF] piggy break stored=.. mul=.. gain=.. by=click|buy` |
| 새 `ShopPiggyRefresh()` | 설치 칸 문자열의 값(6번째 칸)을 `ShopPiggy`로 다시 씀(불어날 때·돌파 상점 복귀 때) |
| `ShopStageClear` | 이자 계산 **뒤**, 저금통이 있고 설치된 스테이지가 아니면 `ShopPiggy = min(PiggyCap, ShopPiggy + PiggyGrow + PiggyGrowStep × _T.piggyGrows)`, `_T.piggyGrows += 1`, `ShopPiggyRefresh()`. 로그 `[VRF] piggy grow stored=.. next=..`. 황금 무료 진열이면 `ShopGoldResult`. 끝에 `ShopGreedUpdate()` |
| `ShopPickBreak` | 진열 복구 뒤 `ShopPiggyRefresh()` |
| `RequestShopLockCard` | 저금통 설치 칸이면 무시 |
| `ShopLevelUp` | 끝에 `ShopGreedUpdate()` |
| 새 `ShopGreedUpdate()` | 4-B 5·6번. 값이 바뀌면 `runBonus.AtkPct` 차이 반영 → `RecalcStats()` → `ShopGreedPct` 갱신, 오르면 알림. 로그 `[VRF] greed per=.. meso=.. pct=..` |
| `OnUpdate` | `_T.greedPer > 0 and self.Meso ~= _T.greedMesoSeen`이면 `ShopGreedUpdate()` |
| `ShopAutoBuy` | `piggy` 카드 점수 0(안 삼). 설치된 저금통 칸은 후보에서 제외. 탐욕은 `stat` 점수 그대로 |
| 새 `ShopDebugPut(integer slot, string kind)` | 테스트용: 그 칸에 `piggy`·`greed` 카드를 바로 놓음(조건 무시). 디버그 판에서만 쓰고 저장 영향 없음 |

### 5-2. 클라이언트 `RootDesk/MyDesk/Tower/RunShopUILogic.mlua`

- `DrawCard`: `c.kind=="piggy"` → 테두리·바탕·띠 = 등급 `PiggyTier` 색, 모서리·큰 그림 = 카드 아이콘. 설치 상태(`c.target==1`, 또는 `i == m.ShopPiggySlot`)면 가격 칸·`CIc` 숨김, Tags = `<color=#9BF07A>n</color> 메소`, 테두리 빛 점(`New`) 켬, 카드 버튼은 항상 활성(깨기). `sig`에 `ShopPiggy`·`ShopPiggySlot`·`ShopGreedPct` 추가.
- 탐욕 카드는 `stat` 그대로 그려진다(직업 칩은 `jobName`이 비어 숨겨짐).
- `ShowTip`: piggy(진열/설치)·탐욕 문구(4-A·4-B). 탐욕 카드 툴팁 끝에 "지금 보유 m → +x%".
- `ShowInfoTip("interest")`: `m.ShopGreedPct > 0`이면 `탐욕 공격력 +n%` 한 줄. `ShowInfoTip("luck")`: D3 문구.
- `StartGoldFx`: `m.ShopGoldKind`로 마지막 소리만 분기(4-C).
- `ShopPiggySeq` 변화 감지(처음 접속은 연출 없이 값만 기억) → `ShopPiggyMul`에 따라 소리 + ×4면 `flashAt = now`(금빛 띠).
- `[VRF]` 로그: `piggy fx mul=..`, `gold fx kind=..`.

### 5-3. 소리 `RootDesk/MyDesk/Game/UISoundLogic.mlua`
- 새 키 `gold_triple` = 임시로 기존 `success`와 같은 RUID(원본 후보 `Sound/UI.img/EnchantStarSuccess.mp3`). 1단계 빠진 리소스 업로드가 되면 같이 교체.

### 5-4. 화면 파일 `ui/RunShopUI` (빌더로만)
- `.builder-work/run_shop/gold_shop/patch_gold.cjs`의 D4 값만 바꿔 `--write`(멱등, 엔티티 ID·바인딩 그대로). 새 엔티티 없음.

### 5-5. 데이터
`RootDesk/MyDesk/Data/RunConfig.csv` 추가 줄:
```
ShopKindWeights,skill:50|stat:35|item:15|greed:4|piggy:3,카드 종류 가중치 (주의: 아래 메모)
GoldTripleChance,15,황금 진열 결과: 같은 스킬 3장 확률(%). Docs/Plans/20261210-Save-Spend-Jackpot-P2.md
GoldRainChance,8,황금 진열 결과: 메소 비 확률(%)
GoldRainMeso,20,메소 비 지급 메소
GreedPer10,1,탐욕 카드 등급당 보유 메소 10당 파티 공격력 %
GreedMesoCap,100,탐욕이 세는 보유 메소 상한
GreedCapPct,50,탐욕 공격력 상한(%)
PiggyCost,3,돼지 저금통 가격
PiggyTier,3,돼지 저금통 카드 색 등급
PiggyGrow,3,저금통 첫 불어남(스테이지 클리어마다 +1씩 커짐)
PiggyGrowStep,1,저금통 불어남 증가량
PiggyCap,40,저금통 상한(배수 전)
PiggyMidChance,12,저금통 깰 때 중간 배수 확률(%)
PiggyMidMul,2,중간 배수
PiggyBigChance,3,저금통 대박 배수 확률(%)
PiggyBigMul,4,대박 배수
PiggyFirstStage,2,저금통 등장 첫 스테이지
PiggyLastStage,24,저금통 등장 마지막 스테이지
```
- **메모(ShopKindWeights)**: CSV 값 칸에 쉼표를 넣으면 칸이 나뉜다. 그래서 (권장) **CSV에는 넣지 않고 속성 기본값만 바꾼다.** 표에서 조절하고 싶으면 `ShopLoadConfig`에서 `|`를 `,`로 바꿔 읽는 한 줄을 넣고 위처럼 `|`로 쓴다. 어느 쪽을 택했는지 구현 기록에 적는다.
- `TalentTable.csv` `Wealth5` 줄(4-E). 두 표 모두 `.userdataset` 짝은 기존 방식(Maker refresh)으로 반영.

### 5-6. 저장 데이터 영향
- 판 안 값은 모두 임시(판이 끝나면 사라짐). 계정 저장 변경 없음.
- 각인 '대박'은 표의 효과만 바뀌고 저장된 레벨(Id `Wealth5`)은 그대로.

### 5-7. 문서 (구현 뒤)
`Docs/Run-Shop-Redesign.md` 2절(메소와 이자)에 저금통·탐욕·황금 결과 3갈래 한 단락씩, 각인 문서(재물 길 '대박' 효과 변경), `Archive/As-built.md` 상점 줄, `Docs/README.md` 색인에 이 문서. 1단계 문서 "남은 메모" 4줄 중 해결된 3줄(D1·D2·D3)에 "2단계에서 해결" 표시.

---

## 6. 완료 조건 체크리스트 (Maker 값 주입으로 확인)

방법: 1단계 문서 "디버그 방법"과 같다(플레이 → 탑 이동 → `DebugStartFloor(1)` → `maker_execute_script` server_main으로 값 주입 → `[VRF]` 로그 한 번 조회 + 스크린샷 `output/verification/save_spend_p2/`). `m` = `TowerRunManager`.

다듬기(D)
- [ ] D1: `GoldRerollStep=100, GoldRerollMax=100`으로 리롤 10번 → 굴림 로그의 금테 스킬 카드 등급이 모두 "평소 굴림 등급 + 1" 이상이고(`skill|..|등급$1`), 맞는 스킬이 없을 때는 같은 칸이 `stat|..|목표등급$1`로 나온다.
- [ ] D2: `GoldEnabled=0`으로 리롤 5번 → `gold roll` 로그가 없고, 다시 `GoldEnabled=1`로 한 첫 리롤 로그가 `k=1`.
- [ ] D3: 행운 툴팁(`ShowInfoTip("luck")` 직접 호출) 스크린샷에서 모든 줄이 한 줄로 끝난다(꺾임 없음).
- [ ] D4: 보유 메소 150(축복 '행운의 이자' 상태 포함)에서 메소 칩 스크린샷: 숫자 `150`, `+15`, 점 10개(12px)가 칩 안쪽에 겹침 없이 보이고 빌드 스크립트 안전 검사 `OK`.

판 밖 연결(E)
- [ ] 디버그 `DebugSetBonus("GoldLuck", 3)`(또는 각인 '대박' 1레벨 계정)에서 판 시작 직후 `ShopLuckPct` = 5, 리롤 1번 뒤 로그 `luck=7`. 각인 화면 '대박' 설명이 `황금 진열 확률 +3%p (리롤마다)`.

탐욕(B)
- [ ] `m:ShopDebugPut(1, "greed")` → 카드가 능력치 색·모서리 주문서 아이콘·직업 칩 없음으로 보이고, 툴팁에 "10메소당 파티 공격력".
- [ ] 등급 2 탐욕을 사고 `Meso=45` → 로그 `greed per=2 meso=45 pct=8`, 세 구성원 공격력이 모두 같은 비율로 오름(`ActorAtk` 전후 값 로그), 알림 "탐욕 공격력 +8%".
- [ ] `Meso=300` → `pct=20`(셀 메소 상한 100). 탐욕을 세 장(합 per 6) 산 뒤 `Meso=100` → `pct=50`(효과 상한).
- [ ] 리롤로 메소가 39 → 37이 되면 `pct`가 6으로 내려가고 알림은 뜨지 않는다.
- [ ] 이자 칩 툴팁에 `탐욕 공격력 +n%` 줄이 있다(탐욕 없으면 줄 없음).
- [ ] 판을 새로 시작하면 `ShopGreedPct=0`, 공격력 원래대로.

황금 결과(C)
- [ ] `GoldTripleChance=100`, Step·Max 100으로 리롤 → 로그 `gold kind=2 skill=..`, 굴림 로그 앞 3칸이 같은 스킬 `$1`, 알림 "황금 삼연!", 클라 `gold fx kind=2`와 마지막 소리 `gold_triple`.
- [ ] 그 3장을 차례로 사면 돌파 상점이 열리고(`shop break open`), 돌파를 고르면 남은 장이 돌아온다.
- [ ] 1·2·3번 칸을 잠근 채 삼연이 나오면 `fallback=1`, 결과는 금테(1).
- [ ] `GoldTripleChance=0, GoldRainChance=100`으로 리롤 → 메소 +20(리롤비 뺀 값 확인), 알림 "메소 비! +20", 카드는 금테, 클라 `meso_get` 3번 뒤 대박 소리.
- [ ] 둘 다 0이면 `gold kind=1`(1단계와 같은 결과).
- [ ] `GoldStageChance=100`으로 클리어 무료 진열에서도 결과 굴림 로그가 찍힌다.

저금통(A)
- [ ] `m:ShopDebugPut(2, "piggy")` → 카드 보라 테두리·저금통 아이콘·가격 3. 사면 메소 −3, `ShopPiggySlot=2`, 칸이 `0 메소` 표시로 남는다.
- [ ] 리롤 3번 → 2번 칸은 그대로(굴림 로그 2번 칸 `P`), 다른 칸만 바뀜. 잠금 모드로 2번 칸을 눌러도 잠금 마스크가 바뀌지 않음.
- [ ] 스테이지 클리어 3번 → 로그 `piggy grow stored=3`, `7`, `12`. 같은 클리어의 이자는 보유 메소 기준(저금통 금액 미포함).
- [ ] `ShopPiggy=38`을 넣고 클리어 → `stored=40`(상한).
- [ ] 2번 칸을 누르면 `piggy break … by=click`, 메소 + 모인 금액 × 배수, '절약' 미션이 진행 중이면 실패하지 않음.
- [ ] 다시 저금통을 놓고 산 뒤 다른 카드를 사면 구매 → `piggy break … by=buy` 순서로 로그가 찍히고, 그 카드 구매로 '절약'은 실패한다.
- [ ] `PiggyBigChance=100`으로 깨면 `mul=4`, 알림 "저금통 대박 ×4! +n", 대박 소리 + 상점 띠 금빛(스크린샷). `PiggyMidChance=100, PiggyBigChance=0` → `mul=2`.
- [ ] 저금통이 설치된 동안 진열 로그에 `piggy` 카드가 나오지 않는다(리롤 20번, `ShopKindWeights`를 `piggy:1000`으로 올려 확인). `Stage`가 25 이상이면 나오지 않는다.
- [ ] 저금통이 1·2번 칸에 있는 채 돌파 상점이 열렸다 닫히면 저금통 칸과 모인 금액이 그대로 돌아온다(그 사이 클리어가 있었으면 불어난 값).
- [ ] 오토 판: 진열에 저금통 카드가 있어도 오토가 사지 않는다(`shop auto buy` 로그, 남은 카드). 저금통을 손으로 산 뒤 오토 클리어 → 오토 구매와 함께 `by=buy`로 깨진다.

연출·UI·회귀
- [ ] 저금통 깨기·탐욕 알림·삼연·메소 비 모두 크기 변화·원형 번짐 없음(스크린샷), 새 UI 요소가 늘지 않음, 화면에 새 설명 문장 없음(설명은 툴팁만).
- [ ] 원본·MSW 아이콘 비교 `output/preview/piggy_greed_icons.png`.
- [ ] 1단계 완료 조건 중 4·6·8·10·12번을 다시 한 번 통과(회귀).
- [ ] `maker_build_logs` 오류 0, 콘솔 오류 0.

---

## 7. 범위에서 뺀 것 (나중으로)

| 후보 | 이유 |
|---|---|
| 각인 재물 길의 나머지 죽은 효과('탐욕'·'큰손' `MesoPct`, '시작 자금' `StartMeso`, '금빛 손길'은 정상) | 상점 판에서 효과 없음을 이번에 발견. 경제 표(`Economy-Balance-Year.md`)와 같이 손봐야 해서 별도 문서로. 예: `MesoPct`를 스테이지 클리어 메소에 적용, `StartMeso`를 판 메소 +n으로 환산 |
| 판 끝 남은 메소·저금통 결산(금색 메소로) | 판 밖 경제에 영향. 경제 검토 필요 |
| 도박꾼 두 갈래(안전·대박 내기) | 물음표 사건 쪽 작업. 이번 범위는 상점 |
| 상점 레벨업 기다림 할인 | 레벨업 쪽 '기다림' 가치. 모으기 장치가 이미 셋이라 과밀 |
| 저금통·탐욕 전용 카드 색(분홍 등) | 색 표 6칸 고정. 등급 색 재사용으로 충분 |
| 황금 결과 4번째(예: 무료 상점 레벨업) | 3갈래 반응을 본 뒤 |
| 1단계 빠진 리소스(별 소리 1~5단·대박 소리·금빛 게이지 그림) 업로드 | 업로드 도구 오류. 해결되면 `UISoundLogic` 키 RUID만 교체(이번 `gold_triple` 포함) |
| 카드 위 고등급 드롭 빛(1단계 4-6 선택 항목) | 연출 과밀 방지 |

---

## 구현 기록
(개발자 에이전트, 2026-12-10. 권장안 A~E 전부 구현, 자른 항목 없음)

### 바꾼 파일
| 파일 | 내용 |
|---|---|
| `RootDesk/MyDesk/Tower/TowerRunManager.mlua` | 새 속성(아래 키 표와 같은 이름·기본값) + `ShopGoldKind`·`ShopGreedPct`·`ShopPiggySlot/Piggy/PiggyNext/PiggySeq/PiggyMul/PiggyBrokeSlot` 동기화. 새 함수 `ShopGoldResult`·`ShopPickTriple`·`ShopGreedCard`·`ShopPiggyCard`·`ShopPiggyGrowNext`·`ShopPiggyRefresh`·`ShopPiggyBreak`·`ShopGreedUpdate`·`ShopSlotGet/Set`·`ShopNumText`·`ShopDebugPut`. 고친 함수 `ShopLoadConfig`·`ShopReset`·`ShopRollCard`(탐욕·저금통 종류, D1)·`ShopRoll`(삼연, 설치 저금통 칸 유지)·`ShopGoldOpened`(결과별 알림·메소 비 지급)·`ShopReroll`(D2, 저금통 칸 제외)·`ShopLevelUp`·`ShopBuy`(저금통 설치·깨기, 탐욕)·`ShopPickBreak`·`RequestShopLockCard`(저금통 칸 잠금 무시)·`ShopStageClear`(불어남, 황금 결과)·`OnUpdate`(탐욕 재계산) |
| `RootDesk/MyDesk/Tower/RunShopUILogic.mlua` | 설치된 저금통 칸(가격·종류 아이콘 숨김, 빛 테두리, 잠금 모드에서 무시), 깨기 신호(`ShopPiggySeq`) → `OnPiggyBreak`(소리, ×4면 금빛 띠, 칸 위로 사라짐), 황금 결과별 마지막 소리(삼연 `gold_triple`, 메소 비 `meso_get`×3 뒤 `gold_jackpot`), 이자 툴팁 탐욕 줄, 행운 툴팁 짧은 5줄(D3), 탐욕·저금통 카드 툴팁, 꺼진 이자 점 색(D4) |
| `RootDesk/MyDesk/Game/UISoundLogic.mlua` | `gold_triple` 키(임시 RUID = `success`와 같은 EnchantSuccess) |
| `RootDesk/MyDesk/Data/RunConfig.csv` | 아래 18개 키 |
| `RootDesk/MyDesk/Data/TalentTable.csv` | `Wealth5` '대박': `MesoJackpot` 10 → `GoldLuck` 3, 설명 `황금 진열 확률 +{v}%p (리롤마다)` |
| `.builder-work/run_shop/gold_shop/patch_gold.cjs` → `ui/RunShopUI.ui` | D4: 이자 점 9 → 12px, 간격 13, 행 ±6.5, 점 묶음 x 60·64×25, 숫자 x −34·폭 46, `+n` x 7·폭 32, 꺼진 점 (0.30,0.30,0.34). 안전 검사 4개 OK. 멱등 |
| 문서 | `Docs/Run-Shop-Redesign.md` 2절, `Archive/As-built.md` 판 안 성장 줄, `Docs/README.md` 색인, `Docs/Engrave/Engrave-Redesign-Spec.md` 재화 길 '대박', 1단계 문서 남은 메모 D1~D3 표시 |
| 미리보기 | `output/preview/piggy_greed_icons.png`(원본 리본돼지 저금통·NPC·황금 메소 주머니 ↔ MSW 사용 그림) |

### 새 RunConfig 키 (매니저 기본값과 같음)
`GoldTripleChance` 15 · `GoldRainChance` 8 · `GoldRainMeso` 20 · `GreedPer10` 1 · `GreedMesoStep` 10 · `GreedMesoCap` 100 · `GreedCapPct` 50 · `PiggyCost` 3 · `PiggyTier` 3 · `PiggyGrow` 3 · `PiggyGrowStep` 1 · `PiggyCap` 40 · `PiggyMidChance` 12 · `PiggyMidMul` 2 · `PiggyBigChance` 3 · `PiggyBigMul` 4 · `PiggyFirstStage` 2 · `PiggyLastStage` 24.
코드 속성만(표에 없음): `GreedIconRUID`, `PiggyIconRUID`(표에 넣으면 읽음), `ShopKindWeights` = `skill:50,stat:35,item:15,greed:4,piggy:3`.

### 결정 사항
1. **`ShopKindWeights`**: CSV에는 넣지 않고 속성 기본값만 바꿨다. 다만 `ShopLoadConfig`가 `|`를 `,`로 바꿔 읽게 해 두어, 나중에 표에 `skill:50|stat:35|…`로 넣어도 된다.
2. **저금통 그림**: 원본 리본돼지 저금통(02672281)이 MSW 리소스에 없어 **황금돼지 그림(`95a890641a2141bfa817b7a8abd2d590`)으로 임시 대체**. 탐욕 = 메소팡팡 주머니(`19f63ae248444eab99193533aea48523`, 원본 황금 메소 주머니 02024309와 같은 모양).
3. **저금통 불어남**: 산 다음 클리어부터 모든 스테이지 클리어마다(3, 4, 5…). 진열 칸은 리롤·클리어 무료 진열·황금 진열 모두에서 그대로.
4. **깨기 판정**: 설치된 칸을 누르면 깸(미션 기록 안 함). 다른 카드를 사면 그 구매 처리 뒤 깸. 저금통 칸은 잠금 불가(요청 무시).
5. **`GreedMesoStep` 키 추가**: "10메소당"의 10을 코드에 박지 않으려고.
6. **돌파 상점 중 깨짐**: 맡겨 둔 진열(`_T.shopSaved`)을 `ShopSlotGet/Set`으로 고친다. 돌아오면 `ShopPickBreak`가 설치 저금통 칸을 다시 그린다.
7. **이름**: 카드 이름 '돼지 저금통', 탐욕 카드 띠 이름 '탐욕'(각인 '탐욕'과 이름이 같지만 카드는 공격력, 각인은 메소%라 아이콘이 다르다).
8. **삼연 후보**: 등급 1~5 파티 스킬 풀에서 보유 장수 % 3이 가장 큰 스킬(같으면 무작위). 앞 3칸 중 잠긴 칸·저금통 칸이 있으면 새로 굴릴 칸이 3 미만 → 기본 황금으로 내린다.
9. **D1**: 황금 스킬은 목표 등급 → 그 위 → 아래 순으로 찾고, 찾은 등급이 목표보다 낮으면 같은 목표 등급 능력치 카드로 바꾼다.
10. **오토**: `ShopAutoBuy`는 손대지 않았다. 저금통 카드는 점수 0이라 사지 않는다. 탐욕은 일반 능력치 카드와 같은 규칙으로 점수를 받는다(오토 장시간 확인 안 함).

### 디버그 방법 (Maker 플레이 중, `server_main`)
판 진입: `_TeleportService:TeleportToMapPosition(u, Vector3(0,0,0), "OrbisTower")` → `m = _EntityService:GetEntityByPath("/maps/OrbisTower"):GetComponent("script.TowerRunManager")` → 축복 창이면 `m:PickBless(1)` → `m:DebugStartFloor(1)`.
```lua
-- 다음 틱에 실행해야 상태가 맞다
_TimerService:SetTimerOnce(function()
  m.Meso = 60
  m:ShopDebugPut(2, "piggy")        -- 2번 칸에 저금통 진열 (등급은 PiggyTier)
  m:ShopDebugPut(1, "greed", 2)     -- 1번 칸에 2등급 탐욕
  m:ShopBuy(2)                      -- 저금통 설치
  m:ShopStageClear(false)           -- 불어남 (+3, 다음 +4)
  m.PiggyBigChance = 100            -- 대박 ×4 강제 (중간 ×2는 PiggyMidChance = 100, PiggyBigChance = 0)
  m:ShopBuy(2)                      -- 설치 칸 누르기 = 깨기
  m.PiggyBigChance = 3
  -- 황금 삼연 강제 (메소 비는 GoldTripleChance = 0, GoldRainChance = 100)
  m.GoldTripleChance = 100; m.GoldRerollStep = 100; m.GoldRerollMax = 100
  m:ShopReroll()
  m.GoldTripleChance = 15; m.GoldRerollStep = 2; m.GoldRerollMax = 30
end, 0)
```
확인 로그(`[VRF]`): `shop debug put`, `piggy buy slot=`, `piggy grow stored= +g next=`, `piggy break stored= mul= gain= by=click|buy`, `piggy fx mul=`(클라), `shop buy greed`, `greed per= meso= pct= atk=전->후`, `gold kind=K roll=`, `gold kind=2 skill= tier= owned= fallback=0|1`, `gold skill tier fallback want= found= -> stat`(D1), `shop gold open by= kind= meso=`, `gold fx sfx=triple|meso1..3`(클라).

### 개발 확인 (2026-12-10 01:11~01:13, Maker)
- 빌드 오류 0, 콘솔 오류 0(`error`·`LEA-`·`exception` 검색 0건). LSP 오류 0.
- 판 진입 → 상점 표시. 탐욕 2등급 구매: 메소 58 → 공격력 +10%(`atk=352/225/167->371/239/178`), 클리어로 메소 65 → +12%.
- 저금통 구매(칸 2 설치, 메소 −3) → 클리어 `stored=3 next=4` → 리롤에도 칸 2 유지(로그 `P`) → 대박 강제 깨기 `stored=3 mul=4 gain=12` → 클라 `piggy fx mul=4`. 두 번 클리어 후 설치 칸에 '7 메소' 표시(스크린샷 03).
- 황금 삼연 강제: `gold kind=2 skill=H09 tier=4 fallback=0`, 앞 3칸 H09·저금통 칸 유지, 클라 마지막 소리 `triple`.
- 스크린샷: `output/verification/gold_shop_p2/01_after_shop.png`(메소 150 `+15` 점 10개 12px, 진열된 저금통 카드), `03_piggy_installed.png`(설치 저금통 '7 메소' + 행운 툴팁 5줄).
- 확인 못 한 것(테스트 에이전트 몫): 메소 비 실제 화면, 중간 ×2, 다른 카드 구매로 깨기, 돌파 상점 왕복 중 깨짐, 오토 장시간.

### 알려진 한계
- ~~깨진 칸 위로 사라짐 연출은 클라가 아직 그 칸을 저금통으로 그리고 있을 때만 나온다.~~ → 테스트 중 수정(아래 "테스트 결과"): 칸이 먼저 비워져 도착해도 `Refresh`가 설치 저금통 칸이 빈 칸으로 바뀐 것을 보고 같은 위로 사라짐 연출을 한다.
- `ShopPiggyMul`·`ShopPiggyBrokeSlot`은 `ShopPiggySeq`보다 먼저 넣지만, 동기화 도착 순서가 다르면 한 번 이전 값으로 소리가 날 수 있다.
- 탐욕 재계산은 서버 `OnUpdate`에서 메소가 바뀐 프레임마다 한다(가벼운 계산). 알림은 값이 오를 때만.
- 저금통 카드 테두리·띠는 등급 색(3등급)을 재사용한다(전용 색 없음, 7절대로).

### 빠진 리소스 (업로드 도구 오류로 임시)
| 대상 | 지금 | 목표 |
|---|---|---|
| 저금통 카드 그림 | 황금돼지 `95a890641a2141bfa817b7a8abd2d590` | 원본 리본돼지 저금통 아이콘(Item 02672281) 업로드 |
| `gold_triple` 소리 | EnchantSuccess(`success`와 같음) | `UI.img/EnchantStarSuccess` |
| 1단계 별 소리 1~5단·대박 소리·금빛 게이지 그림 | 1단계 기록 그대로 임시 | 1단계 문서 "빠진 리소스" |

## 테스트 결과
(테스트 에이전트, 2026-12-10 01:18~01:38, Maker 플레이 3회. 판 진입 → `DebugStartFloor(1)`(디버그 판, 저장·지급 없음) → `maker_execute_script`로 값 주입. 스테이지가 저절로 넘어가 진열이 바뀌지 않게 화면 확인 때는 `DebugGod(true)` + `DebugSetBonus("AtkPct", -5000)`으로 전투를 멈췄다(디버그 값, stop으로 원복). 스크린샷은 `output/verification/gold_shop_p2/1x_*.png`, 가로 1400.)

| # | 완료 조건 | 결과 | 근거 |
|:-:|---|---|---|
| D1 | 황금 스킬 카드 등급 +1 보장 | 통과(단서) | Step·Max 100 리롤 10번: 스킬 27장 모두 3등급 이상(`minSkillTier=3`), `GoldTierUp=4` 강제 3번: 스킬·능력치 모두 5등급(`skill5,stat5…`). 아래 등급으로 내려간 사례 0. 다만 이 파티는 5등급 스킬이 있어 "능력치로 바꾸기" 대체 경로(`gold skill tier fallback … -> stat`)는 관찰 못 함(코드 확인만) |
| D2 | `GoldEnabled=0`이면 리롤 수 안 셈 | 통과 | 클리어 뒤 끈 채 리롤 5번: `rerollsThisStage=0 luck=0.0` → 켠 첫 리롤 `rerollsThisStage=1 luck=4.0`(= k=1) |
| D3 | 행운 툴팁 한 줄씩 | 통과 | 5줄 모두 꺾임 없음 `1x_fix_meso_chip_150_luck_tip.png` |
| D4 | 메소 150에서 숫자·`+n`·점 10개 겹침 없음 | 실패 → 테스트 중 수정 → 통과 | `+15`는 한 줄이지만 **`+10`이 `+1`/`0` 두 줄로 꺾임**(`0`이 더 넓음, 글자 칸 32). 수정 뒤 `165 +10 ●×10` 한 줄 `1x_fix_meso_chip_150.png`, 빌드 스크립트 안전 검사 4개 OK |
| E | 각인 '대박' GoldLuck +3%p | 통과 | `_T.talent.GoldLuck=3`(각인 1레벨과 같은 값) 뒤 클리어 `ShopLuckPct=5.0`, 리롤 1번 뒤 `7.0`, `ShopLuckFor(15)=33`. 표 `Wealth5` = `GoldLuck`·3·`황금 진열 확률 +{v}%p (리롤마다)` 실행 중 확인. 각인 화면 자체는 열지 않음(표 Desc를 읽는 구조라 글자만 바뀜) |
| B1 | 탐욕 카드 모양·툴팁 | 통과 | 2등급 파랑 테두리·모서리 주문서 아이콘·큰 그림 메소 주머니·직업 칩 없음 `1x_greed_piggy_cards.png`, 툴팁 "이번 판 동안 보유 메소 10당 파티 공격력 +2% / 지금 보유 40 → +8% (최대 50%)" `1x_greed_tip.png` |
| B2 | 2등급 + 메소 45 → `pct=8`, 세 명 모두 오름 | 통과 | `greed per=2 meso=45 pct=8 atk=387/250/186->368/236/176`, 구매 순간(메소 98) `pct=18 atk=352/225/167->387/250/186`, 알림 "탐욕 공격력 +18%". 공격력 % 합산식이라 구성원마다 오름 비율이 조금 다름(각자 다른 % 보너스, 9.9~11.4%) |
| B3 | 메소 300 → 20(셀 메소 상한), 합 per 6 + 100 → 50(효과 상한) | 통과 | `meso300 pct=20.0`, `per=6 meso100 pct=50.0 runAtk=50.0` |
| B4 | 리롤로 메소가 줄면 pct 내려가고 알림 없음 | 통과 | 40 → 리롤 38: `pct 8 → 6`, `enhanceSeqDelta=0` |
| B5 | 이자 툴팁에 탐욕 줄 | 통과 | "탐욕 공격력 +10%" `1x_piggy_installed_interest_tip.png`, "+30%" `1x_fix_interest_tip.png`. 탐욕 없을 때는 1단계 화면과 같음 |
| B6 | 새 판에서 0, 공격력 원래대로 | 통과 | 다시 `DebugStartFloor(1)`: `greedPct=0.0 per=0 runAtk=nil piggySlot=0 atk=352/225/167`(탐욕 전 값과 같음) |
| C1 | 황금 삼연 | 통과 | `gold kind=2 skill=H22 tier=3 owned=2 fallback=0`, 진열 `skill|H22|3|1`×3 + 나머지 금테, 알림 "황금 삼연!", 클라 `gold fx start … kind=2` → star1~5 → `sfx=triple` |
| C2 | 3장 사면 돌파 상점, 고르면 남은 장 복귀 | 통과 | 보유 2장이라 첫 구매에서 `break=H22`, 맡긴 진열 `skill|H22 skill|H22 …` → 돌파 고른 뒤 `cards=- H22 H22 V22 Pill mask=01111` |
| C3 | 1·2·3 잠근 채 삼연 → fallback | 통과 | `gold kind=2 fallback=1 free=2 cand=true`, 결과 `kind=1 mask=11111 lock=11100` |
| C4 | 메소 비 | 통과 | `kind=3 mesoDelta=18`(+20 − 리롤 2), 알림 "메소 비! +20", 카드 금테 `1x_gold_rain.png`, 클라 `sfx=meso1·meso2·meso3 → jackpot` |
| C5 | 둘 다 0 → 금테 | 통과 | `kind=1 mask=11111 msg=황금 진열!` |
| C6 | 클리어 무료 진열에서도 결과 굴림 | 통과 | `GoldStageChance=100`: `seqDelta=1 kind=1 mask=11111`, `gold kind=1 roll=…` 로그 |
| A1 | 저금통 진열·구매 | 통과 | 보라(3등급) 테두리·황금돼지 그림·"스테이지마다 +3↑"·가격 3 `1x_greed_piggy_cards.png`. 구매 `mesoDelta=-3 slot=2`, 칸 문자열 `piggy|Piggy|3|0|…|1|` |
| A2 | 리롤 3번에 칸 유지, 잠금 무시 | 통과 | `slot2same=true`(굴림 로그 `P`), 클라에서 잠금 요청·잠금 모드 클릭: `shop lock card 2 ignored piggy mask=00000` |
| A3 | 클리어 3번 3·7·12, 이자는 보유 메소 기준 | 통과 | `stored=3/gain=11 stored=7/gain=11 stored=12/gain=11`(보유 40 → 기본 7 + 이자 4, 저금통 미포함) |
| A4 | 38 → 40 상한 | 통과 | `cap stored=40` |
| A5 | 누르면 깸, '절약' 실패 안 함 | 통과 | `piggy break stored=40 mul=1 gain=40 by=click`, `thriftDone=false` |
| A6 | 다른 카드 구매 → 구매 뒤 깨짐, '절약' 실패 | 통과 | 능력치 카드(3메소) 구매: `mesoDelta=0`(−3 +3), `by=buy`가 `ShopBuy` 구매 처리 뒤 줄에서 호출, `thriftDone=true` |
| A7 | ×4·×2 | 통과 | `mul=4 gain=28 msg=저금통 대박 ×4! +28`, `mul=2 gain=14`. 클라 `piggy fx mul=4`, 칸이 위로 흐려지며 올라감·메소 78 `1x_piggy_break_x4.png`(금빛 띠는 상점 띠 위 가장자리에 얇게 보임) |
| A8 | 설치 중·25스테이지 이상 등장 안 함 | 통과 | `piggy:1000` 가중치: 설치 없음·5스테이지 리롤 5번 → 진열마다 1장(`rollsWithMoreThan1=0`), 설치 중 리롤 20번 0장, 25스테이지 20번 0장 |
| A9 | 돌파 상점 왕복 | 통과 | 유지: 설치(3) → 돌파 상점 → 그 사이 클리어 `piggy=7`(맡긴 진열에 반영) → 고른 뒤 `slot=1 piggy=7 val=7 inst=1`. 깨짐: 3장째 스킬 구매로 돌파 상점이 열리면 그 구매로 저금통이 깨짐(`mesoDelta=6` = +7 −1, 맡긴 진열 칸 빈칸) → 돌아온 뒤 칸 빈칸. **실제 플레이에서는 돌파 상점이 카드 구매로만 열리므로 저금통은 늘 깨진 채 돌아온다**(규칙대로) |
| A10 | 오토가 저금통을 안 사고, 손으로 산 저금통은 오토 구매 때 깨짐 | 통과 | `shop auto buy meso=19 rerolls=0` 뒤 저금통 카드만 남음. 설치 뒤 오토 클리어: `piggy break stored=3 mul=2 gain=6 by=buy`(호출 경로 `ShopAutoBuy`), 같은 클리어 오토 `rerolls=10 burst=true gold=true` |
| U1 | 크기 변화·원형 번짐 없음, 새 UI·설명 문장 없음 | 통과 | 저금통 깨기·메소 비·금테 모두 위치·알파만(`1x_piggy_break_x4.png`, `1x_gold_rain.png`), 설명은 툴팁만 |
| U2 | 원본·MSW 아이콘 비교 | 통과 | `output/preview/piggy_greed_icons.png` 있음(개발자 작성) |
| U3 | 1단계 4·6·8·10·12 회귀 | 통과 | 아래 "1단계 회귀" |
| U4 | 빌드 오류 0, 콘솔 오류 0 | 통과 | 3번의 refresh 모두 `maker_build_logs` error 0, 콘솔 `error`·`LEA-`·`exception` 0건 |

**1단계 회귀**: 금테 표시(`mask=11111`, 금테 5장·가격 1 `1x_gold_rain.png`) · 잠근 금테 유지(클리어 뒤 `same=true cost=1 mask=00100 lock=00100`) · 돌파 상점 왕복 금테 복구(C2 `mask=01111`) · 이자 `+n`·점(보유 40 → `+4` 점 4개 `1x_greed_piggy_cards.png`, 165 → `+10` 점 10개) · 오토 몰아 리롤(A10 `rerolls=10 burst=true gold=true`) · `GoldEnabled=0`(D2) 모두 통과.

**UI §14**: ① 안전 여백 — 메소 칩 요소 4개 빌드 검사 OK, 카드·툴팁 띠 안. ② 시스템 버튼 영역 — 새 요소 모두 화면 아래 왼쪽, 해당 없음. ③ 글자 한 줄 — D4 `+10` 수정, 이자 툴팁 첫 줄 수정(아래). ④ 아이콘 중앙 — 탐욕·저금통 그림 칸 가운데. ⑦ 연출 — 등장 아래→위·사라짐 위로 + 페이드, 스케일 펄스·원형 번짐 없음. ⑪ 툴팁 1개·검은 배경·대상 옆.

### 테스트 중 수정
1. **저금통 칸이 먼저 비워져 오면 사라짐 연출이 빠짐**(개발자 알려진 한계) — 재현: 클라 `_T.lastPiggySeq`를 매 0.01초 비워 깨짐 신호 경로를 막고 서버에서 깨면 칸이 연출 없이 바로 빈 칸(`anim=false` 400번). 수정: `RunShopUILogic.Refresh`에서 설치 저금통 문자열(7번째 칸 1)이 빈 칸으로 바뀌면 구매 연출(`buyAnim`, 위로 + 페이드)을 시작(약 7줄). 같은 재현으로 `[VRF] piggy fx late slot=3`, `anim started` 확인 `1x_fix_piggy_late_rise.png`. 평소 경로(`OnPiggyBreak`)는 그대로.
2. **탐욕 알림이 저금통·황금 알림을 덮어씀** — 깨기·메소 비로 메소가 늘면 같은 틱에 `ShopGreedUpdate`가 "탐욕 공격력 +n%"를 다시 띄워 "저금통 대박 ×4!"·"메소 비! +20"이 화면에 안 보임(같은 틱 `EnhanceSeq` 2번 증가). 수정: `ShopPiggyBreak`·`ShopGoldOpened`가 알림 뒤 `_T.greedQuietSeq = EnhanceSeq`, `ShopGreedUpdate`는 그 값이 그대로면 알림을 생략(3줄). 확인: ×4 깨기에서 탐욕 10 → 14%로 올라도 `msg=저금통 대박 ×4! +28 seqDelta=1`, 메소 비에서도 `msg=메소 비! +20`.
3. **이자 칩 `+10`이 두 줄로 꺾임**(D4) — `.builder-work/run_shop/gold_shop/patch_gold.cjs` `Mp/Gain` x 7·폭 32 → x 9·폭 36(점 묶음 왼쪽 끝 28과 겹치지 않음), 안전 검사 값도 같이, `--write`(엔티티 212개·ID·바인딩 그대로).
4. **이자 툴팁 첫 줄 꺾임** "…+1 (최대 / 10)" — 문구를 `보유 10메소마다 클리어 때 +1 (최대 10)`로 줄임. 확인 `1x_fix_interest_tip.png`.

### 남은 메모 (실패 아님)
- 황금 진열의 **소비 카드**는 아이템 자체 등급으로 나와 목표 등급보다 낮을 수 있다(`GoldTierUp=4` 때 `item1·item2·item4`). D1은 스킬만 다뤘다. 소비 카드도 "+1"을 보장할지 기획 판단.
- 저금통이 다른 경로(서버 구매·오토)로 깨지면, 그 칸에 떠 있던 툴팁은 닫히지 않고 옛 내용으로 남는다(길게 누른 상태에서만). 화면을 누르면 사라짐.
- 실제 플레이에서는 돌파 상점이 열릴 때 저금통이 늘 깨진다(돌파 상점 = 스킬 카드 구매). "돌파 상점 왕복 중 유지"는 디버그 경로에서만 생긴다.
- D1 능력치 대체 경로는 5등급 스킬이 없는 파티에서 다시 볼 것.

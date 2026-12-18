# 특성 4차 개편 — 공격·방어·특수 3길 × 길 안 상반되는 두 갈래 설계

> 최신 기준: 2026-12-17 · 상태: **구현 완료 · Maker 확인 완료**(아래 "구현 기록") · **⚠ 2026-12-17 탭마다 길 2개(6길)로 줄였다 — 맨 끝 "6길로 줄이기" 변경 기록이 현재 기준이고, 본문의 9길·72칸·동료·탐험·타격·사냥감 길 내용은 이력이다. 현재 전체 기준은 [../Engrave/Engrave-Redesign-Spec.md](../Engrave/Engrave-Redesign-Spec.md).** · 작성: 기획자 에이전트, 구현: 개발자 에이전트
> 대체: [20261216-Status-Talent-V3.md](20261216-Status-Talent-V3.md) **B절(특성 12길·맞수 길)만** 대체한다. A절(상태이상 엔진·`StatusTable`·직업 스킬 부여)은 그대로 유효하다.
> 이 문서가 구현되면 [../Engrave/Engrave-Redesign-Spec.md](../Engrave/Engrave-Redesign-Spec.md)를 4차 기준으로 다시 쓴다.

## 0. 사용자 지시 (2026-12-16 오전, 원문)
> "자 다시 개선하자. 공격 방어 특수 3길로 다시 하고, 안에서 고를떄 상태이상이라는곳에서 지속피해와 디버프 둘중 하나를 고르는거야. 그 안에서 약간 상반되는게 있어야지 전체수정해봐"

해석(오케스트레이터 전달, 이대로 설계):
- 탭은 공격·방어·특수 그대로, **탭마다 길 3개 = 9길**. 4단 유지.
- **길 하나 안에 서로 상반되는 두 갈래**. 왼쪽 열 = 갈래 A, 오른쪽 열 = 갈래 B. 단마다 두 칸 중 하나(짝 규칙 `err_pair` 그대로).
- 공격 탭 **상태이상** 길 = 왼쪽 **지속 피해** / 오른쪽 **디버프**. 나머지 8길도 상반되는 두 갈래.
- 한 갈래에 몰아 찍으면 4단 핵심이 열리는 장치 하나. 길 사이 맞수 규칙(Rival)은 없앤다.
- 점수·단 해금·길 보너스 문턱은 그대로. 저장 키 새로(`OrbisTalentV3`) → 모두 0점부터.
- 이름·아이콘은 사용자가 나중에 바꾼다. 아이콘은 지금 표의 48개를 재사용하되 **한 탭 안에서는 겹치지 않게**.

## 1. 설계 렌즈 4줄
1. **도파민** — 4단 핵심이 열리는 순간(갈래 이름이 초록으로 바뀌고 핵심 칸 금테가 켜짐), 판 안에서는 역병 전이·연쇄 처치·최후의 일타·그림자 반격처럼 숫자가 튀는 핵심이 갈래마다 하나씩.
2. **전략적 선택** — 단마다 "이번 갈래를 따라갈지, 반대 갈래 칸 하나를 빌려 올지". 1~3단 세 칸 중 **2칸 이상 고른 쪽의 핵심만** 열리므로, 순수(3:0)는 갈래 시너지를 끝까지, 혼합(2:1)은 반대쪽 유틸 하나를 얻는다. 편성(비숍 유무·근거리 수)과 직업(화상·독 vs 약화·둔화)에 따라 답이 바뀐다.
3. **꾸준한 성장** — 계정 2레벨마다 1점(최대 50). 9길 다 찍기 90점 > 50점이라 끝까지 고르게 된다. 초기화는 무료.
4. **깊지만 단순** — 규칙 한 줄: "**왼쪽과 오른쪽은 서로 다른 길, 핵심은 아래에서 더 많이 고른 쪽만 열린다.**" 새 화면·새 재화 없음. 화면에 더하는 글자는 길마다 갈래 이름 두 개뿐.

## 2. 레퍼런스 (실제 게임 동작, 2026-12-16 웹 확인)
| 게임 | 실제 동작 (요약) | 재미 포인트 | 우리 게임에 옮긴 것 | 출처 |
|---|---|---|---|---|
| Last Epoch — 마스터리 | 모든 마스터리 트리의 **앞 절반**에는 점수를 둘 수 있지만 **뒤 절반은 고른 마스터리 하나만** 열린다. 재분배는 크로노맨서 NPC | 섞을 수는 있지만 끝(정체성)은 하나 | **4단 핵심은 한 갈래만**: 1~3단은 섞어도 되고, 핵심은 다수 쪽 하나만 | maxroll.gg/last-epoch/resources/passives-and-skills |
| Path of Exile — 어센던시 | 미궁(Labyrinth)을 처음 깨면 그 직업의 어센던시 **3개 중 1개**를 고르고, 미궁 난이도마다 2점씩 **최대 8점**. 다른 어센던시로 바꾸려면 점수를 전부 되돌려야 함 | 같은 직업 안에서 정체성이 확 갈림 | 길 안 두 갈래 = 같은 주제(상태이상) 안에서 정체성이 갈리는 하위 선택 | pathofexile.fandom.com/wiki/Ascendancy_class, poedb.tw/us/Ascendancy |
| Hades — 다이달로스 망치 | 무기 강화가 3개 중 1개로 제시되고, **어떤 강화는 서로 배타적**이라 하나를 고르면 같은 동작을 바꾸는 다른 강화가 후보에서 빠진다(패치 노트: 레일 Piercing Fire와 Explosive Fire를 배타로 지정). 한 판에 보통 2개 | 같은 동작을 "꿰뚫기 vs 폭발"처럼 반대 방향으로 바꿈 | **같은 단 두 칸은 반대 방향**(꿰뚫기 vs 폭발 = 무리 vs 거물, 지속 피해 vs 디버프) | hades.fandom.com/wiki/Daedalus_Hammer, supergiantgames.com/blog/hades-the-high-speed-update-patch-notes, maxroll.gg/hades-2/guides/hades-2-daedalus-hammer-upgrades |
| Hades — 밤의 거울 | 줄마다 **기본·대체 특성 중 하나만** 켠다. 재배분은 자유 | 줄마다 양자택일 | 단마다 둘 중 하나(V3부터 유지), 초기화 무료 | hades.wiki.fextralife.com/Mirror+of+the+Night |
| Diablo 4 — 스킬 강화 | 스킬에 점수를 넣으면 '강화' 노드가 열리고, 그 뒤 **두 개 중 하나**의 개조를 고른다(궁극기는 선택 없음). 2026-04 개편 뒤에도 한 갈래에서 큰 개조 하나만 고르는 구조 유지 | 같은 스킬이 두 방향으로 갈림 | 핵심 칸을 "아래에서 투자한 쪽"에 묶음 | maxroll.gg/d4/getting-started/skill-trees, news.xbox.com/en-us/2026/04/22/diablo-4-skill-tree-overhaul/ |
| Grim Dawn — 이중 클래스 | 2레벨에 첫 마스터리, 10레벨에 두 번째 마스터리를 골라 **두 클래스를 섞는다**. 마스터리 막대에 먼저 투자해야 스킬 단이 열리고, 한번 고른 마스터리는 바꿀 수 없음 | 섞는 조합이 빌드의 개성 | 혼합(2:1)을 허용해 "반대 갈래 칸 하나 빌리기"를 선택지로 남김. 단 해금 = 그 길 아래 점수(막대 투자와 같은 원리) | grimdawn.com/guide/character/masteries |
| WoW 용군단 특성 | 선택 노드는 **둘 중 하나**, 아래 줄은 위에 쓴 점수로 열림 | 문턱으로 깊이 조절 | 단 해금 0·3·6·9(V3 유지) | worldofwarcraft.blizzard.com/en-us/news/23797209 |
| Torchlight Infinite 특성 | 3점마다 다음 노드, 12·24점에 **핵심 특성** 하나 선택 | 핵심 칸이 빌드를 정함 | 4단 = 핵심(금테), 갈래마다 하나 | maxroll.gg/torchlight-infinite/getting-started/talent-trees |
| Monster Train — 주·동맹 클랜 | 판마다 **주 클랜 + 동맹 클랜** 두 개를 짝지어 덱이 정해짐. 주 클랜이 챔피언을 정함 | 주력 하나 + 보조 하나 | 다수 갈래 = 주력(핵심 열림), 소수 갈래 칸 = 보조 | destructoid.com/best-clan-combinations-in-monster-train-2/ |

- "길 안 두 갈래 중 다수 쪽만 핵심"과 똑같은 규칙의 게임은 찾지 못했다(확인 못 함). 가장 가까운 것은 Last Epoch(앞 절반 자유·뒤 절반 하나)이고, 우리 규칙은 그것을 길 하나 크기로 줄인 것이다.

## 3. 후보 비교 → 권장안
| 후보 | 규칙 한 줄 | 장점 | 단점 |
|---|---|---|---|
| **A. 다수결 핵심 (권장)** | 4단 핵심은 **같은 열 1~3단에 2칸 이상** 찍어야 열린다 | 4단은 아래 9점(1~3단 모두 3레벨, 단마다 한 칸)이 필요하므로 **항상 정확히 한쪽 핵심만** 열린다. 혼합(2:1)도 허용 → 선택이 둘 | 핵심을 바꾸려면 탭 초기화(무료) |
| B. 몰입 보너스 | 같은 열 3칸 모두면 핵심 수치 ×1.5 | 순수 빌드 보상이 큼 | 핵심이 둘 다 열려 "상반"이 약함, 숫자 두 벌 관리 |
| C. 첫 칸 잠금 | 1단에서 고른 쪽만 2~4단을 고를 수 있음 | 가장 강한 갈림 | 단마다 고르는 재미가 없어짐(사실상 길 18개) |

**권장 A.** 화면에서는 "갈래 이름이 초록으로 켜진 쪽의 핵심만 열린다"로 바로 보인다. B는 나중 손잡이로 남긴다(9절).

## 4. 구조 (예전 12길 vs 새 9길)
| 항목 | V3 (지금) | **V4 (새)** |
|---|---|---|
| 길 | 12 (탭당 4) | **9 (탭당 3)** |
| 길 안 구조 | 왼쪽·오른쪽 칸 의미 없음 | **왼쪽 열 = 갈래 A, 오른쪽 열 = 갈래 B** (상반) |
| 단 / 칸 | 4단 × 2칸 = 96칸 | 4단 × 2칸 = **72칸** (갈래마다 1~3단 3칸 + 핵심 1칸) |
| 최대 레벨 | 1~3단 3, 4단 1 | 그대로 |
| 단 해금(그 길 아래 단 점수) | 0·3·6·9 | 그대로 |
| 짝 규칙 | 같은 단 둘 중 하나 | 그대로 |
| 길 사이 맞수(Rival) | 같은 탭 맞수 길은 한쪽만 3단 이상 | **없앰** |
| **갈래 핵심 규칙(새)** | 없음 | 4단 칸은 **같은 열 1~3단 중 2칸 이상**에 점수가 있어야 열림(`err_branch`) |
| 길 보너스 | 4·7·10점 | 그대로(갈래와 무관하게 길 점수로) |
| 길 하나 / 전부 | 10 / 120 | 10 / **90** |
| 점수 | 계정 2레벨마다 1점, 최대 50 | 그대로(`LvPerPoint = 2`) |
| 저장 키 | `OrbisTalentV2` | **`OrbisTalentV3`** (새 키, V2는 읽지도 지우지도 않음 → 모두 0점부터 = 전부 환급) |
| 판 시작 핵심 배너 | 최대 4 | 그대로(50점이면 핵심 최대 5개) |

## 5. 9길과 갈래
| 탭 | Route | 길 이름 | 갈래 A (왼쪽) | 갈래 B (오른쪽) | 상반되는 점 | A 핵심 | B 핵심 |
|---|---|---|---|---|---|---|---|
| 공격 | `Status` | 상태이상 | **지속 피해** 화상·독·출혈을 세게 | **디버프** 둔화·약화·취약·기절을 세게 | 시간으로 깎기(보스에게도 그대로) vs 적을 약하게 만들어 모두가 세짐(보스에게 절반) | 역병 전이 | 죽음의 표식 |
| 공격 | `Strike` | 타격 | **빠른 손** 공속·연타·쿨타임 | **한 방** 치명·치명 피해·첫 타 | 자주 때리기 vs 한 번에 크게 | 되감기 | 넘치는 급소 |
| 공격 | `Prey` | 사냥감 | **휩쓸기** 범위·일반 몬스터·대상 수 | **일점 집중** 단일·정예·적은 대상 | 많은 적 빨리 vs 큰 적 하나 | 회오리 일격 | 반토막 범위 |
| 방어 | `Guard` | 생존 | **버티기** 체력·방어·받는 피해 감소 | **피하기** 회피·몬스터 둔화·회피 회복 | 맞고 견디기 vs 안 맞기 | 응징의 갑옷 | 그림자 반격 |
| 방어 | `Recover` | 회복 | **흡혈** 때리며·잡으며 회복 | **방벽** 쉬며·맞으며 회복, 위기 방어 | 공격해야 회복 vs 가만히 있어도 회복 | 어둠의 치유 | 축복의 방벽 |
| 방어 | `Party` | 동료 | **합동** 비숍과 함께·연계·고른 돌파 | **결사** 비숍 없이·체력 낮을수록 강함 | 파티를 고르게 vs 혼자 짊어짐 | 세 영웅의 맹세 | 꺾이지 않는 의지 |
| 특수 | `Wealth` | 재물 | **모으기** 이자·저금통 | **걸기** 피의 거래·황금 진열 | 안전하게 불리기 vs 위험을 걸고 대박 | 복리 금고 | 벼랑 끝 광기 |
| 특수 | `Fate` | 운명 | **풍요** 더 많이 얻기(축복 증폭·두 장 모두) | **안목** 더 잘 고르기(리롤·선택지) | 많이 vs 잘 | 축복의 손 | 넓은 축복 |
| 특수 | `Explore` | 탐험 | **보물** 돌발 미션·보물 방·상자 | **장사** 상점 레벨·등급·층 장비 | 길 위의 운 vs 상점 안목 | 욕심쟁이 | 개업 대박 |

### 길 보너스 (길 점수 4·7·10점, 갈래와 무관)
| Route | 4점 | 7점 | 10점 | 새 코드 |
|---|---|---|---|---|
| Status | `StatusDmg` 4 "상태이상 걸린 적에게 주는 피해 +{v}%" | `StatusLv` 1 "상태이상 레벨 +{v}" | `StatusDmg` 8 "상태이상 걸린 적에게 주는 피해 +{v}%" | `StatusLv` 새 코드 |
| Strike | `SkillDmg` 4 "스킬 피해 +{v}%" | `UltGainPct` 10 "궁극기 충전량 +{v}%" | `DefIgnore` 5 "방어율 무시 +{v}%" | - |
| Prey | `ProcChance` 2 "공격 시 발동 스킬 확률 +{v}%p" | `BasicDmg` 6 "기본 공격 피해 +{v}%" | `AtkPct` 3 "공격력 +{v}%" | - |
| Guard | `EliteReduce` 3 "정예·보스에게 받는 피해 -{v}%" | `HighHpReduce` 3 "체력 50% 이상일 때 받는 피해 -{v}%" | `HitNullify` 3 "피격 {v}% 확률로 피해 무효" | - |
| Recover | `HpPct` 4 "최대 체력 +{v}%" | `HealRecv` 10 "받는 회복량 +{v}%" | `DmgReduce` 2 "받는 피해 -{v}%" | - |
| Party | `UltGainPct` 5 "궁극기 충전량 +{v}%" | `AtkPct` 3 "공격력 +{v}%" | `SkillDmg` 5 "스킬 피해 +{v}%" | - |
| Wealth | `StartMeso` 2 "판 시작 메소 +{v}" | `StageMeso` 1 "스테이지 클리어 메소 +{v}" | `GoldMesoPct` 10 "스테이지 클리어 금색 메소 +{v}%" | - |
| Fate | `Reroll` 1 "축복·돌파 상점 다시 뽑기 +{v}회" | `BlessGold` 34 "축복을 고르면 {v}% 확률로 다음 클리어 진열이 황금" | `BreakMeso` 1 "돌파할 때마다 메소 +{v}" | - |
| Explore | `ShopDiscount` 5 "무료 리롤 확률 +{v}%" | `GoddessUp` 10 "여신 제안 이로운 효과 +{v}%" | `TreasurePortal` 30 "정예 뒤 갈림길에 {v}% 확률로 보물 포탈" | - |

- 보너스는 두 갈래 모두에 쓸모 있는 키로 골랐다(예: 상태이상 길 7점 `StatusLv`는 지속 피해·디버프 둘 다 +1).
- 표 `TalentRouteTable`의 열 이름 `Key5/Val5/Label5 · Key10… · Key15…`는 그대로 두고(실제 문턱은 `BonusNeed "4,7,10"`), **`Rival` 열을 지우고 `BranchA,BranchB,DescA,DescB` 4열을 맨 끝에 더한다**(10절).

## 6. 갈래 핵심 규칙 (몰입 장치)
1. **한 줄**: 4단 핵심 칸은 **같은 열(같은 갈래)의 1~3단 칸 중 2칸 이상**에 점수가 있어야 열린다.
2. 4단 자체가 아래 단 점수 9점(= 1·2·3단을 모두 3레벨, 단마다 한 칸)이 있어야 열리므로, 4단이 열린 길에서는 항상 **한쪽 갈래만 2칸 이상** → 핵심은 정확히 하나만 고를 수 있다.
3. 순수(3:0)와 혼합(2:1) 모두 같은 핵심을 얻는다. 혼합은 반대 갈래 칸 하나(예: 지속 피해 빌드가 디버프 `HexLv` 하나를 빌림)를 얻고, 순수는 그 갈래 시너지를 모두 얻는다.
4. 판정 순서(`LockReason`): 없는 칸 `err_node` → 단 해금 `err_tier` → **갈래 `err_branch`**(4단만). 짝 `err_pair`는 지금처럼 `DoTalentUp`에서.
5. 문구: `err_branch` = "핵심은 같은 쪽 칸을 아래에 2개 이상 찍어야 열려요".
6. 불러오기 보정: `PruneLevels`의 맞수 부분을 지우고, 잠김 반복 루프(단 2~4)가 `IsNodeOpen`으로 `err_branch`도 자동으로 걸러 환급한다(로그 `[VRF] talent refund locked node <Id>`). 판 시작 `TalentRunData`도 같은 함수로 거른다(V3 4차 수정 그대로).
7. 화면: 길 머리에 갈래 이름 두 개(왼쪽·오른쪽 열 위). 그 열 1~3단에 2칸 이상 찍히면 그 갈래 이름이 **초록(`TextGood`)**, 아니면 회색(`TextSub`). 잠긴 핵심 칸은 지금 잠금 덮개 + 상세 칸 잠김 사유.

## 7. 72칸 표
열: Id(`길_단_열`) · Tab · Route · Tier · Col · 갈래(A=왼쪽 열, B=오른쪽 열) · Name(임시) · EffectKey · PerLv · MaxLv · IconRUID(임시, 괄호는 V3 표에서 가져온 칸 Id, `*`는 같은 탭 안 겹침을 피하려고 다른 칸 그림을 쓴 것) · Desc(`{v}` = 레벨 합 값, `{c:키=기본}` = RunConfig 자리표) · Rule(금테) · 새 코드.
- **한 탭 24칸 안에서 아이콘 겹침 0**(공격 24종·방어 24종·특수 24종 확인). 탭이 다르면 같은 그림을 쓸 수 있다.
- **72칸의 EffectKey 72종이 모두 다르다.** 이 중 70종은 지금 코드가 이미 읽는 키다. 새 코드는 `DotSpread`·`KillSplash` 2칸 + 길 보너스 `StatusLv` 1개 = **3개**.
- 모든 4단(핵심)은 Rule 1(금테). 1~3단 Rule 값은 V3 표 값을 그대로 옮겼다(편성 조건·판 규칙 칸).

#### Status — 왼쪽 A **지속 피해** / 오른쪽 B **디버프**

| Id | Tab | Route | Tier | Col | 갈래 | Name | EffectKey | PerLv | MaxLv | IconRUID (임시, V3 출처) | Desc | Rule | 새 코드 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Status_1_1 | Atk | Status | 1 | 1 | A 지속 피해 | 진한 고통 | `DotDmg` | 8 | 3 | `b17d47333423400f9b7e4ff1d5d74ad5` (Dot_3_1) | 지속 피해 +{v}% | 0 | - |
| Status_1_2 | Atk | Status | 1 | 2 | B 디버프 | 약자 사냥 | `HexDmg` | 4 | 3 | `9f73253e798e459abceba700d648f7f4` (Dot_1_1*) | 디버프 걸린 적에게 주는 피해 +{v}% | 0 | - |
| Status_2_1 | Atk | Status | 2 | 1 | A 지속 피해 | 깊어지는 상처 | `DotLv` | 1 | 3 | `442ec85d6a714ddd9b4cb062775cbc2c` (Dot_1_2*) | 지속 피해(화상·독·출혈) 레벨 +{v} | 0 | - |
| Status_2_2 | Atk | Status | 2 | 2 | B 디버프 | 무거운 저주 | `HexLv` | 1 | 3 | `55f415384df14dffbbc4e17f7cec30b0` (Hex_1_1) | 디버프(둔화·약화·취약·기절) 레벨 +{v} | 0 | - |
| Status_3_1 | Atk | Status | 3 | 1 | A 지속 피해 | 긴 고통 | `DotTimePct` | 15 | 3 | `2b0acc0c86f541398c14117b92d848d7` (Dot_3_2) | 지속 피해 시간 +{v}% | 0 | - |
| Status_3_2 | Atk | Status | 3 | 2 | B 디버프 | 긴 저주 | `HexTimePct` | 15 | 3 | `1fd1da489dbd4e6d9f6fcf612de80bbc` (Dot_2_2*) | 디버프 시간 +{v}% (기절 제외) | 0 | - |
| Status_4_1 | Atk | Status | 4 | 1 | A 지속 피해 | 역병 전이 | `DotSpread` | 1 | 1 | `2b87af61b99d4392801e3a7c607c9a19` (Dot_4_1) | 지속 피해가 걸린 적이 쓰러지면 남은 화상·독·출혈이 가장 가까운 적에게 옮겨 간다(시간 새로, 옮겨 간 것은 다시 옮지 않음) | 1 | 새 코드 |
| Status_4_2 | Atk | Status | 4 | 2 | B 디버프 | 죽음의 표식 | `HexBurst` | 15 | 1 | `c1a4af4338af4bc98e64506c14996941` (Hex_4_1) | 디버프가 3종 이상 걸린 적에게 최대 체력 {v}% 피해 1회 (몬스터마다 1번, 정예·보스는 절반) | 1 | 새 코드 |

#### Strike — 왼쪽 A **빠른 손** / 오른쪽 B **한 방**

| Id | Tab | Route | Tier | Col | 갈래 | Name | EffectKey | PerLv | MaxLv | IconRUID (임시, V3 출처) | Desc | Rule | 새 코드 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Strike_1_1 | Atk | Strike | 1 | 1 | A 빠른 손 | 속도의 알약 | `Speed` | 3 | 3 | `1e51faafbdbf4a6f94b7e9af1313d639` (Hex_2_1*) | 공격 속도 +{v}% | 0 | - |
| Strike_1_2 | Atk | Strike | 1 | 2 | B 한 방 | 날카로운 눈 | `Crit` | 2 | 3 | `2d8fb860f50549c091b80df3d0bbe22e` (Hex_2_2*) | 치명타 확률 +{v}%p | 0 | - |
| Strike_2_1 | Atk | Strike | 2 | 1 | A 빠른 손 | 연타 베기 | `DoubleHit` | 5 | 3 | `f73042275dc34ed38c0dda6af33f2bde` (Hex_4_2*) | 기본 공격 시 {v}% 확률로 한 번 더 공격 | 0 | - |
| Strike_2_2 | Atk | Strike | 2 | 2 | B 한 방 | 급소 난도질 | `CritDmg` | 8 | 3 | `8a0a3c5113944728b2a2cd88fa30275b` (Haste_2_1*) | 치명타 피해 +{v}%p | 0 | - |
| Strike_3_1 | Atk | Strike | 3 | 1 | A 빠른 손 | 가벼운 몸놀림 | `CdReduce` | 2 | 3 | `50a17d6899e04e2eab21fe0f2d315519` (Haste_4_1*) | 스킬 재사용 대기시간 -{v}% | 0 | - |
| Strike_3_2 | Atk | Strike | 3 | 2 | B 한 방 | 기습 | `FirstHitDmg` | 10 | 3 | `8a0b0d445b0448eb8265cb123245b38f` (Assassin_2_2) | 첫 타격 피해 +{v}% | 0 | - |
| Strike_4_1 | Atk | Strike | 4 | 1 | A 빠른 손 | 되감기 | `CastRefund` | 25 | 1 | `ccc5ef2e6715474ab1ffc69a8c8561a8` (Haste_4_2) | 스킬을 쓰면 {v}% 확률로 재사용 대기시간·마나 비용의 절반을 돌려받음 | 1 | 새 코드 |
| Strike_4_2 | Atk | Strike | 4 | 2 | B 한 방 | 넘치는 급소 | `CritOverflow` | 1 | 1 | `ff79ae441eb44cea8ca0a01f29708e03` (Assassin_4_1) | 치명타 확률이 100%를 넘으면 넘은 1%p마다 치명타 피해 +1%p | 1 | 새 코드 |

#### Prey — 왼쪽 A **휩쓸기** / 오른쪽 B **일점 집중**

| Id | Tab | Route | Tier | Col | 갈래 | Name | EffectKey | PerLv | MaxLv | IconRUID (임시, V3 출처) | Desc | Rule | 새 코드 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Prey_1_1 | Atk | Prey | 1 | 1 | A 휩쓸기 | 넓은 칼날 | `AoeDmg` | 5 | 3 | `064dad3f9a45484a9f7f0a9ef0aa953d` (Tough_1_1*) | 범위 공격 피해 +{v}% | 0 | - |
| Prey_1_2 | Atk | Prey | 1 | 2 | B 일점 집중 | 날 선 일격 | `SingleDmg` | 5 | 3 | `b511edeedf2041e2be2ed6f39a50641e` (Recover_1_2*) | 단일 공격 피해 +{v}% | 0 | - |
| Prey_2_1 | Atk | Prey | 2 | 1 | A 휩쓸기 | 잡몹 사냥 | `NormalDmg` | 8 | 3 | `a0bf130e5af340f383eaa35bdad5a09f` (Evasion_3_2*) | 일반 몬스터에게 주는 피해 +{v}% | 0 | 새 코드 |
| Prey_2_2 | Atk | Prey | 2 | 2 | B 일점 집중 | 거인 사냥 | `EliteDmg` | 8 | 3 | `3b9ba76a1b22485a929c9409d201c7af` (Tough_2_1*) | 정예·보스에게 주는 피해 +{v}% | 0 | - |
| Prey_3_1 | Atk | Prey | 3 | 1 | A 휩쓸기 | 넓게 휩쓸기 | `ExtraTargets` | 1 | 3 | `0779fd36074b4483928e05481ce408bb` (Counter_1_1*) | 범위 공격의 최대 대상 +{v}마리 | 0 | 새 코드 |
| Prey_3_2 | Atk | Prey | 3 | 2 | B 일점 집중 | 고독한 사냥 | `FewTargetDmg` | 10 | 3 | `0550dc6ddd4f40ccafbc26c15e61a082` (Counter_1_2*) | 맞는 적이 1마리면 피해 +{v}%. 2마리면 그 절반 | 0 | 새 코드 |
| Prey_4_1 | Atk | Prey | 4 | 1 | A 휩쓸기 | 회오리 일격 | `BasicAoe` | 1 | 1 | `00000001b70033001fe5860b50534379` (Counter_2_1*) | 기본 공격이 범위 공격으로 바뀜 (최대 3마리에게 같은 피해) | 1 | 새 코드 |
| Prey_4_2 | Atk | Prey | 4 | 2 | B 일점 집중 | 반토막 범위 | `HalfTargets` | 50 | 1 | `278bd982b3724efd97a086cffdfeca94` (Counter_2_2*) | 모든 범위 공격의 대상 수가 절반(올림)이 되지만 피해 +{v}% | 1 | 새 코드 |

#### Guard — 왼쪽 A **버티기** / 오른쪽 B **피하기**

| Id | Tab | Route | Tier | Col | 갈래 | Name | EffectKey | PerLv | MaxLv | IconRUID (임시, V3 출처) | Desc | Rule | 새 코드 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Guard_1_1 | Def | Guard | 1 | 1 | A 버티기 | 단단한 체력 | `HpPct` | 3 | 3 | `064dad3f9a45484a9f7f0a9ef0aa953d` (Tough_1_1) | 최대 체력 +{v}% | 0 | - |
| Guard_1_2 | Def | Guard | 1 | 2 | B 피하기 | 옆걸음 | `Evade` | 2 | 3 | `55f415384df14dffbbc4e17f7cec30b0` (Evasion_1_1) | 회피율 +{v}% (상한 50%) | 0 | - |
| Guard_2_1 | Def | Guard | 2 | 1 | A 버티기 | 튼튼한 갑옷 | `DefPct` | 6 | 3 | `1e51faafbdbf4a6f94b7e9af1313d639` (Tough_1_2) | 방어력 +{v}% | 0 | - |
| Guard_2_2 | Def | Guard | 2 | 2 | B 피하기 | 느려지는 시간 | `MonSlow` | 4 | 3 | `1fd1da489dbd4e6d9f6fcf612de80bbc` (Haste_3_1) | 몬스터 공격 간격 +{v}% | 0 | - |
| Guard_3_1 | Def | Guard | 3 | 1 | A 버티기 | 강철 피부 | `DmgReduce` | 2 | 3 | `3b9ba76a1b22485a929c9409d201c7af` (Tough_2_1) | 받는 피해 -{v}% | 0 | - |
| Guard_3_2 | Def | Guard | 3 | 2 | B 피하기 | 한숨 돌리기 | `EvadeHeal` | 1 | 3 | `a0bf130e5af340f383eaa35bdad5a09f` (Evasion_3_2) | 회피할 때 최대 체력 {v}% 회복 | 0 | - |
| Guard_4_1 | Def | Guard | 4 | 1 | A 버티기 | 응징의 갑옷 | `Thorns` | 30 | 1 | `f73042275dc34ed38c0dda6af33f2bde` (Tough_4_1) | 받은 피해의 {v}%를 반사 | 1 | - |
| Guard_4_2 | Def | Guard | 4 | 2 | B 피하기 | 그림자 반격 | `EvadeCounter` | 100 | 1 | `2b87af61b99d4392801e3a7c607c9a19` (Evasion_4_1) | 회피할 때 공격력 {v}% 반격 | 1 | - |

#### Recover — 왼쪽 A **흡혈** / 오른쪽 B **방벽**

| Id | Tab | Route | Tier | Col | 갈래 | Name | EffectKey | PerLv | MaxLv | IconRUID (임시, V3 출처) | Desc | Rule | 새 코드 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Recover_1_1 | Def | Recover | 1 | 1 | A 흡혈 | 생명 흡수 | `LifestealPct` | 1 | 3 | `b511edeedf2041e2be2ed6f39a50641e` (Recover_1_2) | 준 피해의 {v}%만큼 체력 회복 | 0 | - |
| Recover_1_2 | Def | Recover | 1 | 2 | B 방벽 | 정비 시간 | `ClearHeal` | 5 | 3 | `b17d47333423400f9b7e4ff1d5d74ad5` (Tough_2_2*) | 스테이지 클리어 시 최대 체력의 {v}% 회복 | 0 | - |
| Recover_2_1 | Def | Recover | 2 | 1 | A 흡혈 | 처치 회복 | `KillHeal` | 1 | 3 | `2d8fb860f50549c091b80df3d0bbe22e` (Tough_4_2*) | 몬스터 처치 시 최대 체력의 {v}% 회복 | 0 | - |
| Recover_2_2 | Def | Recover | 2 | 2 | B 방벽 | 응급 약제 | `HitHeal` | 4 | 3 | `50a17d6899e04e2eab21fe0f2d315519` (Recover_4_1*) | 피격 시 10% 확률로 최대 체력의 {v}% 회복 | 0 | - |
| Recover_3_1 | Def | Recover | 3 | 1 | A 흡혈 | 승리의 숨결 | `BossHeal` | 5 | 3 | `0779fd36074b4483928e05481ce408bb` (Counter_1_1*) | 정예·보스 처치 시 최대 체력의 {v}% 회복 | 0 | - |
| Recover_3_2 | Def | Recover | 3 | 2 | B 방벽 | 그림자 방벽 | `Bulwark` | 10 | 3 | `0550dc6ddd4f40ccafbc26c15e61a082` (Counter_1_2*) | 체력 50% 이하일 때 방어력 +{v}% | 0 | - |
| Recover_4_1 | Def | Recover | 4 | 1 | A 흡혈 | 어둠의 치유 | `CritHeal` | 1.5 | 1 | `00000001b70033001fe5860b50534379` (Counter_2_1*) | 치명타마다 최대 체력 {v}% 회복 | 1 | - |
| Recover_4_2 | Def | Recover | 4 | 2 | B 방벽 | 축복의 방벽 | `HitShield` | 8 | 1 | `278bd982b3724efd97a086cffdfeca94` (Counter_2_2*) | 피격 시 최대 체력 {v}% 보호막 (캐릭터마다 5초에 1회) | 1 | - |

#### Party — 왼쪽 A **합동** / 오른쪽 B **결사**

| Id | Tab | Route | Tier | Col | 갈래 | Name | EffectKey | PerLv | MaxLv | IconRUID (임시, V3 출처) | Desc | Rule | 새 코드 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Party_1_1 | Def | Party | 1 | 1 | A 합동 | 연계 공격 | `LinkDmg` | 5 | 3 | `6012d865842e4f33b77034ae316a6321` (Counter_3_1) | 다른 구성원의 스킬이 적중한 뒤 {c:TalentLinkSec=2}초 안에 적중한 스킬 피해 +{v}% | 1 | - |
| Party_1_2 | Def | Party | 1 | 2 | B 결사 | 결사의 눈 | `NoHealer` | 4 | 3 | `00000001b70033006f2398a4ccd0b8d8` (Counter_3_2*) | 파티에 비숍이 없으면 공격력 +{v}% | 1 | - |
| Party_2_1 | Def | Party | 2 | 1 | A 합동 | 치유의 오라 | `HealerAlly` | 5 | 3 | `100305a427fe4dfa8c247d56e41d194e` (Counter_4_2*) | 파티에 비숍이 있으면 스테이지 클리어 시 최대 체력의 {v}% 회복 | 1 | - |
| Party_2_2 | Def | Party | 2 | 2 | B 결사 | 배수진 | `LowHpAtk` | 5 | 3 | `9f73253e798e459abceba700d648f7f4` (Dot_1_1*) | 체력 50% 이하일 때 공격력 +{v}% | 0 | - |
| Party_3_1 | Def | Party | 3 | 1 | A 합동 | 합동 수련 | `EvenGrowth` | 2 | 3 | `442ec85d6a714ddd9b4cb062775cbc2c` (Dot_1_2*) | 돌파를 1번 이상 한 구성원 1명당 공격력 +{v}% | 1 | - |
| Party_3_2 | Def | Party | 3 | 2 | B 결사 | 연막 뿌리기 | `LowHpReduce` | 4 | 3 | `2b0acc0c86f541398c14117b92d848d7` (Dot_3_2*) | 체력 30% 이하일 때 받는 피해 -{v}% | 0 | - |
| Party_4_1 | Def | Party | 4 | 1 | A 합동 | 세 영웅의 맹세 | `Trinity` | 25 | 1 | `c1a4af4338af4bc98e64506c14996941` (Hex_4_1*) | 세 구성원이 모두 돌파를 1번 이상 하면 공격력·궁극기 충전량 +{v}% | 1 | - |
| Party_4_2 | Def | Party | 4 | 2 | B 결사 | 꺾이지 않는 의지 | `LastStand` | 30 | 1 | `8a0a3c5113944728b2a2cd88fa30275b` (Haste_2_1*) | 판마다 1회 쓰러질 때 체력 {v}%로 버팀 | 1 | - |

#### Wealth — 왼쪽 A **모으기** / 오른쪽 B **걸기**

| Id | Tab | Route | Tier | Col | 갈래 | Name | EffectKey | PerLv | MaxLv | IconRUID (임시, V3 출처) | Desc | Rule | 새 코드 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Wealth_1_1 | Util | Wealth | 1 | 1 | A 모으기 | 알뜰 저축 | `InterestMax` | 1 | 3 | `5117d5e3fdec44429b47848fe01f471d` (Wealth_1_1) | 이자 상한 +{v} | 0 | - |
| Wealth_1_2 | Util | Wealth | 1 | 2 | B 걸기 | 피의 거래 | `BloodPrice` | 1 | 3 | `90cdac1e7aea4ff3b4781ab1858d5012` (Gamble_1_1) | 스테이지 클리어 메소 +{v}, 클리어 회복 -{v}×{c:BloodHealPer=5}%p | 1 | - |
| Wealth_2_1 | Util | Wealth | 2 | 1 | A 모으기 | 저금 습관 | `PiggyGrowUp` | 1 | 3 | `fc221dcfcd8b4a338de5639d10b3d710` (Wealth_1_2*) | 저금통이 불어날 때마다 +{v} 더 | 0 | - |
| Wealth_2_2 | Util | Wealth | 2 | 2 | B 걸기 | 운명의 카드 | `GoldLuck` | 1 | 3 | `0764c9b610f940af9efa23a40949a576` (Gamble_2_2) | 리롤 황금 진열 확률 +{v}%p | 0 | - |
| Wealth_3_1 | Util | Wealth | 3 | 1 | A 모으기 | 황금 돼지 | `PiggyBigUp` | 2 | 3 | `95a890641a2141bfa817b7a8abd2d590` (Wealth_3_1) | 저금통 대박(×4) 확률 +{v}%p | 0 | - |
| Wealth_3_2 | Util | Wealth | 3 | 2 | B 걸기 | 세 장의 행운 | `GoldTripleUp` | 5 | 3 | `c7a95643f6274e00b574f8d7fabd0f46` (Gamble_3_2) | 황금 진열 같은 스킬 3장 확률 +{v}%p | 0 | - |
| Wealth_4_1 | Util | Wealth | 4 | 1 | A 모으기 | 복리 금고 | `Compound` | 1 | 1 | `974cab08af37452eb982e7c8120c78dd` (Wealth_4_2) | 이자 상한 {c:CompoundCapMul=2}배, 대신 스테이지 클리어 메소 -{c:CompoundMesoCut=2} | 1 | - |
| Wealth_4_2 | Util | Wealth | 4 | 2 | B 걸기 | 벼랑 끝 광기 | `EdgeGold` | 1 | 1 | `c1a4af4338af4bc98e64506c14996941` (Gamble_4_1) | 메인 캐릭터 체력 {c:EdgeHpPct=30}% 이하로 스테이지를 깨면 그 클리어 진열이 황금 | 1 | - |

#### Fate — 왼쪽 A **풍요** / 오른쪽 B **안목**

| Id | Tab | Route | Tier | Col | 갈래 | Name | EffectKey | PerLv | MaxLv | IconRUID (임시, V3 출처) | Desc | Rule | 새 코드 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fate_1_1 | Util | Fate | 1 | 1 | A 풍요 | 축복 증폭 | `BlessPower` | 20 | 3 | `e65b2d0a925e448789f67eab8aa9c244` (Break_2_2) | 축복 효과 +{v}% | 1 | - |
| Fate_1_2 | Util | Fate | 1 | 2 | B 안목 | 덤 한 번 | `FreeReroll` | 2 | 3 | `4e3b5548f3ad4da88735d06a1feffd9a` (Break_1_1) | 판 시작 무료 리롤 {v}회 | 1 | - |
| Fate_2_1 | Util | Fate | 2 | 1 | A 풍요 | 깨달음의 행운 | `BreakBoth` | 5 | 3 | `ccc5ef2e6715474ab1ffc69a8c8561a8` (Break_2_1) | 돌파 상점에서 {v}% 확률로 두 장 모두 얻기 | 1 | - |
| Fate_2_2 | Util | Fate | 2 | 2 | B 안목 | 카드 바꿔치기 | `RerollOne` | 1 | 3 | `00000001b70033005c310f7961589b9b` (Break_1_2) | 다시 뽑기 +{v}회 · 축복 카드 한 장만 다시 뽑기 | 1 | - |
| Fate_3_1 | Util | Fate | 3 | 1 | A 풍요 | 한 번 더 축복 | `BlessExtraStage` | 34 | 3 | `e9114903e18e4b83904d163fc9f20791` (Break_3_1) | 21스테이지에도 {v}% 확률로 축복 3택 | 1 | - |
| Fate_3_2 | Util | Fate | 3 | 2 | B 안목 | 넓은 시야 | `ExtraPick` | 5 | 3 | `3dbc656ddfc24480939a125ed4758786` (Break_3_2) | 돌파 상점 선택지 +1 확률 +{v}%p | 1 | - |
| Fate_4_1 | Util | Fate | 4 | 1 | A 풍요 | 축복의 손 | `BlessDouble` | 1 | 1 | `ea5951b165714bc0849723a9556a5995` (Break_4_2) | 축복 3택에서 2장을 고른다 | 1 | - |
| Fate_4_2 | Util | Fate | 4 | 2 | B 안목 | 넓은 축복 | `BlessFour` | 100 | 1 | `3886c7f65f48489a88079740857968f1` (Break_4_1) | 축복 카드 {v}% 확률로 4장 | 1 | - |

#### Explore — 왼쪽 A **보물** / 오른쪽 B **장사**

| Id | Tab | Route | Tier | Col | 갈래 | Name | EffectKey | PerLv | MaxLv | IconRUID (임시, V3 출처) | Desc | Rule | 새 코드 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Explore_1_1 | Util | Explore | 1 | 1 | A 보물 | 호기심 | `MysteryUp` | 5 | 3 | `8a0a3c5113944728b2a2cd88fa30275b` (Explore_1_2) | 돌발 미션 확률 +{v}%p | 0 | - |
| Explore_1_2 | Util | Explore | 1 | 2 | B 장사 | 장사 수완 | `ShopXpUp` | 1 | 3 | `01371e98db084a748c189d89a25c34d4` (Wealth_3_2) | 상점 레벨업 경험치 +{v} | 0 | - |
| Explore_2_1 | Util | Explore | 2 | 1 | A 보물 | 수상한 발견 | `MysteryGain` | 20 | 3 | `00000001b7003300b6209f1575a8c8bc` (Wealth_4_1*) | 보물 상자 메소 +{v}% | 0 | - |
| Explore_2_2 | Util | Explore | 2 | 2 | B 장사 | 감정안 | `ShopEpic` | 3 | 3 | `14c64ff02eb64da0be624eed933e9d9c` (Gamble_2_1*) | 상점 높은 등급 확률 +{v}%p | 0 | - |
| Explore_3_1 | Util | Explore | 3 | 1 | A 보물 | 보물 지도 | `TreasureExtra` | 34 | 3 | `20c67c7249ee43c8975fdd8b6bc8fab5` (Explore_3_1) | {v}% 확률로 그 층 보물 방 한 번 더 | 1 | - |
| Explore_3_2 | Util | Explore | 3 | 2 | B 장사 | 장비 감정 | `FloorGearEpic` | 5 | 3 | `0b63f7c97e2c48c49e786f4055737dba` (Explore_3_2) | 층 장비 높은 등급 확률 +{v}%p | 1 | - |
| Explore_4_1 | Util | Explore | 4 | 1 | A 보물 | 욕심쟁이 | `TreasureTwo` | 1 | 1 | `00000001b7003300525abfde0e05d5dd` (Explore_4_2) | 보물 상자를 2개 연다 | 1 | - |
| Explore_4_2 | Util | Explore | 4 | 2 | B 장사 | 개업 대박 | `OpenSale` | 6 | 1 | `ff79ae441eb44cea8ca0a01f29708e03` (Gamble_3_1*) | 판에서 처음 사는 카드 {v}장 가격 -1 | 1 | - |

### 새 코드가 필요한 3개
| 키 | 어디서 | 할 일 |
|---|---|---|
| `DotSpread` (Status_4_1 역병 전이) | `Tower/StatusLogic.mlua` `OnMonsterDeath(e)` | 지금 `PoisonSpread` 분기를 넓힌다: `Bonus(mgr,"DotSpread") > 0`(또는 `PoisonSpread > 0`)이면 독 중첩(지금 코드 그대로)에 더해 `st.dot`의 화상·출혈도 가장 가까운 적(`Nearest(mgr, e, 1)`)에게 `Apply(rec.actor, id, 0, to, { fixedLv = rec.lv, mul = rec.mul, noSpread = true })`(시간은 기본 시간 새로). `noSpread`가 붙은 것은 다시 옮기지 않음. 로그 `[VRF] status dot spread n=<개수> from=<이름> to=<이름>` |
| `KillSplash` (Prey_4_1 연쇄 처치) | `Tower/TowerRunManager.mlua` 새 `KillSplashFrom(e)` | `KillQueued`(7415줄 근처)와 맨 앞 몬스터 처치(7977줄 근처)의 `_StatusLogic:OnMonsterDeath` 바로 앞에서 호출. `v = Bonus("KillSplash")`가 0보다 크고 `self._T.killSplashing`이 아니면: 가장 가까운 살아 있는 몬스터 하나에 `math.floor(처치한 캐릭터 공격력(ActorAtk, 없으면 PlayerAtk) × v / 100)`을 `SwapDmgCtx({ aoe = true })` + `ApplySplashDamage(to, dmg, false, 0)`로 준다. 그 피해로 또 쓰러져도 다시 번지지 않게 호출 동안 `self._T.killSplashing = true`. 로그 `[VRF] talent kill splash dmg=<n> to=<이름>` |
| `StatusLv` (Status 길 7점 보너스) | `Tower/StatusLogic.mlua` `FinalLv` | 243줄 갈래 보너스(`DotLv`/`HexLv`) 다음에 `lv = lv + self:Bonus(mgr, "StatusLv")` 한 줄(지속 피해·디버프 모두) |

## 8. 빠진 칸 (V3 96칸 → V4 72칸)
### 길 보너스로 옮긴 키 (칸에서는 빠졌지만 효과는 남음)
`UltGainPct`(기 모으기) · `ProcChance`(기세 타기) · `SkillDmg`(넘치는 기운) · `DefIgnore`(갑옷 틈새) · `EliteReduce`(기세 꺾기) · `HighHpReduce`(흐트러뜨리기) · `HitNullify`(**허상** 핵심 → 생존 길 10점 보너스 3%) · `HealRecv`(생명력 증폭) · `StartMeso`(출발 자금) · `StageMeso`(잔돈 줍기) · `GoldMesoPct`(금빛 손길) · `BlessGold`(**금빛 축복** → 운명 길 7점 보너스) · `ShopDiscount`(단골손님) · `TreasurePortal`(**보물 포탈** 핵심 → 탐험 길 10점 보너스 30%)

### 아예 빠진 칸 (특성에서 키를 더 쓰지 않음, 코드는 남김 — 축복·유물·층 장비가 쓸 수 있음)
| V3 Id | 이름 | 키 | 규칙 칸 | 빠진 이유 |
|---|---|---|---|---|
| Dot_1_1·Dot_1_2·Dot_2_1 | 불씨 키우기·독샘·깊은 상처 | `BurnLv` `PoisonLv` `BleedLv` | | 갈래 칸이 4개뿐 → 종류별 레벨 대신 갈래 전체 `DotLv`(칸)로 합침 |
| Dot_2_2 | 끈질긴 독 | `PoisonMax` | | 위와 같음 |
| Dot_4_1 | 업화 번짐 | `BurnNova` | ○ | 화상 전용이라, 지속 피해 핵심을 모든 종류에 듣는 `DotSpread`로 넓힘 |
| Dot_4_2 | 역병 전이(독만) | `PoisonSpread` | ○ | `DotSpread`(이름 그대로 '역병 전이')로 대체 |
| Hex_1_1·1_2·2_1·2_2 | 무거운 족쇄·기운 빼기·약점 노출·뇌진탕 | `SlowLv` `WeakLv` `VulnLv` `StunLv` | | 갈래 전체 `HexLv`(칸)로 합침 |
| Hex_4_2 | 거인 족쇄 | `HexBoss` | ○ | 디버프 핵심은 하나(약점 간파). 보스 절반 규칙이 지속 피해와 디버프를 가르는 '상반됨'이 됨 |
| Haste_4_1 | 질풍 가속 | `CritCd` | ○ | 빠른 손 핵심은 되감기 하나 |
| Assassin_4_2 | 연쇄 급소 | `CritExtra` | ○ | 한 방 핵심은 넘치는 급소 하나 |
| Counter_1_1·1_2 | 앞줄 지키기·뒷줄 저격 | `FrontLine` `BackLine` | ○ | 동료 길 축을 '비숍과 함께 vs 없이'로 정함 |
| Gamble_1_2 | 행운의 알약 | `GoldStageUp` | | 걸기 갈래 칸 부족(황금 진열은 `GoldLuck`·`GoldTripleUp`·`EdgeGold`가 맡음) |
| Gamble_2_1 | 도발의 포효 | `TrialMore` | ○ | 붉은 길 칸 2개를 한 번에 뺌 |
| Gamble_3_1 | 핏빛 전리품 | `TrialMesoUp` | ○ | 위와 같음 |
| Gamble_4_2 | 도박사의 패 | `MysteryLuck` | ○ | 걸기 핵심은 벼랑 끝 광기 하나 |

- 같은 키가 두 칸이던 것(`DefPct` 5·7 → `DefPct` 6 한 칸, `DmgReduce` 1·2 → 2 한 칸)은 하나로 합쳤다.
- 빠진 규칙 칸(금테) 정리: **업화 번짐 · 거인 족쇄 · 질풍 가속 · 연쇄 급소 · 앞줄 지키기 · 뒷줄 저격 · 도발의 포효 · 핏빛 전리품 · 도박사의 패** (허상·금빛 축복·보물 포탈은 길 보너스로 남음, 역병 전이는 넓혀서 남음).

### 살린 규칙 칸 (어젯밤 이름)
축복의 손 · 복리 금고 · 벼랑 끝 광기(아슬아슬) · 세 영웅의 맹세(삼위일체) · 욕심쟁이 · 덤 한 번(리롤) · 카드 바꿔치기 · 넓은 축복 · 깨달음의 행운 · 축복 증폭 · 한 번 더 축복 · 개업 대박 · 피의 거래 · 연계 공격 · 치유의 오라 · 결사의 눈 · 합동 수련 · 보물 지도 · 장비 감정 · 넓은 시야(V3 길 보너스 `ExtraPick`을 칸으로 올림) · 그리고 핵심 폭풍 해방 · 그림자 암살 · 최후의 일타 · 응징의 갑옷 · 그림자 반격 · 어둠의 치유 · 축복의 방벽 · 꺾이지 않는 의지 · 약점 간파 · 역병 전이(넓힘).

## 9. 수치 근거와 조절 손잡이
- 칸 수치는 V3 값을 그대로 옮겼다. V3에 칸이 없던 키(`AoeDmg` 5·`FarDmg` 6·`SingleDmg` 5·`EliteCritDmg` 10·`LowHpAtk` 5·`LowHpReduce` 4·`Bulwark` 10·`PiggyGrowUp` 1)는 유물·층 장비·옛 각인 값과 비슷하게 잡았다.
- `DotLv`·`HexLv` 칸은 1×3 = 최대 +3레벨. V3에서 화상 하나에 최대 +4(종류 3 + 길 보너스 1)였으므로, 상태이상 길 7점 `StatusLv` +1을 더하면 +4로 같고 대신 모든 종류에 붙는다.
- `EliteCritDmg`는 코드가 `MonsterElite`(정예)일 때만 읽으므로 설명을 "정예에게"로 썼다. 보스에도 붙이려면 코드 확인 후 설명을 고친다.
- `KillSplash` 80% 1회(번지지 않음), `DotSpread`는 옮긴 것은 다시 옮지 않음 — 무한 연쇄 없음.
- 지속 피해 vs 디버프의 상반됨은 V3 A절 규칙이 이미 만든다: 지속 피해는 보스·정예에게 줄지 않음, 디버프는 보스·정예에게 효과 절반(약점 간파는 보스에게도 그대로 붙는 피해 증가라 보스전 보완).
- 손잡이: `TalentTable.PerLv`(칸), `TalentRouteTable.Val*`(보너스), `PlayerTalent.BranchNeed = 2`(핵심 조건 칸 수, 3이면 순수 빌드만 핵심), `PlayerTalent.LvPerPoint = 2`.
- 나중 후보(이번엔 안 함): 3절 B안 "순수(3:0)면 핵심 수치 ×1.5"(`BranchPureMul`).

## 10. 바꿀 파일·함수 (개발자가 이것만 보고 구현)
### 10-1. 표 생성기 `.builder-work/talent_v4/gen_tables.cjs` (새, `talent_v3/gen_tables.cjs`를 복사해 고침, 멱등 `--write`)
- 칸 정의는 7절 표 그대로(순서: 길마다 1-1, 1-2, 2-1, 2-2, 3-1, 3-2, 4-1, 4-2).
- **아이콘은 IconRUID 열의 RUID 값을 직접 넣는다.** V3 생성기는 `git show HEAD`의 옛 Id에서 복사했는데, HEAD가 이미 V3 표라 그 방식은 더 이상 맞지 않는다.
- 생성 때 검사: 72행, 탭마다 IconRUID 중복 0, EffectKey 중복 0, 4단 Rule=1, 1~3단 MaxLv 3·4단 MaxLv 1. 하나라도 어기면 종료 코드 1.
- `TalentTable.csv` 열은 그대로 `Id,Tab,Route,Tier,Col,Name,EffectKey,PerLv,MaxLv,IconRUID,Desc,Rule` (갈래는 `Col`로 판단: 1 = A, 2 = B).
- `TalentRouteTable.csv` 열: `Route,Tab,Order,Name,Desc,Key5,Val5,Label5,Key10,Val10,Label10,Key15,Val15,Label15,BranchA,BranchB,DescA,DescB` (`Rival` 삭제). Order는 5절 표 순서(탭마다 1·2·3). 보너스는 5절 "길 보너스" 표. 이름·설명:

| Route | Name | Desc | BranchA | DescA | BranchB | DescB |
|---|---|---|---|---|---|---|
| Status | 상태이상 | 지속 피해와 디버프 중 하나를 깊게 | 지속 피해 | 화상·독·출혈 피해·레벨·시간 | 디버프 | 둔화·약화·취약·기절 레벨·시간, 걸린 적 피해 |
| Strike | 타격 | 자주 때릴지, 크게 때릴지 | 빠른 손 | 공격 속도·연타·재사용 대기 | 한 방 | 치명타·치명 피해·첫 타 |
| Prey | 사냥감 | 무리를 쓸지, 거물을 잡을지 | 휩쓸기 | 범위·일반 몬스터·대상 수 | 일점 집중 | 단일·정예·적은 대상 |
| Guard | 생존 | 맞고 버틸지, 피할지 | 버티기 | 체력·방어·피해 감소 | 피하기 | 회피·몬스터 둔화·회피 회복 |
| Recover | 회복 | 때리며 회복할지, 버티며 회복할지 | 흡혈 | 흡혈·처치·치명타 회복 | 방벽 | 클리어·피격 회복, 보호막 |
| Party | 동료 | 비숍과 함께, 또는 혼자 결사 | 합동 | 비숍 있음·연계·고른 돌파 | 결사 | 비숍 없음·체력 낮을수록 강함 |
| Wealth | 재물 | 모을지, 걸지 | 모으기 | 이자·저금통 | 걸기 | 피의 거래·황금 진열 |
| Fate | 운명 | 더 많이 얻을지, 더 잘 고를지 | 풍요 | 축복 효과·두 장 모두·한 번 더 | 안목 | 무료 리롤·다시 뽑기·선택지 |
| Explore | 탐험 | 길 위 보물, 또는 상점 안목 | 보물 | 돌발 미션·보물 방·상자 | 장사 | 상점 레벨·등급·층 장비 |

- `.userdataset`은 V3 기록대로 열 정의가 없어 그대로 둔다(새 열은 CSV만 바꾸면 읽힌다 — Maker에서 `GetCell(r, "BranchA")` 확인).

### 10-2. `RootDesk/MyDesk/Character/PlayerTalent.mlua`
| 곳 | 바꿀 것 |
|---|---|
| 속성 | `TalentKey = "OrbisTalentV3"` · `RivalTier` 삭제 · 새 `property integer BranchNeed = 2` · `StatusKeys = "DotDmg,DotLv,DotTimePct,DotSpread,HexDmg,HexLv,HexTimePct,HexMulti,StatusLv,StatusDmg"` |
| `LoadTables` | `Rival` 읽기 삭제. `ro.branch = { BranchA, BranchB }`, `ro.branchDesc = { DescA, DescB }` (pcall로, 없으면 빈 글자) |
| 새 `BranchCount(levels, routeId, col)` | 그 길에서 `tier < CoreTier`이고 `col`이 같은 칸 중 레벨 > 0인 칸 수 |
| `LockReason` | `err_rival` 줄 삭제 → `if n.tier >= self.CoreTier and self:BranchCount(levels, n.route, n.col) < self.BranchNeed then return "err_branch" end`. 주석 갱신 |
| `RivalDeep`·`RivalBlocked` | 삭제 |
| `PruneLevels` | 맞수 블록(첫 for) 삭제. 짝·잠김 루프는 그대로(잠김 루프가 `IsNodeOpen`으로 `err_branch`도 거름) |
| `TalentMsgText` | `err_rival` 삭제, `err_branch` = "핵심은 같은 쪽 칸을 아래에 2개 이상 찍어야 열려요" |
| `Encode`/`Decode` | 머리 `v=3`. V2 원문은 읽지 않음 |
| 주석·`DebugTalentRaw` | `OrbisTalentV3` |
| `TalentRunData` | 그대로(`StatusKeys`만 바뀜) |

### 10-3. `RootDesk/MyDesk/Engrave/EngraveUILogic.mlua`
| 곳 | 바꿀 것 |
|---|---|
| 속성 | `RouteCount = 3` · `RivalTier`·`RivalOnColor`·`RivalOffColor` 삭제 · 새 `BranchNeed = 2`(서버와 같은 값) |
| `OnBeginPlay` 바인딩 | 길 루프 `r = 1, RouteCount`. 맞수 사슬(`Left/Rival1`·`Rival2`) 바인딩·툴팁 블록(100~106줄 근처) 삭제. 새: 길마다 `RouteN/BranchAHit`·`BranchBHit`에 `_TooltipLogic:Register` → `ShowBranchTip(r, col, hit)` |
| `RivalDeep`·`RivalBlocked`·`ShowRivalTip` | 삭제 |
| 새 `BranchCount(levels, routeId, col)` | 서버와 같은 계산 |
| 새 `ShowBranchTip(r, col, target)` | 툴팁: 갈래 이름 / DescA 또는 DescB 한 줄 / "핵심: 〈그 열 4단 칸 이름〉 — 아래 2칸 이상" |
| `TierOpen(levels, routeId, t)` | 맞수 검사 삭제. 4단은 칸마다 열림이 다르므로 `RefreshNode`에서 `t >= 4 and BranchCount(levels, route, k) < BranchNeed`면 잠금 덮개 |
| `RefreshNode` | 잠금 덮개 글자 "맞수" → 없앰(잠금 그림만). 상세 칸 해금 조건 줄에 `err_branch` 문구 |
| 새 `RefreshBranch(r, levels)` (`Refresh`에서 길마다) | `RouteN/BranchA`·`BranchB` 글자 = 표 `BranchA/B`, 색 = 그 열 `BranchCount ≥ BranchNeed`면 `TextGood`, 아니면 `TextSub` |
| `ShowRouteTip` | 맞수 줄 삭제, "왼쪽 〈A〉 / 오른쪽 〈B〉" 한 줄 추가 |
| `LoadTables` | `Rival` 대신 `BranchA/B`·`DescA/B` 읽기 |

### 10-4. 특성 창 화면(EngraveUI) — 새 빌드 스크립트 `.builder-work/talent_v4/build.cjs --write` (멱등, UIBuilder만 사용)
- 왼쪽 판 Body 그대로(가로 1160.64, 가운데 x −346.32). **길 3열**: 너비 **360**, 간격 **378** → 가운데 x **−724.32 · −346.32 · 31.68** (좌우 안쪽 여백 22.3px, 안전 16 이상).
- `Route4`와 그 아래 전체, `Left/Rival1`·`Rival2`는 **끄기(enable false), 지우지 않음**(같은 경로 재생성 금지 규칙). 코드에서도 찾지 않는다.
- Route1~3: `RouteN` 크기 360×752. `Bg` 위 245·아래 −469.2 그대로(너비 360). `Name`·`NameHit`·`Points` 폭 348. 보너스 칩 3개 96×30, x = −110·0·110, y 156.04 그대로.
- 칸 104×104, **짝 좌우 ±90**, 단 y를 28 내림: **51.9 · −98.1 · −248.1 · −398.1** (4단 아래 끝 −450.1, Bg 아래 끝과 19px). `HLinkN` 76×6(두 칸 사이), 세로 `Link1~3`은 x 0, 단 사이 가운데, 길이 156. `Link4`·`Node_5_1` 계속 끔.
- **새 엔티티**(새 이름): `RouteN/BranchA`·`BranchB` 글자 160×26, x ∓90, y **117.9** (1단 칸 위 끝 103.9와 보너스 칩 아래 끝 141 사이), 글자 크기 20, 가운데 정렬, 색 `TextSub`. 같은 자리·크기 투명 버튼 `RouteN/BranchAHit`·`BranchBHit` (툴팁용, V3 `Rival1` 만든 방식과 같게).
- 스크립트 끝 검사: 모든 칸·글자가 Body 안쪽 안전 여백 16 안, 길끼리 겹침 0, 갈래 글자와 칸·칩 겹침 0 (`bad=0` 출력). 공통 UI 기준 `Docs/UI-Design-System.md` §14 확인.

### 10-5. 상태이상·판 진행 (새 코드 3개, 7절 아래 표)
- `Tower/StatusLogic.mlua`: `FinalLv`에 `StatusLv`, `OnMonsterDeath`에 `DotSpread`.
- `Tower/TowerRunManager.mlua`: 새 `KillSplashFrom(e)`와 호출 2곳. `TalentCoreBannerSend`는 그대로(상한 4).
- 손대지 않음: `Account/LevelUpUILogic.mlua`(특성 +N 띠 그대로), `LvPerPoint`.

### 10-6. 문서
- 구현 뒤: `Docs/Engrave/Engrave-Redesign-Spec.md`를 4차 기준으로 다시 씀, `Docs/README.md` 특성 행, `Docs/Agents/Team-Handbook.md` 5절 "판 밖 → 판 안 효과 표" 행(`OrbisTalentV3`·갈래·`talent_v4` 경로), `Archive/As-built.md`, 이 문서 "구현 기록" 절.

## 11. 디버그
- `PlayerTalent:DebugTalentSet("Status_1_1:3,Status_2_1:3,Status_3_1:3,Status_4_1:1")` (서버, 새 Id 형식).
- 계정 레벨이 낮으면 V3 기록 방식대로 `AccountLevel` 주입 후 `PlayerTalent:SyncPoints()`.
- 디버그 판 `DebugStartFloor(1)`, 무적 `DebugGod(true)`.

## 12. Maker 완료 조건 (짧게)
순서: stop → 4초 → refresh → 10초 → 빌드 로그 오류 0 → play → 15초.
1. 빌드 로그 오류 0건. 부팅 로그 `[VRF] EngraveUILogic(talent) begin nodes=72 routes=9`.
2. 새 키: `DebugTalentRaw()`가 `<none>` 또는 `v=3;...`. 칸 하나 찍고 재접속 후 유지.
3. 성장 → 특성: 공격·방어·특수 탭마다 **길 3열 × 4단 × 2칸 + 갈래 이름 2개**가 겹침 없이 보임(스크린샷 3장), 사슬·4번째 길은 안 보임.
4. `DebugTalentSet("Status_1_1:3,Status_2_1:3,Status_3_2:3")` → 상태이상 길 4단 왼쪽(역병 전이) 열림·오른쪽(약점 간파) 잠김(상세 사유 `err_branch` 문구), "지속 피해" 글자 초록·"디버프" 회색.
5. `DebugTalentSet("Status_1_1:3,Status_2_1:3,Status_3_2:3,Status_4_2:1")` 후 재접속 → `[VRF] talent refund locked node Status_4_2`.
6. 같은 단 두 칸 중 한쪽을 찍으면 다른 쪽 비활성(짝 규칙 그대로).
7. 상태이상 길 10점 + 4단 왼쪽으로 판 시작 → 로그 `[VRF] talent status ...`에 `StatusLv=1`·`DotSpread=1`. 화상 또는 출혈이 걸린 적이 쓰러지면 `[VRF] status dot spread`.
8. `Prey_4_1`(연쇄 처치)을 찍고 판 → 몬스터 처치 때 `[VRF] talent kill splash`, 그 피해로 쓰러진 몬스터에서는 다시 나오지 않음.
9. 시스템 버튼 영역(x≥740, y≥410) 겹침 없음, 갈래 이름에 툴팁이 뜸.

## 13. 판단 필요 점 (권장안으로 정함, 사용자 확인 권장)
1. 핵심 조건 **2칸**(다수결). 3칸이면 순수 빌드만 핵심 → 더 갈리지만 혼합이 사라진다(`BranchNeed`).
2. 종류별 레벨 칸(화상·독·출혈·둔화…)을 갈래 전체 레벨로 합쳤다 → 화상 vs 독 세부 특화는 특성에서 빠지고 직업 스킬(누가 무엇을 거나)과 축복·층 장비(V3 A-5 목록)가 맡는다.
3. 동료 길의 축을 "비숍 있음 vs 없음"으로 정해 앞줄·뒷줄 칸을 뺐다.
4. 저장 키를 바꾸므로 모든 플레이어 특성이 다시 0점부터(전부 환급과 같음).
5. 이름·아이콘은 임시(사용자가 나중에 바꿈).

## 구현 기록
(개발자, 2026-12-16)

### 바꾼 파일
| 파일 | 내용 |
|---|---|
| `.builder-work/talent_v4/gen_tables.cjs` (새) | 7절 72칸·9길 표를 그대로 담은 생성기. 아이콘 RUID는 문서 표 값을 직접 넣음(V3 생성기처럼 `git show HEAD` 옛 Id에서 가져오지 않음). 검사: 72행, 길마다 8칸, 탭 안 아이콘 중복 0, `EffectKey` 중복 0, 4단 `Rule=1`·`MaxLv=1`, 1~3단 `MaxLv=3`. `--write`로 `Data/TalentTable.csv`·`TalentRouteTable.csv`를 씀(멱등) |
| `RootDesk/MyDesk/Data/TalentTable.csv` | 96칸 → 72칸(Id `길_단_칸`, 예 `Status_4_1`) |
| `RootDesk/MyDesk/Data/TalentRouteTable.csv` | 12길 → 9길. `Rival` 열 삭제, 끝에 `BranchA,BranchB,DescA,DescB` |
| `Character/PlayerTalent.mlua` | 저장 키 `OrbisTalentV3`(머리 `v=3`), `RivalTier` → `BranchNeed = 2`, 새 `BranchCount(levels, routeId, col)`, `LockReason`에 `err_branch`(4단만, 단 해금 다음), 맞수 함수(`RivalDeep`·`RivalBlocked`)와 `PruneLevels`의 맞수 환급 삭제, 문구 `err_branch`, `StatusKeys`에 `DotSpread`·`StatusLv` |
| `Engrave/EngraveUILogic.mlua` | `RouteCount = 3`, 맞수 사슬 바인딩·색칠 삭제, 새 `BranchCount`·`BranchBlocked`·`NodeOpen`·`RefreshBranch`·`ShowBranchTip`. 갈래 이름 초록(`TextGood`)·회색(`TextSub`), 갈래 이름 툴팁(갈래 설명 + 핵심 칸 이름 + "아래 2칸 이상"), 길 이름 툴팁에 "왼쪽 〈A〉 / 오른쪽 〈B〉". 갈래 때문에만 잠긴 핵심 칸은 덮개 글자 없이 잠금, 오른쪽 상세에 `err_branch` 문구 + "(현재 N칸)" |
| `Tower/StatusLogic.mlua` | `FinalLv`에 `StatusLv` 더함. `OnMonsterDeath`: `DotSpread`면 남은 화상·출혈을 가장 가까운 적에게 같은 레벨·배율로 옮김(옮긴 것은 다시 안 옮음, 로그 `[VRF] status dot spread`), 독 전이는 `PoisonSpread` 또는 `DotSpread` |
| `Tower/TowerRunManager.mlua` | 새 `KillSplashFrom(e)`(처치한 캐릭터 공격력 × `KillSplash`% 를 가장 가까운 적 하나에 범위 피해로, 그 피해로 쓰러져도 다시 번지지 않음 `_T.killSplashing`, 로그 판마다 30줄). 호출 2곳: `KillQueued`와 맨 앞 몬스터 처치(둘 다 `_StatusLogic:OnMonsterDeath` 앞) |
| `.builder-work/talent_v4/build.cjs` (새) → `ui/EngraveUI` | UIBuilder만 사용, 멱등. 길 3열(너비 360, x −724.32/−346.32/31.68), 칸 ±90, 단 y 51.9/−98.1/−248.1/−398.1, 보너스 칩 96×30. `Route4`·`Left/Rival1·2`·`Link4`·`Node_5_1`은 지우지 않고 끔. 길마다 새 `BranchA/B`(글자 160×26, 크기 20) + `BranchAHit/BHit`(투명 버튼 160×30). 안전 여백 검사 `bad=0`. 갈래 글자 `Overflow`는 0(자르기 1이면 높이 26에서 글자가 통째로 사라짐 — Maker에서 확인 후 고침) |

- `.userdataset` 파일은 열 이름을 읽지 않는 방식이라 그대로 둠. 72칸 `EffectKey`와 길 보너스 키가 모두 `.mlua` 어딘가에서 읽히는 것을 확인(빠진 키 0).
- 손대지 않음: `LevelUpUILogic`(특성 +N 띠), `LvPerPoint`, `TalentCoreBannerSend`(상한 4).

### 디버그
- 서버 `PlayerTalent:DebugTalentSet("Status_1_1:3,Status_2_1:3,Status_3_1:3,Status_4_1:1")`, 확인 `DebugTalentRaw()`, 되돌리기 `DebugTalentRestore("<none>")`.
- 화면: 클라이언트 `_EngraveUILogic:Open()` → `SelectTab("Atk"|"Def"|"Util")` → `OnNodeClick(길, 단, 칸)`, 갈래 툴팁 `ShowBranchTip(길, 1|2, 엔티티)`.
- 디버그 판: `DebugStartFloor(1)` 뒤 `PickBless(1)`, 몬스터가 안 나오면 `SpawnMonster()`. 몬스터가 바로 죽으면 판 안 `_T.talent.AtkPct = -5000` + `RecalcStats()`(저장 안 됨).

### Maker 확인 (2026-12-16 10:53~11:05, 테스트 계정 계정 Lv 25·총 12점, 끝나고 특성 `<none>`으로 되돌림·펫·파티 손대지 않음)
| 항목 | 결과 | 근거 |
|---|---|---|
| 빌드 오류 0 | 통과 | refresh 뒤 빌드 로그 "error" 0건(경고는 옛 LWA만) |
| 부팅 | 통과 | `[VRF] EngraveUILogic(talent) begin nodes=72 routes=9` |
| 새 키 | 통과 | `key=OrbisTalentV3`, 처음 `DebugTalentRaw()` = `<none>` |
| 세 탭 3길·4단·갈래 이름, 화면 밖 없음 | 통과 | 스크린샷 00·03·04. 4번째 길·사슬 안 보임 |
| err_branch | 통과 | `Status_1_1:3,Status_2_1:3,Status_3_2:3` → `Status_4_1` 열림 / `Status_4_2` `err_branch`, `Strike_4_2` 열림 / `Strike_4_1` `err_branch`. 화면: "지속 피해" 초록·"디버프" 회색, 상세 "핵심은 같은 쪽 칸을 아래에 2개 이상 찍어야 열려요 (현재 1칸)"(스크린샷 01) |
| 단 해금 | 통과 | 1단만 찍힌 길 2단 `Prey_2_1` = `err_tier` |
| 불러오기 환급 | 통과 | `Status_4_2:1` 넣고 `LoadTalent` → `[VRF] talent refund locked node Status_4_2`, 남은 값 `Status_1_1:3,Status_2_1:3,Status_3_2:3`(저장 왕복 유지) |
| 짝 규칙 | 통과 | `PruneLevels({Status_1_1=3, Status_1_2=2})` → `pair Status_1_2` 환급. 화면에서도 같은 단 반대 칸 흐림 |
| 맞수 잠금 없음 | 통과 | 공격 탭 상태이상·타격 두 길 모두 3단 이상 찍혀도 잠김 없음(V3이면 `err_rival`), 사슬 꺼짐 |
| 판 시작 반영 | 통과 | `[VRF] talent status DotDmg=24,DotLv=3,DotTimePct=45,DotSpread=1,StatusLv=1,StatusDmg=12`, `talent run data ... KillSplash=80 ... cores=DotSpread,KillSplash` |
| StatusLv | 통과 | 디버그 화상 3레벨 → `status apply DotBurn lv=7`(3 + `DotLv` 3 + `StatusLv` 1) |
| DotSpread | 통과 | `[VRF] status dot spread n=1 from=TowerMonster_55 to=TowerMonster_54` |
| KillSplash | 통과 | `[VRF] talent kill splash dmg=313 from=TowerMonster_2 to=TowerMonster_1` 등 실제 전투 4회, 연쇄로 다시 번지는 줄 없음 |
| 갈래 툴팁 | 통과 | 스크린샷 02 "지속 피해 / 화상·독·출혈 피해·레벨·시간 / 핵심: 역병 전이 — 아래 2칸 이상" |
| 새 LEA·`attempt to` | 통과(게임 코드) | 이번 실행 LEA 2건은 디버그 스크립트 잘못(죽은 몬스터에 `Apply`, `ApplyMonsterDamage` 인자 틀림). 게임 코드에서 새로 난 것 없음 |

스크린샷: `output/verification/talent_v4/00_atk_tab.png`(공격 탭), `01_atk_core_open_and_locked.png`(4단 왼쪽 열림·오른쪽 잠김 + 사유), `02_branch_tooltip.png`(갈래 툴팁), `03_def_tab.png`(방어), `04_util_tab.png`(특수).

### 남은 것
- 닉네임이 없는 테스트 계정은 탑 맵에서 디버그 판이 축복 뒤 몬스터를 부르지 않아(`WAIT`) `SpawnMonster()`를 직접 불렀다. 특성과 무관(닉네임 입장 막기 쪽).
- `StatusLogic.Apply` 13줄은 이미 죽은 몬스터(`St` nil)에 불리면 `LEA-2007`이 난다(02:12 영웅 스킬 경로에서도 한 번 기록, 4차 이전부터). 이번 개편 범위 밖.
- 13절 판단 필요 점(핵심 2칸, 동료 길 축, 모두 0점부터, 임시 이름·아이콘)은 사용자 확인 권장 그대로.

## 테스트 결과
(테스트 작성)


## 변경 기록 (2026-12-16 오후, 사용자 요청)

- 상태이상 길 4단 오른쪽(디버프 핵심) '약점 간파'(`HexMulti`, 디버프 2종 이상 적에게 피해 +25%)를 **'죽음의 표식'(`HexBurst`)** 으로 바꿨다.
  - 효과: 디버프(둔화·약화·취약·기절과 히어로 자상·암흑·표식 등 `HexCount`로 세는 것)가 **3종 이상** 걸린 적에게 **최대 체력 15%** 피해를 **한 번** 준다. 몬스터마다 1번(`TowerMonster._T.hexBurst`).
  - 정예·보스(`IsBossLike`)는 `HexBurstBossMul` 0.5배(7.5%, 사용자 요청으로 3분의 1에서 절반으로 변경). 3종 기준은 `HexBurstNeed` 3. 둘 다 `StatusLogic` 속성.
  - 피해 보너스·치명타·섬멸을 다시 곱하지 않는 고정 피해다. 숫자는 치명타 모양으로 띄운다.
  - 판정: 디버프를 걸 때(`Apply` 끝) + 상태가 있는 몬스터를 0.3초마다(`TickOne`) 확인해 다른 곳에서 걸린 표식으로 3종이 된 경우도 잡는다.
  - 참고: 리스크 오브 레인 2 '죽음의 표식'(디버프 4종 이상 적에게 표식), 워프레임 '컨디션 오버로드'(상태이상 종류마다 피해).
- 1단 '약자 사냥'은 그대로 둔다. `HexMulti` 키는 코드에 남아 있지만 지금 특성에는 없다.
- Maker 확인(12:49): 맨 앞 몬스터 체력 36,000 → 3종째에 5,400 피해 1회, 다시 걸어도 안 터짐. 줄 선 몬스터 54,000 → 8,100 피해 1회. 빌드 오류 0건, 이번 실행 중 오류 로그 없음. 정예·보스 감소(0.5배)는 실전 미확인.

### 변경 기록 (2026-12-16 오후, 사용자 요청) — 타격 길 4단 교체

- 왼쪽 4단 `Strike_4_1` **되감기** (`CastRefund`, 25): 스킬을 쓸 때 25% 확률로 그 스킬의 재사용 대기시간을 절반으로 줄이고, 마나 비용의 절반을 돌려준다. 예전 '폭풍 해방'(`UltReset`, 궁극기 쓰면 쿨 초기화)을 대신한다.
  - 코드: `TowerRunManager:RollCastRefund()` + 세 직업 전투 스크립트(`JobCombat`·`HeroCombat`·`BishopCombat`)의 `TryCastRefund` — 쿨타임형 스킬 시전(`PickCooldownCast`)과 마나형 스킬 시전(`PickActedInner` 일반 경로) 직후 판정. 직업별 우선 시전 경로(콤보 데스폴트·코마·비숍 성수 가득)는 대상이 아니다.
- 오른쪽 4단 `Strike_4_2` **넘치는 급소** (`CritOverflow`, 1): 치명타 확률이 100%를 넘을 수 있고, 넘은 1%p마다 치명타 피해 +1%p. 예전 '그림자 암살'(`FirstCrit`, 첫 타격 크리티컬 확정)을 대신한다.
  - 코드: `TowerRunManager:ActorCritRaw()`(100에서 자르지 않은 값)를 새로 두고, `ActorCritDmg()`가 `CritOverflow`가 있으면 `ActorCritRaw - 100`만큼 더한다. 확률 판정용 `ActorCrit()`은 그대로 100에서 자른다.
- `UltReset`·`FirstCrit` 코드는 다른 출처(층 장비 레전더리 등)가 쓰므로 남겨 둔다.

### 변경 기록 (2026-12-16 오후, 사용자 요청) — 사냥감 길 개편

- 갈래 이름: 왼쪽 **휩쓸기** / 오른쪽 **일점 집중** (예전 무리 / 거물).
- 몬스터 칸 개념이 없어져 '뒷줄 노리기'(`FarDmg`, 뒤 칸 피해)를 빼고, `RelicDamageBonus`에서 칸 보너스(`FarDmg`·`NearDmg`)를 더하지 않는다.
- 단별 칸 (왼쪽 / 오른쪽):
  - 1단: 넓은 칼날 `AoeDmg` 5 / 날 선 일격 `SingleDmg` 5 (예전 2단 일점 집중을 1단으로)
  - 2단: 잡몹 사냥 `NormalDmg` 8 (일반 몬스터 피해) / 거인 사냥 `EliteDmg` 8 (정예·보스 피해)
  - 3단: 넓게 휩쓸기 `ExtraTargets` 1×3 (범위 공격 최대 대상 +3) / 고독한 사냥 `FewTargetDmg` 10×3 (맞는 적 1마리 +30%, 2마리 +15%, 3마리 이상 0)
  - 4단: 회오리 일격 `BasicAoe` (기본 공격이 최대 3마리 범위 피해) / 반토막 범위 `HalfTargets` 50 (범위 공격 대상 수 절반·올림, 피해 +50%)
- 빠진 효과: 뒷줄 노리기(`FarDmg`), 숨통 끊기(`LowHpDmg`), 거인 급소(`EliteCritDmg`), 연쇄 처치(`KillSplash`), 최후의 일타(`FinalDouble`). 코드는 다른 출처가 쓸 수 있어 남긴다.
- 코드 (`TowerRunManager`):
  - `TalentAoeCount(n)`: 범위 대상 수 n(2 이상)에 `ExtraTargets`를 더하고 `HalfTargets`면 절반(올림). `DmgCtxOf(r)`가 시전마다 한 번(`r.tgAdj`) `r.targets`를 고친다 — 모든 직업 스킬 시전이 이 함수를 지난 뒤 `ApplyCast`로 간다.
  - `DmgCtxOf` 결과에 `tg`(대상 수)·`halfAoe`를 넣고, `RelicDamageBonus`가 `HalfTargets`·`FewTargetDmg`를 더한다. 기본 공격(맥락 없음)은 1마리로 본다.
  - 일반 몬스터 피해: 맨 앞 몬스터는 공격 피해 계산 두 곳(`MonsterElite`가 아니면 `NormalDmg`), 줄 선 몬스터는 `RelicDamageBonus`(정예·보스가 아니면).
  - `BasicSplash`: `TowerPlayer.ResolveHit`가 기본 공격 타격 직후 부른다. 줄 선 몬스터 중 가까운 순으로 (총 대상 − 1)마리에게 같은 피해, 치명타는 마리마다 따로, 범위 피해로 친다.

### 변경 기록 (2026-12-17, 사용자 요청) — 6길로 줄이기 (현재 기준)
사용자: "음 게속 보니까 너무 많고 복잡한거같아 타입별로 두덩이만 두면될거같음" → 초안 확인 뒤 "이 초안대로 진행".

| 탭 | 길 | 왼쪽 갈래 | 오른쪽 갈래 |
|---|---|---|---|
| 공격 | 상태이상 `Status` (그대로) | 지속 피해 | 디버프 |
| 공격 | **전투 `Combat`** (타격+사냥감 합침) | 휩쓸기 | 일점 집중 |
| 방어 | 생존 `Guard` (그대로) | 버티기 | 피하기 |
| 방어 | 회복 `Recover` (그대로) | 흡혈 | 방벽 |
| 특수 | 재물 `Wealth` (그대로) | 모으기 | 걸기 |
| 특수 | 운명 `Fate` (그대로) | 풍요 | 안목 |

전투 길 8칸 (사용자가 직접 정한 타격 4단·사냥감 2~4단을 모두 살림):

| 단 | 왼쪽: 휩쓸기 | 오른쪽: 일점 집중 |
|---|---|---|
| 1 | 잡몹 사냥 `NormalDmg` 8%/Lv ×3 | 거인 사냥 `EliteDmg` 8%/Lv ×3 |
| 2 | 넓게 휩쓸기 `ExtraTargets` +1마리/Lv ×3 | 고독한 사냥 `FewTargetDmg` 10%/Lv ×3 |
| 3 | 회오리 일격 `BasicAoe` 주변 +1마리/Lv ×3 (규칙) | 반토막 범위 `HalfTargets` 17%/Lv ×3 (규칙) |
| 4 | 되감기 `CastRefund` 25% (핵심) | 넘치는 급소 `CritOverflow` (핵심) |

- 길 보너스 4·7·10점: 공격 속도 +4% `Speed` / 치명타 확률 +4%p `Crit` / 공격력 +3% `AtkPct`.
- 3단 두 칸은 초안에서 1레벨이었으나, 단 해금(4단 = 아래 9점)을 채우려면 1~3단이 각 3레벨이어야 해서 3레벨로 바꿨다. 회오리 일격은 레벨마다 주변 대상 +1(`BasicAoeCount` = `TalentAoeCount(1 + BasicAoe)`, 3레벨이면 총 4마리), 반토막 범위는 레벨마다 범위 피해 +17%(3레벨 51%).
- 없앤 길: 동료 `Party`, 탐험 `Explore`. 옛 타격 `Strike`·사냥감 `Prey` Id도 없음. 키 코드는 지우지 않음.
- 저장 키 `OrbisTalentV4`(새 키) → 모든 플레이어 0점부터. 6길 다 찍기 60점 > 포인트 최대 48점.
- 표 생성 `.builder-work/talent_v5/gen_tables.cjs --write`(48칸·6길 검사), 화면 `.builder-work/talent_v5/build.cjs --write`(Route1·2 너비 440, x −586.32 / −106.32, Route3 끔), `EngraveUILogic.RouteCount = 2`.


> 최신 기준: 2026-12-10 · 상태: **구현 기록(이력)** — 현재 기준은 [../Run-Shop-Redesign.md](../Run-Shop-Redesign.md) 2-1절 "판 안 경제"(본문 수치는 계획 당시 값일 수 있음) · 진행: 구현·테스트 완료(아래 "구현 기록"·"테스트 결과", 실패 1건은 기존 배치 여백) · 작성: 기획자 에이전트 · 앞 단계: [1단계](20261210-Save-Spend-Jackpot.md)(황금 진열·이자 보이기) · [2단계](20261210-Save-Spend-Jackpot-P2.md)(저금통·탐욕·황금 3갈래·각인 '대박') — 둘 다 구현·테스트 완료
> 최종값과 다른 점: **레벨업 기다림 할인은 클리어 경험치로 레벨이 저절로 올라도 초기화**(통합 테스트 이상 B 결정, 4-C의 "초기화 안 함"은 폐기). 도박꾼 3버튼은 x 22·172·322 폭 142(4단계 마무리). **도박꾼 두 갈래 내기(4-B)는 2026-12-28 슬롯머신으로 바뀌었다 — 아래 8절이 현재 구현**(4-B·B 완료 조건·3버튼 배치는 옛 기록).

# 모을까, 쓸까, 대박 — 3단계: 판 밖 재물 길 + 도박꾼 두 갈래 + 레벨업 기다림

사용자 목표(2026-12-10 요지): 판 안에서 "모을지 쓸지" 고민 + 운 좋으면 대박, 판 밖에서 꾸준한 성장, 안은 깊고 겉은 단순.
사용자가 자는 동안(07시까지) 자동 진행 지시가 있어 모든 결정은 권장안으로 내렸고 근거를 각 절에 적었다. 범위는 오케스트레이터가 정한 A~E.

---

## 0. 현재 사실 (코드·표로 재확인, 2026-12-10)

| 항목 | 현재 | 위치 |
|---|---|---|
| 각인 판 반영 | `PlayerTalent:TalentRunData()`가 표 `EffectKey`별로 `PerLv × 레벨`(+루트 보너스)을 합쳐 `_T.talent`에 넣고, `TowerRunManager:Bonus(키)`가 더한다. **새 키도 표만 바꾸면 `Bonus("새키")`로 바로 읽힌다**(코드 쪽은 그 키를 쓰는 줄만 있으면 됨) | `Character/PlayerTalent.mlua` 604줄, `TowerRunManager.Bonus` 2567줄, `_T.talent` 4331줄 |
| `Bonus()` 합산 범위 | 직업 스킬 + 계정 + 각인 + 은총 + 유물 + 슬롯 + 거래 + 저주 + **`RuleVal`(층의 기운 + 축복)** + 디버그 | `Bonus` 2567~2597줄 |
| 재물 길(Util/Wealth) 10칸 + 루트 보너스 3개 | 아래 표. **상점 판에서 살아 있는 것은 '금빛 손길'(금색 메소)과 '대박'(2단계에서 황금 진열로 바꿈)뿐** | `Data/TalentTable.csv` Wealth*, `Data/TalentRouteTable.csv` Wealth |
| 판 시작 메소 | `BeginRun`이 `Meso = Bonus("StartMeso")`로 넣지만 곧 `ShopBeginRun`이 `Meso = ShopStartMeso(5) + 선행 학습×2`로 **덮어씀** → '시작 자금' 효과 0 | 4468줄, `ShopBeginRun` 10584줄 |
| 클리어 메소·이자 상한 | `ShopStageClear`: 기본 5/8/10 + `RuleVal("StageMeso")`, 이자 상한 10 + `RuleVal("InterestMax")`. 표시용 `ShopUpdateInterestCap`도 `RuleVal` | 11415~11423줄, 10893줄 |
| 처치 메소 | 상점 판은 0 → `MesoPct`·`MesoJackpot` 무의미 | `GiveKillReward` 6337줄 |
| 돌파석·정비소 | 상점 판에는 마법의 서 흐름이 없고(돌파 = 상점), 정비소는 폐지 → `StoneDrop`·`EquipCostDown` 무의미 | `DropSkillStone` 8651줄, `CalcEquipCost` 3957줄 |
| 레벨업 | 4메소에 상점 경험치 +4(`ShopLevelUpXp`). 비용은 `@Sync ShopLevelUpCost` 하나(설정 값 그대로). 클라는 이 값을 표시·판정 | `ShopLevelUp` 11234줄, `RunShopUILogic` 684·688줄 |
| 도박꾼(물음표) | 판 메소 절반을 걸고 50%(각인 '행운아' 75%) 두 배. 버튼은 받는다/지나친다 2개. 오토는 지나침 | `OpenMystery` 7529줄, `DoMystery` 7645줄, 오토 8176줄 |
| 미스터리 화면 | 창 880×480, 왼쪽 그림 무대(-240), 오른쪽 설명+효과 칸 3줄(C1~C3, `+`이득 `-`대가 `~`운), 버튼 `Win/Accept`(60,-186, 220×72)·`Win/Skip`(300,-186) | `.builder-work/mystery/build_mystery2.cjs`, `Tower/MysteryUILogic.mlua` |
| 황금 진열 소비 카드 | 황금이면 목표 등급 +1이지만 소비 아이템은 `it.tier <= tier` 중에서 골라 **목표보다 낮은 등급으로 나올 수 있음**(2단계 테스트 메모). 아이템 등급은 1·2·3·4(5등급 없음) | `ShopRollCard` item 갈래, `ShopItemDefs` 316줄 |
| 툴팁 | `_TooltipLogic:IsShowing(대상)`·`Hide()`가 있음. 저금통이 서버·오토 구매로 깨지면 그 칸 툴팁이 옛 내용으로 남음(2단계 테스트 메모) | `Tooltip/TooltipLogic.mlua` 123·131줄, `RunShopUILogic.OnPiggyBreak` 1026줄 |

### 재물 길 지금 효과 (상점 판 기준)

| Id | 단 | 이름 | 키 × PerLv (최대 Lv) | 상점 판에서 |
|---|---|---|---|---|
| Wealth11 | 1 | 탐욕 | MesoPct 5 (3) | **죽음** (처치 메소 0) |
| Wealth12 | 1 | 시작 자금 | StartMeso 100 (3) | **죽음** (덮어씀) |
| Wealth21 | 2 | 원석 감각 | StoneDrop 2 (3) | **죽음** (돌파석 쓸 곳 없음) |
| Wealth22 | 2 | 흥정 | EquipCostDown 3 (3) | **죽음** (정비소 폐지) |
| Wealth31 | 3 | 큰손 | MesoPct 7 (3) | **죽음** |
| Wealth32 | 3 | 금빛 손길 | GoldMesoPct 5 (3) | 살아 있음(판 밖 금색 메소) |
| Wealth41 | 4 | 광맥 | StoneDrop 3 (3) | **죽음** |
| Wealth42 | 4 | 도매가 | EquipCostDown 4 (3) | **죽음** |
| Wealth5 | 5 | 대박 | GoldLuck 3 (1) | 살아 있음(2단계) |
| 루트 5점 / 10점 / 13점 | — | — | MesoPct 5 / GoldMesoPct 10 / MesoPct 10 | 죽음 / 살아 있음 / 죽음 |

---

## 1. 목표와 설계 렌즈 4줄 답

목표: ① 판 밖 각인이 판 안 "모으기·쓰기" 경제를 **매 판 실제로** 밀어 주게(꾸준한 성장) ② 물음표 도박꾼을 **안전/대박 두 갈래**로(운의 대박 + 선택) ③ 레벨업에도 **기다림의 가치**(모으기 쪽 무게) ④ 황금 진열 소비 카드도 "+1 등급" 약속을 지킴 ⑤ 툴팁 찌꺼기 정리.

| 렌즈 | 답 |
|---|---|
| 도파민 | 도박꾼 대박 내기 30% → 건 메소 **다섯 배**(최대 +100)가 대박 소리·금빛으로 터짐. 각인 '눈썰미'로 클리어 무료 진열 황금 확률이 오르고, '황금 돼지'로 저금통 ×4가 더 자주. |
| 전략적 선택 | 도박: 안전(70%·두 배, 기대 +0.4배) vs 대박(30%·다섯 배, 기대 +0.5배 · 70%는 잃음) vs 지나치기 — 보유 메소·이자 단계·탐욕 카드에 따라 답이 바뀜. 레벨업: 지금 4메소로 올릴까, 두 스테이지 기다려 2메소에 올릴까. 각인: 같은 단에서 모으기 칸 vs 쓰기 칸. |
| 꾸준한 성장 | 재물 길 8칸·루트 보너스 2개가 죽어 있던 것을 **판 안 메소 경제 효과**로 되살린다. 저장된 각인 레벨 그대로 이어지고(Id·최대 레벨 유지), 판 밖 재화(금색 메소)는 바꾸지 않아 1년 경제 표는 그대로. |
| 깊지만 단순 | 새 화면 0, 새 재화 0. 각인은 표 글자만 바뀜. 도박은 기존 미스터리 창에 버튼 1개(파랑) 추가. 레벨업 할인은 가격 숫자 색(초록)만. 규칙 한 줄씩: "재물 길 = 판 안 메소 늘리기" / "안전하게 두 배, 대담하게 다섯 배" / "레벨업은 기다릴수록 싸진다". |

---

## 2. 사례 근거 (짧게. 상세 표·출처는 1단계 문서 2절)

| 게임 | 규칙 한 줄 | 옮긴 것 |
|---|---|---|
| Slay the Spire '마상 시합' | 50골드 걸고 70% 100 / 30% 250 중 고름 | B. 안전/대박 두 갈래, 기대값을 숫자로 공개 ([StS 위키 이벤트](https://slaythespire.wiki.gg/wiki/Events_List)) |
| 하스스톤 전장 | 선술집 승급 비용이 매 턴 1씩 싸짐 | C. 레벨업 기다림 할인 ([하스스톤 위키](https://hearthstone.wiki.gg/wiki/Tier-related)) |
| TFT 경제 증강 | 판 밖이 아니라 판 안 시작 골드·이자 상한을 늘리는 증강 | A. 각인을 '시작 메소·클리어 메소·이자 상한'으로 ([LoL 위키 TFT:Gold](https://wiki.leagueoflegends.com/en-us/TFT:Gold)) |
| Balatro 바우처 | '시드 머니'·'머니 트리'가 이자 상한을 $10·$20으로 | A. 이자 상한 + 칸 ([상점 경제 정리](https://saschb2b.github.io/game-mechanics/games/balatro/shop-economy)) |

추가 웹 조사는 하지 않았다(1·2단계 조사로 충분).

---

## 3. 항목별 후보 비교 → 권장안

| 항목 | 후보 | 판정 |
|---|---|---|
| A 재물 길 | ① 죽은 칸 삭제·새 칸 추가 ② **같은 Id·같은 최대 레벨에서 효과 키·수치·이름·설명만 교체**(+판 반영 코드 6곳 각 1~2줄) ③ 경제 표 전면 재설계 | **②** — 저장 키(`OrbisTalentV1`의 Id:레벨)가 그대로 이어지고, 각인 화면은 표 `Name`·`Desc`를 읽으므로 글자만 바뀜. 초기화는 늘 무료라 효과가 바뀌어도 플레이어가 다시 찍을 수 있음 |
| B 도박꾼 | ① 내기 비율 고르기(25·50·75%) ② **안전 70%×2 / 대박 30%×5 두 버튼**(1단계 7절 안) ③ 주사위 연속 굴리기 | **②** — 규칙 한 줄, 기대값이 계산되고 대박이 큼. 기존 미스터리 창 재사용, 버튼 1개만 추가 |
| C 레벨업 | ① **안 한 스테이지마다 −1, 최소 2, 사면 원래 값**(하스스톤) ② 경험치 보너스 누적 | **①** — 표시가 가격 숫자 하나라 글자 0. 최소 2 = 기본 4의 절반 |
| D 황금 소비 카드 | ① **목표 등급과 같은 등급 아이템만, 없으면 목표 등급 능력치 카드**(스킬 D1과 같은 방식) ② 아이템에 5등급 추가 | **①** — 지시대로, 코드 몇 줄 |
| E 툴팁 | ① 저금통 깨질 때만 닫기 ② **칸 카드 문자열이 바뀌면 그 칸에 떠 있던 툴팁을 새 내용으로 다시 띄우거나(빈 칸이면) 닫기** | **②** — 저금통뿐 아니라 오토 구매·리롤로 칸이 바뀌는 경우도 같이 해결, 코드 양 비슷 |

---

## 4. 권장안 상세

### 4-A. 각인 재물 길 재설계 (판 안 "모으기·쓰기" 경제)

**규칙 한 줄: "재물 길 = 판 안 메소를 늘리는 길(모으기 칸 · 쓰기 칸 · 운 칸) + 금색 메소."**

설계 원칙
- 같은 단의 두 칸은 **모으기 쪽 / 쓰기·운 쪽**으로 나눠 고민이 생기게.
- 판 안 메소는 판이 끝나면 사라지므로 **판 밖 1년 경제(금색 메소·다이아)에 직접 영향이 없다.** 판 밖 재화 효과('금빛 손길' `GoldMesoPct`, 루트 10점)는 **그대로** 둔다.
- 수치는 작게: 판 하나의 판 안 메소 수입은 대략 클리어 30회 × 약 6 + 이자 ≈ 300 안팎. 각 칸 만렙이 이 수입의 약 10% 안쪽이 되게.
- 아이콘은 지금 그림을 그대로 쓰고, 저금통 칸 2개만 상점에서 이미 쓰는 황금돼지 그림(`95a890641a2141bfa817b7a8abd2d590`)으로 바꾼다(새 리소스 0).

#### 새 표 (TalentTable.csv 9줄 + TalentRouteTable.csv 1줄 교체. Id·Tab·Route·Tier·Col·MaxLv 그대로)

| Id | 단 | 새 이름 | EffectKey | PerLv | 최대 Lv → 만렙 값 | Desc (`{v}` = PerLv × Lv) | 쪽 | IconRUID |
|---|---|---|---|---|---|---|---|---|
| Wealth11 | 1 | **알뜰** | `InterestMax` | 1 | 3 → +3 | `이자 상한 +{v}` | 모으기 | 그대로 |
| Wealth12 | 1 | 시작 자금 | `StartMeso` | **2** | 3 → +6 | `판 시작 메소 +{v}` | 쓰기 | 그대로 |
| Wealth21 | 2 | **저금 습관** | `PiggyGrowUp` | 1 | 3 → +3 | `저금통이 불어나는 양 +{v}` | 모으기 | 황금돼지 `95a890641a2141bfa817b7a8abd2d590` |
| Wealth22 | 2 | **눈썰미** | `GoldStageUp` | 1 | 3 → +3 | `스테이지 클리어 진열 황금 확률 +{v}%p` | 운 | 그대로 |
| Wealth31 | 3 | 큰손 | `StageMeso` | 1 | 3 → +3 | `스테이지 클리어 메소 +{v}` | 둘 다 | 그대로 |
| Wealth32 | 3 | 금빛 손길 | `GoldMesoPct` | 5 | 그대로 | 그대로 | 판 밖 | 그대로 |
| Wealth41 | 4 | **황금 돼지** | `PiggyBigUp` | 2 | 3 → +6 | `저금통 대박(×4) 확률 +{v}%p` | 모으기·운 | 황금돼지 |
| Wealth42 | 4 | 도매가 | `ShopXpUp` | 1 | 3 → +3 | `상점 레벨업 경험치 +{v}` | 쓰기 | 그대로 |
| Wealth5 | 5 | 대박 | `GoldLuck` | 3 | 그대로(2단계) | 그대로 | 쓰기·운 | 그대로 |

루트 보너스 `TalentRouteTable.csv` Wealth 줄:

| 칸 | 지금 | 새 값 |
|---|---|---|
| `Desc` | 판 안 메소·금색 메소·돌파석 | `모으기·쓰기·황금 진열·금색 메소` |
| 5점 `Key5/Val5/Label5` | MesoPct 5 | `StartMeso` / `2` / `판 시작 메소 +{v}` |
| 10점 `Key10…` | GoldMesoPct 10 | **그대로** |
| 13점 `Key15/Val15/Label15` | MesoPct 10 | `StageMeso` / `1` / `스테이지 클리어 메소 +{v}` |

이름 근거: '탐욕'은 2단계 탐욕 카드와 이름이 겹쳐(효과가 다름) '알뜰'로, '원석 감각'·'흥정'·'광맥'은 돌파석·정비소 이름이라 새 효과 이름으로. '시작 자금'·'큰손'·'도매가'(같은 값에 더 많이)·'대박'·'금빛 손길'은 새 효과와 뜻이 맞아 유지.

#### 수치 감각 (모두 만렙 기준, 처음 값)

| 칸 | 한 판 영향 | 비교 |
|---|---|---|
| 알뜰 +3 | 보유 100 이상일 때만 클리어마다 +1~3 (이자 상한 10 → 13, 축복 '행운의 이자' +5와 합산) | 모으기 빌드 전용 보상 |
| 시작 자금 +6 (+루트 5점 2) | 첫 스테이지 메소 5 → 11~13 | 초반 리롤·레벨업 1~2번 |
| 저금 습관 +3 | 저금통 3,4,5… → 6,7,8…, 상한 40 그대로 → 상한에 더 빨리(5번 → 4번 클리어) | 저금통이 뜬 판만 |
| 눈썰미 +3%p | 클리어 무료 진열 황금 1% → 4% (판당 약 0.3번 → 약 1.1번) | 안 돌려도 보는 대박 |
| 큰손 +3 (+루트 13점 1) | 클리어마다 +3~4 → 판당 약 +90~120 | 가장 큰 칸이라 3단(6점 투자) |
| 황금 돼지 +6%p | 저금통 ×4 확률 3% → 9%, 기대 배수 1.21 → 1.39 | 저금통이 뜬 판만 |
| 도매가 +3 | 레벨업 1번 경험치 4 → 7 (같은 4메소) | 쓰기 빌드 |

#### 판 반영 코드 (`TowerRunManager.mlua`, 각 1~2줄)

| # | 함수 | 바꿀 줄 | 확인 로그 |
|---|---|---|---|
| A1 | `ShopBeginRun` | `self.Meso = self.ShopStartMeso + …선행 학습… + math.max(0, math.floor(self:Bonus("StartMeso") + 0.5))` | 기존 `[VRF] shop begin run meso=` |
| A2 | `ShopStageClear` | `RuleVal("StageMeso")` → `Bonus("StageMeso")`, `RuleVal("InterestMax")` → `Bonus("InterestMax")` | 기존 `shop stage clear base= interest= cap=` |
| A3 | `ShopUpdateInterestCap` | `RuleVal("InterestMax")` → `Bonus("InterestMax")` | 클라 `shop interest view … cap=` |
| A4 | `ShopPiggyGrowNext` | `g = self.PiggyGrow + math.floor(self:Bonus("PiggyGrowUp")) + self.PiggyGrowStep × grows` | 기존 `piggy grow stored= +g` |
| A5 | `ShopPiggyBreak` | 대박 판정 `r < self.PiggyBigChance + self:Bonus("PiggyBigUp")`, 중간 판정 경계도 같은 합 위에 `PiggyMidChance` | 기존 `piggy break … mul=` |
| A6 | `ShopStageClear` 황금 판정 | `… < self.GoldStageChance + self:Bonus("GoldStageUp")` | 기존 `shop stage clear … gold=` |
| A7 | `ShopLevelUp` | `self:ShopAddXp(self.ShopLevelUpXp + math.max(0, math.floor(self:Bonus("ShopXpUp") + 0.5)))` | 기존 `shop buy xp lv= xp=` |
| A8 | 저금통 카드 설명(`ShopPiggyCard`가 만드는 `desc`·`tags`) | "3, 4, 5…씩"·"12% ×2 · 3% ×4" 숫자를 실제 값(`PiggyGrow + PiggyGrowUp`, `PiggyBigChance + PiggyBigUp`)으로 | 툴팁 스크린샷 |

- `RuleVal` → `Bonus` 교체 이유: `Bonus`는 `RuleVal`(층의 기운 + 축복)을 이미 포함하므로 **축복 '주사위 수입'·'행운의 이자', 층의 기운 '질풍'·'탐욕'은 이전과 같은 값**이고 각인 값이 더해진다. 다른 출처(유물·계정 등)에 `StageMeso`·`InterestMax`·`StartMeso` 키는 없다(표·코드 검색 확인). 개발자는 각인 0 상태에서 교체 전후 `base`·`cap` 값이 같은지 로그로 확인.
- 클라 '행운' 툴팁의 "최대 n%"는 구현 때 `GoldLuck`(각인 '대박')을 더해 보이게 고쳤다(`ShopGoldLuckBonus`).
- `GiveKillReward`의 `MesoPct`·`MesoJackpot`, `DropSkillStone`의 `StoneDrop`, `CalcEquipCost`의 `EquipCostDown` 코드는 표에서 키가 사라져도 무해하므로 그대로 둔다.

### 4-B. 도박꾼 두 갈래 내기

**규칙 한 줄: "안전하게 두 배, 대담하게 다섯 배."**

1. 물음표 사건 '도박꾼'이 열리면 판 메소의 절반(내림)을 건다. 단 **건 메소 상한 `GambleBetCap` 25**(대박 최대 +100). `@Sync MysteryBet`에 건 메소를 넣는다.
2. 선택 3개:

| 버튼 | 색(공용 버튼) | 성공 확률 | 성공 때 | 실패 때 | 기대값(건 메소 b 기준) |
|---|---|---|---|---|---|
| 안전 (`Win/Accept` 재사용) | 초록 | `GambleSafeChance` 70% | +b (두 배로 돌려받음) | −b | **+0.4b** |
| 대박 (새 `Win/Bet2`) | 파랑(특수) | `GambleBigChance` 30% | +4b (다섯 배로 돌려받음, `GambleBigMul` 5) | −b | **+0.5b** (70%는 잃음) |
| 지나친다 (`Win/Skip`) | 회색 | — | 변화 없음 | — | 0 |

   - 각인 '행운아'(`MysteryLuck` > 0): 두 확률에 `GambleLuckPct` +10%p → 안전 80%(+0.6b) / 대박 40%(+1.0b). 표 `Explore5` `Desc`를 `도박 확률 +10%p, 보물 상자는 메소와 깃털 모두`로(코드 판정은 아래 3번).
   - b = 20 예시: 안전 = 70% +20 / 30% −20, 대박 = 30% **+80** / 70% −20.
   - 건 메소가 0이면(보유 0~1) 안전·대박 버튼을 Disabled + 입력 차단, 지나친다만 가능.
3. 서버(`TowerRunManager`):
   - `OpenMystery` gamble 글: `"도박꾼\n\"어느 쪽에 거시겠소?\"\n~dice:70% 두 배\n~pouch:30% 다섯 배\n-meso:" .. bet .. " 메소 걸기"` (확률 숫자는 행운아 반영 값). `self.MysteryBet = bet`.
   - 새 `@ExecSpace("Server") method void RequestGamble(integer kind)`(보낸 사람 검사는 `RequestMystery`와 같게) → 새 `@ExecSpace("ServerOnly") method void DoGamble(integer kind)`: `RunState == "MYSTERY"`이고 `MysteryId == "gamble"`일 때만. `bet = min(MysteryBet, Meso)`, 확률·배수로 굴려 `Meso`·`RunMeso`·`MesoProcSeq` 갱신, `GambleResult`(0 실패·1 안전 성공·2 대박 성공)를 먼저 넣고 `GambleSeq += 1`, 알림 `SetEnhanceMsg`: "도박 성공! 메소 +n" / "대박! 메소 +n" / "도박 실패... 메소 -n". 그다음 `MysteryId = ""`, `OfferRoute()`(지금 `DoMystery` 끝과 같음). 로그 `[VRF] gamble kind=1|2 bet= p= win= gain= meso=`.
   - 기존 `DoMystery(true)`의 gamble 갈래는 `DoGamble(1)`을 부르게 바꾼다(옛 경로 호환). 오토는 지금처럼 지나친다(변경 없음).
   - 새 키는 `LoadRunConfig`에서 `n()`/`i()`로 읽는다.
4. 클라(`MysteryUILogic`):
   - `Fill`에서 `id == "gamble"`이면 3버튼 배치로 바꾸고, 아니면 원래 2버튼 배치로 되돌린다(원래 값은 처음 `Fill` 때 기억). 3버튼 배치(창 기준, y −186, 높이 72): 안전 x 24 · 대박 x 180 · 지나친다 x 336, 폭 각 148(간격 8, 오른쪽 끝 410 < 안전 여백 424). 버튼 글자: 안전 "안전" · 대박 "대박" · 지나친다는 원래 글자. 공용 버튼 글자는 숨은 원본 글자에 쓰면 `UIButtonLogic.SyncCommonText`가 반영한다(Labels/Front/Glow).
   - `Bind`: 도박 중 `Accept` 클릭은 `RequestGamble(1)`, `Bet2` 클릭은 `RequestGamble(2)`. 받기 연출(`FxGet`)은 두 버튼 모두.
   - 아이콘 표 `icons`에 `pouch` = 탐욕 카드 그림(메소팡팡 주머니 `19f63ae248444eab99193533aea48523`) 1줄 추가.
   - `GambleSeq` 변화 감지(처음 값은 기준만): 결과 2 → `gold_jackpot` 소리, 1 → `meso_get`, 0 → `fail`. 창은 이미 닫히는 중이라 화면 연출은 알림 글자로 충분(크기 변화·원형 번짐 없음).
5. 화면 파일(`ui/MysteryUI`, 빌더로만): 새 패치 스크립트 `.builder-work/mystery/patch_gamble_bet2.cjs --write`(멱등)로 `Win/Bet2` 추가 — `Win/Accept`와 같은 구성(공용 버튼 **파랑** short 그림, Labels/Front/Glow, 숨은 원본 글자, ButtonComponent), 처음엔 꺼 둠, 위치 (180, −186) 148×72. 처음 꺼진 창 안의 늘림 앵커 글자는 크기 0이 되므로 **Labels·Front·Glow는 고정 크기**(팀 핸드북 4절). 같은 이름 재생성 금지(있으면 건너뜀). 148 폭에서 공용 버튼 그림이 찌그러지거나 테두리가 깨지는지 스크린샷으로 보고, 깨지면 세 버튼 모두 short 160 원래 비율로 두고 y −186 줄 대신 **창 폭 전체**(x −170·0·170, 그림 무대 아래와 겹치지 않게 무대 높이를 줄임)로 바꾼다 — 이 대안은 구현 기록에 적는다.

### 4-C. 상점 레벨업 기다림 할인

**규칙 한 줄: "레벨업은 기다릴수록 싸진다."**

1. 레벨업을 사지 않고 스테이지를 클리어할 때마다 레벨업 가격 −`ShopLevelWaitStep`(1), 최소 `ShopLevelUpMinCost`(2). 레벨업을 **한 번이라도 사면** 원래 가격(`ShopLevelUpBaseCost` = 설정의 `ShopLevelUpCost` 4)으로.
   - 처음 값 예: 4 → (한 스테이지 기다림) 3 → (두 스테이지) 2 → 사면 4.
   - 스테이지 경험치(+2)로 저절로 오르는 레벨업은 "산 것"이 아니다(초기화 안 함). 오토의 레벨업 구매는 산 것.
   - 상점 레벨 최대(MAX)면 표시만 그대로(의미 없음).
2. 서버:
   - 새 `@Sync property integer ShopLevelUpBaseCost = 4`. `ShopLoadConfig`의 `ShopLevelUpCost` 줄은 **기준 값**으로 읽어 `ShopLevelUpBaseCost`와 `ShopLevelUpCost`에 같이 넣는다. 새 키 `ShopLevelWaitStep`·`ShopLevelUpMinCost`.
   - 내부 `_T.levelWait`(기다린 스테이지 수), `_T.leveledThisStage`.
   - 새 `ShopUpdateLevelCost()`: `ShopLevelUpCost = max(min(Base, Min), Base − Step × levelWait)`.
   - `ShopReset`·`ShopBeginRun`: `levelWait = 0`, `leveledThisStage = false`, 갱신.
   - `ShopLevelUp`(메소를 낸 뒤): `levelWait = 0`, `leveledThisStage = true`, 갱신.
   - `ShopStageClear`(오토 구매 **전**): `leveledThisStage`가 거짓이면 `levelWait += 1`, 그다음 `leveledThisStage = false`, 갱신. 로그 `[VRF] shop level cost wait= cost=`.
3. 클라(`RunShopUILogic`): 가격 숫자는 지금처럼 `ShopLevelUpCost`(코드 변경 없음). **할인 중(`ShopLevelUpCost < ShopLevelUpBaseCost`)이면 가격 글자색 초록 `#9BF07A`**, 아니면 원래 색(처음 색을 기억). `sig`에 `ShopLevelUpCost` 추가.
4. (자를 수 있음) 레벨업 버튼 길게 누르기 툴팁 "기다린 스테이지마다 −1 (최소 2)\n사면 다시 4": 카드와 같은 길게 누르기 판정(짧게 누르면 구매, 길게 누르면 툴팁·구매 안 함)이 필요해 15줄쯤. 시간이 모자라면 뺀다(색만으로 동작은 보임).

### 4-D. 황금 진열 소비 카드 등급 +1 보장

`ShopRollCard` item 갈래: `_T.goldRoll`이면 후보를 `it.tier == tier`(목표 등급과 **같은** 등급)로만 거른다. 후보가 없으면(목표 5등급 등) 로그 `[VRF] gold item tier fallback want=.. -> stat`를 남기고 아래 능력치 카드로 넘어간다(능력치 카드는 같은 `tier`를 쓰므로 목표 등급이 보장됨). 평소 굴림은 그대로.

### 4-E. 툴팁 찌꺼기 정리

`RunShopUILogic.Refresh`에서 칸마다 이전 카드 문자열을 기억해 두고, 바뀐 칸에 대해 `_TooltipLogic:IsShowing(그 칸 카드)`이면 새 문자열이 비었으면 `_TooltipLogic:Hide()`, 아니면 `self:ShowTip(i)`로 새 내용으로 다시 띄운다. 이자 칩 툴팁이 떠 있는 채 메소·탐욕 값이 바뀌면 `ShowInfoTip("interest")`로 다시 띄운다. 저금통 깨기(서버·오토·늦은 도착 모두)가 이 경로로 정리된다.

---

## 5. 구현 범위 (약 3시간)

### 5-0. 순서와 자르는 선

| 순서 | 항목 | 예상 | 넘치면 자를 것 (먼저 자르는 순서 ①→⑤) |
|---|---|---|---|
| 1 | A 표 2개 + 코드 A1~A7 | 40분 | ④ A8 저금통 카드 설명 숫자(툴팁에 기본 숫자로 남음) |
| 2 | D 황금 소비 카드 | 10분 | — |
| 3 | E 툴팁 정리 | 15분 | ③ 이자 칩 툴팁 다시 띄우기(칸 툴팁만) |
| 4 | C 레벨업 할인 (서버 + 가격 색) | 30분 | ① 레벨업 버튼 툴팁(4-C 4번) |
| 5 | B 도박꾼 (서버 + 빌더 + 클라) | 70분 | ② 결과 소리 분기(알림 글자만) · ⑤ 그래도 넘치면 **B 전체를 4단계로** (A·C·D·E만 테스트) |
| 6 | 테스트(한 번의 플레이 묶음) | 35분 | — |

### 5-1. 바꿀 파일

| 파일 | 내용 |
|---|---|
| `RootDesk/MyDesk/Data/TalentTable.csv` | 4-A 표 9줄(Wealth11·12·21·22·31·41·42의 Name/EffectKey/PerLv/IconRUID/Desc, Explore5 Desc). Wealth32·Wealth5는 그대로 |
| `RootDesk/MyDesk/Data/TalentRouteTable.csv` | Wealth 줄 Desc·5점·13점 |
| `RootDesk/MyDesk/Data/RunConfig.csv` | 아래 새 키 7줄 |
| `RootDesk/MyDesk/Tower/TowerRunManager.mlua` | A1~A8, B(`MysteryBet`·`GambleSeq`·`GambleResult` 동기화 속성, `Gamble*` 숫자 속성, `OpenMystery` gamble 글, `RequestGamble`·`DoGamble`, `DoMystery` gamble 갈래, `LoadRunConfig` 읽기, 테스트용 `DebugOpenMystery(string id)`), C(`ShopLevelUpBaseCost`·`ShopLevelWaitStep`·`ShopLevelUpMinCost`, `ShopUpdateLevelCost`, `ShopReset`·`ShopBeginRun`·`ShopLevelUp`·`ShopStageClear`·`ShopLoadConfig`), D(`ShopRollCard` item 갈래) |
| `RootDesk/MyDesk/Tower/MysteryUILogic.mlua` | 3버튼 배치·글자, `Bet2` 연결, `RequestGamble`, `pouch` 아이콘, `GambleSeq` 소리, 건 메소 0이면 비활성 |
| `RootDesk/MyDesk/Tower/RunShopUILogic.mlua` | C 가격 글자색(+선택: 버튼 툴팁), E 툴팁 정리, `sig`에 `ShopLevelUpCost` |
| `ui/MysteryUI` (빌더) | `.builder-work/mystery/patch_gamble_bet2.cjs --write`로 `Win/Bet2` 추가 |
| 문서(구현 뒤) | `Docs/Engrave/Engrave-Redesign-Spec.md` 재화 루트 줄, `Docs/Run-Shop-Redesign.md`(레벨업 기다림·황금 소비 카드), 물음표 사건 문서가 있으면 도박꾼 줄, `Docs/README.md` 색인에 이 문서, `Archive/As-built.md` |

### 5-2. 새 데이터 키 (`RunConfig.csv`, 속성 기본값과 같게)

```
GambleSafeChance,70,도박꾼 안전 내기 성공 확률(%). Docs/Plans/20261210-Save-Spend-Jackpot-P3.md
GambleBigChance,30,도박꾼 대박 내기 성공 확률(%)
GambleBigMul,5,대박 내기 성공 때 돌려받는 배수(건 메소 ×)
GambleBetCap,25,도박꾼이 거는 메소 상한(보유 절반과 비교해 작은 값)
GambleLuckPct,10,각인 행운아: 두 내기 성공 확률 +%p
ShopLevelWaitStep,1,레벨업을 안 사고 넘긴 스테이지마다 레벨업 가격 감소
ShopLevelUpMinCost,2,기다림 할인 최소 레벨업 가격
```
- 안전 내기 배수는 2로 고정(규칙 "두 배"). 기존 `ShopLevelUpCost`(4) 줄은 그대로 = 기준 가격.
- 새 각인 효과 키(코드가 `Bonus`로 읽음): `StartMeso`·`StageMeso`·`InterestMax`(기존 키 재사용), `PiggyGrowUp`·`PiggyBigUp`·`GoldStageUp`·`ShopXpUp`(새 키).
- `.userdataset` 짝은 기존 방식(Maker refresh)으로 반영.

### 5-3. 저장 데이터 영향
- 각인: 저장된 `Id:레벨`이 그대로 이어지고 효과만 바뀐다(최대 레벨 그대로라 넘치는 칸 없음). 계정 저장 형식 변경 없음.
- 판 안 값(도박·레벨업 대기)은 모두 임시.
- 판 밖 재화(금색 메소 `GoldMesoPct`, 다이아) 수식은 바꾸지 않음 → `Economy-Balance-Year.md` 영향 없음.

---

## 6. 완료 조건 체크리스트 (Maker 값 주입으로 확인)

방법: 1·2단계와 같다. 플레이 → 탑 이동 → (축복 창이면 `m:PickBless(1)`) → `m:DebugStartFloor(1)`(디버그 판, 저장·지급 없음) → `maker_execute_script`(server_main)로 값 주입 → `[VRF]` 로그 한 번 조회 + 스크린샷 `output/verification/save_spend_p3/`. `m` = `TowerRunManager`. 각인 값은 저장을 건드리지 않게 **`m:DebugSetBonus(키, 값)`**(판 시작에도 지워지지 않음) 또는 `m._T.talent[키] = 값`으로 넣는다(`DebugTalentSet`은 저장하므로 쓰지 않음). 전투가 저절로 넘어가지 않게 화면 확인 때는 `DebugGod(true)` + `DebugSetBonus("AtkPct", -5000)`.

재물 길(A)
- [ ] 각인 효과 0일 때 교체 전과 같은 값: 보유 40으로 클리어 → `shop stage clear base=5 interest=4 cap=10`(층의 기운·축복 없을 때). 축복 '주사위 수입' 뒤 `base=8`, '행운의 이자' 뒤 `cap=15`(이전과 같음).
- [ ] `DebugSetBonus("StartMeso", 6)` 뒤 `DebugStartFloor(1)` → `shop begin run meso=11`.
- [ ] `DebugSetBonus("StageMeso", 3)` → 일반 스테이지 클리어 `base=8`.
- [ ] `DebugSetBonus("InterestMax", 3)` + 보유 150 → `interest=13 cap=13`, 클라 `+13`(점 10개 그대로).
- [ ] `DebugSetBonus("PiggyGrowUp", 3)` + 저금통 설치 → 클리어 두 번 `piggy grow stored=6`, `stored=13`(6, 7).
- [ ] `DebugSetBonus("PiggyBigUp", 97)`(합 100) → 깨기 `mul=4`.
- [ ] `DebugSetBonus("GoldStageUp", 99)`(합 100) → 클리어 무료 진열 `gold=1`.
- [ ] `DebugSetBonus("ShopXpUp", 3)` → 레벨업 1번 `shop buy xp … xp=` 이 7 늘어남(넘치면 다음 레벨로).
- [ ] 각인 화면(성장창 각인 탭 → 특수 → 재화 루트) 스크린샷: 새 이름·설명 7칸, 저금통 칸 2개 황금돼지 그림, 루트 보너스 글자. 이미 찍힌 칸의 레벨이 그대로.
- [ ] `TalentRunData` 로그(`[VRF] talent run data …`)에 새 키 이름이 보인다(각인을 찍은 계정일 때). 테스트 계정에 찍힌 각인이 없으면 이 줄은 "해당 없음"으로 적는다.

황금 소비 카드(D)
- [ ] `GoldRerollStep=100, GoldRerollMax=100`, `ShopKindWeights`를 `item:100`으로 바꾸고(`ShopLoadConfig` 다시 부르거나 `_T.shopKinds` 직접) 리롤 5번 → 굴림 로그의 `item|..|등급$1`이 모두 "목표 등급"(평소 등급 +1)과 같고, 목표 5등급이면 `gold item tier fallback want=5 -> stat`과 함께 `stat|..|5$1`. 끝나면 가중치 원래대로.

툴팁(E)
- [ ] 설치된 저금통 칸 툴팁을 띄운 채(`ShowTip(slot)` 직접 호출) 서버에서 다른 카드 구매로 깨기 → 툴팁이 닫힌다(스크린샷, 클라 `_TooltipLogic:IsShowing()` 거짓).
- [ ] 아무 카드 툴팁을 띄운 채 서버에서 리롤 → 툴팁이 새 카드 내용으로 바뀐다(제목 이름 비교 로그 또는 스크린샷).

레벨업 기다림(C)
- [ ] 판 시작 `ShopLevelUpCost=4`. 레벨업 안 사고 클리어 1번 → `shop level cost wait=1 cost=3`, 2번 → `cost=2`, 3번 → `cost=2`(최소). 하단 상점 가격 숫자 2가 초록(스크린샷).
- [ ] 메소 2로 레벨업 성공(메소 −2) → 가격 4, 글자 원래 색. 같은 스테이지 안 다시 사면 4.
- [ ] 레벨업을 산 스테이지를 클리어하면 `wait=0 cost=4`(그 스테이지는 대기로 안 셈), 그다음 안 사고 클리어하면 `wait=1 cost=3`.
- [ ] 스테이지 경험치로 저절로 레벨이 올라도 가격이 초기화되지 않는다.
- [ ] 오토 판: 오토가 레벨업을 사면 가격 4로 초기화(`shop auto buy` 로그 뒤 `cost=4`).

도박꾼(B)
- [ ] `m.Meso = 40` 뒤 `m:DebugOpenMystery("gamble")` → 창에 버튼 3개(초록 안전·파랑 대박·회색 지나친다)가 한 줄에 겹침 없이, 효과 칸 "70% 두 배"·"30% 다섯 배"·"20 메소 걸기"(스크린샷). 다른 사건(`DebugOpenMystery("chest")`)은 원래 2버튼.
- [ ] `GambleSafeChance=100` → `m:RequestGamble(1)` 대신 서버 `m:DoGamble(1)` → `gamble kind=1 bet=20 win=true gain=20 meso=60`, 알림 "도박 성공! 메소 +20", 클라 `meso_get` 소리 로그. 0이면 `meso=20`, "도박 실패... 메소 -20", `fail`.
- [ ] `GambleBigChance=100` → `gamble kind=2 win=true gain=80`, 알림 "대박! 메소 +80", 클라 `gold_jackpot`.
- [ ] 보유 200 → 건 메소 25(상한), 대박 성공 `gain=100`.
- [ ] 보유 1 → 건 메소 0, 안전·대박 버튼 Disabled 그림이고 `ButtonComponent.Enable=false`, 지나친다는 동작.
- [ ] 각인 '행운아'(`DebugSetBonus("MysteryLuck", 1)`) → 창 글자 "80% 두 배"·"40% 다섯 배", 굴림 로그 `p=80`/`p=40`.
- [ ] 결과 뒤 상태가 `ROUTE`(갈림길)로 넘어간다. 오토 판에서는 도박꾼을 지나친다(변경 없음).
- [ ] 새 버튼이 창 안쪽 안전 여백 안(빌드 스크립트 검사 OK), 148 폭에서 버튼 그림·글자가 깨지지 않음(확대 스크린샷).

연출·회귀
- [ ] 도박·레벨업 할인·툴팁 모두 크기 변화·원형 번짐 없음, 화면에 새 설명 문장 없음.
- [ ] 1단계 회귀: 리롤 행운 `k=1 luck=4` → `k=2 luck=6`, 황금 진열 `mask=11111`. 2단계 회귀: 저금통 설치·불어남·깨기, 탐욕 `pct` 1회씩.
- [ ] `maker_build_logs` 오류 0, 콘솔 `error`·`LEA-`·`exception` 0건.
- [ ] 출시 전 확인: `DebugOpenMystery`는 디버그 전용(평소 흐름에서 부르지 않음), 테스트로 바꾼 RunConfig·가중치 값 원복.

---

## 7. 나중으로 미룬 것

| 후보 | 이유·메모 |
|---|---|
| 돌파 길(Util/Break) 죽은 효과 | 상점 판에는 마법의 서·돌파 카드 흐름이 없어 `Reroll`·`ExtraPick`·`BookRefund`·`StartStone`·`Book3`·`BookNoStep`이 대부분 무의미(`StartLevel`만 시작 메소 +2로 살아 있음). 재물 길과 같은 방식(표 교체)으로 다음 단계에서: 예) 돌파 상점 다시 굴리기, 같은 스킬 카드 확률 +, 삼연 확률 + |
| 계정 레벨 보상 `MesoPct`(`AccountRules` 15·50·95레벨) | 상점 판에서 무의미. 계정 규칙 화면과 함께 손봐야 해서 별도 |
| ~~'행운' 툴팁 "최대 30%"에 `GoldLuck` 더해 보이기~~ | 3단계 구현 때 같이 함(`ShopGoldLuckBonus`) |
| 판 끝 남은 메소·저금통 결산(금색 메소로) | 판 밖 경제 영향 → 경제 검토 필요 |
| 황금 결과 4번째(무료 레벨업 등) · 연승형 보상 | 3갈래·기다림 할인 반응을 본 뒤 |
| 도박꾼 결과 무대 연출(주사위 굴림 그림) | 창이 닫히는 중이라 지금은 알림 글자·소리만. 원본 미니게임 그림 찾는 시간이 필요 |
| 1·2단계 빠진 소리·그림 업로드(별 소리 1~5단, 대박 소리, 금빛 게이지, 리본돼지 저금통) | 업로드 도구 오류 해결 뒤 `UISoundLogic` 키 RUID·`PiggyIconRUID`만 교체 |

---

## 구현 기록
(개발자 에이전트, 2026-12-10 01:40~02:05. 권장안 A~E 전부 구현 + 행운 툴팁 최대값. 자른 항목: 4-C 4번 레벨업 버튼 길게 누르기 툴팁(자르기 ①) 하나)

### 바꾼 파일
| 파일 | 내용 |
|---|---|
| `RootDesk/MyDesk/Tower/TowerRunManager.mlua` | A1 `ShopBeginRun` 시작 메소 + `Bonus("StartMeso")`. A2 `ShopStageClear` `RuleVal`→`Bonus`(`StageMeso`·`InterestMax`). A3 `ShopUpdateInterestCap` 같은 교체. A4 `ShopPiggyGrowNext` + `PiggyGrowUp`. A5 `ShopPiggyBreak` 대박 확률 + `PiggyBigUp`(중간 판정은 그 위). A6 클리어 진열 황금 + `GoldStageUp`. A7 `ShopLevelUp` 경험치 + `ShopXpUp`. A8 `ShopPiggyCard` 설명 숫자(불어남·×4 확률)에 각인 값 반영. B 새 속성·`GambleChance`·`GambleMulWord`·`RequestGamble`·`DoGamble`·`DebugOpenMystery`, `OpenMystery` 도박꾼 글·`MysteryBet`, `DoMystery` 도박 갈래 → `DoGamble(1)`, `LoadRunConfig` `Gamble*`. C `ShopUpdateLevelCost` 새 함수, `ShopLoadConfig`(`ShopLevelUpCost` = 기준 가격, 새 키 2개)·`ShopReset`·`ShopBeginRun`·`ShopLevelUp`·`ShopStageClear`(오토 구매 전에 기다림 셈). D `ShopRollCard` item 갈래(황금 굴림 = 같은 등급만). 행운 툴팁 `ShopGoldLuckBonus`(`ShopLuckFor`에서 갱신) |
| `RootDesk/MyDesk/Tower/RunShopUILogic.mlua` | C `DrawLevelCostColor`(할인 중 초록 `#9BF07A`, 실패 빨강 중이면 되돌릴 색만 바꿈), `sig`에 `ShopLevelUpCost`·`ShopLevelUpBaseCost`. E `Refresh`에서 툴팁이 떠 있던 칸의 문자열이 바뀌면: 빈 칸·구매 연출 → 닫기, 퇴장 연출 중 → 닫고 `SwapIn` 때 새 내용으로 다시, 그 밖 → 바로 다시 띄움. 이자 칩 툴팁은 메소·탐욕·상한이 바뀌면 다시 띄움. 행운 막대·툴팁 "최대"에 `ShopGoldLuckBonus` 포함 |
| `RootDesk/MyDesk/Tower/MysteryUILogic.mlua` | `Win/Bet2` 연결, 도박꾼이면 받는다 자리 = `RequestGamble(1)`·Bet2 = `RequestGamble(2)`, `LayoutButtons`(도박꾼 3버튼 x 22·172·322 폭 142(4단계에서 흰 안쪽 여백 맞춤) / 다른 사건은 처음 값으로 되돌림, Labels·Front·Glow 폭도 같이), 건 메소 0이면 안전·대박 `ButtonComponent.Enable=false`(동기화가 늦어도 매 프레임 맞춤), `GambleSeq` 결과 소리(2 `gold_jackpot`·1 `meso_get`·0 `fail`), 아이콘 표 `pouch` |
| `ui/MysteryUI` | `.builder-work/mystery/gamble2.cjs --write`(멱등): `Win/Accept`를 복사한 파랑 short 공용 버튼 `Win/Bet2`(처음 꺼 둠, 숨은 원본 글자 '대박', Labels/Front/Glow 고정 148×72, Front 외곽선 파랑용 (0.08,0.18,0.22,0.55)). **효과 칸 3줄이 버튼 줄과 겹쳐서** 칸 높이 62→52·간격 72→58로 위로 모음(3번째 칸 아래 끝 −72 > 버튼 위 끝 −87). 안전 검사 4개 OK |
| `RootDesk/MyDesk/Data/TalentTable.csv` | 4-A 표대로 Wealth11·12·21·22·31·41·42(이름·키·PerLv·아이콘·설명), Explore5 설명 |
| `RootDesk/MyDesk/Data/TalentRouteTable.csv` | Wealth 줄 Desc·5점(StartMeso 2)·13점(StageMeso 1) |
| `RootDesk/MyDesk/Data/RunConfig.csv` | 새 키 7줄(아래) |
| 문서 | `Docs/Engrave/Engrave-Redesign-Spec.md` 재화 루트 표·설명, `Docs/Run-Shop-Redesign.md` 레벨업 기다림·황금 소비 카드·재물 길·툴팁, `Docs/Run-Variety-Plan.md` A6 도박꾼, `Docs/README.md` 색인, `Archive/As-built.md` 판 안 성장 줄 |

### 새 키
- `RunConfig.csv`(매니저 속성 기본값과 같음): `GambleSafeChance` 70 · `GambleBigChance` 30 · `GambleBigMul` 5 · `GambleBetCap` 25 · `GambleLuckPct` 10 · `ShopLevelWaitStep` 1 · `ShopLevelUpMinCost` 2. 기존 `ShopLevelUpCost`(표에 없으면 속성 4)는 기준 가격.
- 동기화 속성: `MysteryBet`·`GambleResult`·`GambleSeq`·`ShopLevelUpBaseCost`·`ShopGoldLuckBonus`.
- 각인 효과 키(`Bonus`로 읽음): `StartMeso`·`StageMeso`·`InterestMax`(기존 키 재사용), `PiggyGrowUp`·`PiggyBigUp`·`GoldStageUp`·`ShopXpUp`(새 키).

### 결정 사항 (질문 없이 권장안 기준으로)
1. **건 메소 상한은 상점 판에서만** 적용(`ShopOn()`). 상점이 없는 옛 판은 메소 단위가 커서 상한 25가 의미 없음. 확률·배수는 두 판 공통.
2. **도박꾼 버튼 y**: 기획서는 y −186이지만 실제 화면은 이미 −123(창 밝은 안쪽 아래 끝 맞춤, `patch_dim_icons.cjs`)이라 −123 줄에 세 버튼. 148 폭에서 공용 버튼 9-slice(테두리 16px) 깨짐 없음 → 대안 배치(창 폭 전체) 안 씀.
3. **효과 칸 간격 변경**: 도박꾼은 효과 줄이 3개(안전·대박·건 메소)라 원래 칸(높이 62, 간격 72)이면 3번째 칸이 버튼과 겹침(스크린샷으로 확인). 모든 사건에 같은 칸 크기(52, 58)를 쓴다. 다른 사건은 2줄이라 위쪽에 모여 보임(`04_chest_two_buttons.png`).
4. **대박 배수 글자**: `GambleMulWord`로 5 → "다섯 배"(표에 다른 값을 넣어도 한글 수사, 11 이상은 숫자).
5. **건 메소 0**: 알림 "그냥 지나쳤다", 결과 신호(`GambleSeq`)는 올리지 않음(소리 없음). 버튼은 이미 막혀 있어 서버 직접 호출 때만 생김.
6. **오토**: 도박꾼은 지금처럼 지나친다(변경 없음). 오토의 레벨업 구매는 `ShopLevelUp` 경유라 가격이 초기화된다.
7. **효과 칸 아이콘**: 미스터리 효과 칸 아이콘은 이미 꺼져 있다(`patch_dim_icons.cjs`). `pouch` 아이콘은 표에만 넣었다(켜면 바로 쓰임).

### 디버그 방법 (Maker 플레이 중, `server_main`)
판 진입은 1·2단계와 같다: 서버에서 `_TeleportService:TeleportToMapPosition(u, Vector3(0,0,0), "OrbisTower")` → 약 15초 뒤 `m = _EntityService:GetEntityByPath("/maps/OrbisTower"):GetComponent("script.TowerRunManager")`, 축복 창이면 `m:PickBless(1)`. 전투가 넘어가지 않게 `m:DebugGod(true)`, `m._T.debugBonus = m._T.debugBonus or {}; m._T.debugBonus["AtkPct"] = -5000`.
```lua
_TimerService:SetTimerOnce(function()
  -- C 레벨업 기다림: 3번 클리어 → cost 3·2·2, 사면 4, 산 스테이지 클리어는 wait=0
  m.Meso = 40; m:ShopStageClear(false); m:ShopStageClear(false); m:ShopStageClear(false); m:ShopLevelUp(); m:ShopStageClear(false)
  -- A 각인 값 (저장 없이): _T.debugBonus 에 바로 넣는다 (DebugSetBonus 는 다음 틱에 들어감)
  m._T.debugBonus["StageMeso"] = 3; m._T.debugBonus["InterestMax"] = 3; m.Meso = 150; m:ShopStageClear(false)  -- base +3, cap +3
  m._T.debugBonus["StartMeso"] = 6; m:ShopBeginRun()                                                       -- meso = 5 + 6
  m._T.debugBonus["GoldStageUp"] = 99; m._T.debugBonus["PiggyGrowUp"] = 3                                   -- 클리어 gold=1, 저금통 6,7
  m._T.debugBonus["PiggyBigUp"] = 97; m._T.debugBonus["ShopXpUp"] = 3; m._T.debugBonus["GoldLuck"] = 3
  -- D 황금 소비 카드: m._T.shopKinds = { { kind = "item", w = 100 } }; m.GoldRerollStep = 100; m.GoldRerollMax = 100; m:ShopReroll()
end, 0)
-- B 도박꾼: 창 열기(다음 틱) → 결과
m.Meso = 40; m:DebugOpenMystery("gamble")          -- 다른 사건: "chest" 등 (2버튼)
m.GambleSafeChance = 100; m:DoGamble(1)            -- 안전 성공 / 대박: m.GambleBigChance = 100; m:DoGamble(2)
```
- 확인 로그(`[VRF]`): `shop level cost wait= cost=`, 클라 `shop level cost view cost= base= green=`, `shop stage clear base= interest= … cap=`, `shop begin run meso=`, `piggy grow stored= +g`, `piggy break … mul=`, `shop buy xp lv= xp=`, `gold item tier fallback want= -> stat`, `mystery open gamble`, 클라 `mystery buttons gamble bet= can=`·`mystery fill gamble lines=5`, `gamble kind= bet= p= win= gain= meso=`, 클라 `gamble click kind=`·`gamble fx result= sfx=`, 클라 `shop tip refresh slot= hide|after swap|reshow`.
- `DebugOpenMystery`는 디버그 전용(평소 흐름에서 안 부름). 전투 중에 열면 결과 뒤 `OfferRoute`로 넘어간다.

### 개발 확인 (2026-12-10 01:57~02:03, Maker 플레이 2회)
- 빌드 오류 0(refresh 2회 모두 `maker_build_logs` error 0), 콘솔 `error`·`LEA-`·`exception` 0건. LSP 오류 0.
- A: 각인 0에서 `base=5 interest=4 cap=15`(축복 '행운의 이자' +5 상태, 교체 전과 같은 식), `StageMeso 3` → `base=8`, `InterestMax 3` + 보유 150 → `interest=15 cap=18`, `StartMeso 6` → `shop begin run meso=11`, `PiggyGrowUp 3` → `stored=6 +6`, `stored=13 +7`, `PiggyBigUp 97` → `mul=4 gain=52`, `GoldStageUp 99` → 클리어 2번 모두 `gold=1`, `ShopXpUp 3` → 경험치 2 → 9(+7), `GoldLuck 3` → `ShopGoldLuckBonus=3 luck=7`.
- C: `wait=1 cost=3` → `wait=2 cost=2` → `wait=3 cost=2` → 사면 `cost=4`(메소 −2) → 그 스테이지 클리어 `wait=0 cost=4` → 다음 `wait=1 cost=3`. 하단 가격 3 초록(`03_levelup_wait_discount_green.png`).
- D: 소비 카드만 + 황금 리롤 3번: 진열된 소비 카드가 목표 등급과 같고(`item|Elixir|2`, `item|Power|4` 등), 같은 등급이 없거나 이미 쓴 칸은 `gold item tier fallback want=N -> stat` 뒤 같은 등급 능력치 카드.
- B: 보유 40 → `bet=20`, 세 버튼 한 줄(`01_gamble_three_buttons.png`), `DoGamble(1)` 100% → `gain=20 meso=60`, 클라 `sfx=meso_get`; 보유 200·대박 100% → `bet=25 gain=100 meso=300`, `sfx=gold_jackpot`; 대박 0% → `gain=-20`, `sfx=fail`; 행운아 + 보유 1 → 글 "80% 두 배"·"40% 다섯 배"·"0 메소 걸기", `can=false`; 보물 상자 → 2버튼 원래 배치(`04_chest_two_buttons.png`). 결과 뒤 상태 `WALK`(갈림길로 이동).
- E: 1번 칸 툴팁을 띄운 채 서버 리롤 → `shop tip refresh slot=1 after swap` → 새 카드 이름으로 다시 뜸(`IsShowing=true`, `02_tooltip_refresh_after_reroll.png`). 클리어로 칸이 바뀔 때도 같은 경로로 다시 뜸.
- 확인 못 한 것(테스트 몫): 실제 클릭으로 안전·대박 누르기, 저금통이 서버 구매로 깨질 때 툴팁 닫힘(같은 경로 `hide`, 코드 확인만), 오토 판 레벨업 구매 뒤 초기화, 각인 화면(성장창 → 특수 → 재화) 글자·황금돼지 그림, 1·2단계 회귀 전체.

### 알려진 한계
- `MysteryBet`·`MysteryText`·`MysterySeq`의 동기화 순서가 다르면 첫 프레임 버튼 활성이 한 번 틀릴 수 있다 → 매 프레임 `MysteryBet`으로 다시 맞춘다. 글 자체는 기존 구조(`MysterySeq`만 보고 한 번 채움) 그대로.
- 도박 결과는 창이 닫히는 중이라 알림 글자·소리만 있다(무대 연출 없음, 7절).
- 툴팁 다시 띄우기는 길게 눌러 띄운 카드 툴팁이 대상이다. 퇴장 연출 동안(약 0.2초) 툴팁이 잠깐 닫혔다 새 카드가 올라올 때 다시 뜬다.
- 레벨업 버튼 길게 누르기 툴팁(4-C 4번)은 하지 않았다 — 할인은 초록 숫자로만 보인다.
- 각인 재물 길 아이콘 중 '눈썰미'·'도매가'는 옛 돌파석 그림(`01371e98…`)을 그대로 쓴다(기획서대로 "그대로"). 맞는 그림으로 바꿀지는 다음 판단.

### 빠진 리소스
없음(새 그림·소리 0. 저금통 칸 2개는 상점의 황금돼지 그림 재사용, 결과 소리는 기존 키).

---

## 테스트 결과
(테스트 에이전트, 2026-12-10 02:05~02:17, Maker 플레이 1회·판 1회. refresh → 10초 → 빌드 오류 0 → 플레이. 로비에서 각인 화면 확인 → 탑 이동 → 축복 `PickBless(1)`(보호막, 메소 효과 없음) → `DebugStartFloor(1)`(디버그 판, 저장·지급 없음) → `DebugGod(true)` + `AtkPct -5000` → `maker_execute_script`로 값 주입. 스크린샷은 `output/verification/gold_shop_p3/1x_*.png`, 가로 1400. 끝나고 Maker stop.)

| # | 완료 조건 | 결과 | 근거 |
|:-:|---|---|---|
| C1 | 판 시작 4, 안 사고 클리어 1·2·3번 → 3·2·2 | 통과 | `TC start cost=4` → `c1 cost=3 wait=1` → `c2 cost=2 wait=2` → `c3 cost=2 wait=3` |
| C2 | 메소 2로 레벨업 성공(−2) → 4, 같은 스테이지 다시 사면 4 | 통과 | 메소 2: `buy ok=true cost=4 meso=0`, 다시: `buy2 ok=true cost=4` |
| C3 | 산 스테이지 클리어 `wait=0 cost=4`, 다음 `wait=1 cost=3` | 통과 | `c4 after bought stage cost=4 wait=0` → `c5 cost=3 wait=1` |
| C4 | 스테이지 경험치로 저절로 레벨업해도 초기화 안 됨 | 통과 | c5에서 클리어 경험치로 `lv=3 → 4`(구매 없음)인데 `cost=3`, 이어서 `nat1~6` 모두 `cost=2`(최소)·`wait` 계속 증가 |
| C5 | 오토 판: 오토가 레벨업을 사면 4 | 통과 | 할인 `cost=2 wait=8` 상태에서 `AutoMode=true`·메소 200 클리어 → `shop buy xp lv=4 xp=18/20`(호출 경로 `ShopAutoBuy`) → `auto after cost=4 wait=0` |
| C6 | 할인 중 가격 숫자 초록 | 통과 | 가격 3·2가 초록 `output/verification/gold_shop_p3/1x_piggy_tip_before_break.png`(레벨업 칸 `3`), `output/verification/gold_shop_p3/1x_regress_locked_gold_kept.png`(`2`) |
| B1 | 보유 40 → 버튼 3개 한 줄, "70% 두 배"·"30% 다섯 배"·"20 메소 걸기" | 통과 | `mystery buttons gamble bet=20 can=true`, `output/verification/gold_shop_p3/1x_gamble_three_buttons.png` |
| B2 | 실제 클릭(`maker_mouse_input`) | 미확인(입력 경로 미시험) | 안전 버튼 중심 (983, 419)에 click·down/up 두 번 → `gamble click` 로그 0. Maker 입력 도구가 엔진 버튼을 누르지 못함(1단계와 같음). **대신 버튼 엔티티에 `ButtonClickEvent`를 보내 클라 클릭 처리 → 서버 RPC 경로는 확인**: 아래 B3·B4·B5 |
| B3 | 안전 100% → `gain=20 meso=60`, `meso_get` | 통과 | 클라 `gamble click kind=1` → 서버 `gamble kind=1 bet=20 p=100 win=true gain=20 meso=60`(호출 경로 `RequestGamble`) → 클라 `gamble fx result=1 sfx=meso_get` |
| B4 | 보유 200·대박 100% → 건 메소 25, `gain=100`, `gold_jackpot` | 통과 | `mystery buttons gamble bet=25` → `gamble kind=2 bet=25 p=100 win=true gain=100 meso=300` → `sfx=gold_jackpot` |
| B5 | 보유 1 → 건 메소 0, 안전·대박 Disabled, 지나친다 동작 | 통과 | `bet=0 can=false`, 클라 `accept=false bet2=false skip=true`, 글자 흐림 `output/verification/gold_shop_p3/1x_gamble_bet0_luck_disabled.png`. 지나친다 클릭 → 서버 `RequestMystery` → `route walk-off`, 메소 1 그대로 |
| B6 | 행운아 → "80% 두 배"·"40% 다섯 배" | 통과(4단계) | 확률 기본값(70·30·행운 10) 상태에서 `MysteryLuck 1` → 서버 `GambleChance(1)=80`·`(2)=40`, 클라 효과 칸 "80% 두 배 / 40% 다섯 배 / 20 메소 걸기", `output/verification/gold_shop_p3/2x_gamble_safe_margin.png` |
| B7 | 결과 뒤 갈림길(ROUTE)로 | 통과 | 안전·대박·지나친다 세 번 모두 `route walk-off next=normal`(`OfferRoute` → 걸어 나감 → 다음 스테이지) |
| B8 | 다른 사건은 원래 2버튼, 효과 칸 간격 줄인 뒤 겹침 없음 | 통과 | 보물 상자·떠돌이 상인·소원의 우물 `output/verification/gold_shop_p3/1x_mystery_chest_two_buttons.png`·`1x_mystery_merchant.png`·`1x_mystery_well.png`(효과 2줄이 위에 모이고 버튼과 떨어짐) |
| B9 | 세 버튼 9-slice·글자 한 줄 | 통과 | 확대: 148 폭에서 테두리·모서리 깨짐 없음, "안전"·"대박"·"지나친다" 한 줄 |
| B10 | 창 안쪽 안전 여백(좌우 16) | 통과(4단계 수정 뒤) | 처음엔 실패(지나친다 오른쪽 여백 약 6px). 4단계에서 흰 안쪽 기준으로 다시 배치: 도박꾼 지나친다 오른쪽 여백 실측 약 23px, 보물 상자 지나친다 약 18px, 그림 무대 왼쪽 16px. `2x_gamble_safe_margin.png`·`2x_chest_safe_margin.png`·`2x_well_safe_margin.png` |
| B11 | 시스템 버튼 영역(x≥740, y≥410) | 통과 | 버튼 오른쪽 끝 x 410, 창 가운데 → 해당 없음 |
| E1 | 저금통 칸 툴팁을 띄운 채 서버 다른 카드 구매로 깨기 → 툴팁 닫힘 | 통과 | `ShowTip(2)` → 서버 `ShopBuy(1)` → `piggy break stored=3 mul=1 gain=3 by=buy` → 클라 `shop tip refresh slot=2 hide`, `IsShowing=false`. 전 `output/verification/gold_shop_p3/1x_piggy_tip_before_break.png` → 후 `output/verification/gold_shop_p3/1x_piggy_tip_closed_after_server_break.png` |
| E2 | 툴팁을 띄운 채 서버 리롤 → 새 카드 내용 | 통과 | `ShowTip(3)` → 서버 리롤 → `shop tip refresh slot=3 after swap` → `SwapIn`에서 다시 `Tooltip show`(크기 440×222 → 440×160, 내용 바뀜), `IsShowing=true` |
| A9 | 각인 화면(특수 → 재화): 새 이름·설명·그림, 루트 보너스, 글자 넘침 없음 | 통과(메모) | `output/verification/gold_shop_p3/1x_engrave_wealth_route.png`(저금 습관 3/3, 황금돼지 그림 2칸, 루트 보너스 "5점: 판 시작 메소 +2 / 10점: 스테이지 클리어 금색 메소 +10% / 13점: 스테이지 클리어 메소 +1"), 가장 긴 설명 `output/verification/gold_shop_p3/1x_engrave_wealth_long_desc.png`("스테이지 클리어 진열 황금 확률 +3%p" 한 줄). 메모: '눈썰미'·'도매가'는 옛 모루 그림 그대로(구현 기록의 알려진 한계) |
| A9b | 저장된 각인 레벨이 있는 계정에서 화면이 깨지지 않음 | 통과 | 저장값 읽기: `talent loaded data=Affliction12:3,Affliction21:3 total=48`. 재화 칸 레벨은 **서버 메모리에만** 넣어(`_T.lv` + `SyncTalent`, `TalentDirty=false` 유지) 화면을 그렸고, 끝나고 원래 값으로 되돌림. 저장 호출 없음(`talent saved`·`final save` 로그 0) |
| A10 | `TalentRunData` 로그에 새 키 | 통과 | `talent run data … InterestMax=3,PiggyBigUp=2,PiggyGrowUp=2,ShopXpUp=2,StageMeso=3,StartMeso=2`(메모리 값, 루트 5점 `StartMeso 2`·10점 `GoldMesoPct 10` 포함) |
| A1~A8 | 각인 효과 값 주입(시작·클리어 메소, 이자 상한, 저금통, 눈썰미, 도매가) | 통과(4단계) | `_T.debugBonus` 주입(저장 호출 없음): A1 `StartMeso 6` → `shop begin run meso=11` / 기준 `base=5 interest=4 cap=10` / A2·A3 `StageMeso 3`·`InterestMax 3`·보유 150 → `base=8 interest=13 cap=13` / A4 `PiggyGrowUp 3` → `piggy grow stored=6 +6` → `stored=13 +7` / A5 `PiggyBigUp 97` → `piggy break stored=13 mul=4 gain=52` / A6 `GoldStageUp 99` → 클리어 2번 모두 `gold=1 mask=11111` / A7 `ShopXpUp 3` → `lv=3 xp=4/10` → `lv=4 xp=1/20`(+7) / A8 저금통 카드 설명 "6, 7, 8…씩"·"100% ×4" |
| D | 황금 소비 카드 목표 등급 | 통과(4단계) | 소비 카드만·황금 100%·등급표를 고정(`_T.shopOdds`)해 리롤: 평소 2등급 → 목표 3 → `item|Pill|3$1`(3등급 소비 카드 1장뿐이라 나머지는 `gold item tier fallback want=3 -> stat` 뒤 `stat|..|3$1`), 평소 4등급 → 목표 5 → 모두 `fallback want=5 -> stat`·`stat|..|5$1`. 끝나고 가중치·등급표·Step 2·Max 30 원복 |
| R1 | 1단계 회귀: 황금 진열 | 통과 | 삼연·메소 비 확률 0으로 두고 Step·Max 100 리롤 → `gold mask=11111 kind=1 seq=2` |
| R2 | 잠근 금테 유지 | 통과 | 3번 칸 잠금 후 클리어 → `mask=00100 lock=00100 bit3=true`, 가격 1 `output/verification/gold_shop_p3/1x_regress_locked_gold_kept.png`(자물쇠·금테·1) |
| R3 | 저금통 불어남·깨기 | 통과 | 설치 후 클리어 2번 `stored=3 → 7`(+3, +4), 누르기 `piggy break stored=7 gain=7 by=click`, 다른 카드 구매 `by=buy` |
| R4 | 탐욕 | 통과 | 1등급 구매, 보유 44 → `greed per=1 meso=44 pct=4`, 메소 변화에 따라 `pct=6`·`5` |
| R5 | 이자 +n·점 | 통과 | 클라 `shop interest view meso=40 next=+4 pips=4`, `meso=186 next=+10 pips=10`, 화면 `71 +7`·점 7개 `output/verification/gold_shop_p3/1x_regress_locked_gold_kept.png` |
| R6 | 오토 몰아 리롤 | 통과 | `shop auto buy meso=186 rerolls=11 burst=true gold=true` |
| U | 크기 변화·원형 번짐 없음, 새 설명 문장 없음 | 통과 | 도박 결과는 알림·소리만, 할인은 숫자 색만, 툴팁은 기존 툴팁 |
| L | 빌드 오류 0, 콘솔 error·`LEA-`·exception 0 | 통과 | 빌드 error 0(플레이 전·후), 콘솔 2,095줄 중 Error 0·`LEA-` 0. 경고 6줄은 기존 `LWA-3008 'ATTACK' AlreadyExist` 2줄과 디버그로 전투 중 사건을 연 탓의 `stray monster removed` 4줄 |

**집계**(4단계 갱신): 통과 31 · 실패 0 · 미확인 1(B2 실제 클릭 입력 경로 — Maker 입력 도구 한계, `ButtonClickEvent` 경로는 통과)

### 실패 B10 — 개발자에게
- 재현: `m.Meso = 40; m:DebugOpenMystery("gamble")` → 스크린샷 → 지나친다 버튼 오른쪽 끝과 흰 안쪽 오른쪽 끝 간격 약 6px(16 필요). 보물 상자 등 2버튼 사건도 같은 오른쪽 끝(410), 효과 칸(폭 460)도 같은 끝.
- 원인: `.builder-work/mystery/gamble2.cjs` 안전 검사가 창 외곽(880) 기준. 밝은 안쪽 반폭은 약 415(스크린샷 측정) → 버튼·효과 칸 오른쪽 끝을 399 이하로(예: 세 버튼 폭 148 → 142, x 21·171·321 또는 창 폭을 넓힘). 왼쪽 그림 무대도 밝은 안쪽 왼쪽 끝과 약 5px.
- 기존 배치 전체에 걸친 문제라 테스트 중 수정하지 않음(작은 수정이 아님 — 효과 칸·무대·두 배치 모두 바뀜).

### 테스트 중 수정
없음.

### 남은 메모
- 도박꾼 결과 뒤 상태는 곧바로 `ROUTE` → 걸어 나가 다음 스테이지(`FIGHT`)라, 늦게 읽으면 `FIGHT`로 보인다(정상).
- `maker_execute_script`로 보낸 서버 스크립트가 이번 판에서 10~20초 늦게 실행·기록되는 경우가 있었다(전투·로그 양 때문으로 보임). 기능 결과에는 영향 없음.

---

## 4단계 마무리
(개발·테스트 겸임 에이전트, 2026-12-10 02:20~02:30, Maker 플레이 1회. stop → refresh → 10초 → 빌드 오류 0 → 플레이 → 탑 → `PickBless(1)` → `DebugStartFloor(1)`(저장·지급 없음). 끝나고 Maker stop. 커밋 안 함.)

### 도박꾼 창 여백 수정 (B10)
- 원인: 창 그림(`window_titled.png`, 880×480 9-slice)의 테두리가 좌우 24·위(머리띠) 64·아래 36px라 흰 안쪽은 x ±416, y −204~176. 이전 안전 검사는 창 바깥(±440) 기준이었다.
- `.builder-work/mystery/gamble2.cjs --write`(멱등, 두 번 돌려 같은 결과): 안전 검사를 **흰 안쪽 기준**(x −400~400, y −175~160)으로 바꾸고, 창 아래 모든 깊이의 보이는 엔티티(제목 줄 제외) 24개를 절대 좌표로 검사 + 2버튼·3버튼 배치(겹침·그림 무대·효과 칸과 12px) + 버튼 글자 한 줄(글자 수 × 29 × 0.95 ≤ 폭) 검사.
- 고친 값

| 대상 | 전 | 후 |
|---|---|---|
| 그림 무대 `Win/Scene` | (−240, 6) 340×330 → x −410~−70 | (−238, 0) 324×318 → x −400~−76, y −159~159 |
| 본문 `Win/Body` | (180, 20) 460×300 → 오른쪽 410 | (172, 20) 456×280 → x −56~400 |
| 한 줄 설명 `Body/Text` | y 112, 폭 460 | y 110(위 끝 160), 폭 456 |
| 효과 칸 `C1~C3` / 글자 | 폭 460 / 410 | 폭 456 / 406 |
| 2버튼 받는다·지나친다 | x 60·300, 폭 220(오른쪽 410) | x 56·288, 폭 220(오른쪽 398) |
| 도박꾼 3버튼(`MysteryUILogic.LayoutButtons`, `Win/Bet2` 기본 자리) | x 24·180·336, 폭 148(오른쪽 410) | x 22·172·322, 폭 142(오른쪽 393, 간격 8) |

- 결과: 실측(1470폭 스크린샷 → 1920 기준) 도박꾼 지나친다 오른쪽 여백 약 23px, 보물 상자 약 18px, 그림 무대 왼쪽 16px. 2버튼 사건(보물 상자·소원의 우물, 떠돌이 상인도 같은 배치)도 맞음. 142·220 폭에서 공용 버튼 9-slice 테두리 깨짐 없음, "안전"·"대박"·"지나친다"·"받는다" 한 줄. 가장 넓은 그림(우물 290)도 무대 안.
- 스크린샷: `output/verification/gold_shop_p3/2x_gamble_safe_margin.png`(도박꾼, 행운아 80%·40%), `output/verification/gold_shop_p3/2x_chest_safe_margin.png`(보물 상자), `output/verification/gold_shop_p3/2x_well_safe_margin.png`(소원의 우물).

### 3단계 미확인 마무리
- A1~A8 각인 값 주입, D 황금 소비 카드 등급 +1, B6 행운아 80%·40% → 모두 통과(테스트 결과 표 갱신). 테스트로 바꾼 값(`_T.debugBonus`, 가중치·등급표·황금 Step/Max)은 스크립트 안에서 되돌렸고 stop으로 원복. 저장 호출 없음.
- 빌드 오류 0, 콘솔 `LEA-`·`error`·`exception` 0건.

## 8. 도박꾼 슬롯머신 개편 (2026-12-28 사용자 확정)

사용자 확정: "버튼 두개로 하고, 동전 넣기, 닫기 이렇게 해. 그래서 결과화면을 확률에따라 적용되게해줘. 슬롯머신이 3칸이 게속 돌아갔다가 왼쪽부터 하나씩 멈춘는거임 빠르게". 시안 `output/preview/gamble_slot_draft/slot_draft.png`(배치 참고), 고른 리소스 `output/preview/gamble_slot_draft/picked.png`.

### 규칙
- 거는 메소는 그대로(보유 절반 내림, 상점 판 상한 `GambleBetCap` 25). 0이면 [동전 넣기] 비활성(입력 차단).
- 버튼 2개: **[동전 넣기]**(공용 초록 280×80, 글자 + 메소 아이콘 + 건 수) / **[닫기]**(공용 회색 200×80 = 그냥 지나침, 옛 "지나친다"와 같은 `RequestMystery(false)`).
- 한 번만 돌린다. 결과는 서버가 확률로 정하고 릴은 그 결과에 맞춰 멈춘다.

| 결과 | 릴 | 확률 | 돌려받는 배수 | `GambleResult` | 옛 결과와 대응 |
|---|---|---|---|---|---|
| 잭팟 | 7·7·7 | 5% | ×5 | 3 | 옛 대박 성공(배너·`gold_jackpot`) |
| 대박 | 별·별·별 | 12% | ×3 | 2 | 옛 대박 성공(배너 "대박 +n") |
| 성공 | 메소·메소·메소 | 33% | ×2 | 1 | 옛 안전 성공(`meso_get`) |
| 본전 | 앞 두 칸 같고 마지막만 다름 | 15% | ×1 | 4 | 새 결과(메소 변화 없음) |
| 꽝 | 셋 다 다름(꽝 그림 포함) | 35% | 0 | 0 | 옛 실패(`fail`) |

- 기대 회수 = 0.05×5 + 0.12×3 + 0.33×2 + 0.15×1 = 약 1.42배(옛 안전 1.4 · 대박 1.5와 비슷).
- 옛 각인 '행운아'(`MysteryLuck` > 0, 지금은 출처 없음): 꽝 확률을 `GambleLuckPct`(10)%p 줄여 성공(메소 셋)에 더한다.
- 그 밖에 도박꾼 결과에 걸린 것은 머리 위 글자(`SetEnhanceMsg`)·탐욕 갱신(`ShopGreedUpdate`)·메소 변화 신호(`MesoProcSeq`)·판 메소 합(`RunMeso`, 얻은 만큼)·배너뿐이었다(퀘스트·통계·깨달음 연동 없음 — 코드 전수 확인). 모두 새 결과에 그대로 이어 붙였다.
- 오토: 그대로 지나친다(`AutoDelay` 뒤 `DoMystery(false)`). 릴이 도는 중에는 받기·지나치기 요청을 받지 않는다(`_T.gambleSpin`).

### 시간 흐름
| 때(초) | 일 |
|---|---|
| 0 | [동전 넣기] → 서버 `DoGamble`이 결과를 정하고 `GambleResult`·`GambleGain`(증감, 꽝이면 음수)·`GambleSeq`+1. 화면은 두 버튼을 잠그고 릴 3칸을 돌린다(그림이 위→아래로 지나가며 0.07초마다 바뀜, 전구 틀 두 장 번갈아) |
| 0.5 · 0.8 · 1.1 | 릴이 왼쪽부터 하나씩 멈춤(`MysteryUILogic.ReelStops`, 위에서 22px 내려앉음 0.09초, 크기 변화 없음, 칸마다 `lock` 소리) |
| 1.1 | 결과 줄 `+N`/`-N`/`±0`(메소 아이콘 + 숫자, 아래에서 올라오며 등장) + 결과 소리, 3개 일치면 전구 틀 반짝임, 대박·잭팟 배너 |
| 1.2 (`GambleSpinSec`) | 서버가 메소 적용 + 머리 위 글자 |
| 2.2 (+`GambleShowSec` 1.0) | 서버가 사건 끝 처리(`AfterEvent`) → 창이 위로 사라짐(`PopupClose`) |

### 구현 기록
| 파일 | 한 일 |
|---|---|
| `RootDesk/MyDesk/Tower/TowerRunManager.mlua` | `GambleTable()`(확률·배수 표 + 행운), `DoGamble`(결과 굴림 → 신호 → 타이머로 메소 적용·사건 끝, `_T.gambleTok` 으로 낡은 타이머 무시), `DebugGambleForce(kind)`, 동기화 값 `GambleSlotInfo`(화면 보상표용 "확률들;배수들"), `OpenMystery` gamble 글은 제목만, `DoMystery` 는 도는 중 무시. `GambleChance`·`GambleMulWord`·속성 `GambleSafeChance`·`GambleBigChance`·`GambleBigMul` 삭제 |
| `RootDesk/MyDesk/Tower/MysteryUILogic.mlua` | 도박꾼이면 `Slot` 창을 연다(`Show`). `BindSlot`·`SlotReset`·`SlotStart`·`SlotUpdate`·`SlotFinal`·`SlotResult`·`SlotPayTip`. 옛 3버튼 배치(`SetRect`, `LayoutButtons(gamble)`) 삭제 — `Win/Bet2` 는 화면 파일에 남아 있지만 늘 꺼 둔다 |
| `ui/MysteryUI` | 새 묶음 `Slot`(창 판 760×540·제목·`Reels/R1~R3`(마스크 140×140 + `Icon`)·`Frame`(전구 틀 676×304)·`Pay`(보상표 줄, 누르면 툴팁)·`Result`·`Insert`·`Leave`). 빌드 `.builder-work/gamble_slot/build.cjs --write`(멱등, 안전 여백·버튼 글자·릴 칸 검사) |
| `RootDesk/MyDesk/Data/RunConfig.csv` | 새 키 `GambleSlotChances`·`GambleSlotMuls`·`GambleSpinSec`·`GambleShowSec`, 삭제 `GambleSafeChance`·`GambleBigChance`·`GambleBigMul`, `GambleLuckPct` 설명 고침 |
| 그림 | `output/ui/gamble_slot/manifest.json` — 전구 틀 4장(원본 `UIWindowEvent.img/luckyPapyrus/result/effect/0` 9~12번, 원점 맞춘 공통 캔버스 2배), 릴 그림 7(`BasicEff.img/NoCri1/7` 3배)·꽝(`UIWindow8.img/HiddenCatch_MainBoard/ani/0/Incorrect/3` 2배), 메소·별은 이미 올린 금색 메소·스테이지 별. 창 판(차콜 + 금색 테두리)은 직접 그린 그림. SSD `수정한리소스/` 저장·README 기록 |

### 디버그 방법 (Maker 플레이 중, 서버)
```lua
local m = _EntityService:GetEntityByPath("/maps/OrbisTower"):GetComponent("script.TowerRunManager")  -- 서버(server_main)에서, 판에 들어간 뒤
m.Meso = 40                     -- 건 메소 = 20
m:DebugGambleForce("jackpot")   -- "jackpot" | "big" | "win" | "even" | "lose" (한 번 쓰면 풀림)
m:DebugStageEvent("gamble")     -- 정비 중이면 바로, 전투 중이면 이번 스테이지 클리어 뒤에 도박꾼이 뜬다
-- 창이 뜬 뒤 [동전 넣기]를 누르거나 서버에서 m:DoGamble(1)
```
볼 로그: 서버 `[VRF] gamble slot open bet=…` → `[VRF] gamble slot roll result=jackpot code=3 bet=… gain=…` → `[VRF] gamble slot apply …` → `[VRF] gamble slot end …`. 화면 `[VRF] mystery show box=Slot` → `[VRF] gamble slot reset` → `[VRF] gamble slot click insert` → `[VRF] gamble slot spin start` → `[VRF] gamble slot stop reel=1 t=0.5x` (2·3) → `[VRF] gamble slot final res=3 reels=seven,seven,seven` → `[VRF] gamble slot result res=3 gain=… sfx=gold_jackpot`.

### 완료 조건
- [ ] 도박꾼이 뜨면 슬롯 창(제목·릴 3칸·보상표 줄·버튼 2개)이 아래에서 올라오며 열린다. 다른 사건은 원래 창 그대로.
- [ ] 메소 0에서 [동전 넣기] 비활성, [닫기]만 눌린다.
- [ ] `DebugGambleForce` 5종마다 릴 그림·`+N`/`-N`·메소 증감이 표와 같다. 꽝은 3개가 같아 보이지 않는다.
- [ ] 릴이 왼쪽부터 0.5·0.8·1.1초쯤에 멈추고 약 2.2초 뒤 창이 닫히며 다음 흐름으로 넘어간다.
- [ ] 릴이 도는 중 버튼 두 개가 눌리지 않는다. 오토 판에서는 도박꾼을 지나친다.

### 알려진 한계
- Maker 실행 확인은 메인 세션이 한다(이 작업은 mLua 진단 0 오류·빌더 검사·CSV 검사까지).
- 슬롯 전용 소리(릴 도는 소리)는 올려 둔 것이 없어 기존 UI 소리로 대신했다(`reroll`·`lock`).
- 창 판(차콜 + 금색 테두리)은 원본이 아닌 직접 그린 그림이다.


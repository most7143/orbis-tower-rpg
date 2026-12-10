> 최신 기준: 2026-12-10 · 상태: **구현 기록(이력)** — 현재 기준은 [../Run-Shop-Redesign.md](../Run-Shop-Redesign.md) 2-1절 "판 안 경제"(본문 수치는 계획 당시 값일 수 있음) · 진행: 1차 범위 구현·테스트 통과(테스트 중 계정 화면 글자 1건 수정, "테스트 결과") · 2차(슬롯 단계 보상 17줄·카드 글자 줄바꿈·리롤 비활성 색·펫 표 순서) 구현, 문서 끝 "2차 구현 기록" · 작성: 기획자 에이전트 · 앞 문서: [3단계](20261210-Save-Spend-Jackpot-P3.md) 7절 "나중으로 미룬 것"(돌파 길·계정 레벨 메소)
> 최종값과 다른 점: 무료 리롤 당첨은 "무료 리롤!" 알림 대신 리롤 가격 칸 0.5초 초록 0, 돌파 상점 리롤 가격은 `×남은 횟수`(동전 아이콘 숨김), 깨달음은 배너 "돌파 2개"(`BreakBothFx`). 슬롯 단계 보상은 5-H 초안이 아니라 "2차 구현 기록" 표가 최종.

# 죽은 영구 성장 효과 정리 — 하단 상점 판 기준

사용자 목표 축 ③ "판 밖에서 꾸준한 성장"이 실제로 체감되려면, 판 밖에서 올린 수치가 **지금 기본 판(하단 상점 판)에서 0이 되면 안 된다.** 옛 판 구조(처치 메소·레벨업 돌파 카드·마법의 서·정비소·판 안 장비 강화)를 전제로 한 효과 키를 코드로 전수 조사하고, 표 행 교체 + 짧은 코드로 되살린다.
자동 진행 기간이라 모든 결정은 권장안으로 내렸고 근거를 각 절에 적었다.

---

## 0. 조사 방법과 판정 기준

- 판정 대상 콘텐츠: 각인(`TalentTable`·`TalentRouteTable`), 계정 레벨 보상(`Account/AccountRules.mlua`), 은총(해금 표의 '축복' = `GraceOptionTable`), 유물(`RelicTable`), 펫(`PetTable`), 장신구(`AccessoryTable`·`AccessorySubTable`), 슬롯 단계 보상(`SlotMilestoneTable`), 판 안 축복(`BlessTable`), 층의 기운(`FloorRuleTable`), 캐릭터 레벨 효과·잠재능력(참고).
- 효과가 판에 들어오는 길(코드 확인):
  - `TowerRunManager.Bonus(키)`(2593줄) = 직업 스킬 + 계정(`_T.accountBonus`) + 각인(`_T.talent`) + 은총(`_T.grace`) + 유물(`_T.relic`) + 슬롯 단계(`_T.slotBonus`) + 거래 + 저주 + 여신(MesoPct만) + 펫(Evade·MesoGainPct만) + `RuleVal`(층의 기운 + 판 안 축복) + 디버그.
  - 펫은 `PetEffect(키)`(3221줄)를 **키 이름으로 직접** 읽는 곳에서만 반영. 장신구·잠재·펫 일부 전투 키는 `AccessoryBonus`(8011줄).
  - 슬롯 단계의 `SlotEnhRate/SlotCostDown/SlotStartEnh/SlotDoubleEnh`는 `Bonus`가 아니라 `_T.slotInfo`로 따로 감(`PlayerGear.MileData` 2309줄).
- 판정 기호
  - **✕ 죽음**: 상점 판에서 읽는 코드가 없거나, 읽어도 결과가 0·화면에 안 보임.
  - **△ 사실상 0**: 아주 드문 갈래(정예 뒤 갈림길에서 특정 포탈을 고를 때)에서만 동작하거나, 대상 재화가 넘쳐 의미가 없음.
  - **○ 살아 있음**.
- 상점 판의 사실(코드 재확인)
  - 처치 메소 0: `GiveKillReward` 6377줄 `if self:ShopOn() then meso = 0 end`. 미스터리 메소 사건도 0(7530줄).
  - 레벨업 돌파 카드 없음: 스테이지 클리어의 `ExtraPick` 판정은 `ShopOn()`이 아닐 때만(9457~9463줄). `DoLevelUp`(6320줄)은 "4단계부터 호출 없음".
  - 돌파 = 돌파 상점: 같은 스킬 카드 `ShopBreakEvery`(3)장째에 `ShopOpenBreak`(11475줄)가 **1·2칸에 2장 고정**(`k <= 2`). 돌파 상점 중 리롤·레벨업·잠금 막힘(`ShopReroll` 11343줄, 클라 `RunShopUILogic` 716줄).
  - **정예 뒤 갈림길은 상점 판에도 남아 있다**: 정예(5·10·15·20·25) 클리어 → 상점 휴식(`SHOPREST`) → `OfferRoute`(8460줄)가 마법의 서·거래·물음표 포탈 3개. 그래서 마법의 서·거래 관련 효과는 "죽음"이 아니라 "△"로 본다(3단계 문서의 "상점 판엔 마법의 서 흐름이 없다"는 표현은 **사실과 다름** — 9절).
  - 스킬석은 스테이지 클리어마다 +1(9441줄) → 한 판 약 30개. 마법의 서 리롤 비용은 1·2·3…이고 휴식마다 초기화 → 스킬석이 부족할 일이 없다.
  - 카드 팝업(`Tarot/TarotLogic.mlua`)은 카드 **3장까지만** 그린다(148·261줄 `for i = 1, 3`). 4번째 카드를 만드는 효과(`Book3`, 펫 `BreakChoice`)는 화면에 안 보인다.
  - 판 안 장비 강화 화면(`MainPanelLogic` 장비 줄 → `RequestEnhance`)은 왼쪽 탭이 `SideTabsDisabled = true`(52줄 기본값)라 열리지 않는다 → 강화 확률·비용 효과 전부 무의미. 정비소(`OpenWorkshop`, 8139줄)는 `BeginPartyWalk(..., "shop")` 호출이 없어 도달 불가.
  - 장비 부위는 `Weapon·Cap·Coat·Glove·Cape` 5개(`PlayerGear` 131줄이 `Shoes` 제외).

---

## 1. 전수 조사 표

### 1-1. 각인 (TalentTable — 공격·방어 루트 18+18칸은 전투 키라 모두 ○, 재화 루트 9칸은 3단계에서 정리되어 모두 ○)

| 항목(Id·이름) | 효과 키 × PerLv(최대) | 상점 판 | 근거 코드 |
|---|---|---|---|
| Break11 재추첨 | `Reroll` 1 (3) | △ | `BeginRun` 4557줄 `Rerolls`. 쓰는 곳은 `RequestReroll`(3117줄): `CHOICE`/`BREAK` 상태의 카드 팝업에서만 → 상점 판에서는 거래 '돌파 선택'(DealTable `SkillPick`)·물음표 '제단' 뒤 카드 창에서만 |
| Break12 비전서 수집가 | `ExtraPick` 4 (3) | ✕ | 9463줄(상점 판 아닐 때만)·6327줄(`DoLevelUp`, 호출 없음) |
| Break21 학자 | `BookRefund` 10 (3) | △ | 마법의 서 리롤 8877줄. 스킬석 넘침 |
| Break22 준비된 원석 | `StartStone` 1 (3) | △ | 4575줄. 스킬석 넘침 |
| Break31 선행 학습 | `StartLevel` 1 (3) | ○ (설명 틀림) | `ShopBeginRun` 10703줄: 시작 메소 + `StartLevel`×2. 표 설명은 아직 "판 시작 시 돌파 선택 +{v}회" |
| Break32 넓은 시야 | `Book3` 10 (3) | ✕ | 8849줄 4번째 카드 → 카드 팝업이 3장까지만 그림 |
| Break41 다시 보기 | `Reroll` 1 (3) | △ | Break11과 같음 |
| Break42 영감 | `ExtraPick` 5 (3) | ✕ | Break12와 같음 |
| Break5 깨달음 | `BookNoStep` 1 (1) | △ | 8881줄. 스킬석 넘침 |
| Explore11 할인 | `ShopDiscount` 4 (3) | ✕ | 읽는 곳은 `RollAccessory`(7989줄, 정비소 장신구 뽑기) 뿐 → 도달 불가 |
| Explore12 호기심 | `MysteryUp` 5 (3) | ✕ | **어디서도 읽지 않음**(코드 검색 0건). 옛 판에서도 죽어 있었음 |
| Explore21 감정안 | `ShopEpic` 5 (3) | ✕ | `RollAccessory` 7961줄(정비소) 뿐 |
| Explore22 보물 사냥 | `MysteryGain` 20 (3) | ○ | 5165줄(보물 방 상점 판 갈래)·7741줄 |
| Explore31 축복 / Explore42 총애 | `GoddessUp` 5 / 7 (3) | ○(조건부) | 9901줄 거래 효과. 정예 뒤 거래 포탈을 고를 때 |
| Explore32 단골 | `ShopDiscount` 5 (3) | ✕ | Explore11과 같음 |
| Explore41 모험심 | `MysteryUp` 5 (3) | ✕ | Explore12와 같음 |
| Explore5 행운아 | `MysteryLuck` 1 (1) | ○ | 7633·7730줄(도박꾼) |

루트 보너스(TalentRouteTable)

| 루트 | 5점 | 10점 | 13점 |
|---|---|---|---|
| 돌파 | `Reroll` 1 △ | `ExtraPick` 5 ✕ | `StartStone` 1 △ |
| 탐험 | `ShopDiscount` 5 ✕ | `MysteryUp` 5 ✕ | `GoddessUp` 10 ○ |
| 그 밖(파괴·상태이상·가속·강인·회복·반격·재화) | ○ | ○ | ○ |

### 1-2. 계정 레벨 보상 (`Account/AccountRules.mlua`, 100레벨 중 메타 키만. 나머지는 공격·체력·방어·전투 키 ○)

| 레벨 | 효과 키 · 값 | 상점 판 | 근거 |
|---|---|---|---|
| 15 | `MesoPct` 10 | ✕ | `MesoPct`는 처치 메소(6369줄)·미스터리 메소(7532줄)만 → 둘 다 상점 판 0 |
| 50 (두 번째 줄) | `MesoPct` 10 | ✕ | 같음 (첫 줄 `SkillDmg` 16은 ○) |
| 65 | `EnhRate` 2 | ✕ | `RecalcStats` 4299줄 `EnhanceBonus` → 판 안 장비 강화(9124줄) 화면이 열리지 않음 |
| 75 | `ExtraPick` 4 | ✕ | 1-1 Break12와 같음 |
| 95 | `MesoPct` 20 | ✕ | 15레벨과 같음 |

### 1-3. 은총 (해금 '축복' 15층, `GraceOptionTable` 23종 · 5칸)

| 옵션 Id(이름) | 효과 키 | 상점 판 | 근거 |
|---|---|---|---|
| Meso(메소 획득) | `MesoPct` | ✕ | 1-2와 같음 |
| Exp(경험치 획득) | `ExpPct` | ✕ (모든 판) | `Bonus("ExpPct")`를 읽는 곳 없음(경험치 자체가 없음) |
| Enhance(장비 강화 확률) | `EnhRate` | ✕ | 1-2 65레벨과 같음 |
| Stone(추가 스킬 카드 확률) | `ExtraPick` | ✕ | 1-1 Break12와 같음 |
| 나머지 19종 | 전투 키 | ○ | — |

→ 은총을 굴릴 때 23종 중 4종(약 17%)이 꽝.

### 1-4. 유물 (`RelicTable` 24종, 값 = Base × (1 + 0.25 × (Lv−1)), Lv9 = 3배)

| Id·이름 | 효과 키 · Base | 상점 판 | 근거 |
|---|---|---|---|
| RL20 응원수건1 | `StartStone` 1 | △ | 스킬석 넘침 |
| RL21 우선 | `StoneDrop` 1 | △ | `DropSkillStone` 8762줄. 스킬석 넘침 |
| RL22 웃는 얼굴가면 | `Book3` 15 | ✕ | 4번째 카드 안 그려짐 |
| RL23 도깨비 망토 | `MesoPct` 10 | ✕ | 처치 메소 0 |
| RL24 방패연 망토 | `ShopEpic` 5 | ✕ | 정비소 뽑기 뿐 |
| RL01~RL19 | 전투·쿨타임·마나·클리어 회복 | ○ | `RelicCd`·`RelicMana`는 전투 컴포넌트, `ClearHeal` 9444줄 |

### 1-5. 펫 (`PetTable` 23종, 효과는 `PetEffect(키)`로만)

| Id·이름 | 효과 키 | 상점 판 | 근거 |
|---|---|---|---|
| P16 초용 | `StartBreak` | ○ | `ShopBeginRun` 10703줄(시작 메소 ×2) |
| P17 마족 메투스 | `StoneGainPct` | △ | `PetStoneExtra` 3250줄. 스킬석 넘침 |
| P19 은하 | `ShopDiscount` | ✕ | `RollAccessory` 7989줄(정비소) 뿐 |
| P20 눈냥냥 | `MesoGainPct` | ✕ | `Bonus("MesoPct")`에 더해짐(2618줄) → 처치 메소 0 |
| P21 쁘띠 초롱 | `BreakChoice` | ✕ | `RollPartyBreaks` 2869줄 4번째 카드(안 그려짐), 돌파 상점은 2장 고정 |
| 나머지 18종 | 전투·회복·부활 | ○ | `PetActorBonus`·`ClearHealPct`·`ReviveHpPct` 등 |

### 1-6. 슬롯 단계 보상 (`SlotMilestoneTable`, 부위 5개 × 단계 5·10·15·20·25·30)

| 단계(부위) | 효과 키 | 상점 판 | 근거 |
|---|---|---|---|
| 5 (5부위) | `SlotEnhRate` 5 | ✕ ×5 | 판 안 장비 강화 확률 → 화면 안 열림 |
| 10 (5부위) | `SlotCostDown` 10 | ✕ ×5 | `CalcEquipCost` 3992줄 → 같은 이유 |
| 25 (5부위) | `SlotDoubleEnh` 10 | ✕ ×5 | 9129줄 → 같은 이유 |
| 20 (5부위) | `SlotStartEnh` 2 | ○ | 4502줄 판 시작 `EquipEnh` → 장비 능력치 ×(1 + 0.1×강) (3950줄) |
| Cap 30 | `FloorHeal` 20 | ✕ (모든 판) | 읽는 곳 없음 |
| Cape 15 | `MesoPct` 10 | ✕ | 처치 메소 0 |
| 15·30 나머지 8줄 | 전투 키 | ○ | `slotBonus` → `Bonus` |
| Shoes 6줄 | — | 표 찌꺼기 | 부위 목록에서 빠짐(효과 없음, 무해) |

### 1-7. 문제 없음

| 콘텐츠 | 결과 | 근거 |
|---|---|---|
| 장신구 28종 + 부가 옵션 10종 | 전부 ○ (전투 키, `MesoPct` 줄은 12-06에 이미 삭제) | `AccessoryBonus` 8011줄 |
| 판 안 축복(BlessTable) 12종 | 전부 ○ (`InterestMax`·`StageMeso`는 3단계에서 `Bonus` 경로, `RerollCut`은 5055줄, `GearDrop`·`StageHeal`은 `RuleVal`) | — |
| 층의 기운(FloorRuleTable) 8종 | 전부 ○ | `RuleVal` 4624줄 |
| 캐릭터 레벨 효과·잠재능력(GearPotTable) | 전부 전투 키 ○ | — |

### 1-8. 참고: 판 안 일회성 요소 (영구 성장 아님, 이번 범위 밖)

| 항목 | 상태 | 메모 |
|---|---|---|
| 거래 `A_Meso` 천사의 선물(`MesoPct` 10) | ✕ | 아래 권장안 A(메소 획득 → 클리어 메소)로 같이 살아남 |
| 거래 `D_Meso` 악마의 재물(`MesoGain`) | ✕ | 7428줄 `not ShopOn()` → 상점 판은 대가(체력 40%)만 냄. 따로 정리 필요(9절) |
| 돌파 `WarriorWeaponMastery_8` 장비 손질(`EnhRate` 5) | ✕ | 판 안 강화 화면 없음. 돌파 표 정리 때 |

### 1-9. 개수

| 콘텐츠 | ✕ 죽음 | △ 사실상 0 |
|---|:-:|:-:|
| 각인 칸 | 8 | 5 |
| 각인 루트 보너스 | 3 | 2 |
| 계정 레벨 보상 | 5 | 0 |
| 은총 옵션 | 4 | 0 |
| 유물 | 3 | 2 |
| 펫 | 3 | 1 |
| 슬롯 단계 보상 | 17 | 0 |
| **합계** | **43** | **10** |

---

## 2. 목표와 설계 렌즈 4줄 답

목표: 판 밖에서 올린 모든 수치가 **매 판 하단 상점 경제·돌파 상점에서 눈에 보이게** 한다. 새 화면 0, 새 재화 0, 저장 형식 변경 0.

| 렌즈 | 답 |
|---|---|
| 도파민 | 돌파 길 핵심 '깨달음' → **돌파 상점에서 하나를 고르면 15% 확률로 남은 하나도 얻는다**(대박 소리). '무료 리롤!'·'돌파 선택지 3장'이 판마다 몇 번씩 터진다. |
| 전략적 선택 | 같은 단 두 칸이 "돌파 상점 다시 굴리기(원하는 돌파 고르기)" vs "돌파 상점 선택지 +1(운)", "돌파할 때 메소" vs "황금 삼연 확률"로 갈린다. 탐험 길은 "무료 리롤" vs "돌발 미션". |
| 꾸준한 성장 | 죽어 있던 43개 효과(계정 메소 3줄·펫 3마리·유물 3개·은총 4종 포함)가 판 안 경제로 이어진다. 계정·유물·펫 레벨이 오를수록 매 판 클리어 메소·무료 리롤·돌파 선택지가 실제로 늘어난다. 판 밖 재화 수식(금색 메소·다이아)은 손대지 않음. |
| 깊지만 단순 | 규칙 한 줄씩: "메소 획득 % = 스테이지 클리어 메소 %" / "상점 할인 = 무료 리롤 확률" / "높은 등급 확률 = 하단 상점 진열 등급" / "돌파 길 = 돌파 상점 강화". 대부분 **같은 효과 키를 상점 판 코드에서 다시 읽는 것**이라 표 글자만 바뀐다. |

---

## 3. 사례 근거 (짧게. 상세는 1~3단계 문서)

| 게임 | 규칙 한 줄 | 옮긴 것 |
|---|---|---|
| Slay the Spire '물음표 카드' 유물 | 카드 보상 선택지 +1장 | 돌파 상점 선택지 +1 (`ExtraPick`·펫 `BreakChoice`) ([StS 위키](https://slaythespire.wiki.gg/wiki/Question_Card)) |
| Balatro '리롤 잉여' 바우처 | 상점 리롤 비용 −$2 | 상점 할인 → 무료 리롤 확률 (`ShopDiscount`) ([Balatro 위키](https://balatrowiki.org/w/Vouchers)) |
| TFT 증강 | 판 안 골드·상점 확률을 바꾸는 영구형 효과 | 메소 획득 % → 클리어 메소, 높은 등급 확률 → 진열 등급 ([LoL 위키 TFT:Gold](https://wiki.leagueoflegends.com/en-us/TFT:Gold)) |
| 하스스톤 전장 '발견' | 3장 중 1장, 가끔 둘 다 얻는 효과 | 깨달음: 돌파 2종 모두 얻기 확률 ([하스스톤 위키](https://hearthstone.wiki.gg/wiki/Discover)) |

정리 작업이라 추가 웹 조사는 하지 않았다.

---

## 4. 후보 비교 → 권장안

| 쟁점 | 후보 | 판정 |
|---|---|---|
| 메소 획득 %(`MesoPct`) 7곳 (계정 3·펫·유물·은총·슬롯 망토 + 거래) | ① 출처마다 표 행을 `StageMeso`·`StartMeso`로 교체(7곳 따로) ② **상점 판 클리어 메소에 `Bonus("MesoPct")`%를 더하는 한 줄**(+ 값 절반으로 조정) | **②** — 코드 1곳으로 7곳이 같이 살아나고, "메소 획득 +10%" 글자가 그대로 참이 된다. 값은 출처별로 절반(아래 표)이라 늦은 계정 최대 약 +85%(5 → 9) |
| 상점 할인(`ShopDiscount`) 각인 2칸+루트·펫 은하 | ① `StageMeso` 등으로 교체 ② **하단 상점 리롤 무료 확률로 다시 읽기**(상한 50%) ③ 카드 가격 할인(가격이 1~5라 %가 안 먹힘) | **②** — 상점 판 가격은 너무 작아 %할인이 0이 됨. 무료 리롤은 리롤마다 "무료!"가 터져 보인다 |
| 높은 등급 확률(`ShopEpic`) 각인 1칸·유물 1개 | ① 교체 ② **하단 상점 등급 굴림에서 1등급 확률 v%p를 위 등급으로** | **②** — 이름 뜻 그대로, `ShopRollTier`에 몇 줄 |
| 물음표 확률(`MysteryUp`) 각인 2칸+루트 | ① 갈림길 물음표 확률(갈림길은 늘 3포탈이라 의미 없음) ② **돌발 미션 등장 확률 +v%p** | **②** — `MissionChance` 한 줄. 미션 보상(메소·무료 리롤)이 상점 판에서 살아 있음 |
| 돌파 길 9칸 | ① 마법의 서를 상점 판에서 살려 기존 효과 유지 ② **돌파 상점 흐름에 맞는 효과로 교체**(다시 굴리기·선택지 +1·돌파 메소·삼연·둘 다 얻기) | **②** — 지시대로. 마법의 서 갈래는 정예 뒤 갈림길에서만이라 기본 흐름이 아님 |
| 스킬석 관련(유물 2·펫 1) | ① 마법의 서 리롤 비용을 올려 스킬석을 귀하게 ② **판 안 경제 키로 표 행 교체** | **②** — 마법의 서 갈래 자체를 어떻게 할지 미정(9절). 스킬석 효과는 넘치는 재화라 체감 0 |
| 판 안 장비 강화 효과(계정 65·은총·슬롯 15줄) | ① 판 안 강화 화면 되살리기 ② **살아 있는 `SlotStartEnh`(판 시작 강화)·판 안 경제 키로 교체** | **②** — 판 안 강화는 정비소와 함께 정리된 흐름. 시작 강화는 장비 능력치에 바로 반영 |

---

## 5. 권장안 상세 (교체 표)

### 5-A. 코드에서 다시 읽는 기존 키 (표 글자만 바뀜)

| # | 키 | 상점 판 새 규칙 | 바꿀 곳 (`TowerRunManager.mlua`) | 새 설정 키 (`RunConfig.csv`) |
|---|---|---|---|---|
| A1 | `MesoPct` | 스테이지 클리어 기본 메소(5/8/10 + `StageMeso`)에 `Bonus("MesoPct") × ShopMesoPctRate`%를 더함. 소수점은 확률 반올림(6.4 → 40%로 7). 붉은 길 2배는 그 뒤 | `ShopStageClear` 11571줄 다음 | `ShopMesoPctRate,1,메소 획득 %를 상점 판 클리어 메소에 반영하는 비율` |
| A2 | `ShopDiscount` | 리롤할 때 `min(ShopFreeRerollCap, Bonus("ShopDiscount") + PetEffect("ShopDiscount"))`% 확률로 메소를 받지 않음. 알림 "무료 리롤!" | `ShopReroll` 11341줄(메소 차감 직전). 오토 리롤도 같은 함수라 같이 적용 | `ShopFreeRerollCap,50,무료 리롤 확률 상한(%)` |
| A3 | `ShopEpic` | `ShopRollTier`: 1등급 확률에서 `min(1등급, Bonus("ShopEpic"))`%p를 빼서 2~5등급에 지금 비율대로 나눔(2~5등급이 모두 0이면 2등급에). 황금 굴림은 그대로 | `ShopRollTier` 10750줄(표 사본에 적용) | — |
| A4 | `MysteryUp` | 돌발 미션 등장 확률 `MissionChance + Bonus("MysteryUp")` | 4664줄 | — |
| A5 | `ExtraPick` | 돌파 상점이 열릴 때 `ExtraPick`% 확률로 돌파 카드 +1장 | `ShopOpenBreak` 11475줄 (아래 B2) | — |
| A6 | `Reroll` | 돌파 상점 중 리롤 버튼 = 무료 다시 굴리기, 판마다 `Rerolls`회(이미 `BeginRun` 4557줄에서 `Bonus("Reroll")`로 채워지고 `@Sync`) | 아래 B1 | — |
| A7 | 펫 `BreakChoice` | 돌파 상점 카드 +1장(확정) | `ShopOpenBreak` (아래 B2) | — |

### 5-B. 돌파 상점 새 동작 (코드)

| # | 동작 | 규칙 | 바꿀 곳 |
|---|---|---|---|
| B1 | 돌파 상점 다시 굴리기 | 돌파 상점 중(`ShopBreakSkill ~= ""`) 리롤 요청 → `Rerolls > 0`이면 1 줄이고 같은 스킬의 남은 돌파(`RemainingBreaks`)에서 카드를 다시 뽑아 같은 칸 수로 다시 씀(맡겨 둔 진열 `_T.shopSaved`는 건드리지 않음). 남은 돌파가 지금 진열 수 이하면 버튼 비활성. 오토는 쓰지 않음 | `ShopReroll` 첫 줄 분기 → 새 `ShopBreakReroll()`. `ShopOpenBreak`의 카드 만들기 부분을 새 `ShopFillBreakCards(sk, pool, n)`으로 빼서 같이 씀. 클라 `RunShopUILogic.Refresh` 716줄: 돌파 상점 중 리롤 버튼 = `m.Rerolls > 0 and not goldFx`일 때 활성, 가격 숫자 `0`(초록 `#9BF07A`, 레벨업 할인 색과 같음). `sig`에 `m.Rerolls` 추가 |
| B2 | 돌파 상점 선택지 +1 | 카드 수 `n = min(#pool, 4, 2 + (RandomDouble×100 < Bonus("ExtraPick") and 1 or 0) + min(1, floor(PetEffect("BreakChoice") + 0.5)))`. 3·4번째 카드는 3·4칸(하단 상점 칸은 5칸이라 화면 추가 없음) | `ShopOpenBreak`, B1 재뽑기도 같은 n 유지 |
| B3 | 돌파할 때 메소 | 돌파 상점이 열릴 때 메소 + `floor(Bonus("BreakMeso") + 0.5)` (메소 굴림 연출 `MesoProcSeq`) | `ShopOpenBreak` |
| B4 | 황금 삼연 확률 | `ShopGoldResult` 11058줄: 삼연 판정 `GoldTripleChance + Bonus("GoldTripleUp")` (메소 비 경계도 그 합 위) | 1줄 |
| B5 | 스킬 카드 진열 확률 | `ShopRollCard` 10795줄 종류 굴림에서 `skill` 가중치에 `Bonus("SkillKindUp")` 더함 | 2줄 |
| B6 | 깨달음: 둘 다 얻기 | `ShopPickBreak` 11500줄: 고른 돌파 적용 뒤 `Bonus("BreakBoth")`% 확률이면 진열된 다른 돌파 카드 1장(아직 안 얻은 것 중 첫 칸)도 같은 방식으로 적용. 알림 "돌파 2개! [a] [b]". 새 `@Sync BreakBothSeq` += 1 → 클라 `gold_jackpot` 소리 | `ShopPickBreak`, `RunShopUILogic`(Seq 변화 감지·소리) |

새 각인 효과 키(코드가 `Bonus`로 읽음): `BreakMeso`·`GoldTripleUp`·`SkillKindUp`·`BreakBoth`.

### 5-C. 각인 표 교체 (Id·Tab·Route·Tier·Col·MaxLv 그대로 → 저장 `Id:레벨` 이어짐)

| Id | 이름 | EffectKey | PerLv (최대) | Desc (`{v}` = PerLv × Lv) | 아이콘 |
|---|---|---|---|---|---|
| Break11 | 재추첨 | `Reroll` | 1 (3) | `돌파 상점 다시 굴리기 +{v}회` | 그대로 |
| Break12 | 비전서 수집가 | `ExtraPick` | 4 (3) | `돌파 상점 선택지 +1 확률 +{v}%p` | 그대로 |
| Break21 | **장학금** | `BreakMeso` | 1 (3) | `돌파할 때마다 메소 +{v}` | 그대로 |
| Break22 | **삼연 감각** | `GoldTripleUp` | 3 (3) | `황금 진열이 같은 스킬 3장일 확률 +{v}%p` | 그대로 |
| Break31 | 선행 학습 | `StartLevel` | 1 (3) | `판 시작 메소 +2 × {v}` (효과는 지금 그대로, 설명만 바로잡음) | 그대로 |
| Break32 | 넓은 시야 | `SkillKindUp` | 5 (3) | `스킬 카드 진열 확률 +{v}` | 그대로 |
| Break41 | 다시 보기 | `Reroll` | 1 (3) | `돌파 상점 다시 굴리기 +{v}회` | 그대로 |
| Break42 | 영감 | `ExtraPick` | 5 (3) | `돌파 상점 선택지 +1 확률 +{v}%p` | 그대로 |
| Break5 | 깨달음 | `BreakBoth` | 15 (1) | `돌파 상점에서 {v}% 확률로 두 장 모두 얻기` | 그대로 |
| Explore11 | 할인 | `ShopDiscount` | 4 (3) | `무료 리롤 확률 +{v}%` | 그대로 |
| Explore12 | 호기심 | `MysteryUp` | 5 (3) | `돌발 미션 확률 +{v}%p` | 그대로 |
| Explore21 | 감정안 | `ShopEpic` | **3** (3) | `상점 높은 등급 확률 +{v}%p` | 그대로 |
| Explore32 | 단골 | `ShopDiscount` | 5 (3) | `무료 리롤 확률 +{v}%` | 그대로 |
| Explore41 | 모험심 | `MysteryUp` | 5 (3) | `돌발 미션 확률 +{v}%p` | 그대로 |

- 감정안 PerLv 5 → 3 이유: 상점 레벨 1의 확률표가 1등급 100%라 만렙 15%p면 초반 2등급이 너무 잦음(유물과 합쳐 최대 9 + 6 = 15%p).
- `SkillKindUp` 감각: 기본 가중치 skill 50 / stat 35 / item 15 / greed 4 / piggy 3(합 107) → 만렙 +15면 스킬 카드 47% → 54%.

루트 보너스(`TalentRouteTable.csv`)

| 루트 | Desc | 5점 | 10점 | 13점 |
|---|---|---|---|---|
| Break | `돌파 상점: 다시 굴리기·선택지·삼연` | `Reroll` 1 `돌파 상점 다시 굴리기 +{v}회` | `ExtraPick` 5 `돌파 상점 선택지 +1 확률 +{v}%p` | **`BreakMeso` 1** `돌파할 때마다 메소 +{v}` |
| Explore | `무료 리롤·돌발 미션·물음표 보상·여신` | `ShopDiscount` 5 `무료 리롤 확률 +{v}%` | `MysteryUp` 5 `돌발 미션 확률 +{v}%p` | `GoddessUp` 10 그대로 |

수치 감각(만렙, 처음 값)

| 효과 | 한 판 영향 |
|---|---|
| 다시 굴리기 3 + 3 + 1 = 7회 | 돌파 상점(한 판 약 5~8번)마다 원하는 빌드 돌파를 거의 고를 수 있음 → 빌드 완성 체감 |
| 선택지 +1 확률 12 + 15 + 5 = 32% (+유물 최대 15·계정 4·은총) | 돌파 상점 3번에 1번꼴 3장 |
| 장학금 3 + 1 = 4 | 돌파 6번이면 +24메소(판 수입 약 300의 8%) |
| 삼연 +9%p | 황금 결과 삼연 15% → 24% |
| 깨달음 15% | 판당 약 1번 "두 장 모두" |
| 무료 리롤 12 + 15 + 5 = 32% (+펫 은하 최대 20, 상한 50) | 리롤 10번에 3번 무료 |
| 돌발 미션 +15%p (+루트 5) | 25% → 45% (판당 최대 4번 상한 그대로) |

### 5-D. 계정 레벨 보상 (`Account/AccountRules.mlua`, 코드 5줄)

| 레벨 | 지금 | 새 값 |
|---|---|---|
| 15 | `MesoPct` 10 "메소 획득 +10%" | `MesoPct` **5** "메소 획득 +5%" (A1로 클리어 메소에 반영) |
| 50 둘째 줄 | `MesoPct` 10 | `MesoPct` **5** "메소 획득 +5%" |
| 65 | `EnhRate` 2 "인게임 장비 강화 확률 +2%p" | `ShopXpUp` 1 "상점 레벨업 경험치 +1" |
| 75 | `ExtraPick` 4 "추가 스킬 카드 확률 +4%p" | `ExtraPick` 4 "돌파 상점 선택지 +1 확률 +4%p" |
| 95 | `MesoPct` 20 | `MesoPct` **10** "메소 획득 +10%" |

### 5-E. 은총 (`GraceOptionTable.csv` 4줄. 저장은 옵션 Id·등급·단계라 값은 표에서 다시 계산 — `GraceValues` 950줄)

| Id | Name | Type | Unit | G1 | G2 | G3 | G4 | G5 |
|---|---|---|---|---|---|---|---|---|
| Meso | 메소 획득 | `MesoPct` | % | 1~2 | 2~3 | 3~4 | 4~6 | 6~8 (절반) |
| Exp | **진열 황금 확률** | `GoldStageUp` | %p | 0.2~0.4 | 0.4~0.7 | 0.7~1 | 1~1.5 | 1.5~2 |
| Enhance | **무료 리롤 확률** | `ShopDiscount` | % | 1~1.5 | 1.5~2.5 | 2.5~3.5 | 3.5~5 | 5~6 |
| Stone | **돌파 선택지 추가 확률** | `ExtraPick` | %p | 그대로 1~10 | | | | |

### 5-F. 유물 (`RelicTable.csv` 5줄. 저장은 Id·레벨)

| Id | 이름 | Effect | Base (Lv9 = ×3) | Label |
|---|---|---|---|---|
| RL20 | 응원수건1 | `GoldStageUp` | 1 | `스테이지 클리어 진열 황금 확률 +{v}%p` |
| RL21 | 우선 | `ShopDiscount` | 4 | `무료 리롤 확률 +{v}%` |
| RL22 | 웃는 얼굴가면 | `ExtraPick` | 5 | `돌파 상점 선택지 +1 확률 +{v}%p` |
| RL23 | 도깨비 망토 | `MesoPct` | **5** | `메소 획득 +{v}%` |
| RL24 | 방패연 망토 | `ShopEpic` | **2** | `상점 높은 등급 확률 +{v}%p` |

### 5-G. 펫 (`PetTable.csv` 2줄 + `Bonus` 1줄)

| Id | 이름 | EffectKey | Eff1 → Eff10 | Desc |
|---|---|---|---|---|
| P17 | 마족 메투스 | `GoldStageUp` | 1 → 4 | `스테이지 클리어 진열 황금 확률 +{v}%p` |
| P19 | 은하 | `ShopDiscount` (그대로) | 그대로 5 → 20 | `무료 리롤 확률 +{v}%` |
| P20 | 눈냥냥 | `MesoGainPct` (그대로) | **5 → 20** | `메소 획득 +{v}%` |
| P21 | 쁘띠 초롱 | `BreakChoice` (그대로) | 그대로 | 그대로 `돌파 선택지 +{v}개` (B2로 살아남) |

- `Bonus` 2618줄 옆에 `if effType == "GoldStageUp" then total = total + self:PetEffect("GoldStageUp") end` 추가. 은하(`ShopDiscount`)는 A2에서 `PetEffect`를 직접 더함.

### 5-H. 슬롯 단계 보상 (`SlotMilestoneTable.csv` 17줄, 2차 범위)

| 단계 | 지금 | 새 값 (5부위 같게) | Desc 예(무기) |
|---|---|---|---|
| 5 | `SlotEnhRate` 5 | `SlotStartEnh` 1 | `판 시작 시 무기 +1강` |
| 10 | `SlotCostDown` 10 | 부위 능력치: Weapon `AtkPct` 3 · Cap `HpPct` 3 · Coat `DefPct` 5 · Glove `Crit` 1 · Cape `Evade` 1 | `공격력 +3%` |
| 25 | `SlotDoubleEnh` 10 | `SlotStartEnh` 1 | `판 시작 시 무기 +1강` |
| Cap 30 | `FloorHeal` 20 | `ClearHeal` 3 | `스테이지 클리어 시 체력 3% 회복` |
| Cape 15 | `MesoPct` 10 | `MesoPct` 5 | `메소 획득 +5%` |

- 판 시작 강화 합계: 5단계 1 + 20단계 2 + 25단계 1 = 4강(상한 `MaxEnhance` 10) → 그 부위 장비 능력치 +40%.
- Shoes 6줄은 그대로 둔다(부위 없음, 무해).

### 5-I. 수치 합계 점검 (메소 획득 %, A1 비율 1 기준)

| 출처 | 최대 |
|---|---|
| 계정 15·50·95 | 5 + 5 + 10 = 20 |
| 펫 눈냥냥 10레벨 | 20 |
| 유물 도깨비 망토 9레벨 | 15 |
| 은총 Meso 5칸 G5 | 40 (현실적으로 1~2칸 8~16) |
| 슬롯 망토 15단계 | 5 |
| 합 | 늦은 계정 현실값 약 +60~80% → 일반 클리어 5 → 8~9 |

판 안 메소만 늘고 판이 끝나면 사라지므로 `Economy-Balance-Year.md`의 판 밖 재화(금색 메소·다이아) 수식은 그대로다. 조절 손잡이는 `ShopMesoPctRate`(전체)·각 표 값.

---

## 6. 1차 범위 (약 2.5시간) 와 자르는 순서

| 순서 | 항목 | 예상 | 넘치면 자를 것(①부터) |
|---|---|---|---|
| 1 | A1 메소 획득 → 클리어 메소 + 계정 3줄 값·유물 RL23·펫 P20·은총 Meso 값 | 20분 | — |
| 2 | 각인 표 14줄 + 루트 2줄 + 계정 65·75 글자 | 15분 | — |
| 3 | A2 무료 리롤(+펫 은하·은총 Enhance·유물 RL21) | 15분 | — |
| 4 | A4 돌발 미션 확률 | 5분 | — |
| 5 | B2 선택지 +1(+펫 쁘띠 초롱·유물 RL22) · B3 장학금 · B4 삼연 | 20분 | — |
| 6 | B1 돌파 상점 다시 굴리기(서버 + 버튼) | 35분 | ⑤ B1 전체(→ 재추첨·다시 보기는 계속 △) |
| 7 | B6 깨달음 둘 다 얻기 | 15분 | ① 소리(`BreakBothSeq`)만 빼고 알림 글자 · ④ B6 전체(→ 깨달음 임시로 `BreakMeso` 3) |
| 8 | A3 높은 등급 확률(+유물 RL24) · B5 스킬 카드 진열 | 15분 | ② B5(→ 넓은 시야 임시로 `GoldTripleUp` 3) · ③ A3(→ 감정안·방패연 망토는 계속 ✕, 문서에 남김) |
| 9 | 은총 Exp 행·유물 RL20·펫 P17 + `Bonus` 펫 줄(`GoldStageUp`) | 10분 | — |
| 10 | 테스트(한 번의 플레이 묶음) | 35분 | — |

2차(다음 단계): 5-H 슬롯 단계 보상 17줄, 9절 마법의 서·거래 정리.

---

## 7. 바꿀 파일·키

| 파일 | 내용 |
|---|---|
| `RootDesk/MyDesk/Tower/TowerRunManager.mlua` | A1 `ShopStageClear`(+`ShopMesoPctRate`), A2 `ShopReroll`(+`ShopFreeRerollCap`), A3 `ShopRollTier`, A4 4664줄, B1 `ShopBreakReroll`·`ShopFillBreakCards`(`ShopReroll` 분기), B2·B3 `ShopOpenBreak`, B4 `ShopGoldResult`, B5 `ShopRollCard`, B6 `ShopPickBreak`·`@Sync BreakBothSeq`, `Bonus` 펫 `GoldStageUp` 줄, `ShopLoadConfig`(또는 `LoadRunConfig`)에서 새 설정 키 2개 읽기 |
| `RootDesk/MyDesk/Tower/RunShopUILogic.mlua` | 돌파 상점 중 리롤 버튼 활성·가격 `0` 초록, `sig`에 `Rerolls`·`BreakBothSeq`, `BreakBothSeq` 변화 → `gold_jackpot` |
| `RootDesk/MyDesk/Account/AccountRules.mlua` | 15·50·95 값, 65 키·글자, 75 글자 |
| `RootDesk/MyDesk/Data/TalentTable.csv` | 5-C 14줄 |
| `RootDesk/MyDesk/Data/TalentRouteTable.csv` | Break·Explore 줄 |
| `RootDesk/MyDesk/Data/GraceOptionTable.csv` | 5-E 4줄 |
| `RootDesk/MyDesk/Data/RelicTable.csv` | 5-F 5줄 |
| `RootDesk/MyDesk/Data/PetTable.csv` | 5-G 3줄 |
| `RootDesk/MyDesk/Data/RunConfig.csv` | `ShopMesoPctRate,1` · `ShopFreeRerollCap,50` |
| (2차) `RootDesk/MyDesk/Data/SlotMilestoneTable.csv` | 5-H 17줄 |
| 문서(구현 뒤) | `Docs/Engrave/Engrave-Redesign-Spec.md` 돌파·탐험 루트, `Docs/Pet/Pet-Spec.md` P17·P19·P20, `Docs/Run-Shop-Redesign.md` 돌파 상점(다시 굴리기·선택지·둘 다)·무료 리롤·높은 등급, `Docs/README.md` 색인, `Archive/As-built.md`, 계정 레벨 보상 문서(`Account-System-UI-Implementation-Handoff.md`) |

- 화면 파일(`.ui`) 변경 없음. `.userdataset` 짝은 Maker refresh로 반영.
- 저장 데이터: 각인 `Id:레벨`, 은총 `Id·등급·단계`, 유물 `Id·레벨`, 펫 `Id·레벨` 모두 그대로 이어지고 효과만 표에서 다시 계산된다. 계정 저장 형식 변경 없음. 각인 초기화는 무료라 효과가 바뀌어도 다시 찍을 수 있다.
- `MesoPct`를 읽는 옛 코드(처치 메소·미스터리)는 상점 판에서 0으로 막혀 있으니 그대로 둔다. `Book3`·`BookRefund`·`BookNoStep`·`StartStone`·`StoneDrop`·`EquipCostDown`·`EnhRate` 읽는 코드도 표에서 키가 사라질 뿐 무해하므로 그대로.

---

## 8. 완료 조건 체크리스트 (Maker 값 주입으로 확인)

방법: 3단계와 같다. 플레이 → 탑 이동(서버 `_TeleportService:TeleportToMapPosition(u, Vector3(0,0,0), "OrbisTower")`) → 축복 창이면 `m:PickBless(1)` → `m:DebugStartFloor(1)`(디버그 판, 저장·지급 없음) → `m:DebugGod(true)`, `m._T.debugBonus = m._T.debugBonus or {}; m._T.debugBonus["AtkPct"] = -5000` → `maker_execute_script`(server_main)로 값 주입 → `[VRF]` 로그 한 번 조회 + 스크린샷 `output/verification/dead_effects/`. `m` = `TowerRunManager`. 각인·계정·유물·은총 값은 **`m._T.debugBonus[키] = 값`**(저장 안 함), 펫 값은 **`m._T.petRun.eff[키] = 값`**. 돌파 상점은 진열의 스킬 카드 Id(카드 문자열 2번째 칸)로 `m:ShopBuySkill(id)`를 3번 불러 연다.

메소 획득(A1)
- [ ] `debugBonus["MesoPct"]` 0 → 일반 클리어 `shop stage clear base=5`(교체 전과 같음).
- [ ] `MesoPct` 100 → `base=10`. `MesoPct` 50 → `base=7` 또는 `8`(확률 반올림, 로그 `shop stage meso pct=50 add=2.5`). 붉은 길이면 그 뒤 2배.
- [ ] 펫 `m._T.petRun.eff["MesoGainPct"] = 20` → `pct=20`(`Bonus("MesoPct")` 경로).
- [ ] `ShopMesoPctRate` 0으로 바꾸면 `base=5`(손잡이 동작).

무료 리롤(A2)
- [ ] `debugBonus["ShopDiscount"]` 100 → 리롤 5번 메소 변화 0, 로그 `shop reroll free p=50`(상한 50이라 실제 확률 50 — 상한 확인은 `ShopFreeRerollCap=100`으로 바꾼 뒤 5번 모두 무료), 알림 "무료 리롤!".
- [ ] 펫 `eff["ShopDiscount"] = 20` + 각인 0 → 로그 `p=20`.
- [ ] 오토 몰아 리롤에서도 무료가 섞임(`shop auto buy … rerolls=`와 메소 차감 수 비교).

높은 등급(A3)·스킬 진열(B5)
- [ ] 상점 레벨 1에서 `debugBonus["ShopEpic"]` 100 → 리롤 3번 진열이 모두 2등급(`shop roll tier=2`), 0이면 모두 1등급.
- [ ] `debugBonus["SkillKindUp"]` 1000 → 리롤 3번 카드가 거의 모두 `skill|`.

돌발 미션(A4)
- [ ] `debugBonus["MysteryUp"]` 100 → 다음 스테이지 시작에 미션 시작 로그(`mission start`), 판당 상한 4·연속 금지 규칙 그대로.

돌파 상점(B1~B4·B6)
- [ ] 아무 효과 없이 `ShopBuySkill(id)` 3번 → `shop break open … n=2`, 1·2칸만 돌파 카드.
- [ ] `debugBonus["ExtraPick"]` 100 → `n=3`(3칸 돌파 카드, 카드 그림·무료 표시 정상 스크린샷). 펫 `eff["BreakChoice"]=1` 더하면 `n=4`. 남은 돌파가 2개뿐이면 `n=2`.
- [ ] `m.Rerolls = 2` → 돌파 상점 중 리롤 버튼 활성·가격 `0` 초록(스크린샷). 리롤 → `shop break reroll left=1`, 카드 바뀜, 메소 그대로, 맡겨 둔 진열(`_T.shopSaved`) 그대로. 2번 뒤 버튼 비활성. 돌파를 고르면 원래 진열로 돌아감(3단계 회귀).
- [ ] `m.Rerolls = 0`이면 돌파 상점 중 리롤 버튼 비활성(지금과 같음). 오토 판은 돌파 상점에서 리롤하지 않음.
- [ ] `debugBonus["BreakMeso"]` 3 → 돌파 상점 열릴 때 메소 +3(`shop break meso +3`).
- [ ] `debugBonus["GoldTripleUp"]` 85(합 100) + 황금 진열 강제(`GoldRerollStep=100, GoldRerollMax=100` 후 리롤) → `gold … kind=2`(삼연).
- [ ] `debugBonus["BreakBoth"]` 100 → 돌파 하나 고르면 `shop break both a= b=`, 두 돌파 모두 `SkillBreaks`에 들어감, 알림 "돌파 2개!", 클라 `gold_jackpot` 소리 로그. 0이면 하나만.

표 글자·저장(5-C~5-G)
- [ ] 각인 화면(성장창 각인 탭 → 특수 → 돌파·탐험) 스크린샷: 새 이름·설명, 글자 넘침 없음, 이미 찍힌 칸 레벨 그대로.
- [ ] `TalentRunData` 로그에 `BreakMeso`·`GoldTripleUp`·`SkillKindUp`·`BreakBoth`·`MysteryUp`가 보임(메모리 값 주입, 3단계 A10 방식 — 저장 호출 0).
- [ ] 계정 정보 화면 65·75레벨 글자, 15·50·95 값(스크린샷).
- [ ] 은총·유물·펫 화면에서 바뀐 옵션·라벨이 보이고 `RelicValues`·`GraceValues`·`PetEffect` 로그에 새 키(`GoldStageUp`·`ShopDiscount`·`ExtraPick`)가 찍힘. 펫 `eff["GoldStageUp"]=99` → 클리어 무료 진열 `gold=1`.

회귀·공통
- [ ] 3단계 회귀: 레벨업 기다림 `cost=4→3→2`, 저금통 불어남·깨기, 황금 진열 `mask=11111`, 이자 `+n`.
- [ ] 화면에 새 설명 문장 없음, 크기 변화·원형 번짐 없음(알림 글자·소리만).
- [ ] `maker_build_logs` 오류 0, 콘솔 `error`·`LEA-`·`exception` 0.
- [ ] 테스트로 바꾼 `RunConfig`·속성 값 원복.

---

## 9. 나중으로 미룬 것 · 결정 필요

| 항목 | 메모 |
|---|---|
| **마법의 서가 상점 판에도 남아 있음** | 정예 뒤 갈림길 포탈 3개(마법의 서·거래·물음표)가 상점 판에서도 나온다(`OfferRoute` 8460줄, `SHOPREST` 끝 9507줄). 마법의 서는 휴식마다 무료 돌파 1개를 주며, `RemainingBreaks`가 판 안 구매 여부(`SkillLv`)를 보지 않아 **상점에서 사지 않은 덱 스킬에도 돌파가 붙을 수 있다**(코드 확인, Maker 미확인). 돌파 상점과 겹치므로 ① 상점 판에서는 마법의 서 포탈을 '돌파 상점 1회 열기'로 바꾸거나 ② 포탈에서 빼고 보물 방 등으로 대체하는 결정이 필요. 결정 뒤 스킬석·`StoneDrop` 등 남은 스킬석 코드를 정리 |
| 거래 `D_Meso` 악마의 재물 | 상점 판에서 메소는 0인데 대가(체력 40%)만 냄(7428줄). 상점 판 값(예: 메소 +15 고정)으로 바꾸거나 상점 판 거래 목록에서 제외 |
| 거래·제단 뒤 카드 창(`RollPartyBreaks`) | 상점 판에서도 `SkillPick` 거래·물음표 '제단'이 옛 돌파 카드 창을 연다. 돌파 상점 규칙과 통일할지 결정 |
| ~~5-H 슬롯 단계 보상 17줄~~ | 2차에서 구현(문서 끝 "2차 구현 기록"). 5-H 초안과 달리 부위별 성격을 나눈 판 안 경제 키로 바꿈 |
| 돌파 `WarriorWeaponMastery_8` 장비 손질(`EnhRate`) | 돌파 표 정리 때 교체 |
| `MainPanel` 판 안 장비 강화 화면 | `SideTabsDisabled` 기본 true로 닫혀 있음. 실행 중 값이 true인지 테스트가 한 번 확인(`.ui`에서 덮어썼을 가능성) — 열려 있다면 1-2 65레벨·은총 Enhance 판정이 "△"로 바뀜 |
| 옛 표 찌꺼기 | `EngraveTable.csv`(옛 각인, `PlayerEngrave` 32줄에서만 이름 참조)·`SkillTable.csv`의 `MesoProc` 등은 판에 안 들어감. 정리 작업 때 보관 |

---

## 구현 기록

(개발자 에이전트, 2026-12-10 02:35~03:00. 6절 1차 범위 1~9 전부 구현, 자른 항목 없음. 9절 '결정 필요'(마법의 서·거래·`RollPartyBreaks`)와 5-H 슬롯 단계 보상(2차)은 손대지 않음. Maker 플레이 1회로 핵심 값 확인. 커밋 안 함.)

### 바꾼 파일
| 파일 | 내용 |
|---|---|
| `RootDesk/MyDesk/Tower/TowerRunManager.mlua` | 새 속성 `@Sync ShopBreakRerollable`·`@Sync BreakBothSeq`·`ShopMesoPctRate`(1)·`ShopFreeRerollCap`(50), `ShopLoadConfig`에서 두 키 읽기. A1 `ShopStageClear`(StageMeso 뒤·붉은 길 2배 전), A2 `ShopReroll`(메소 차감 대신 무료 굴림, 알림 "무료 리롤!"), A3 `ShopRollTier`(확률표 사본에서 1등급 %p 이동), A4 `MaybeStartMission`(`MissionChance + Bonus("MysteryUp")`), B1 `ShopReroll` 첫 분기 → 새 `ShopBreakReroll`, 카드 쓰기는 새 `ShopFillBreakCards(sk, pool, n, avoid)`로 뺌(다시 굴리기는 지금 진열된 돌파를 남은 후보가 모자랄 때만 다시 뽑음), B2·B3 `ShopOpenBreak`(카드 수 n = min(남은 돌파, 4, 2 + ExtraPick% 1장 + 펫 BreakChoice 확정 1장), 장학금 메소), B4 `ShopGoldResult`, B5 `ShopRollCard`(skill 가중치 + `SkillKindUp`), B6 `ShopPickBreak`(두 장 모두 + `BreakBothSeq`), `Bonus`에 펫 `GoldStageUp` 줄 |
| `RootDesk/MyDesk/Tower/RunShopUILogic.mlua` | 돌파 상점 중 리롤 버튼 = `Rerolls > 0 and ShopBreakRerollable`(황금 연출 중 막힘), 가격 `0` 초록(새 `DrawRerollCostColor`, 레벨업 할인 색과 같음). `sig`에 `Rerolls`·`ShopBreakRerollable`. `BreakBothSeq` 증가 → `gold_jackpot` 소리 |
| `RootDesk/MyDesk/Account/AccountRules.mlua` | 15·50 `MesoPct` 10 → 5, 95 20 → 10, 65 `EnhRate` → `ShopXpUp` 1 "상점 레벨업 경험치 +1", 75 글자 "돌파 상점 선택지 +1 확률 +4%p" |
| `Data/TalentTable.csv` | 5-C 14줄 (Id·Tab·Route·Tier·Col·MaxLv·아이콘 그대로) |
| `Data/TalentRouteTable.csv` | Break·Explore 줄 (Break 13점 = `BreakMeso` 1) |
| `Data/GraceOptionTable.csv` | Meso 절반, Exp → `GoldStageUp` "진열 황금 확률", Enhance → `ShopDiscount` "무료 리롤 확률", Stone 이름 "돌파 선택지 추가 확률" |
| `Data/RelicTable.csv` | RL20 `GoldStageUp` 1 · RL21 `ShopDiscount` 4 · RL22 `ExtraPick` 5 · RL23 `MesoPct` 5 · RL24 `ShopEpic` 2 |
| `Data/PetTable.csv` | P17 `GoldStageUp` 1→4 · P19 설명 · P20 5→20·설명 |
| `Data/RunConfig.csv` | `ShopMesoPctRate,1` · `ShopFreeRerollCap,50` (매니저 기본값과 같음) |

- 글자 넘침 방지로 유물 RL20·펫 P17 설명은 문서안 "스테이지 클리어 진열 황금 확률"에서 **"클리어 진열 황금 확률 +{v}%p"** 로 줄였다. 나머지 설명은 옛 글자 길이 이하.
- `.ui` 변경 없음, 저장 형식 변경 없음(각인 `Id:레벨`·은총·유물·펫 Id 그대로, 효과만 표에서 다시 계산).
- 판 밖 재화(금색 메소·다이아) 수식은 손대지 않음. `MesoPct`는 판 안 클리어 메소에만 더해짐.

### 돌파 상점 3·4장 확인 (주의 항목)
- 카드 3장 제한은 `Tarot/TarotLogic`(카드 팝업)에만 있다. 돌파 상점은 하단 상점 5칸을 그대로 쓰고 `RunShopUILogic.Refresh`가 채워진 칸 수로 가운데 정렬하므로 3·4장도 그려진다. **Maker 실측: n=3 돌파 카드 3장이 가운데 정렬로 표시됨**(`output/verification/dead_effects/1_break_shop_3cards.png`). 4장은 남은 돌파가 3개뿐인 스킬이라 실측 못 함(같은 코드 경로, 테스트 에이전트가 남은 돌파 4개 이상인 스킬로 확인 권장). → 확정 +1 안 그대로 유지.

### Maker 실측 (플레이 1회, 디버그 판 `DebugStartFloor(1)`, 저장·지급 없음)
| 항목 | 결과 로그 |
|---|---|
| 빌드 | `maker_build_logs` error 0 |
| A1 | 계정 15·50레벨 + 유물로 기본 `MesoPct` 12 → `shop stage meso pct=12.0 add=0.6 got=1` · `base=6`. debug +100 → `pct=112 add=5.6 got=5` `base=10`. +50 → `pct=62 add=3.1 got=3` `base=8` |
| A2 | `ShopDiscount` 100(상한 50) 리롤 4번 → 메소 100 → 94(3번 유료·1번 무료, `shop reroll free p=50.0 hit=true`), 상한 100 → 3번 모두 무료(94 → 94) |
| B5 | `SkillKindUp` 1000 → 리롤 진열 5칸 모두 `skill\|` |
| A3 | `ShopEpic` 100(+유물 2) 상점 레벨 2 → 리롤 5장 모두 `shop roll tier=2 epic=102.0` |
| A4 | `MysteryUp` 100 → 다음 스테이지 `mission chance base=25.0 up=100` → `mission start Crit … stage=2` |
| 회귀 | 기다림 할인 `cost=3→2`, 이자·황금 판정 로그 정상, 콘솔 `error`·`LEA-` 0, 끝난 뒤 stop → refresh → 빌드 오류 0 |
| B4 | `GoldTripleUp` 85 → `gold kind=2` |
| B2·B3 | `ExtraPick` 100 + 펫 `BreakChoice` 1, 남은 돌파 3 → `shop break open V03 n=3`, `BreakMeso` 3 → 메소 92 → 95 |
| B1 | `Rerolls` 2 → 리롤 → `shop break reroll left=1`, 메소 그대로, 맡겨 둔 진열(`_T.shopSaved[1]`) 그대로. 버튼 활성·가격 0(`2_break_reroll_button.png`) |
| B6 | `BreakBoth` 100 → `shop break both a=V03_B1 b=V03_B2`, 클라 `shop break both fx seq=1`(소리) |

### 테스트가 쓸 디버그 방법
- 진입: 서버 `_TeleportService:TeleportToMapPosition(u, Vector3(0,0,0), "OrbisTower")` → `m = _EntityService:GetEntityByPath("/maps/OrbisTower"):GetComponent("script.TowerRunManager")` → BLESS면 `m:PickBless(1)` → `m:DebugStartFloor(1)` → `m:DebugGod(true)`, `m._T.debugBonus["AtkPct"] = -5000`.
- 효과 값: `m._T.debugBonus[키] = 값`(키: `MesoPct`·`ShopDiscount`·`ShopEpic`·`MysteryUp`·`ExtraPick`·`BreakMeso`·`GoldTripleUp`·`SkillKindUp`·`BreakBoth`·`GoldStageUp`). 펫: `m._T.petRun = m._T.petRun or { eff = {}, pets = {}, atkPct = 0 }; m._T.petRun.eff["BreakChoice"] = 1`.
- 바로 확인: 클리어 메소 `m:ShopStageClear(false)`, 리롤 `m:ShopReroll()`, 황금 결과 `m:ShopGoldResult()`, 돌파 상점 `m:ShopBuySkill(id)` 3번(id는 `m:ShopSkillPool(1)`의 `.id`), 돌파 고르기 `m:ShopBuy(1)`. 다시 굴리기는 `m.Rerolls = 2`(남은 돌파가 진열 수보다 많아야 버튼이 켜짐 — 강제로 보려면 `m._T.shopBreakN = 2; m.ShopBreakRerollable = true`).
- 손잡이: `m.ShopMesoPctRate`(0이면 A1 꺼짐), `m.ShopFreeRerollCap`.
- `[VRF]` 로그: `shop stage meso pct= add= got=` · `shop reroll free p= hit=` · `shop roll tier= epic=`(2등급 이상일 때만) · `mission chance base= up=` · `shop break open … n= remain= extraP= pet= rerolls=` · `shop break meso +` · `shop break reroll left= n=` · `shop break both a= b= p=` · 클라 `shop break both fx seq=` · `gold kind= … triple=`.
- 주의: `maker_execute_script`가 로그 한 줄마다 약 1초씩 느리게 돌았다(전투 중). 스크립트를 보내고 20~60초 기다린 뒤 로그를 본다.

### 알려진 한계
- 돌파 상점 4장은 화면 실측 못 함(위). 오토 판은 돌파 상점에서 다시 굴리기를 쓰지 않는다(의도).
- 다시 굴리기는 남은 돌파가 진열 수보다 많을 때만 켜진다. 남은 돌파는 스킬 레벨(`breakLv`)로 제한돼 초반엔 3개 안팎이라, 선택지 +1이 터진 판은 다시 굴리기가 막히는 경우가 많다.
- 깨달음(두 장 모두)은 진열된 다른 돌파 중 첫 칸 것을 준다(고를 수 없음).
- `Bonus("ShopEpic")` 등은 카드 1장마다 다시 계산한다(진열 5장 × 리롤, 부담은 작음).
- 문서 6절의 각인 화면·계정 화면 스크린샷 확인은 하지 못함(표 글자만 바꿈, 길이는 옛 글자 이하) — 테스트 에이전트 확인 필요.

---

## 테스트 결과

(테스트 에이전트, 2026-12-10 02:47~03:15. Maker 플레이 2회 — 1회차: 로비 화면 글자 확인, 2회차: 계정 화면 수정 확인 + 디버그 판 `DebugStartFloor(1)` 1회. 값은 전부 `m._T.debugBonus`·`m._T.petRun.eff`·속성 메모리 주입, **저장 호출 0**(출석 보상도 받지 않고 `_AttendanceUILogic:Close()`로 닫음, 각인 값은 `PlayerTalent:ComputeValues(ParseLevels(...))`로 메모리 계산만). 해금은 클라 메모리에서 `_UnlockRules._T.map[*].quest = ""`로만 풀었다. 스크린샷 `output/verification/dead_effects/1x_*.png`(가로 1400).)

### 완료 조건 (8절)
| # | 완료 조건 | 결과 | 근거 |
|---|---|---|---|
| A1-1 | `MesoPct` 합 0 → `base=5` | 통과 | 기본 `MesoPct` 12(계정 15·50 + 유물) → `debugBonus=-12`: `shop stage clear base=5`(pct 로그 없음) |
| A1-2 | 100 → `base=10`, 50 → 7~8 | 통과 | `shop stage meso pct=100.0 add=5.0 got=5` → `base=10` / pct 50 → `base=7` |
| A1-3 | 펫 `MesoGainPct` 20 → `pct=20` | 통과 | `shop stage meso pct=20.0 add=1.0 got=1` |
| A1-4 | `ShopMesoPctRate` 0 → `base=5` | 통과 | 첫 호출 `base=5`(기본 12%가 있어도 반영 안 됨) |
| A2-1 | `ShopDiscount` 100 → p=50, 상한 100이면 모두 무료 | 통과 | 상한 50: 3번 중 2번 무료(`p=50.0 hit=true`×2, 메소 200→198), 상한 100: 3번 메소 198→198 |
| A2-2 | 펫 `ShopDiscount` 20 + 나머지 0 → `p=20` | 통과 | `shop reroll free p=20.0 hit=false` |
| A2-3 | 오토 몰아 리롤에도 무료 섞임 | 통과 | `ShopAutoBuy` 안 `ShopReroll`에서 `shop reroll free p=50.0 hit=true` 연속(메소 60 유지) |
| A3 | 상점 레벨 1, `ShopEpic` 100 → 모두 2등급, 0 → 모두 1등급 | 통과 | 리롤 2번 10장 모두 `shop roll tier=2 epic=102.0` / 합 0 리롤 진열 등급 `1` 5장 |
| B5 | `SkillKindUp` 1000 → 거의 모두 `skill` | 통과 | 진열 5칸 모두 `skill/V03/1` |
| A4 | `MysteryUp` 100 → 미션 시작 | 통과 | `mission chance base=25.0 up=100` → `mission start Thrift … stage=1` |
| B2-1 | 효과 없이 3장째 → `n=2` | 통과 | 기본 `ExtraPick` 8(유물 RL22 + 은총)을 0으로 → `T B def n=2` |
| B2-2 | `ExtraPick` 100 → `n=3`, 펫 `BreakChoice` 1 더하면 `n=4` | 통과 | H22 `n=3`(`1x_break_shop_3cards_reroll_on.png`), H08 `n=4`(`1x_break_shop_4cards.png`, 4장 가운데 정렬). 4장 확인을 위해 `m._T.breakLv[id]=9`로 남은 돌파 4개 이상을 만듦 |
| B1-1 | `Rerolls=2` → 버튼 활성·가격 0 초록, 다시 굴리기 → 카드 바뀜·메소·맡겨 둔 진열 그대로, 2번 뒤 비활성 | 통과 | `T BB r1 ok=true meso=50 cards=H22_B4,B5,B3`(전 B2,B3,B5), `saved` 동일, `r3=false left=0`. 활성 초록 0 / 소진 후 어둡게(`1x_break_shop_reroll_used_off.png`) |
| B1-2 | `Rerolls=0`이면 비활성, 오토는 돌파 상점에서 리롤 안 함 | 통과(코드+화면) | 소진 화면 비활성. `ShopAutoBuy` 첫 줄 돌파 상점이면 `ShopBuy(1)`만, 몰아 리롤 조건 `ShopBreakSkill == ""` |
| B3 | `BreakMeso` 3 → 메소 +3 | 통과 | `T BC n4 … meso 50->53` |
| B4 | `GoldTripleUp` 85 → `kind=2` | 통과 | `gold kind=2 roll=55.3 triple=100.0` |
| B6 | `BreakBoth` 100 → 두 돌파 모두, 알림·소리 | 통과 | `shop break both a=H22_B2 b=H22_B5 p=100`, `SkillBreaks[H22]=H22_B2,H22_B5`, 클라 `shop break both fx seq=1` |
| 표-1 | 각인 화면 새 이름·설명, 글자 넘침 없음, 찍힌 레벨 그대로 | 통과 | 돌파·탐험 18칸 설명 폭 199~477 / 칸 590, 루트 보너스 폭 ≤ 358 / 627(`1x_engrave_break_route.png`·`1x_engrave_explore_route.png`). 저장 `Affliction12:3,Affliction21:3` 그대로(공격 6점) |
| 표-2 | `TalentRunData`에 새 키 | 통과 | 메모리 계산 `BreakBoth=15,BreakMeso=4,ExtraPick=32,GoldTripleUp=9,MysteryUp=35,Reroll=7,ShopDiscount=32,ShopEpic=9,SkillKindUp=15,StartLevel=3 cores=BreakBoth`, `TalentData` 변화 없음 |
| 표-3 | 계정 정보 화면 65·75 글자, 15·50·95 값 | **실패 → 테스트 중 수정 → 통과** | 수정 전: 화면 파일에 구운 옛 글자(`메소 획득 +10%`·`인게임 장비 강화 확률 +2%p`·`추가 스킬 카드 확률 +4%p`·`메소 획득 +20%`)가 그대로 보임(`1x_account_lv65_before_fix.png`, 위 '현재 합계'만 새 값). 수정 후 `메소 획득 +5%` / `스킬 피해 +16% / 메소 획득 +5%` / `상점 레벨업 경험치 +1` / `돌파 상점 선택지 +1 확률 +4%p` / `메소 획득 +10%`(`1x_account_lv65_after_fix.png`) |
| 표-4 | 은총·유물·펫 화면 바뀐 옵션·라벨, 펫 `GoldStageUp` 99 → `gold=1` | 통과 | 은총 실제 줄에 `진열 황금 확률 +0.4%p`·`돌파 선택지 추가 확률 +3%p`·`무료 리롤 확률 +1.5%`·`메소 획득 +2%`(`1x_grace_options.png`, 도감 목록 폭 ≤152/168). 유물 RL20~24 Lv1·Lv9 문구 폭 ≤297/342(`1x_relic_RL22.png`). 펫 P17·P19·P20·P21 Lv1+Lv10 문구 폭 ≤621/845 한 줄(`1x_pet_P17.png`). 펫 99 → 클리어 진열 `gold=1 mask=11111` |
| 회귀-1 | 레벨업 기다림 4→3→2, 저금통 불어남·깨기, 황금 진열 `mask=11111`, 이자 `+n` | 통과 | `shop level cost wait=1 cost=3`→`wait=2 cost=2`(하한 2 유지), `piggy buy`→`piggy grow stored=3 +3`→`piggy break … by=click`, `mask=11111`, `interest=1`·`2`, 화면 `+5`(메소 50) |
| 회귀-2 | 탐욕·도박꾼 창 | 통과 | `shop buy greed +1 per=1`, `greed per=1 meso=110 pct=10`. `DebugOpenMystery("gamble")` → 도박꾼 창(70% 두 배·30% 다섯 배·25 메소 걸기, `1x_gamble_window.png`) |
| 공통-1 | 새 설명 문장 없음, 크기 변화·원형 번짐 없음 | 통과(화면) | 돌파 상점·다시 굴리기는 기존 칸·버튼만 사용, 새 글자 엔티티 없음 |
| 공통-2 | 빌드 오류 0, 콘솔 error·LEA 0 | 통과(조건부) | 빌드 error 0(2회). 2회차 콘솔 `LEA-`·`error`·`exception` 0. 1회차 LEA-2007 23줄은 테스트 방식 부산물(아래) |
| 공통-3 | 바꾼 값 원복 | 통과 | 모든 값은 메모리 주입, 끝난 뒤 Maker stop(저장 호출 없음) |
| 추가 | `MainPanel.SideTabsDisabled` 실행 중 값(9절) | 확인 | 클라 `T side=true` → 판 안 장비 강화 화면은 닫혀 있음, 1-2 65레벨·은총 Enhance 판정 그대로 |
| 추가 | 마지막 수정(`shop roll tier` 로그) | 통과 | `epic > 0 and t > 1`일 때만 찍힘(합 0 리롤은 로그 없음). 유물 RL24 보유 계정은 2등급 이상 카드마다 1줄씩 찍힌다(기본 `epic=2.0`) — 동작 문제 아님 |

### 테스트 중 수정
| 파일 | 내용 | 재확인 |
|---|---|---|
| `RootDesk/MyDesk/Account/AccountUILogic.mlua` (`Refresh`의 레벨별 효과 줄) | 줄 글자를 화면 파일에 구운 값 대신 `_AccountRules:RewardText(i)`로 매번 다시 넣음(2줄). 보상 표가 바뀌어도 화면이 따라감 | stop → refresh → 빌드 error 0 → play, 15·50·65·75·95 글자 로그와 스크린샷 |

### 테스트 방식 부산물 (실패 아님)
- 1회차 `[LEA-2007] 'cfg' 인덱싱 불가`(`PlayerPet.Cfg` ← `PetUILogic.Refresh`) 23줄, 02:54:10 1초 동안. `maker_execute_script`가 아주 느리게 돌아(줄당 약 1초) `PetUILogic.Open → LoadTables`가 `_T.pets`만 채운 채 멈춘 사이 `OnUpdate`의 `Refresh`가 `_T.cfg`(nil)를 읽은 것. 실제 탭 클릭은 한 프레임에 끝나 재현되지 않음. 원하면 `PlayerPet.LoadTables`에서 `_T.cfg = {}`를 `_T.pets` 대입보다 먼저 두면 막힘(미적용).

### 관찰 (이번 범위 밖, 기록만)
- 돌파 카드 설명이 단어 중간에서 줄이 꺾인다(UI-Design-System §14-22): `콤보 최대에서 발동하면 파티 피해 / 증가 10% → 16%`, `강화된 레이징 블 / 로우 이펙트`, `(최 / 대 2번 더)`. 돌파 표 설명 글자 문제로 이번 변경과 무관.
- 각인 오른쪽 `해금 조건` 줄은 5단 칸에서 두 줄(기존 문구, 이번 변경 아님).
- 돌파 상점에서 리롤 버튼이 비활성이어도 가격 `0`이 초록으로 보인다(활성 여부는 버튼 어둡기로 구분됨).
- 5-C 수치 감각의 돌발 미션 "+15%p(+루트 5)"는 실제 표 기준 각인 두 칸 합 30 + 루트 5 = 35%p(`TalentRunData MysteryUp=35`).

### 미확인
- 없음. "무료 리롤!" 알림 글자는 `hit=true` 로그로만 확인(화면 캡처 안 함).

---

## 2차 구현 기록

(개발자 에이전트, 2026-12-10 03:12~03:35. 오케스트레이터 지시 4건: 슬롯 단계 보상 17줄, 상점 카드 효과 글자 줄바꿈, 돌파 상점 리롤 비활성 색, 펫 표 읽는 순서. 질문 없이 권장안으로 정함. Maker 플레이 2회. 커밋 안 함.)

### 결정: 슬롯 단계 보상 17줄 (5-H 초안 대체)
5-H 초안(5·25단계 = 판 시작 강화 +1, 10단계 = 부위 능력치)은 5부위가 같은 모양이라 부위 고르는 재미가 없고, 상점 판 경제와도 무관했다. 지시대로 **부위마다 성격을 나누고**, `Bonus()`로 실제 읽히는 기존 키만 썼다(새 키·새 코드 0, 표 행 교체만). 수치는 각인·축복보다 작게.

| 부위(성격) | 5단계 | 10단계 | 25단계 | 그 밖 |
|---|---|---|---|---|
| 무기 (공격) | `AtkPct` 2 공격력 +2% | `AtkPct` 3 공격력 +3% | `AtkPct` 5 공격력 +5% | — |
| 투구 (체력·성장) | `HpPct` 3 최대 체력 +3% | `ShopXpUp` 1 상점 레벨업 경험치 +1 | `HpPct` 5 최대 체력 +5% | 30단계 `FloorHeal`(읽는 곳 없음) → `ClearHeal` 3 스테이지 클리어 시 체력 3% 회복 |
| 옷 (방어·저축) | `DefPct` 5 방어력 +5% | `PiggyGrowUp` 1 저금통 불어남 +1 | `InterestMax` 1 이자 상한 +1 | — |
| 장갑 (행운) | `GoldLuck` 1 리롤 황금 진열 확률 +1%p | `GoldStageUp` 1 클리어 진열 황금 확률 +1%p | `ShopDiscount` 5 무료 리롤 확률 +5% | — |
| 망토 (메소) | `MesoPct` 3 메소 획득 +3% | `MesoPct` 3 메소 획득 +3% | `StageMeso` 1 스테이지 클리어 메소 +1 | 15단계 `MesoPct` 10 → 5 |

- 그대로 둔 줄: 15·30단계 전투 키 8줄(무기 `EliteDmg`·`DefIgnore`, 투구 `KillHeal`, 옷 `DmgReduce`·`EliteReduce`, 장갑 `CritHeal`·`Crit`, 망토 `Evade`), 20단계 `SlotStartEnh` 5줄(살아 있음), Shoes 6줄(부위 없음, 무해).
- 망토 만렙 메소 획득 합 11% → 클리어 기본 5메소 기준 평균 +0.55. `StageMeso` 1은 판당 약 +30(판 수입 약 300의 10%)이라 늦은 25단계에만 뒀다.
- 판 밖 재화(금색 메소·다이아) 수식 불변(`MesoPct`·`StageMeso`는 판 안 클리어 메소에만).
- 저장 호환: 슬롯 저장은 부위별 단계(장착 장비 단계 → `EquivLevel`)라 형식 그대로, 효과만 표에서 다시 계산(`PlayerGear.MileData`).
- 슬롯 화면 설명 글자: 표 `Desc`는 `SlotUILogic.LoadTables`가 읽기만 하고 **지금 어느 화면에도 그리지 않는다**(코드 검색 결과). 그래도 새 설명은 옛 글자 길이 이하로 맞췄다(가장 긴 줄 "스테이지 클리어 시 체력 3% 회복" 17자 ≤ 옛 "무기 강화 성공 시 10% 확률로 +2강" 21자).

### 바꾼 파일
| 파일 | 내용 |
|---|---|
| `RootDesk/MyDesk/Data/SlotMilestoneTable.csv` | 위 17줄(Slot·Level 그대로, Type·Value·Desc만) |
| `RootDesk/MyDesk/Tower/RunShopUILogic.mlua` | 새 `WrapTag(e, text)`: 카드 효과 글자(`Tags`)가 한 줄 폭(`칸 너비 / (TagOneLineSize × 0.95)`, 지금 23자)에 안 들어가면 직접 두 줄로. `" · "` 자리를 먼저 보고(두 줄 모두 한 줄 폭 안이거나 띄어쓰기 자리보다 나으면), 아니면 가운데에 가장 가까운 띄어쓰기(앞뒤가 `·`인 띄어쓰기 제외 → 둘째 줄이 `·`로 시작하지 않음). 글자 수는 색 태그(`<color=…>`)를 뺀 보이는 글자로 셈. `DrawCard`에서 `FitTags` 다음에 호출(한 줄 칸 판정은 원래 글자로 그대로). 돌파 상점 리롤 가격 초록은 `breakReroll and not goldFx`(실제로 누를 수 있을 때)만, `SetBtn` 비활성 글자 알파 0.4 → 0.35(공용 버튼 규칙). `[VRF] shop tag wrap cap= -> a / b`(글자마다 1번), `[VRF] shop break reroll cost view green= rerolls=` |
| `RootDesk/MyDesk/Character/PlayerPet.mlua` | `LoadTables`에서 `PetConfig`(`_T.cfg`) 읽기를 `_T.pets` 대입보다 앞으로(LEA-2007 방지) |
| 문서 | 이 문서, `Archive/As-built.md`, `Docs/Run-Shop-Redesign.md`, `Docs/README.md` |

- `.ui` 변경 없음, 새 설정 키 없음.

### Maker 확인 (플레이 2회, 디버그 판 `DebugStartFloor(1)`, 저장 호출 0)
| 항목 | 결과 |
|---|---|
| 빌드 | 두 번 모두 `maker_build_logs` error 0. 새 경고는 `WrapTag`의 `utf8.len` 다중 반환 LWA-1111 1건(기존 `TarotLogic.WrapDesc`와 같은 종류, 무해) |
| 콘솔 | 두 번 모두 `LEA-`·`error`·`exception` 0. 펫 표 `[VRF] pet tables pets=23 gachaLv=10 cfgTicket1=300` |
| 슬롯 효과(실제 단계 값 주입) | `PlayerGear:MileData({Weapon=25, Cap=30, Coat=25, Glove=25, Cape=25})` 결과를 `m._T.slotBonus`에 메모리로만 넣음(저장·`debugBonus` 안 씀). `mile bonus … AtkPct=10,StageMeso=1,ShopXpUp=1,HpPct=8,ShopDiscount=5,GoldStageUp=1,ClearHeal=3,GoldLuck=1,DefPct=5,InterestMax=1,MesoPct=11,PiggyGrowUp=1`. `Bonus` 전 → 후: `AtkPct 10→20, HpPct 10→18, DefPct 0→5, MesoPct 12→23, StageMeso 0→1, InterestMax 0→1, PiggyGrowUp 0→1, ShopXpUp 0→1, GoldLuck 0→1, GoldStageUp 0.4→1.4, ShopDiscount 5.5→10.5, ClearHeal 5→8`. 클리어 `m:ShopStageClear(false)` → `shop stage meso pct=23.0 add=1.38 got=1`, `shop stage clear base=7 … cap=11`(기본 5 + `StageMeso` 1 + 메소 획득 1, 이자 상한 10 → 11), 저금통 다음 불어남 4(3 + 1). 클라 `shop interest view … cap=11` |
| 카드 글자 줄바꿈 | H22 돌파 상점(`m._T.breakLv["H22"]=9`, `ExtraPick` 100으로 3장): `콤보 최대에서 발동하면 파티 / 피해 증가 10% → 16%`, `지속 중 히어로 공격 적중 / 시 30% 확률로 자상 1중첩`, 짧은 `지속 중 재발동 확률 +10%p`는 한 줄 그대로. 능력치 카드 `치명타 확률 +2%`(색 태그 포함)는 1회차에 잘못 두 줄로 나뉘어 → 색 태그 빼고 세도록 고침 → 2회차 한 줄. `output/verification/dead_effects/2_break_card_wrap_reroll_off.png`, 확대 `2_break_card_wrap_zoom.png` |
| 리롤 비활성 색 | `Rerolls=0` → `green=false`, 가격 0이 흐린 처음 색. `Rerolls=2` → `green=true`, 초록 0·버튼 활성. `2_reroll_cost_off_vs_on.png`(왼쪽 비활성·오른쪽 활성), 전체 `2_break_reroll_on.png` |
| 끝 | Maker stop |

### 테스트가 쓸 디버그 방법
- 슬롯 단계 효과: 서버 `g = 유저:GetComponent("script.PlayerGear")`, `m._T.slotBonus = g:MileData({ Weapon = 25, Cap = 30, Coat = 25, Glove = 25, Cape = 25 }).bonus` 뒤 `m:Bonus(키)` / `m:ShopStageClear(false)`. 단계를 낮추면(예: 모두 5) `AtkPct`·`HpPct`·`DefPct`·`GoldLuck`·`MesoPct`만 더해짐.
- 줄바꿈: 돌파 상점 열기(1차 방법) → 클라 `[VRF] shop tag wrap`.

### 알려진 한계
- 경제 키(`MesoPct`·`StageMeso`·`InterestMax`·`PiggyGrowUp`·`ShopXpUp`·`GoldLuck`·`GoldStageUp`·`ShopDiscount`)와 `AtkPct`·`HpPct`·`DefPct`·`ClearHeal`은 **1칸(파티 대표) 장비 단계** 기준으로 파티 전체에 한 번 들어간다(`_T.slotBonus` = `GearRunData().party.bonus`). 2·3칸 장비 단계는 이 키들에 영향 없음(칸별 차이 `SlotMileDelta`는 `Evade`·`DmgReduce`·`EliteReduce`·`DefIgnore`·`Crit`·`EliteDmg`만). 의도된 단순화로 둔다.
- 줄바꿈은 두 줄까지만 직접 나눈다. 50자 넘는 돌파 설명(예: H10_B5)은 두 줄로 나뉜 뒤 BestFit이 글자를 줄인다. 가운데 띄어쓰기를 고르므로 "적중 / 시"처럼 짧은 말이 다음 줄로 넘어갈 수는 있다(단어 중간 꺾임은 없음).
- 장비 강화 화면이 닫혀 있어 `SlotEnhRate`·`SlotCostDown`·`SlotDoubleEnh` 읽는 코드(`PlayerGear.MileData`·`TowerRunManager`)는 남아 있지만 표에서 키가 사라져 0(무해).


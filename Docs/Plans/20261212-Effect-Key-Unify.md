> 최신 기준: 2026-12-22 · 상태: **현재 유효 — 효과 키 기준표** · 작성: 개발자 에이전트
> 새 표·코드에 효과 키를 넣을 때 이 표의 "남긴 키"만 쓴다. 아래 "없앤 키"는 표·코드 어디에도 남아 있지 않다.

# 효과 키 통일 (같은 뜻 = 한 키)

## 1. 통일표

| 남긴 키 | 없앤 키 | 어디서 | 단위·적용 | 값 처리 |
|---|---|---|---|---|
| `EliteDmg` | `BossDmg` (펫 P12 반반) | `PetTable.csv` | 정예·보스에게 주는 피해 +%. 보스도 `MonsterElite = true`라 정예 피해는 보스에도 들어간다. 옛 `BossDmg`는 보스에게만이었다 → **정예·보스로 넓힘** | 수치 그대로(5 → 20). 설명 "보스 피해" → "정예·보스 피해" |
| `MesoPct` | `MesoGainPct` (펫 P20 눈냥냥) | `PetTable.csv` | 판 안 메소 획득 %. 원래도 `Bonus("MesoPct")`에 더해지던 같은 값 | 그대로(5 → 20) |
| `ClearHeal` | `ClearHealPct` (펫 P18 세레나), `StageHeal` (축복 샘·층의 기운 탐욕) | `PetTable.csv`·`BlessTable.csv`·`FloorRuleTable.csv` | 단위가 달랐다: `ClearHeal` = 최대 체력 %p를 더 회복, 옛 두 키 = 기본 클리어 회복(`StageClearHealPct` 15%)의 배율 +%. **기본 15% 기준으로 %p로 환산** | 세레나 20~80% → **3~12** · 샘 +50% → **+7.5** · 탐욕 −50% → **−7.5** |
| `CdReduce` | `RelicCd` (유물 RL07 새털 구름) | `RelicTable.csv` | 스킬 재사용 대기시간 −%. 전투 3종이 따로 더하던 값 | 그대로(4). 하한 0.2배 유지 |
| `Crit` | `CritRate` (장갑 장비 능력치 이름) | `EquipTable.csv` `Stat` 열 | 치명타 확률 %p. 코드는 `Stat` 열을 읽지 않고(부위로 판단) 장갑 값을 `Bonus("Crit")`과 바로 더한다 → 같은 단위·같은 자리 | 이름만 |
| `Acc` | `Accuracy` (망토 장비 능력치 이름) | `EquipTable.csv` `Stat` 열 | 명중 %. 망토 값 + `Bonus("Acc")` → 같은 단위 | 이름만 |

### 바뀐 합산 (빠짐·이중 합산 없음)
- **정예·보스 피해**: `ActorHitDamage`의 `if MonsterBoss then + PetEffect("BossDmg")` 줄 삭제. 펫 `EliteDmg`는 이미 `AccessoryBonus(actor,"EliteDmg")` → `PetActorBonus` 경로로 정예(보스 포함) 타격에 더해진다. `PlayerHitDamage`(메인 단독 타격)는 원래도 펫 값을 쓰지 않았다(피에르와 같음).
- **메소**: `Bonus("MesoPct")`가 `PetEffect("MesoPct")`를 더한다. `AccessoryBonus`는 `MesoPct`를 펫 경로에서 빼므로 이중 합산 없음.
- **클리어 회복**: 두 번 나뉘어 있던 회복(기본×배율, 유물 `ClearHeal`)을 한 번으로: `회복% = max(0, StageClearHealPct + Bonus("ClearHeal"))`. `Bonus`에 `PetEffect("ClearHeal")`을 더했고, 축복·층의 기운은 원래 `Bonus` 안의 `RuleVal`로 들어온다. 유물·각인·슬롯 단계 `ClearHeal`은 그대로.
- **쿨타임**: `AccessoryBonus(actor,"CdReduce")`가 각인 값(`TalentValue`) 대신 `Bonus("CdReduce")`(각인 + 유물 + 디버그, 현재 다른 출처 없음)를 더한다. 전투 3종은 `math.max(0.2, 1 - AccessoryBonus(...,"CdReduce")/100)`만 쓴다. 각인 값은 `Bonus` 안에 있으므로 따로 더하지 않는다.

### 환산 때문에 달라지는 점 (의도된 작은 차이)
- 세레나·샘이 탐욕과 같이 걸리면 예전엔 곱(15×1.8×0.5=13.5), 지금은 합(15+12−7.5=19.5). 하나씩만 걸리면 같다(세레나 10레벨 27%, 샘 22.5%, 탐욕 7.5%). 탐욕 + 유물은 예전·지금 모두 7.5+5=12.5.
- `StageClearHealPct`를 0으로 끄면 예전엔 세레나·샘이 효과 없었고, 지금은 그 %p만큼 회복한다(유물처럼).
- 기본 회복(`RunConfig StageClearHealPct`)을 바꾸면 환산값(3~12·7.5)은 자동으로 따라가지 않는다. 바꿀 때 이 표도 같이 본다.

## 2. 남긴 비슷한 키와 이유 (건드리지 않음)

| 키 | 비슷한 키 | 남긴 이유 |
|---|---|---|
| `Undying` (장신구 영혼·데이브레이크 펜던트) | `LastStand` (각인·각인석) | 장신구는 `AccessoryBonus` 경로로 **구성원마다 각자** 판마다 1번(`_T.accUndying[칸]`), `LastStand`는 **메인만** 판마다 1번(`_T.lastStandUsed`) + 다른 연출. 합치면 버팀 횟수·대상이 바뀐다 |
| `Undying` (스킬 불사·돌파 불굴, `Bonus` 경로) | 장신구 `Undying` | 키 이름은 같지만 경로가 다르다(스킬은 `Bonus`, 장신구는 `AccessoryBonus` → 서로 섞이지 않음). 스킬 쪽은 **층마다** 1번(`undyingUsed`가 층 시작에 초기화). 사용 횟수 규칙이 달라 그대로 |
| `ReviveHpPct` (펫 쁘띠 데스) | `Undying`·`LastStand` | 버팀(쓰러지기 직전 체력 남김)이 아니라 **파티 전멸 후 전원 부활**(`TryPetRevive` → `ReviveDownedPct`). 동작이 다름 |
| `ClearHeal` | `KillHeal`·`BossHeal`·`HitHeal`·`CritHeal` | 회복 시점(처치·정예 처치·피격·치명타)이 다름 |
| `CdReduce` | `CooldownPct` (스킬 별 옵션) | 별 옵션은 **그 스킬 하나만** −%. 범위가 다름 |
| `Crit` | `CritChance`·`StarCrit` (스킬 별 옵션) | 그 스킬 하나만 |
| `RelicMana` (유물 마나 획득) | `UltGainPct` (궁극기 충전량) | 마나(스킬 자원)와 궁극기 게이지는 다른 자원 |
| `MesoPct` | `StageMeso`·`MesoGain`·`GoldMesoPct`·`MysteryGain` | 고정 메소 +N / 즉시 지급(거래) / 금색 메소(판 밖) / 보물 상자 — 대상·단위가 다름 |
| `GoldStageUp` | `GoldLuck` | 클리어 진열 vs 리롤 진열의 황금 확률 — 시점이 다름 |
| `DotDmg` | `StatusDmg`·`BurnPct`·`DotPct` | 지속 피해 자체 / 상태 이상 적에게 주는 모든 피해 / 각인 화상 수치 / 스킬 별 옵션 화상 |
| `DmgReduce` | `EliteReduce` | 모든 피해 vs 층 보스에게 받는 피해 |
| `Evade` | `HitNullify` | 회피(반격 `EvadeCounter` 연동) vs 공격 무효(따로 굴림) |
| `GearPotTable` 옵션 Id `BossDmg`·`BossDmg2` | — | **효과 키가 아니라 저장되는 잠재 줄 Id**(`Stat` 열은 이미 `EliteDmg`). 바꾸면 저장된 잠재가 다시 뽑히므로 그대로 |

## 3. 저장 데이터 호환
- 없앤 키가 계정 저장에 문자열로 들어가는 곳이 없다: 펫·유물·각인·축복은 Id로 저장, 장비 잠재는 옵션 Id(`OptId`)로 저장(효과는 표의 `Stat`), 은총 옵션 표·장신구 보조 옵션 표에는 없앤 키가 원래 없었다. → 변환 코드 불필요.

## 4. 바꾼 파일
- 표: `RootDesk/MyDesk/Data/PetTable.csv`(P12·P18·P20) · `RelicTable.csv`(RL07) · `BlessTable.csv`(Fountain) · `FloorRuleTable.csv`(Greed) · `EquipTable.csv`(장갑 `Crit`, 망토 `Acc` 각 10줄). `.userdataset`은 그대로(열 이름 변경 없음, 값만 → Maker refresh로 반영 확인).
- 코드: `RootDesk/MyDesk/Tower/TowerRunManager.mlua`(`Bonus`·`AccessoryBonus`·스테이지 클리어 회복·`ActorHitDamage`) · `JobCombat.mlua`·`HeroCombat.mlua`·`BishopCombat.mlua`(쿨타임 한 줄씩).
- 문서: `Docs/Pet/Pet-Spec.md`(반반·세레나·눈냥냥 줄) · `Docs/Combat/Stat-Redesign-Spec.md`(Accuracy·BossDmg) · `Docs/Stage-Route-Portal-Design.md`(RelicCd) · `Docs/Agents/Team-Handbook.md`(5절 기준표 위치). `Docs/Plans/` 옛 문서는 이력이라 그대로. `Docs/Run-Shop-Redesign.md` 2-1절에는 없앤 키가 없었다.

## 5. 확인 결과 (Maker, 2026-12-12)
- 순서: stop → 4초 → refresh → 10초 → 빌드 로그 → play → 서버 스크립트 값 주입 → stop. 저장 호출 없음.
- 빌드 로그 Error 1건 = `AccGachaUILogic.mlua` `SayIntro`의 `LEA-1102 void Say(string s)` — **이번 작업과 무관**(작업 전부터 다른 작업으로 수정 중이던 파일, 이번에 바꾼 4개 `.mlua`에는 오류 없음). 이번 실행 콘솔 error·LEA 0건.
- 표 반영(refresh만으로 됨, `.userdataset` 수정 불필요): `[VRF] unify data P12=EliteDmg P18=ClearHeal/12 P20=MesoPct RL07=CdReduce Fountain=ClearHeal/7.5 Greed=ClearHeal/-7.5`
- 합산(다른 출처 0으로 비우고 넣음):
  - 펫 `EliteDmg` 20 → `AccessoryBonus(EliteDmg)=20`, `Bonus(EliteDmg)=0`(이중 합산 없음). 펫 `MesoPct` 20 → `Bonus(MesoPct)=20`.
  - 유물 `CdReduce` 4 + 각인 `CdReduce` 3 → `AccessoryBonus(CdReduce)=7`(쿨 배율 0.93), `Bonus(RelicCd)=0`. 유물 100 → 배율 **0.2**(하한 유지).
  - 펫 `ClearHeal` 12 + 축복 샘 7.5 → `Bonus(ClearHeal)=19.5`, 회복 34.5%. 탐욕 −7.5 추가 → 12, 회복 27%.
- 디버그 판(1층, 비숍 포함 파티, 펫 `ClearHeal`=12 주입): 스테이지 클리어마다 `[VRF] stage clear heal pct=32.0 base=15.0 bonus=17.0`(펫 12 + 계정 쪽 `ClearHeal` 5) 한 번씩만 — 예전 두 번째 회복 줄 없음. 전투 중 쿨타임 경로(Job/Hero/BishopCombat) 오류 없음.

## 6. 테스트가 쓸 디버그 방법
- 서버 `m = _EntityService:GetEntityByPath("/maps/OrbisTower"):GetComponent("script.TowerRunManager")`, `u` = 유저 엔티티.
- `m._T.petRun = { eff = { EliteDmg = 20, MesoPct = 20, ClearHeal = 12 }, pets = {}, atkPct = 0 }` → `m:AccessoryBonus(u,"EliteDmg")`, `m:Bonus("MesoPct")`, `m:Bonus("ClearHeal")`.
- `m._T.relic = { CdReduce = 4 }` → `m:AccessoryBonus(u,"CdReduce")`(각인 값 포함).
- 클리어 회복 실측: `DebugStartFloor(1)` 뒤 `[VRF] stage clear heal pct= base= bonus=`.

## 3. 출처에 따라 계산 자리가 다른 키 — `AtkPct` (2026-12-22 성장 체감 개편 B)

키 이름·표 값·툴팁 문구("공격력 +N%")는 그대로다. 바뀐 것은 **더해지는 자리**다(`TowerRunManager.ActorAtk`, 축 공용 식 `Account/PowerCalc.mlua`).

| 출처 | 뜻 | 계산 |
|---|---|---|
| 판 밖 7축: 장비(슬롯 단계 보상 `_T.slotBonus` + 잠재 `PotBonus`) · 장신구(3칸 + 세트) · 유물 · 축복 · 특성(판 시작 `TalentRunData` 값 `_T.talentOutAtk`) · 펫 · 캐릭터 레벨 효과(`CharLevelEffectTable`) | **축 안 증가** | 같은 축끼리 더한 뒤 축 배율 = 1 + R × 합/100, 축끼리 곱한다(`OutMul`). R = `RunConfig.OutAxisRate` 0.42, 레벨 효과 축만 `OutAxisRateList` `Level=1` |
| 판 안: 직업 스킬·층 장비·거래·저주·층의 기운·판 안 축복 카드·탐욕·여신·상점 능력치 카드·버프·`WeaponEnhAtk`·판 중 조건부 특성(`TalentPartyApply` 등)·디버그 | **판 안 증가**(옛 뜻 그대로) | 한 바구니로 더해 (1 + 합/100) |
| 계정 `AccountAtk`, 캐릭터 차수 `CharTierTable.AtkPct` | 이미 곱(추가) | 판 밖 기본 공격력 `A0`에 곱해져 있음 |

- 구성원 공격력 = `A0` × (1 + 판 안 % 합/100) × `OutMul` + 체력→공격 전환(`HpToAtk`). 판 안 % = 옛 합(`Bonus("AtkPct")` + `GoddessBonus`) − 7축 몫이라 빠짐·이중 합산이 없다(`OutAxes(actor)`).
- `OutAxisOn` 0이면 옛 합산 식(되돌리기·비교용).
- 새 판 밖 공격력 효과를 만들 때: 위 7축 중 하나의 출처면 그 축에 들어가고, 새 축은 `PowerCalc.AxisKeys`·`TowerRunManager.OutAxes`에 같이 추가해야 로비 전투력과 판 안 피해가 같은 식이 된다.
- `AtkPct` 외 키(Crit·HpPct·DefPct 등)는 바뀌지 않았다(축별 곱 없음).

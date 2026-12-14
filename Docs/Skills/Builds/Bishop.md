> 최신 기준: 2026-12-09 · 상태: 기획안 (코드·실제 표 미반영). 공통 지시 `_BRIEF.md`.
> 표: `Bishop-breaks.csv`(돌파 42) · `Bishop-builds.csv`(빌드 5). 적용할 때 `Data/SkillBreakTable.csv`의 비숍 7개 스킬 줄을 이 CSV로 바꾼다(Build·Status 열은 기획용, 실제 표에는 빼거나 새 열로).

# 비숍 — 빌드 중심 돌파 개편

비숍 스킬 7개(`CharSkillPoolTable`): 액티브1 엔젤레이 `B06` · 액티브2 디바인 퍼니시먼트 `B15` · 액티브3 헤븐즈 도어 `B10`(쿨마다 자동) · 패시브1 홀리 워터 `B31` · 패시브2 리저렉션 `B32` · 패시브3 어드밴스드 블레스 `B11`(쿨마다 자동) · 궁극기 프레이 `B12`(게이지).

## 0. 코드 확인 결과 (파티·아군 선택)

| 항목 | 코드 근거 | 내용 |
|---|---|---|
| 최대 편성 인원 | `TowerRunManager.LoadFormation` · `Actors()` | **3명.** 구성원 1(직접 조작, `_T.player`) → 2(`Mate(1)`) → 3(`Mate(2)`). 같은 직업 중복 없음, 빈 칸은 남은 직업으로 채운다 → 실제 판은 항상 3명. |
| 편성 칸 번호 | `ActorSlotNo(actor)` | 메인 1, 동료 `MateIndex + 1`(2·3). 장비·잠재능력도 이 번호를 쓴다. |
| 지금 회복 대상 | `LowestAlly()` | 쓰러지지 않은 파티원 중 **체력 비율이 가장 낮은 1명**(엔젤레이·성배 즉시 회복·빛 구체). |
| 지금 버프 | `AddBuff(tag,key,…)` → `SkillValue`·`Bonus` | **파티 전체 공용 합계.** 구성원 1명에게만 거는 시간제 버프 경로는 없다. |
| 구성원별 능력치 통로 | `GoddessBonus(actor, effect)` (여신·상점 능력치 카드·장신구) | `ActorAtk`(AtkPct), `ActorCrit`(Crit), 공격 간격(Speed), `ActorDefense`(DefPct), 몬스터 공격 받는 피해(DmgTaken, 대상 = `PickTarget` 결과)가 이미 이 값을 구성원별로 읽는다. → **④번 빌드는 이 통로에 시간제 버프를 더해 구현**(신규 함수 1개). |
| 보호막·막기·무적 | `AddShield(e,amt)` · `ShieldOf(e)` · `AddBlockFor` · `AddGuard(e,sec)` | 모두 구성원별. |

### ④ 수호천사의 대상 규칙: "가호 대상"
1. **비숍 자신을 뺀, 쓰러지지 않은 파티원 중 공격력(`ActorAtk`)이 가장 높은 1명.** 같으면 편성 칸 번호가 앞인 사람(1 → 2 → 3).
2. **스테이지마다 한 번 정한다**(키 = `Floor*1000 + Stage`가 바뀐 뒤 첫 판정). 그 스테이지 동안은 버프로 공격력이 바뀌어도 바꾸지 않는다.
3. 대상이 쓰러지면 **즉시 같은 규칙으로 다시 정하고**, 되살아나도 그 스테이지는 새 대상을 유지한다.
4. 비숍만 살아 있으면 비숍 자신.
5. ④번 돌파(아래 표 Build 4)를 하나라도 얻었을 때만 정하고 표시한다. 표시는 대상 몸에 디바인 프로텍션 `repeat` 반복(글자 없음).
- 공격력 기준으로 정한 이유: 이 빌드는 "딜러 한 명을 키운다"가 목적. 첫 칸 기준은 직접 조작 캐릭터가 비숍이면 의미가 없고, 체력 낮은 사람 기준은 대상이 계속 바뀌어 "1명 몰아주기"가 성립하지 않는다.

## 1. 빌드 5개

| # | 이름 | 한 줄 정체성 | 핵심 장치 | 보상 | 약점·대가 | 아이콘 |
|---|---|---|---|---|---|---|
| 1 | **성배의 수호** | 성수를 성배로 바꿔 파티를 지키는 정통 치유사 | 성수 → 성배(홀리 워터) 자주·싸게 소환, 회복이 넘치면 보호막 | 성배 한 번에 파티 회복 + **성스러운 막**(보호막)이 겹겹이 쌓임. 리저렉션을 아낄 수 있어 오래 버틴다 | 딜이 가장 낮다. 보호막은 최대 체력 20%까지만 쌓임 | `B31` 홀리 워터 |
| 2 | **축복과 낙인** | 아군은 강하게, 적은 약하게 | 블레스 유지 + **신성 낙인**(몬스터가 받는 피해 +15%) | 블레스 중 파티 공격력·공속 + 낙인 걸린 적에게 추가타·즉사 | 회복 돌파가 없다. 블레스·낙인 시간이 끊기면 약해짐. 낙인은 앞 몬스터 하나 기준 | `B11` 어드밴스드 블레스 |
| 3 | **벤전스** | 치유의 빛을 심판의 빛으로 | **심판의 빛**(회복을 버리고 피해로) + 성수를 디바인 퍼니시먼트에 몰아 쓰기 | 비숍 자신의 피해가 크게 오른다(엔젤레이 타당 +40%, 성배가 포탑이 됨, 성수 15개 대타) | **회복 대폭 감소**: 심판의 빛은 그 스킬 회복이 0, 벤전스 오브 엔젤은 모든 회복·보호막 −60% | `B15` 디바인 퍼니시먼트 |
| 4 | **수호천사** | 한 사람을 위한 천사 | **가호 대상**(공격력 1위 아군) 1명에게 회복·버프·보호·부활 집중 | 가호 대상 공격력 최대 +60%·공속·무적·추가 부활 → 그 딜러가 판을 끝낸다 | 나머지 파티원은 블레스·엔젤레이 회복을 못 받는다. 가호 대상이 쓰러지면 흐름이 끊김 | `B06` 엔젤레이 |
| 5 | **기적** (기획자 제안) | 쓰러질수록 강해지는 파티 | **기적**: 아군이 쓰러짐을 이겨낼 때마다(헤븐즈 도어 버팀·리저렉션·일으키기) 1개, 층 동안 유지, 최대 5 | 기적 1개당 파티 피해 +6%(최대 +30%), 디바인 퍼니시먼트 +15%, 헤븐즈 도어 메아리 | 기적이 쌓이기 전(층 초반)은 약하다. 위기를 넘겨야 강해지는 위험한 운영. 층이 바뀌면 0 | `B32` 리저렉션 |

- 같은 이름 규칙: 보호막 = **성스러운 막**, 몬스터 받는 피해 증가 = **신성 낙인**, 회복을 피해로 = **심판의 빛**, 가호 대상 전용 = **가호의 ~**, 부활 횟수 연계 = **기적**.

## 2. 스킬별 돌파 6개

Status: KEEP = 기존 효과 그대로 · CHANGED = 기존 코드 조금 수정 · NEW = 새 효과.

### 엔젤레이 `B06`
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| B06_B1 | 심판의 빛 | 3 | 5 | NEW | 회복 없음, 대신 타마다 피해 +40% |
| B06_B2 | 연속 재발동 | 3 | 1 | KEEP | 재발동 확률 15% → 35% |
| B06_B3 | 천사의 은총 | 1 | 1 | KEEP | 회복 2% → 4% |
| B06_B4 | 은총의 메아리 | 1 | 3 | KEEP | 재발동할 때마다 성수 1 |
| B06_B5 | 가호의 빛 | 4 | 1 | NEW | 회복을 가호 대상에게만 2배로 |
| B06_B6 | 낙인의 잔향 | 2 | 7 | CHANGED | 신성 낙인 걸린 적에게 60%로 한 번 더 |

### 헤븐즈 도어 `B10`
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| B10_B1 | 신성 낙인 | 2 | 1 | NEW | 맞은 적이 받는 피해 +15% (8초) |
| B10_B2 | 기적 | 5 | 1 | NEW | 기적 1개당 파티 피해 +6% (최대 5) |
| B10_B3 | 가호의 막 | 4 | 1 | NEW | 가호 대상에게 최대 체력 30% 보호막 |
| B10_B4 | 리저렉션 | 5 | 5 | KEEP | 시전 시 쓰러진 파티원을 체력 50%로 일으킨다 |
| B10_B5 | 재발동의 탄력 | 3 | 3 | KEEP | 다른 스킬이 재발동할 때마다 쿨타임 2초 감소 |
| B10_B6 | 기적의 메아리 | 5 | 7 | CHANGED | 기적 3개 이상이면 끝난 뒤 60%로 한 번 더 |

### 어드밴스드 블레스 `B11`
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| B11_B1 | 리인포스 | 2 | 1 | KEEP | 파티 공격력 +15% → +24% |
| B11_B2 | 퍼시스트 | 2 | 1 | KEEP | 지속 15 → 22초 |
| B11_B3 | 가호의 축복 | 4 | 1 | NEW | 가호 대상에게만 효과 2배 |
| B11_B4 | 넘치는 은혜 | 1 | 5 | NEW | 지속 중 넘친 회복은 보호막으로 (최대 체력 20%까지) |
| B11_B5 | 신성 낙인 | 2 | 3 | NEW | 시전 시 앞 적이 받는 피해 +15% (지속 동안) |
| B11_B6 | 신속의 축복 | 2 | 7 | KEEP | 지속 중 파티 공격 속도 +10% |

### 프레이 `B12` (궁극기)
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| B12_B1 | 기적의 기도 | 5 | 1 | NEW | 시전 시 쓰러진 파티원을 체력 30%로 일으킨다 |
| B12_B2 | 끝없는 기도 | 2 | 1 | CHANGED | 지속 15 → 22초 |
| B12_B3 | 성스러운 막 | 1 | 5 | CHANGED | 시전 시 파티 전원 최대 체력 15% 보호막 (이름만 바꿈) |
| B12_B4 | 기도의 빛 강화 | 3 | 1 | KEEP | 기도의 빛 60% → 100%, 맞으면 마나 +1 |
| B12_B5 | 가호의 기도 | 4 | 3 | NEW | 지속 중 가호 대상 공격력 +30%, 공격 속도 +15% |
| B12_B6 | 응답받은 기도 | 1 | 7 | KEEP | 시전 시 파티 전원 체력 20% 회복 |

### 디바인 퍼니시먼트 `B15`
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| B15_B1 | 심판의 철퇴 | 3 | 1 | KEEP | 쓴 성수 1개당 피해 +20% |
| B15_B2 | 완전한 심판 | 3 | 5 | KEEP | 쿨타임 없음. 성수가 가득이면 최우선 시전 |
| B15_B3 | 최후의 심판 | 5 | 1 | NEW | 기적 1개당 피해 +15% |
| B15_B4 | 가호의 성역 | 4 | 1 | CHANGED | 시전 중 가호 대상도 무적 |
| B15_B5 | 홀리 워터 강화 | 3 | 3 | KEEP | 성수 최대 15 |
| B15_B6 | 낙인 처형 | 2 | 7 | CHANGED | 신성 낙인 걸린 적이 체력 15% 이하면 즉시 쓰러짐 (정예·보스 제외) |

### 홀리 워터 `B31`
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| B31_B1 | 가호의 성배 | 4 | 1 | NEW | 가호 대상 체력 75% 이하에도 발동, 즉시 회복 2배 |
| B31_B2 | 맑은 샘 | 1 | 1 | KEEP | 1초마다 회복 2% → 3% |
| B31_B3 | 아낌없는 성수 | 1 | 3 | KEEP | 성수 소모 3 → 2개 |
| B31_B4 | 심판의 빛 | 3 | 1 | NEW | 성수 3개면 발동, 회복 대신 1초마다 앞 적에게 80% |
| B31_B5 | 성스러운 막 | 1 | 5 | KEEP | 발동 시 파티 전원 최대 체력 8% 보호막 |
| B31_B6 | 성배의 용기 | 2 | 7 | KEEP | 발동 시 파티 공격력 +10% (5초) |

### 리저렉션 `B32`
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| B32_B1 | 완전한 부활 | 5 | 1 | KEEP | 되살리는 체력 40% → 70% |
| B32_B2 | 수호천사 | 4 | 1 | NEW | 가호 대상은 층마다 1번 더 체력 100%로 부활 |
| B32_B3 | 벤전스 오브 엔젤 | 3 | 1 | CHANGED | 비숍 피해 +10% → +40%, 회복·보호막 −60% |
| B32_B4 | 두 번째 기적 | 5 | 5 | KEEP | 층마다 1번 → 2번 |
| B32_B5 | 부활의 빛 | 1 | 3 | KEEP | 부활할 때 파티 전원 체력 15% 회복 |
| B32_B6 | 부활의 분노 | 5 | 7 | KEEP | 부활할 때 파티 공격력 +15% (10초) |

### 분포 점검
| 빌드 | 개수 | 흩어진 스킬 |
|---|---|---|
| 1 성배의 수호 | 9 | B06·B11·B12·B31·B32 |
| 2 축복과 낙인 | 9 | B06·B10·B11·B12·B15·B31 |
| 3 벤전스 | 9 | B06·B10·B12·B15·B31·B32 |
| 4 수호천사 | 7 | B06·B10·B11·B12·B15·B31·B32 |
| 5 기적 | 8 | B10·B12·B15·B32 |
- 상태: KEEP 21 · CHANGED 7 · **NEW 14**. 모든 스킬이 3~5개 빌드로 갈라진다.
- 서로 부딪히는 조합(의도된 선택): `B06_B1 심판의 빛` + `B06_B3`/`B06_B5` → 심판의 빛이 이긴다(회복 0). `B31_B4 심판의 빛`을 얻으면 `B31_B2`·`B31_B5`·`B31_B1`의 회복 부분은 의미가 없다(보호막·공격력 부분은 그대로).

## 3. 빌드별 "이 판에서 노리는 돌파 조합"

| 빌드 | 먼저 잡기 (Lv1) | 이어서 | 완성 모습 |
|---|---|---|---|
| 1 성배의 수호 | 엔젤레이 `천사의 은총`, 홀리 워터 `맑은 샘` | `아낌없는 성수`(Lv3) → 블레스 `넘치는 은혜`(Lv5) → `성스러운 막`(B31 Lv5 / B12 Lv5) | 성수 2개로 6초마다 성배, 성배·프레이마다 보호막, 넘친 회복도 보호막. 리저렉션 `부활의 빛`으로 마지막 보험 |
| 2 축복과 낙인 | 블레스 `리인포스`·`퍼시스트`, 헤븐즈 도어 `신성 낙인` | 블레스 `신성 낙인`(Lv3) → 프레이 `끝없는 기도` → Lv7 `낙인의 잔향`·`낙인 처형`·`신속의 축복` | 블레스 22초(쿨 30초) 동안 공격력 +24%·공속 +10%, 앞 적은 거의 항상 받는 피해 +15%, 낙인 적은 엔젤레이 추가타·15% 즉사 |
| 3 벤전스 | 리저렉션 `벤전스 오브 엔젤`, 홀리 워터 `심판의 빛`, 디바인 `심판의 철퇴` | 엔젤레이 `연속 재발동` → `홀리 워터 강화`(Lv3) → 엔젤레이 `심판의 빛`(Lv5)·`완전한 심판`(Lv5) | 회복은 거의 없고(성배는 포탑, 엔젤레이 회복 0, 나머지 −60%) 비숍 피해 ×1.27, 성수 15개를 디바인 퍼니시먼트에 몰아 쓴다. 생존은 앞줄과 헤븐즈 도어 버팀에 맡긴다 |
| 4 수호천사 | 엔젤레이 `가호의 빛`, 블레스 `가호의 축복`, 홀리 워터 `가호의 성배` | 헤븐즈 도어 `가호의 막`, 리저렉션 `수호천사`, 디바인 `가호의 성역` → 프레이 `가호의 기도`(Lv3) | 공격력 1위 딜러 한 명이 블레스 공격력 +30%·받는 피해 −20%, 프레이 중 +30%·공속 +15%, 회복 2배·보호막·추가 부활. 다른 두 명은 스스로 버텨야 한다 |
| 5 기적 | 헤븐즈 도어 `기적`, 리저렉션 `완전한 부활`, 프레이 `기적의 기도`, 디바인 `최후의 심판` | 헤븐즈 도어 `리저렉션`(Lv5), 리저렉션 `두 번째 기적`(Lv5) → Lv7 `부활의 분노`·`기적의 메아리` | 층 초반 위기를 넘길 때마다 기적이 쌓여 5개면 파티 피해 +30%, 디바인 퍼니시먼트 +75%. 쓰러짐 버팀 수단(헤븐즈 도어 15초 버팀, 리저렉션 2회, 헤븐즈 도어·프레이 일으키기)이 곧 화력 |

- 밸런스 기준(완성 기준 파티 전체 화력 체감): 2번 ≈ +45%(공격력 24% · 낙인 15% · 공속 10%, 유지율 70%), 3번 ≈ 비숍 개인 +60~80%(파티 기준 +25~30%), 4번 ≈ 대상 +60%(파티 화력 비중 40% 가정 시 +25%) + 생존, 5번 ≈ 기적 5개에서 +30%(층 초반 0), 1번 ≈ 화력 0 · 생존 최상. 어느 빌드도 다른 빌드의 1.5배를 넘지 않게 숫자를 잡았다.

## 4. NEW / CHANGED 구현 명세

줄 번호는 2026-12-09 `RootDesk/MyDesk/Tower/BishopCombat.mlua` 기준(전체 1910줄). `TowerRunManager.mlua`는 다른 작업으로 바뀌는 중이라 함수 이름으로만 적는다.

### 4-0. 공통 신규 장치 (먼저 만든다)

**(가) 가호 대상** — `BishopCombat`
- `method boolean GuardOn()`: `Has(B06,5) or Has(B10,3) or Has(B11,3) or Has(B12,5) or Has(B15,4) or Has(B31,1) or Has(B32,2)`.
- `method Entity Guardian()`: 0절 규칙. 상태 `_T.gKey`(=`mgr.Floor*1000+mgr.Stage`), `_T.gEnt`. 키가 바뀌었거나 `gEnt`가 무효·쓰러짐이면 다시 고른다: `mgr:Actors()` 순서대로 돌며 `e ~= self.Entity and not mgr:IsDown(e)`인 것 중 `mgr:ActorAtk(e)`가 **더 클 때만** 교체(같으면 앞 칸 유지). 없으면 `self.Entity`.
- 표시: `Tick`(1611)에서 0.2초 상태 갱신 때 `GuardOn()`이면 `Guardian()` 확인 → 대상이 바뀌면 이전 반복 이펙트 제거, 새 대상에 디바인 프로텍션 `effect` 1회 + `repeat` 반복(`PlayEffectAttached(..., true)`). 원본 `_Resources/Skill/_Canvas/231.img/skill/2311012/effect`(18f)·`repeat`(16f). RUID는 구현 때 msw-search로 찾는다.
- `[VRF] bishop guardian pick=<이름> atk=<값> key=<층*1000+스테이지> reason=stage|down`

**(나) 구성원 1명 시간제 버프** — `TowerRunManager`
- `method void AddActorBuff(Entity actor, string tag, string key, number value, number duration)`: `_T.actorBuffs[ActorSlotNo(actor)]`에 `{tag,key,value,t}` 저장(같은 tag 새로 고침) 후 `RecalcStats()`.
- `GoddessBonus(actor, effect)`의 `index > 0` 분기에 `ActorBuffSum(index, effect)` 합산. → `ActorAtk`·공격 간격(Speed)·`ActorCrit`·`ActorDefense`·몬스터 공격 받는 피해(DmgTaken, 음수 = 감소)에 자동 반영.
- 시간 감소: `TickSkills`의 버프 시간 감소 루프 옆에서 같이 줄이고 0이면 제거.
- `[VRF] actor buff slot=<번호> key=<키> v=<값> t=<초>`

**(다) 기적 중첩** — `BishopCombat`
- 상태 `_T.miracle`, `_T.miracleFloor`. `method void AddMiracle(string why)`: 층이 바뀌었으면 0으로 → `min(5, +1)`. `Has(B10,2)`면 `mgr:AddBuff("bishopMiracle", "PartyDmg", 6 * 기적, 9999, 0)`(층 바뀔 때 0으로 다시 걸기). 연출: 비숍 몸에 리저렉션 빛 `ResurrectAffRUID`(기존, 2321006 affected) 1회.
- 쌓는 시점 4곳: ① `ResurrectPct`(1847)에서 부활시킬 때, ② 매니저 `UseDeathWard`가 true일 때(헤븐즈 도어 버팀) → 매니저에서 `for h in Heroes() if h.JobId=="Bishop" then h:AddMiracle("ward")`, ③ `ApplyCast`의 `r.resurrect`(1198) 직전에 `mgr.PlayerDown or mgr:AnyMateDownAlive()`면, ④ `B12_B1` 일으킬 때.
- 기적은 돌파가 없어도 세되(코드 단순), 보상은 돌파가 있을 때만. HUD `UpdateStatus`(1882)에 기적 > 0이고 5번 돌파가 하나라도 있으면 `기적 N` 한 칸(기존 `성수 x/y`와 같은 방식).
- `[VRF] bishop miracle +1 why=<ward|res|revive|pray> n=<개수> floor=<층>`

**(라) 회복 배율·넘침 처리** — `BishopCombat`
- `method number HealMul()`: `Has(B32,3)`이면 0.4, 아니면 1.
- `method void BishopHeal(Entity e, number amount)`: `amount *= HealMul()`; `Has(B11,4) and On("B11")`이면 넘친 양 `over = max(0, ActorHp+amount−ActorMaxHp)`을 `mgr:AddShield(e, min(over, ActorMaxHp*0.2 − mgr:ShieldOf(e)))`(0 미만이면 생략); 그다음 `mgr:HealActor(e, amount)`.
- 바꿀 곳: `HealTo`(777) 본문, 직접 `HealActor`를 부르는 1390(피스메이커)·1505(B12_B6)·1544(인피니티)·1664(힐)·1809/1818(성배)·1874(B32_B5). 보호막 `AddShield` 호출(1256·1502·1802 및 새 B10_B3)도 `× HealMul()`.

### 4-1. 돌파별 명세

| OptionId | 발동 시점 | 수치 | 걸 곳 (함수·줄) | 이펙트 | `[VRF]` 확인 문구 |
|---|---|---|---|---|---|
| **B06_B1 심판의 빛** (NEW) | 엔젤레이 시전 계산 | `r.lowHeal = 0`, `bonus += 40` | `MakeCast` B06 블록(891~900). 기존 `if Has(B06,1) then hits = 4`(894)는 **삭제**(표 기본 5타보다 줄어드는 문제) | 기존 B06 타격 그대로 | `[VRF] bishop judge light B06 bonus=40 heal=0` |
| **B06_B5 가호의 빛** (NEW) | 엔젤레이 타마다 회복 | 대상 `LowestAlly` → `Guardian()`, 회복 ×2 (B06_B3과 곱: 8%) | `ApplyHit` 1384~1387: `r.guardHeal`이면 `Guardian()`에게 `HealTo(g, r.lowHeal*2)`. `MakeCast`에서 `Has(B06,5)`면 `r.guardHeal = true`(B06_B1이면 회복 0이 우선) | 기존 `HealAffectedRUID` | `[VRF] bishop guard heal B06 to=<이름> pct=<값>` |
| **B06_B6 낙인의 잔향** (CHANGED) | 엔젤레이 끝 | `mgr:IsVuln()`일 때만 `r.echo = 60` | `MakeCast` 899: `if Has(B06,6) and mgr:IsVuln() then r.echo = 60 end` | 기존 echo(1216) | `[VRF] bishop echo B06 vuln=true pct=60` |
| **B10_B1 신성 낙인** (NEW) | 헤븐즈 도어 타격 | 받는 피해 +15%, 8초 | `MakeCast` B10 블록(875)에서 `r.markPct=15, r.markSec=8` → `ApplyCast` 1199 근처 `mgr:HeroSetVuln(max(15, 현재), 8)`. 기존 `MarkTarget`(564)를 `MarkTarget(pct, sec)`로 넓혀 같이 쓴다 | 원본 디스펠 `231.img/skill/2311001/affected`(16f)를 몬스터 머리에 1회(RUID msw-search) | `[VRF] bishop holy mark pct=15 sec=8 src=B10` |
| **B10_B2 기적** (NEW) | 기적이 바뀔 때 | 기적 1당 파티 피해 +6%, 최대 5(+30%) | 4-0 (다) `AddMiracle` | 리저렉션 빛(기존) | `[VRF] bishop miracle buff partyDmg=<값>` |
| **B10_B3 가호의 막** (NEW) | 헤븐즈 도어 시전(ApplyCast) | 가호 대상 최대 체력 30% 보호막 (×HealMul) | `ApplyCast` ward 처리(1225) 옆: `if Has(B10,3) then g=Guardian(); mgr:AddShield(g, ActorMaxHp(g)*0.3*HealMul())` | 기존 `ShellAllyRUID`(2311009 affected)를 대상에 1회 | `[VRF] bishop guard shield B10 to=<이름> amt=<값>` |
| **B10_B6 기적의 메아리** (CHANGED) | 헤븐즈 도어 끝 | 기적 ≥ 3일 때 `r.echo = 60` | `MakeCast` 882: 조건을 `Has(B10,6) and (_T.miracle or 0) >= 3`, 값 40 → 60 | 기존 echo | `[VRF] bishop echo B10 miracle=<n>` |
| **B11_B3 가호의 축복** (NEW) | 블레스 시전 | 파티 버프 대신 가호 대상 공격력 `atk×2`, 받는 피해 `−red×2` (기본 +30% / −20%, 리인포스면 +48%) | `ApplyBuffSkill` B11(1470~1490): `Has(B11,3)`이면 1478~1479 `AddBuff` 대신 `mgr:AddActorBuff(g,"bishopB11g","AtkPct",atk*2*power,dur)`, `AddActorBuff(g,"bishopB11gd","DmgTaken",-red*2*power,dur)`. 공속(B11_B6)·낙인(B11_B5)은 그대로 | 기존 B11 `mobFx`를 대상에게만 | `[VRF] bishop bless guardian to=<이름> atk=<값> red=<값>` |
| **B11_B4 넘치는 은혜** (NEW) | 블레스 지속 중 비숍 회복 | 넘친 회복 → 보호막, 대상 최대 체력 20%까지 | 4-0 (라) `BishopHeal` | 보호막이 새로 생길 때 `ShellAllyRUID` 1회(구성원당 1초에 1번) | `[VRF] bishop overheal shield to=<이름> add=<값> now=<값>` |
| **B11_B5 신성 낙인** (NEW) | 블레스 시전 | 받는 피해 +15%, 블레스 지속(15/22초) | `ApplyBuffSkill` B11 끝에 `self:MarkTarget(15, dur)` | 디스펠 affected(B10_B1과 같음) | `[VRF] bishop holy mark pct=15 sec=<dur> src=B11` |
| **B12_B1 기적의 기도** (NEW) | 궁극기 프레이 적용 | 쓰러진 파티원 전원 체력 30%로, 일으킨 사람이 있으면 기적 +1 | `ApplyCast` prayUlt 분기(1168~1174): `if Has(B12,1) and (mgr.PlayerDown or mgr:AnyMateDownAlive()) then mgr:ReviveDownedPct(30); AddMiracle("pray")`. 기존 확률 돌파(1022 `prayChance=16`)는 궁극기 칸에선 쓰이지 않아 교체 | 리저렉션 `ResurrectRUID`(기존)를 일어난 아군에 | `[VRF] bishop pray revive n=<명>` |
| **B12_B2 끝없는 기도** (CHANGED) | 프레이 시작 | 지속 15 → 22초 | `StartPray` 1497: `dur = 15` → `dur = sk.buffTime + 7`(표 BuffTime이 이미 15라 지금 돌파는 효과 없음) | — | `[VRF] bishop pray on dur=22` (기존 로그) |
| **B12_B3 성스러운 막** (CHANGED) | — | 이름만 "넘치는 은총" → "성스러운 막" | 표만. 코드(1502)는 `× HealMul()`만 추가 | — | 기존 |
| **B12_B5 가호의 기도** (NEW) | 프레이 시작 | 가호 대상 공격력 +30%, 공격 속도 +15%, 프레이 지속 동안 | `StartPray`(1494) 끝: `if Has(B12,5) then g=Guardian(); mgr:AddActorBuff(g,"bishopB12g","AtkPct",30,dur); mgr:AddActorBuff(g,"bishopB12gs","Speed",15,dur)` | 기존 프레이 `mobFx`를 대상에게 한 번 더 | `[VRF] bishop pray guardian to=<이름> dur=<초>` |
| **B15_B3 최후의 심판** (NEW) | 디바인 퍼니시먼트 시전 계산 | `bonus += 15 * 기적` (최대 +75%) | `MakeCast` B15 블록(865~874): 기존 `if Has(B15,3) then hits = 10`(869)을 **교체**(표 기본 12타보다 줄던 문제) | — | `[VRF] bishop final judgment miracle=<n> bonus=<값>` |
| **B15_B4 가호의 성역** (CHANGED) | 디바인 퍼니시먼트 적용 | 가호 대상 `AddGuard(g, r.invuln)` | `MakeCast` 871: `r.sanctuary` 대신 `r.guardInv = r.invuln` → `ApplyCast` 1197: `mgr:AddGuard(Guardian(), r.guardInv)` (기존 파티 −50% 버프는 삭제) | 기존 `ShellAllyRUID` 대상 1회 | `[VRF] guard <이름> dur=<초>` (기존 매니저 로그) |
| **B15_B6 낙인 처형** (CHANGED) | 마지막 타 뒤 | 낙인 중일 때만, 기준 10% → 15% | `MakeCast` 873: `r.execute = 0.15`, `r.executeVuln = true` → `ApplyHit` 1366 조건에 `and (not r.executeVuln or mgr:IsVuln())` 추가, 정예 판정에 `MonsterBoss`도 넣기 | 기존 | `[VRF] bishop execute dmg=<값>` (기존) + `vuln=true` |
| **B31_B1 가호의 성배** (NEW) | 홀리 워터 판정 | 가호 대상 체력 75% 이하면 발동(기본 60% 판정과 별개), 즉시 회복 대상 = 가호 대상, 15% → 30% | `TickHolyPassive`(1746): 1759~1760 대상 고르기를 `low = LowestAlly()` 판정 실패 시 `Has(B31,1)`이면 `g=Guardian()`의 75% 판정으로 다시 → 1815 `first`를 `Has(B31,1) and low==g`면 ×2 | 기존 성배 그림 | `[VRF] v2 bishop holy passive B31 at=<이름> guard=true first=30` |
| **B31_B4 심판의 빛** (NEW) | 홀리 워터 판정 | 체력 조건 없이 성수 ≥ 비용이면 발동(재사용 6초 그대로). 즉시 회복·초당 회복 대신 지속 동안 1초마다 앞 몬스터에 `Strike("B31", 80, 0)` | `TickHolyPassive`: 1759~1760 체력 조건을 `Has(B31,4)`면 건너뜀. 1805 `healAll` 대신 `judgeTick`(앞 몬스터 `DealTo(mon, s.dmg, s.crit, OrbHitRUID, 1, 0)`), 1814~1823 즉시 회복 생략. 보호막(B31_B5)·공격력(B31_B6)은 그대로 | 성배 tile 그대로 + 타격 `OrbHitRUID`(기존) | `[VRF] bishop chalice judge dmg=<값> tick=<k>` |
| **B32_B2 수호천사** (NEW) | 리저렉션 판정 | 층 사용 횟수를 다 썼어도 가호 대상은 층마다 1번 더, 체력 100% | `ResurrectPct`(1847) 1858: `if resUsed >= maxUse then if Has(B32,2) and e == Guardian() and _T.gResFloor ~= fl then _T.gResFloor = fl; pct = 100 (연출·무적 동일) else return 0 end` | 기존 `ResurrectRUID` | `[VRF] v2 bishop resurrection guardian <이름> pct=100` |
| **B32_B3 벤전스 오브 엔젤** (CHANGED) | 항상 | 비숍 피해 +10% → +40%, 비숍의 모든 회복·보호막 ×0.4 (부활 체력은 제외) | `Strike` 807: `resDmg = 20` → `40`. 회복은 4-0 (라) `HealMul()` | 판 시작(`BeginRun`) 또는 돌파를 얻은 첫 전투에 원본 `232.img/skill/2321054/effect`(22f)를 비숍 몸에 1회 (RUID msw-search) | `[VRF] bishop vengeance dmg=40 healMul=0.4` |

### 4-2. 테스트 한 번에 확인하기 (짧게)
- `DebugGiveBreaks`(매니저)로 빌드별 묶음을 준 뒤 한 스테이지만 싸운다: 1번 `B06_B3,B31_B2,B31_B3,B11_B4,B12_B3` / 2번 `B10_B1,B11_B5,B06_B6,B15_B6` / 3번 `B32_B3,B06_B1,B31_B4,B15_B1` / 4번 `B06_B5,B10_B3,B11_B3,B12_B5,B15_B4,B31_B1,B32_B2` / 5번 `B10_B2,B12_B1,B15_B3,B10_B6`.
- 로그는 `[VRF] bishop` 하나로 거른다. 4번은 `guardian pick`이 스테이지마다 1줄, 대상이 쓰러지면 `reason=down` 1줄이 나와야 한다. 5번은 동료 체력을 `maker_execute_script`로 1로 만든 뒤 맞게 해 `miracle +1`을 본다.

## 5. 지금 표·코드에서 발견한 문제 (이번 개편으로 함께 정리)
1. `B06_B1 천사의 폭풍`(2타 → 4타): 표(`JobSkillTable`) 엔젤레이 기본이 **5타**라 돌파를 얻으면 오히려 1타 줄어든다(`MakeCast` 894). → 새 B06_B1로 교체.
2. `B15_B3 끝없는 형벌`(6타 → 10타): 기본이 **12타**라 돌파가 2타를 줄인다(869). → 새 B15_B3로 교체.
3. `B12_B1 간절한 기도`(발동 확률): 프레이가 궁극기 칸(`TriggerAs=Ult`)이라 확률 발동 경로(1023)를 타지 않아 효과가 없다. → 새 B12_B1로 교체.
4. `B12_B2 끝없는 기도`(10 → 15초): 표 BuffTime이 이미 15라 효과가 없다(1497). → 22초로 수정.
5. `B11_B5 홀리 심볼`(처치 경험치 +30%)·`B06_B5 날렵함`·`B10_B1~B3`(피해·쿨·동작 없음) 같은 순수 수치 돌파는 빌드와 엮이지 않아 교체했다.

## 6. 리소스
- 기존 RUID 재사용: 성배·샘·보호막·부활·빛 구체 등 `BishopCombat` 속성(`WaterTileRUID`·`ShellAllyRUID`·`ResurrectRUID`·`ResurrectAffRUID`·`OrbHitRUID`·`HealAffectedRUID`).
- 새로 필요한 원본(구현 때 msw-search로 RUID 확보, 없으면 원본 PNG 업로드): 디바인 프로텍션 `231.img/skill/2311012/effect·repeat`(가호 표시), 디스펠 `231.img/skill/2311001/affected`(신성 낙인), 벤전스 오브 엔젤 `232.img/skill/2321054/effect`(벤전스 켜짐). 모두 `/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Resources/Skill/_Canvas/` 아래.
- 원본 그림 미리보기: `output/preview/bishop_build_new_fx.png`(아이콘 + 대표 프레임).
- 빌드 아이콘은 모두 비숍 스킬 아이콘(`JobSkillTable.IconRUID`): B31·B11·B15·B06·B32.

> 최신 기준: 2026-12-09 · 상태: **코드 구현 완료 (2026-12-09, 실행 시험 전)** — `Tower/JobCombat.mlua`(`Breaks()`·`TickSummons` def 일반화·`AddExtraSummon`·`AddIllu`/`TickIllu`/`BurstIllu`·`FreezeAll`·`BowCastBreaks`·`BowSummonBreaks`·`BowConcBreaks`·`ApplySharpEyes`·`Strike`·`SelfReduce`·미라주 `Params(A14)`화)에 반영. 미라주·샤프 아이즈는 `Learned` 검사로 고침. 프리져 그림·화살비 영역(400030002 tile) 그림은 MSW RUID 미확보라 임시(프리져는 그림 없이 타격만, 영역은 애로우 레인 repeat). · 공통 지시 `_BRIEF.md`
> 표: `Bowmaster-breaks.csv`(돌파 42개) · `Bowmaster-builds.csv`(빌드 5개)

# 보우마스터 빌드 중심 돌파 개편

## 0. 한눈에

| # | 빌드 | 한 줄 정체성 | 대표 아이콘 | 색 |
|---|---|---|---|---|
| 1 | **만궁** (순간 화력) | 강화 화살을 쏘지 않고 가득 모았다가 폭풍의 시·잔영의 시로 한 번에 터뜨린다 | A06 폭풍의 시 | `#FF7A2F` |
| 2 | **흉터 화살비** (누적 딜링) | 많은 타수로 자상·화상을 쌓아 오래 싸울수록 세진다 | A15 잔영의 시 | `#D6336C` |
| 3 | **불새 편대** (소환수) | 퀴버 풀버스트에 피닉스·프리져·가이디드 애로우를 붙여 소환수 수만큼 파티 치명 피해를 올린다 | A12 퀴버 풀버스트 | `#F5C542` |
| 4 | **화살 진지** (설치형 제어) | 애로우 플래터·화살비·환상 화살을 깔아 넉백·둔화·끌어당김·공격 정지로 묶는다 | A24 윈드 오브 프레이 | `#3FA7D6` |
| 5 | **환영 사수** (기획자 선정) | 실루엣 미라주 환영을 쌓아 환영 화살·치명·피해 감소를 키우고 콘센트레이션으로 터뜨린다 | A14 실루엣 미라주 | `#9B7BE0` |

- 돌파 42개 = KEEP 10 · CHANGED 13 · **NEW 19** (상한 20 이내).
- 빌드별 돌파 수(흩어진 스킬 수): 만궁 10(6) · 흉터 화살비 7(5) · 불새 편대 8(5) · 화살 진지 9(6) · 환영 사수 8(6).
- 7개 스킬 모두 6개 돌파가 3~4개 빌드로 갈라진다.

### 0-1. 지금 코드에서 확인한 사실 (설계의 출발점)

`Tower/JobCombat.mlua` 기준. 표의 설명과 실제 동작이 다른 곳이 많아서 정리해 둔다.

| 스킬 | 실제 동작 (`Spec()` 줄 182~198) | 기존 돌파 중 **지금 작동하지 않는 것** |
|---|---|---|
| A06 폭풍의 시 (주력·직접 시전) | `channel` 연사, 40%×10발 | 없음 (모두 작동) |
| A12 퀴버 풀버스트 (보조·쿨마다 자동) | `kind = "summon"` — 8초 동안 2초마다 3명 70%×3 (화염) | B2 `halfUse`(소환 경로에서 안 읽음) |
| A24 윈드 오브 프레이 (기술·쿨마다 자동) | strike, 8명 75%×6, 둔화 | 없음 |
| A08 샤프 아이즈 (패시브) | `BeginRun`(줄 403)에서 파티 치명 +8/12% 고정 | B1~B4 (`Params` 안 읽음), B5 `hunterArrow`(`On("A08")`이 패시브라 항상 거짓) |
| A14 실루엣 미라주 (패시브) | 아무 strike 시전 때 1.5초마다 환영 화살 45%×5 (`ApplyCast` 줄 1751, 계수 하드코딩) | B1~B5 (`echoPct`·`echoTwice`·`knock`·`resPerTarget`가 미라주 코드에 안 닿음) |
| A11 콘센트레이션 (패시브 칸·40초마다 자동 버프) | 15초 공격력 +20%, 범위 대상 +1 | 없음 |
| A15 잔영의 시 (궁극기) | `kind = "summon"` — 6초 동안 0.36초마다 3명 40%×3 | B1 `finisher`·B2 `resTick`·B3 `hits`·B4 `freeze`(모두 strike 경로 전용), B5 마나·쿨(궁극기는 안 씀) |

- 덧붙임: 미라주(`Equipped("A14")`, 줄 1341)와 샤프 아이즈(`Equipped("A08")`, 줄 403)는 **상점에서 사기 전에도** 켜져 있다(`Learned`가 아니라 `Equipped` 검사). 이번 범위 밖이지만 구현 담당이 같이 볼 것.
- 고유 패시브 강화 화살: 직접 공격 1타마다 30% 확률로 +1(최대 10, A12_B5로 15). 화살 1개당 **치명타 피해** +3 / 6 / 9%(Lv.1 / 2 / 3, 2026-12-25 개편 — 옛 화살당 공격력 +0.6%는 폐지). 가득이면 다음 기본 공격에 **화살 폭풍** 5발(80 / 150 / 220%, 3명, 둔화) 후 0, 3단계는 폭풍 뒤 화살 5개 환급 (`JobCombat.RollCasts`). 기준: `Docs/Character-Skill-System.md` '고유 패시브 3단계'.

### 0-2. 같은 효과 = 같은 이름

| 효과 | 이름 | 쓰인 곳 |
|---|---|---|
| 자상 부여 | **흉터** | A24_B6, A15_B2 (히어로와 같은 이름·같은 공유 자상) |
| 둔화 부여 | **족쇄** | A06_B6, A14_B6 |
| 화상 부여 | **불화살** | A12_B6 |
| 강화 화살 획득 | **화살 회수** / 사냥꾼의 직감 | A14_B5 / A08_B5 |
| 공격 횟수 증가 | **보너스 어택** | A06_B1, A24_B1 |
| 새 소환수·설치물 | 원본 스킬 이름 그대로 | 피닉스·프리져·가이디드 애로우·애로우 플래터·애로우 레인·애로우 일루전 |
| 환영 관련 | **환영 ~** | 환영 분신·방패·연사·질풍·해방·눈 |

---

## 1. 빌드 5개

### 빌드 1 — 만궁 (순간 화력)
- **핵심 장치**: 강화 화살. A06_B2 '만궁'을 얻으면 화살이 가득 차도 화살 폭풍이 터지지 않고 그대로 쌓인다.
- **보상**: 폭풍의 시가 화살을 모두 써서 1개당 1발 추가(최대 15발 추가). 화살이 가득인 순간에는 첫 5발 확정 치명(A06_B5), 본인 치명 피해 +30%(A08_B1). 궁극기가 끝날 때도 남은 화살로 폭발(A15_B1).
- **화살 공급**: 콘센트레이션 시작 때 가득(A11_B4), 치명타 15% +1(A08_B5), 환영 화살 25% +1(A14_B5), 최대치 15(A12_B5).
- **약점/대가**: 화살 폭풍(3명 광역·둔화)을 버린다. 폭풍의 시는 단일 대상이라 잡몹 무리에 약하다. 화살이 차기 전까지 피해가 고르지 않다.
- **대표 아이콘**: A06 폭풍의 시 (`312.img/skill/3121020/icon.png`, RUID `5d9a8488ba624e77933cc5de5afd4b68`).

### 빌드 2 — 흉터 화살비 (누적 딜링)
- **핵심 장치**: 몬스터의 **자상(흉터)** 중첩(최대 10, 히어로와 공유)과 화상.
- **보상**: 자상 1중첩당 몬스터 방어 −5%(기존 공유 자상) + 본인 피해 +3%(A08_B3, 최대 +30%). 타수가 많은 윈드 오브 프레이(9타, A24_B1)와 잔영의 시(0.36초마다, A15_B2)가 흉터를 빠르게 채우고, 잔영의 시를 9초로 늘려(A15_B3) 오래 유지한다. 범위 대상 +2(A11_B3)로 줄 선 몬스터까지 번진다.
- **약점/대가**: 첫 몇 초는 약하다. 금방 죽는 잡몹 웨이브보다 정예·보스에서 강하다. 히어로가 파티에 있으면 자상 상한 10을 나눠 쓴다(같이 쌓아 빨리 차지만 상한은 그대로).
- **대표 아이콘**: A15 잔영의 시 (`40003.img/skill/400031020/icon.png`, RUID `a54a44aadf0b4525b20ba6603cfa1d55`).

### 빌드 3 — 불새 편대 (소환수: 딜 + 아군 버프)
- **핵심 장치**: **소환수 수**. 기본 소환수 = 퀴버 풀버스트(이미 `kind = "summon"`). 다른 스킬 돌파가 소환수를 더 붙인다.
  - A12_B4 피닉스: 퀴버 풀버스트와 함께 등장.
  - A11_B1 프리져: **버프 스킬(콘센트레이션)에 소환수가 붙는다** (사용자 예시 그대로).
  - A24_B4 가이디드 애로우: 윈드 오브 프레이를 쓰면 10초 소환.
  - A15 잔영의 시(궁극기)도 소환수로 센다.
- **보상**: 소환수 1마리당 파티 치명 피해 +5%(최대 +20%, A08_B2). 잔영의 시 동안 다른 소환수가 30% 빨리 공격(A15_B5). 퀴버 지속 12초(A12_B2)·대상 6(A12_B3). 콘센트레이션 동료 공격력 +10%(A11_B5).
- **약점/대가**: 소환 타이밍이 모두 쿨마다 자동이라 처음 15초쯤은 소환수가 적다. 직접 공격 돌파가 거의 없어 강화 화살·실루엣 미라주와 엮이지 않는다.
- **대표 아이콘**: A12 퀴버 풀버스트 (`40003.img/skill/400031028/icon.png`, RUID `f1439dd7379045eaac836017985c20f5`).

### 빌드 4 — 화살 진지 (설치형 군중 제어)
- **핵심 장치**: **설치물**(맵 고정, 소환수 수에는 안 셈).
  - A24_B2 애로우 플래터: 윈드 오브 프레이 자리에 10초, 2초마다 맨 앞 넉백 (원본 윈드 오브 프레이가 애로우 플래터를 강화하는 패시브라는 점에 맞춤).
  - A12_B1 애로우 레인: 맨 앞 몬스터 자리에 화살비 6초, 맞으면 둔화.
  - A11_B2 애로우 일루전: 환상 화살 8초, 2초마다 줄 선 몬스터 2마리 끌어오기(원본 '유혹') + 맨 앞 공격력 −20%.
- **보상**: 몬스터가 파티에 닿지 못한다. 넉백(A06_B4·A14_B3), 둔화(A06_B6·A14_B6·A24_B3 60%), 궁극기 동안 전체 공격 정지(A15_B4). 끌어당김으로 모인 무리에 화살비·윈드 오브 프레이가 몰려 떨어진다.
- **약점/대가**: 넉백은 같은 몬스터에 2초 면역(`KnockImmune`)이 있어 넉백 돌파끼리 겹치면 효율이 줄어든다. 단일 순간 화력이 가장 낮다.
- **대표 아이콘**: A24 윈드 오브 프레이 (`312.img/skill/3121052/icon.png`, RUID `2646e3b54ee846b4b97ca66f3b9daf7c`).

### 빌드 5 — 환영 사수 (기획자 선정)
- **선정 이유**: 원본 실루엣 미라주가 "환영이 쌓이고, 큰 피해를 대신 받고, 스킬과 함께 화살을 쏜다"는 독특한 규칙을 가지고 있는데 지금 게임은 화살 부분만 쓴다. 소환수(따로 싸우는 존재)와 달리 **나를 따라 하고 나를 지키는 개수 자원**이라 다른 4개와 확실히 구분된다.
- **핵심 장치**: **환영 수**(기본 최대 2, A14_B4로 3). 생기는 길: 7.5초마다(A14_B1, A14_B4로 5초), 폭풍의 시 시전(A06_B3), 윈드 오브 프레이 시전(A24_B5), 잔영의 시 시전 시 가득(A15_B6).
- **보상**: 환영 1개당 환영 화살 +2발(A14_B1), 받는 피해 −8%(A14_B2), 치명 확률 +8%(A08_B4), 폭풍의 시 끝 추가타 100%(A06_B3). 콘센트레이션 시작 때 환영을 모두 터뜨려 1개당 250%(A11_B6, 그 뒤 다시 쌓음).
- **약점/대가**: 환영을 터뜨리면(A11_B6) 그동안 받던 방어·치명 보너스가 0으로 돌아간다 → 터뜨릴지 유지할지 고르는 재미이자 대가. 환영 화살은 맨 앞 1명만 친다.
- **대표 아이콘**: A14 실루엣 미라주 (`40003.img/skill/400031053/icon.png`, RUID `e01f636da26541ba89ece92882ebdfde`).

---

## 2. 스킬별 돌파 6개

Status: KEEP = 지금 `Breaks()` 값 그대로 · CHANGED = 이름만 바꾸거나 `Breaks()` 한 줄/기존 함수 한두 줄 수정 · NEW = 새 처리 코드.

### A06 폭풍의 시 (액티브1 Main)
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| A06_B1 | 보너스 어택 | 1 만궁 | 1 | KEEP | 10발 → 14발 (같은 시간) |
| A06_B2 | 만궁 | 1 만궁 | 1 | CHANGED | 강화 화살 모두 소비, 1개당 1발 추가. 이 돌파가 있으면 화살 폭풍이 터지지 않고 화살을 보관 |
| A06_B3 | 환영 연사 | 5 환영 | 5 | NEW | 시전하면 환영 +1, 끝에 환영 1개당 추가타(첫 발 피해의 100%) |
| A06_B4 | 저지 사격 | 4 진지 | 3 | KEEP | 5발마다 대상 넉백 |
| A06_B5 | 정조준 | 1 만궁 | 1 | NEW | 시전 순간 강화 화살이 가득이면 첫 5발 확정 치명타 |
| A06_B6 | 족쇄 | 4 진지 | 7 | CHANGED(이름) | 맞은 몬스터 둔화 (옛 이름 '휘몰아치는 화살') |

### A12 퀴버 풀버스트 (액티브2 Sub, 기본 소환수)
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| A12_B1 | 애로우 레인 | 4 진지 | 1 | NEW | 시전 때 맨 앞 몬스터 자리에 화살비 영역 6초: 0.72초마다 영역 안 6명 35%×3 + 둔화 |
| A12_B2 | 긴 화살촉 | 3 편대 | 3 | CHANGED | 지속 8 → 12초. 같이 나온 피닉스도 12초 |
| A12_B3 | 흩뿌리기 | 3 편대 | 1 | KEEP | 대상 3 → 6 |
| A12_B4 | 피닉스 | 3 편대 | 1 | NEW | 시전 때 피닉스도 같은 시간 소환: 2초마다 4명 100%, 30% 기절 1초 |
| A12_B5 | 퀴버 카트리지 강화 | 1 만궁 | 5 | KEEP | 강화 화살 최대 15, 화살 폭풍 7발 |
| A12_B6 | 불화살 | 2 흉터 | 7 | CHANGED(이름) | 맞은 몬스터 30% 확률 화상 (옛 이름 '불붙은 화살') |

### A24 윈드 오브 프레이 (액티브3 Tech)
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| A24_B1 | 보너스 어택 | 2 흉터 | 1 | KEEP | 6타 → 9타 (B6 흉터와 함께면 한 번에 자상 최대 9중첩) |
| A24_B2 | 애로우 플래터 | 4 진지 | 1 | NEW | 시전 때 그 자리에 애로우 플래터 10초: 0.5초마다 2명 45%, 2초마다 맨 앞 넉백 |
| A24_B3 | 진흙탕 | 4 진지 | 5 | KEEP | 둔화 30% → 60% |
| A24_B4 | 가이디드 애로우 | 3 편대 | 1 | NEW | 시전 후 10초간 가이디드 애로우 소환: 0.5초마다 맨 앞 1명 40% |
| A24_B5 | 환영 질풍 | 5 환영 | 3 | NEW | 시전하면 환영 +1. 이미 가득이면 이번 시전에 실루엣 미라주를 대기 없이 발동 |
| A24_B6 | 흉터 | 2 흉터 | 7 | CHANGED(이름) | 맞은 몬스터 자상 1중첩 (옛 이름 '바람의 칼날') |

### A08 샤프 아이즈 (패시브1 P2)
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| A08_B1 | 만궁의 눈 | 1 만궁 | 1 | NEW | 강화 화살이 가득일 때 본인 치명 피해 +30% |
| A08_B2 | 편대 지휘 | 3 편대 | 1 | NEW | 살아 있는 소환수 1마리당 파티 치명 피해 +5% (최대 +20%) |
| A08_B3 | 약점 간파 | 2 흉터 | 5 | NEW | 맨 앞 몬스터 자상 1중첩당 본인 피해 +3% (최대 +30%) |
| A08_B4 | 환영의 눈 | 5 환영 | 1 | NEW | 환영 1개당 본인 치명 확률 +8% |
| A08_B5 | 사냥꾼의 직감 | 1 만궁 | 3 | CHANGED | 치명타가 터지면 15% 확률로 강화 화살 +1 (지금은 조건 버그로 안 켜짐) |
| A08_B6 | 매의 호흡 | 1 만궁 | 7 | KEEP | 치명타가 터지면 10% 확률로 마나 +2 (폭풍의 시를 더 자주) |

### A14 실루엣 미라주 (패시브2 P3)
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| A14_B1 | 환영 분신 | 5 환영 | 1 | NEW | 7.5초마다 환영 1개(최대 2). 환영 1개당 환영 화살 +2발 |
| A14_B2 | 환영 방패 | 5 환영 | 1 | NEW | 환영 1개당 받는 피해 −8% |
| A14_B3 | 환영의 벽 | 4 진지 | 3 | CHANGED | 환영 화살 첫 발에 맞은 몬스터 넉백 |
| A14_B4 | 세 번째 환영 | 5 환영 | 5 | NEW | 환영 최대 2 → 3, (B1이 있으면) 생성 7.5 → 5초 |
| A14_B5 | 화살 회수 | 1 만궁 | 1 | CHANGED | 환영 화살이 맞을 때마다 25% 확률로 강화 화살 +1 |
| A14_B6 | 족쇄 | 4 진지 | 7 | CHANGED(이름) | 환영 화살에 맞은 몬스터 둔화 (옛 이름 '환영의 족쇄', 효과 그대로) |

### A11 콘센트레이션 (패시브3 P4, 40초마다 자동 버프)
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| A11_B1 | 프리져 | 3 편대 | 1 | NEW | 버프 지속(15초) 동안 프리져 소환: 1.5초마다 3명 80% + 둔화 |
| A11_B2 | 애로우 일루전 | 4 진지 | 1 | NEW | 시작 때 환상 화살 8초 설치: 2초마다 줄 선 몬스터 2마리 끌어오기, 설치 중 맨 앞 몬스터 공격력 −20% |
| A11_B3 | 광역 집중 | 2 흉터 | 1 | KEEP | 범위 공격 대상 +1 → +2 |
| A11_B4 | 화살 장전 | 1 만궁 | 3 | KEEP | 시작할 때 강화 화살 가득 |
| A11_B5 | 함께 집중 | 3 편대 | 5 | KEEP | 동료 공격력도 +10% |
| A11_B6 | 환영 해방 | 5 환영 | 7 | NEW | 시작 때 환영을 모두 터뜨려 1개당 맨 앞 몬스터에게 250% |

### A15 잔영의 시 (궁극기 Ult)
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| A15_B1 | 만궁 폭발 | 1 만궁 | 1 | CHANGED | 끝날 때 강화 화살을 모두 써 1개당 100% 폭발 (6명) |
| A15_B2 | 흉터 | 2 흉터 | 3 | CHANGED | 맞은 몬스터 자상 1중첩 |
| A15_B3 | 끝없는 시 | 2 흉터 | 1 | CHANGED | 지속 6 → 9초 (설명은 원래 이랬으나 값이 `hits = 18`로 잘못 들어가 있음) |
| A15_B4 | 정지된 시간 | 4 진지 | 5 | CHANGED | 지속 중 모든 몬스터 공격 정지 (정예·보스는 둔화 60%) — 소환 경로에서도 작동하게 |
| A15_B5 | 잔영 지휘 | 3 편대 | 1 | NEW | 지속 중 다른 소환수 공격 간격 −30% |
| A15_B6 | 잔영 분신 | 5 환영 | 7 | NEW | 시전하면 환영이 가득 찬다 |

---

## 3. 빌드별 "이 판에서 노리는 돌파" 예시

돌파 상점은 같은 스킬 3장마다 그 스킬 돌파 2종 중 1개를 준다. 한 판에 보통 4~6개를 얻는다고 보고, **핵심 2~3개 + 아무 스킬에서나 나오면 좋은 것**으로 적는다.

| 빌드 | 핵심 (먼저 노림) | 있으면 좋음 | 사기 우선 스킬 |
|---|---|---|---|
| 만궁 | A06_B2 만궁 → A06_B5 정조준 → A11_B4 화살 장전 | A08_B1·A12_B5·A14_B5·A08_B5·A15_B1·A06_B1 | A06 폭풍의 시, A11 |
| 흉터 화살비 | A24_B6 흉터 + A24_B1 보너스 어택 → A15_B2 흉터 | A08_B3 약점 간파·A15_B3·A11_B3·A12_B6 | A24, A15(궁극기 칸) |
| 불새 편대 | A12_B4 피닉스 → A08_B2 편대 지휘 → A11_B1 프리져 / A24_B4 가이디드 | A12_B2·A12_B3·A15_B5·A11_B5 | A12, A08 |
| 화살 진지 | A24_B2 애로우 플래터 + A12_B1 애로우 레인 → A11_B2 애로우 일루전 | A24_B3·A15_B4·A06_B4·A06_B6·A14_B3·A14_B6 | A24, A12 |
| 환영 사수 | A14_B1 환영 분신 → A08_B4 환영의 눈 / A14_B2 환영 방패 | A06_B3·A24_B5·A14_B4·A11_B6·A15_B6 | A14, A08 |

- 겹치는 길(의도): 만궁과 환영 사수는 A14·A08에서 갈라진다(같은 스킬 돌파 상점에서 둘 중 무엇을 고르느냐가 빌드 결정). 불새 편대와 화살 진지는 A12·A24·A11에서 소환수냐 설치물이냐로 갈라진다.

---

## 4. 공통 장치 구현 (NEW 돌파들이 같이 쓰는 것)

### C1. 추가 소환물·설치물 (`AddExtraSummon`) — A12_B4·A11_B1·A24_B4·A24_B2·A12_B1·A11_B2가 사용
- 새 함수 `AddExtraSummon(key, def)`: `self._T.summons[key] = { id = key, src = 원래 스킬Id, def = def, left = def.dur, next = 0.3, interval = def.interval, count = 0, knockNext = def.knockEvery or 0, install = def.install, serial = ... }`.
  - `def` = `{ pct, hits, targets, interval, dur, fx, loop, intro, outro, offset = Vector2, eff = { stun/slow/knock/atkDown }, install, pull, pullEvery, at = "self"|"front" }`.
  - 그림: 등장 `intro` 1회, 유지 `loop` 반복(`PlayEffect(..., true, ...)`, `serial` 저장), 사라짐 `outro` 1회. 위치는 지금 `ApplyBuffSkill` 줄 2081~2096과 같은 계산(캐릭터 앞 1유닛)에 `offset`을 더한다. `at = "front"`면 맨 앞 몬스터 x 위치에 고정.
- `TickSummons`(줄 2255~2336) 수정:
  - 줄 2261~2262 `local sk = self._T.skills[id]; local p = self:Params(sk)` → `s.def`가 있으면 `sk = self._T.skills[s.src]`, `p = s.def`(돌파 합산 없이 고정값)로 대신.
  - 피해: `self:Strike(s.src, pct, 0)` (스킬 레벨 배율·별 강화는 원래 스킬 것을 따른다).
  - 효과: `self:ApplyEffects(s.def.eff, e, false)`.
  - `pull`이 있으면 `pullEvery`초마다 `mgr:PullQueued(def.pull)`(줄 919의 기존 함수).
  - 넉백 간격: 줄 2325 `if (p.knockEvery or 0) > 0 and id == "A05"` 조건을 `(p.knockEvery or 0) > 0 and (id == "A05" or s.def ~= nil)`로.
- 새 함수 `SummonCount()`: `self._T.summons`에서 `not s.install`인 것 개수 (A12·A15 본체 포함).
- `ClearState`(줄 314) 기존 정리 루프가 그대로 지운다(`serial` 제거). 추가 작업 없음.
- 같은 key를 다시 부르면 이전 그림을 지우고 새로 시작(지금 줄 2099~2100과 같음).

### C2. 환영 자원 — A14_B1·B2·B4, A06_B3, A24_B5, A08_B4, A11_B6, A15_B6이 사용
- 상태: `self._T.illu`(정수), `self._T.illuNext`(다음 생성까지 초). `ClearState`에서 0.
- `IlluMax()` = `self:Has("A14", 4) and 3 or 2`.
- `AddIllu(n)`: `illu = clamp(illu + n, 0, IlluMax())`, 늘어나면 생성 그림 1회 + 유지 그림 갱신, `log("[VRF] bm illu n=" .. illu)`.
- 생성 타이머: `TickBuffs`(줄 2407) 안에서 `self:Has("A14", 1)`일 때만 `illuNext -= delta`, 0 이하면 `AddIllu(1)`, `illuNext = Has(A14,4) and 5 or 7.5`.
- 표시: `UpdateStatus` 줄 2538 보우마스터 줄에 `환영 n` 한 칸 (색 `#C8B8FF`). 캐릭터 뒤 ±0.4유닛에 환영 몸 반복 그림을 개수만큼(최대 3).
- 그림 (모두 원본 `40003.img/skill/400031053/`):
  - 생성 `effect` 13f — RUID `ef918426c94b4fdabcb296664d5381d6`
  - 환영 몸 `special/stand1` 3f — RUID `c9e19cf1b68a40dcabe353e2994064a7` (반투명 0.6 권장)
  - 소멸·폭발 `special3` 16f — RUID `319fb4d2d4c3476283109c23cc2b3600`

### C3. 전체 공격 정지 함수 (`FreezeAll(sec)`) — A15_B4가 사용
- `ApplyCast` 줄 1782~1791의 `p.freeze` 블록을 그대로 함수로 빼고, 기존 자리는 `self:FreezeAll((r.total or 3) + 0.3)` 호출로 바꾼다.

---

## 5. NEW / CHANGED 구현 명세

각 항목: 발동 시점 · 수치 · 걸 곳(함수·줄) · 그림 · 확인 로그. 줄 번호는 2026-12-09 `JobCombat.mlua` 기준.
검증 공통: `maker_execute_script`로 `mgr:DebugClearBreaks()` → `mgr:DebugGiveBreaks("<OptionId>")` 후 전투, 또는 `DebugAudit`(줄 616)로 수치 차이 확인. 로그 접두어는 `[VRF] bm brk <OptionId>`.

### A06 폭풍의 시
- **A06_B2 만궁 (CHANGED)**
  - `Breaks()` 줄 264: `A06_B2 = { set = { useArrows = true } }` (기존 `dmg = 60` 대체).
  - 발동: 시전 계산 `MakeCast` 줄 1368 `if p.useArrows` 블록이 이미 `hits + 화살 수`, `r.resUse` 처리 → 추가 코드 없음.
  - 화살 보관: `RollCasts` 줄 1521 화살 폭풍 조건에 `and not self:Has("A06", 2)` 추가.
  - 로그: `[VRF] bm brk A06_B2 use=<화살 수> hits=<총 발수>` (줄 1368 블록 안).
  - 확인: 화살 10개에서 시전 → 로그 `hits=20`, 시전 뒤 `res=0`; 가득이어도 `arrow storm` 로그가 안 나와야 함.
- **A06_B3 환영 연사 (NEW, C2 사용)**
  - 발동: `ApplyCast`에서 `r.id == "A06"`이고 `not r.extra`일 때 `AddIllu(1)`. 그리고 `r.echo = 100 * illu`가 아니라, 시전 끝(`r.total + 0.35`)에 환영 수만큼 `DealTo(맨 앞, hitDmg[1], ...)`를 0.1초 간격으로(기존 echo 처리 줄 1851~1859 재사용 형태).
  - 그림: 추가타 hit = A14 환영 화살 hit `832b53107e334c538295faddf3c7cfe1`(`MirageHitRUID`).
  - 로그: `[VRF] bm brk A06_B3 illu=<n> echo=<n>`.
- **A06_B5 정조준 (NEW)**
  - 발동: `MakeCast` 줄 1408 옆에 `local aim = sk.id == "A06" and self:Has("A06", 5) and self.Res >= self.ResMax` → 줄 1409 반복에서 `if aim and h <= 5 then self._T.sureCrit = true end` (줄 1410 `forceCritLast`와 같은 방식, 매 타 뒤 `false`로 되돌림).
  - 화살 소비(B2)는 `ApplyCast`에서 일어나므로 계산 시점엔 아직 가득 → B2와 함께 써도 성립.
  - 로그: `[VRF] bm brk A06_B5 aim=true`.
- **A06_B6 족쇄 (CHANGED, 이름만)**: `Breaks()` 줄 305 그대로. `SkillBreakTable` 이름만 '족쇄'.

### A12 퀴버 풀버스트
- **A12_B1 애로우 레인 (NEW, C1 설치물)**
  - 발동: `ApplyBuffSkill` 소환 분기 줄 2101 `all[sk.id] = s` 직후, `sk.id == "A12" and self:Has("A12", 1)`.
  - 값: `AddExtraSummon("A12rain", { install = true, at = "front", dur = 6, interval = 0.72, pct = 35, hits = 3, targets = 6, eff = { slow = true }, fx = A10 hit })`.
  - 그림: 원본 `40003.img/skill/400030002/tile/0`(12f 720ms, 영역) — **MSW RUID 미확보**(msw-search로 찾고 없으면 원본 PNG 업로드). 확보 전 임시: 애로우 레인 `400031002/repeat` `a86541aaad9346e1bfa8f878079ada0b`. 타격 `400030002/hit/0` = 현재 A10 HitFx `d2717e98e3604e84bd036e05e5657942`. 시전 `400031002/effect` `bf19efb4407448bb82ab28867869bcfe`.
  - 로그: `[VRF] bm brk A12_B1 rain at=<x>`, 타격마다는 남기지 않음.
- **A12_B2 긴 화살촉 (CHANGED)**: 줄 270 `A12_B2 = { dur = 12 }` (기존 `halfUse` 대체, 소환 `p.dur`가 이미 읽음). B4 피닉스 `dur`도 `p.dur`를 받도록 B4에서 처리. 로그: 기존 `[VRF] jobcombat summon A12 dur=12`.
- **A12_B4 피닉스 (NEW, C1 소환수)**
  - 발동: 줄 2101 직후 `sk.id == "A12" and self:Has("A12", 4)`.
  - 값: `AddExtraSummon("A12phx", { dur = p.dur, interval = 2, pct = 100, hits = 1, targets = 4, eff = { stun = { 30, 1 } }, offset = Vector2(-0.6, 1.2) })` (캐릭터 뒤 위쪽, 퀴버와 겹치지 않게).
  - 그림 (원본 `311.img/skill/3111005/`, RUID 모두 확보 — `Docs/Skills/V2/Orig/Resources.md` 611~617줄): 등장 `summon/summoned` `ba67e5de8ed44a60b104fe8131d4adfd`, 유지 `summon/stand` `29faa744fc2e4d898e5f2cff770a0d4a`, 사라짐 `summon/die` `8b1dd7d5b5034b228ee752fc07bfcaf4`, 타격 `hit/0` `2cf3e364df2d4b1594801519ebbd4d90`, 기절 표시 `mob` `24a41e7c8ab9445589d9b637528b7a1c`.
  - 로그: `[VRF] bm brk A12_B4 phoenix dur=<초>`.
- **A12_B6 불화살 (CHANGED, 이름만)**: 줄 305 그대로.

### A24 윈드 오브 프레이
- **A24_B2 애로우 플래터 (NEW, C1 설치물)**
  - 발동: `ApplyCast` 줄 1872 `if not r.extra and r.id ~= ""` 블록 안 `r.id == "A24" and self:Has("A24", 2)`.
  - 값: `AddExtraSummon("A24plat", { install = true, dur = 10, interval = 0.5, pct = 45, hits = 1, targets = 2, knockEvery = 2, offset = Vector2(0.5, 0) })`.
  - 그림 (원본 `311.img/skill/3111013/`, RUID 확보 — Resources.md 621~626줄): 등장 `prepare` `ce170a5f09c74a39ac98da5e4acd9f83`, 유지 `keydown` `e43b8087f4ec4a7ca20b77de9815c8c1`(현재 A05 SummonLoops는 `42222348544e40d686ddc020b4cd410f`, 둘 중 화면 확인 후 결정), 사라짐 `keydownend` `6362341775f04367b37a0970c50da470`, 발사체 `ball` `e2a05bd4787543618ffcbbe719288ee8`, 타격 `hit/0` `0c9b3cf300044efe935e30dca8933a62`.
  - 발사체: A05처럼 `LaunchBall` 경로를 쓰려면 `def.ball`을 넣고 TickSummons 줄 2299~2306 분기에서 `s.def.ball` 우선.
  - 로그: `[VRF] bm brk A24_B2 platter`.
- **A24_B4 가이디드 애로우 (NEW, C1 소환수)**
  - 발동: 줄 1872 블록 `r.id == "A24" and self:Has("A24", 4)`.
  - 값: `AddExtraSummon("A24gd", { dur = 10, interval = 0.5, pct = 40, hits = 1, targets = 1, offset = Vector2(0.3, 1.0) })`.
  - 그림 (원본 `40003.img/skill/400031000/`, RUID 확보 — Resources.md 672~683줄): 유지 `effect` 12f `fc9500a0286543c9a863d19504e9d2df`, 타격 `hit/0` `3fa8beee3cee4cadac0c37c2817b4d15`.
  - 로그: `[VRF] bm brk A24_B4 guided`.
- **A24_B5 환영 질풍 (NEW, C2)**
  - 발동: `MakeCast` 줄 1341 미라주 판정 앞. `sk.id == "A24" and self:Has("A24", 5)`이면, 이미 `illu >= IlluMax()`일 때 `self._T.mirageAt = 0`(대기 무시)으로 만든 뒤 판정, 아니면 `AddIllu(1)`.
  - 로그: `[VRF] bm brk A24_B5 illu=<n> forced=<true|false>`.
- **A24_B6 흉터 (CHANGED, 이름만)**: 줄 305 그대로.

### A08 샤프 아이즈
- **A08_B1 만궁의 눈 (NEW)**: `Strike` 줄 1305 치명 배율에 `+ cdBonus`. `cdBonus = (self.JobId == "Bowmaster" and self.Res >= self.ResMax and self:Has("A08", 1)) and 30 or 0`. 로그(처음 1회만): `[VRF] bm brk A08_B1 critdmg+30`.
- **A08_B2 편대 지휘 (NEW, C1)**: `TickSummons` 끝(줄 2335 옆)에서 `n = SummonCount()`가 바뀔 때만 `mgr:AddBuff("bmSquad", "CritDmg", math.min(20, 5 * n), 99999, 0)`, `n == 0`이면 값 0으로 덮어쓰기(같은 tag는 새로 고침 — `TowerRunManager.AddBuff` 줄 3320). 로그: `[VRF] bm brk A08_B2 summons=<n> critdmg=<%>`.
- **A08_B3 약점 간파 (NEW)**: `Strike` 줄 1295 `mul` 계산 직전 `bonusPct`에 `math.min(30, 3 * 자상수)`. 자상수 = `#self:StatusOwner():MS()._T.bleed` (맨 앞 몬스터 공유 자상 — `HeroCombat` 줄 1788이 같은 식으로 읽음). `StatusOwner()`가 nil이면 0. 로그(값이 바뀔 때): `[VRF] bm brk A08_B3 bleed=<n>`.
- **A08_B4 환영의 눈 (NEW, C2)**: `Strike` 줄 1302 `critRate`에 `+ 8 * illu` (`Has("A08", 4)`). 로그: `[VRF] bm brk A08_B4 crit+<%>`.
- **A08_B5 사냥꾼의 직감 (CHANGED)**: `DealTo` 줄 2049 조건 `self:On("A08")` → `self:Equipped("A08")`. 한 단어 수정. 로그 추가: `[VRF] bm brk A08_B5 arrow+1`.

### A14 실루엣 미라주
- 공통 수정: `ApplyCast` 줄 1751~1765 미라주 블록이 `self:Params(self._T.skills.A14)`를 읽게 바꾼다(지금은 45%·5발·효과가 하드코딩). 아래 B1·B3·B5가 이 블록에 붙는다.
- **A14_B1 환영 분신 (NEW, C2)**: 생성 타이머는 C2. 미라주 발수 = `5 + 2 * illu` (`Has("A14", 1)`일 때). 로그: `[VRF] bm brk A14_B1 arrows=<발수>`.
- **A14_B2 환영 방패 (NEW, C2)**: `SelfReduce` 줄 931에 `if self.JobId == "Bowmaster" and self:Has("A14", 2) then r = r + 8 * illu end` (기존 상한 60 유지). 로그: 값이 바뀔 때 `[VRF] bm brk A14_B2 reduce=<%>`.
- **A14_B3 환영의 벽 (CHANGED)**: 줄 1761 `mirageSlow`와 같은 자리에 `if k == 1 and self:Has("A14", 3) then self:Knock(mon, 2) end`. `Breaks()` 줄 272 값은 그대로 둬도 되고 `flag = "mirageKnock"`으로 바꿔 `Flag()`로 검사해도 된다. 로그: `[VRF] bm brk A14_B3 knock`.
- **A14_B4 세 번째 환영 (NEW, C2)**: `IlluMax()`·생성 간격에서만 읽음(C2 참고). 로그: `AddIllu` 로그에 `max=3`.
- **A14_B5 화살 회수 (CHANGED)**: 미라주 타이머 콜백 안 `DealTo` 뒤 `if self:Has("A14", 5) and _UtilLogic:RandomDouble() < 0.25 then self.Res = math.min(self.ResMax, self.Res + 1) end`. `Breaks()` 줄 272 `resPerTarget`는 지우거나 flag로. 로그(5발 묶음당 1회): `[VRF] bm brk A14_B5 gained=<n>`.
- **A14_B6 족쇄 (CHANGED, 이름만)**: 줄 306·1761 그대로.

### A11 콘센트레이션
- **A11_B1 프리져 (NEW, C1 소환수)**
  - 발동: `ApplyBuffSkill` 버프 분기 줄 2129 근처 `sk.id == "A11" and self:Has("A11", 1)`.
  - 값: `AddExtraSummon("A11frz", { dur = p.dur, interval = 1.5, pct = 80, hits = 1, targets = 3, eff = { slow = true }, offset = Vector2(-0.8, 0.9) })`.
  - 그림: 원본 `321.img/skill/3211005/summon/{summoned, move, attack1, die}` + `hit` (원본 보우마스터가 아닌 신궁 3차 '프리져'이나 사용자가 후보로 지정). **MSW RUID 미확보** → msw-search로 찾고, 없으면 원본 PNG 업로드. 확보 전 임시는 C1 기본(그림 없이 타격만).
  - 로그: `[VRF] bm brk A11_B1 freezer dur=<초>`.
- **A11_B2 애로우 일루전 (NEW, C1 설치물)**
  - 발동: 같은 자리 `self:Has("A11", 2)`.
  - 값: `AddExtraSummon("A11ill", { install = true, dur = 8, interval = 99, pull = 2, pullEvery = 2, offset = Vector2(1.2, 0) })` + 시작 때 맨 앞 몬스터 `tm:SetAtkDown(20, 8)`(기존 `ApplyEffects`의 `atkDown`과 같은 함수).
  - 그림 (원본 `322.img/skill/3221014/` 신궁 '애로우 일루전', RUID 확보 — Resources.md 638~642줄): 등장 `summon/summoned` `53dc8cde6cea40368b101db027255882`, 유지 `summon/stand` `6ca9001e123446bdaf9ea022ced6bf8b`, 사라짐 `summon/die` `2878509d38ca4ac0a729e81e6b009197`, 끌어올 때 `effect` `a348dfb74409448994bce01e6db63f2d`.
  - 로그: `[VRF] bm brk A11_B2 pull n=2`.
- **A11_B6 환영 해방 (NEW, C2)**
  - 발동: 같은 자리 `self:Has("A11", 6) and illu > 0`. `Strike("A11", 250, 0)`을 환영 수만큼 0.12초 간격으로 맨 앞에 `DealTo`, 끝나면 `illu = 0`.
  - 그림: 터질 때 환영 자리마다 `special3` `319fb4d2d4c3476283109c23cc2b3600`, 타격 `MirageHitRUID`.
  - 로그: `[VRF] bm brk A11_B6 burst n=<환영 수>`.

### A15 잔영의 시
- **A15_B1 만궁 폭발 (CHANGED)**: `TickSummons` 줄 2264 소멸 처리, 줄 2276 피닉스 '재탄생'(`endBurst`) 바로 아래에 같은 방식으로 `id == "A15" and self:Has("A15", 1) and self.Res > 0` → `Strike(id, 100 * self.Res, 0)` 1회를 `DealTo(..., 6, ...)`, `self.Res = 0`. `Breaks()` 줄 273 `finisher`는 flag로 교체. 로그: `[VRF] bm brk A15_B1 arrows=<n>`.
- **A15_B2 흉터 (CHANGED)**: 줄 273 `A15_B2 = { set = { bleed = 1 } }`. 소환 타격 줄 2310 `ApplyEffects(p, e, false)`가 이미 `bleed`를 처리. 로그: 기존 자상 로그로 확인.
- **A15_B3 끝없는 시 (CHANGED)**: 줄 273 `A15_B3 = { dur = 9 }` (`hits = 18` 대체). 로그: `[VRF] jobcombat summon A15 dur=9`.
- **A15_B4 정지된 시간 (CHANGED, C3)**: 소환 분기 줄 2101 직후 `if p.freeze then self:FreezeAll(p.dur + 0.3) end`. 로그: 기존 `[VRF] jobcombat freeze <초>`.
- **A15_B5 잔영 지휘 (NEW, C1)**: `TickSummons` 줄 2286 `s.next = s.interval`을 `s.next = s.interval * mul`로. `mul = (id ~= "A15" and all.A15 ~= nil and self:Has("A15", 5)) and 0.7 or 1`. 로그(시작 때 1회): `[VRF] bm brk A15_B5 haste`.
- **A15_B6 잔영 분신 (NEW, C2)**: 소환 분기 줄 2101 직후 `sk.id == "A15" and self:Has("A15", 6)` → `AddIllu(IlluMax())`. 로그: `[VRF] bm brk A15_B6 illu=<max>`.

### 이름만 바뀌는 CHANGED (코드 수정 없음, `SkillBreakTable.csv` Name/Desc만)
A06_B6 족쇄 · A12_B6 불화살 · A24_B6 흉터 · A14_B6 족쇄.

### 버려지는 기존 돌파 (교체되는 칸)
A06_B2 집중 사격(피해 +60%), A12_B1 무거운 화살(+50%), A12_B4 날렵함, A24_B2 거센 바람(+60%), A24_B4 빠른 바람, A24_B5 바람의 화살(넉백 — 화살 진지는 플래터 넉백으로 대신), A08_B1~B4(작동 안 함), A11_B1 깊은 집중(+35%), A11_B2 긴 집중, A11_B6 날카로운 집중, A14_B1·B2·B4(작동 안 함), A15_B5 시의 완성(궁극기에 의미 없음), A15_B6 느려지는 시간. 모두 빌드와 안 엮이는 순수 수치·쿨 감소이거나 지금 작동하지 않는 것.

---

## 6. 원본 그림 근거 (새 소환수·설치물·환영)

| 쓰는 곳 | 원본 스킬 | 원본 경로 (`/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/_Resources/Skill/_Canvas/`) | MSW RUID |
|---|---|---|---|
| A12_B4 피닉스 | 피닉스 `3111005` (보우마스터 3차) | `311.img/skill/3111005/summon/{summoned,move,attack1,die}`, `hit/0`, `mob` | 확보 (위 명세) |
| A11_B1 프리져 | 프리져 `3211005` (신궁 3차) | `321.img/skill/3211005/summon/{summoned,move,attack1,die}`, `hit` | **미확보** |
| A24_B4 가이디드 애로우 | 가이디드 애로우 `400031000` (5차) | `40003.img/skill/400031000/effect~effect6`, `hit/0~3` | 확보 |
| A24_B2 애로우 플래터 | 애로우 플래터 `3111013` | `311.img/skill/3111013/{prepare,keydown,keydownend,ball,flipBall,hit}` | 확보 |
| A12_B1 애로우 레인 | 애로우 레인 `400031002` + 영역 `400030002` | `40003.img/skill/400030002/tile/0`, `hit/0`, `40003.img/skill/400031002/{effect,repeat}` | tile **미확보**, 나머지 확보 |
| A11_B2 애로우 일루전 | 애로우 일루전 `3221014` (신궁 4차) | `322.img/skill/3221014/summon/{summoned,stand,hit,die}`, `effect` | 확보 |
| 환영 (C2) | 실루엣 미라주 `400031053` | `40003.img/skill/400031053/{effect, special/stand1, special3}` | 확보 |

- 미확보 2개(프리져 전체, 화살비 영역 tile)는 구현 때 msw-search로 찾고, 없으면 원본 PNG를 올린다. 고르면 `output/preview/`에 원본·MSW 썸네일 나란히 미리보기를 만든다(사용자 규칙).
- 원본 그림을 고쳐 쓰는 경우(예: 환영 몸 반투명 처리를 그림에 굽는 경우)는 `/Volumes/P7/MapleStoryWorld/수정한리소스/`에 같은 경로로 저장하고 README에 기록. 가능하면 그림은 고치지 말고 렌더러 색·알파로 처리.

---

## 7. 밸런스 메모 (추정, 플레이로 조정)

한 빌드를 핵심 3개 + 보조 2개로 완성했을 때 맨 앞 몬스터 기준 대략의 추가 기여. 기준 = 돌파 없는 보우마스터.

| 빌드 | 대략 추가 기여 | 조정 손잡이 |
|---|---|---|
| 만궁 | 폭풍의 시 1회 400~600% 추가(화살 10~15발 × 40%) + 치명 보정. 대신 화살 폭풍(5×50%×3명) 포기 | B2 화살 1개당 발수, B5 확정 치명 발수(5) |
| 흉터 화살비 | 자상 10중첩이면 몬스터 방어 −50% 상당 + 본인 +30%. 쌓는 데 5~8초 | A08_B3 중첩당 %, A15_B2 확률화 |
| 불새 편대 | 피닉스 초당 약 50%×4명, 가이디드 초당 80%, 프리져 초당 약 53%×3명 + 파티 치명 피해 최대 +20% | 소환수당 치명 피해 5%, 피닉스 간격 2초 |
| 화살 진지 | 직접 딜 가장 낮음(플래터 초당 90%×2명, 화살비 초당 약 146%×6명). 대신 피격 크게 감소 | 넉백 간격, 끌어오기 수 |
| 환영 사수 | 환영 2개면 미라주 9발(+180%/1.5초), 치명 +16%, 받는 피해 −16%. 해방 1회 500~750% | 환영당 발수(2), 해방 계수(250) |

- 가장 센 조합과 가장 약한 조합의 차이가 1.5배를 넘지 않게, 첫 구현 뒤 `[VRF]` 로그의 피해 합계로 30초 구간을 비교한다(짧게, 사용자 규칙: 장시간 밸런스 측정 금지).

---

## 8. 구현 난이도가 높은 3개

1. **C1 추가 소환물 + A12_B4·A11_B1·A24_B4·A24_B2 (소환·설치 묶음)** — `TickSummons`가 지금은 "스킬 1개 = 소환물 1개" 전제라 가짜 스킬 정의(`def`)를 받게 고쳐야 하고, 그림 위치·겹침·발사체(플래터) 경로까지 손봐야 한다. 프리져는 RUID부터 찾아야 한다.
2. **C2 환영 자원 (A14_B1 중심, 8개 돌파가 의존)** — 새 자원·타이머·HUD 표시·캐릭터 뒤 반복 그림 개수 맞추기, 미라주 블록 `Params` 전환까지 한 번에 해야 한다.
3. **A12_B1 애로우 레인 (맵 고정 영역)** — 맨 앞 몬스터 자리에 고정되는 영역, 영역 안 대상 판정(`AoeTargets` 범위를 영역 위치 기준으로), tile 그림 RUID 미확보.

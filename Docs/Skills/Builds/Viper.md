> 작성 2026-12-09 (밤샘 기획) · 상태: **코드 구현 완료 (2026-12-09, 실행 시험 전)** — `Tower/JobCombat.mlua`(`Breaks()`·`Spec`·`Params`·`MakeCast`·`TickDice`·`RollBonusDie`·`StartEnergyOrb`·`TryUltCast`)에 반영. 기본 스킬도 고침: 넵투누스 `Spec.V15`(에너지 50 소비·파티 피해 -20%·해일 400%), 스크류 펀치 끝 끌어당김 1마리(넉백 대신). 훅 봄버 에너지 소비는 기획대로 돌파 `V26_B1`이 붙이고 설명만 맞췄다. 에너지 오브·로디드 다이스 원본 그림은 MSW RUID를 못 찾아 훅 봄버 타격·주사위 눈 그림으로 임시 처리.
> 공통 지시: `_BRIEF.md` · 표: `Viper-breaks.csv`(42줄) · `Viper-builds.csv`(5줄)

# 바이퍼 — 빌드 중심 돌파 개편

## 0. 지금 코드의 바이퍼 장치 (근거: `Tower/JobCombat.mlua`)

| 장치 | 실제 동작 (코드 기준) | 위치 |
|---|---|---|
| 에너지 0~100 | 스킬 타수마다 +5(`EnergyPerHit`), 피스트 인레이지 시전마다 +5(`Spec.V24.res`), 스티뮬레이트 지속 중 매초 +8 | `GainRes` 1466, `AddEnergy` 1492, `TickBuffs` 2415 |
| 충전 완료 | 에너지가 100이 되면 8초. 그동안 직접 공격마다 체력 0.5% 회복. 끝나면 에너지 100 → 50 | `AddEnergy` 1497, `RollCasts` 1534, `TickBuffs` 2423 |
| 에너지 보너스 | 50 이상: 자기 받는 피해 -5%, 100: 공격력 +6% | `SelfReduce` 931, `ResAtkPct` 942 |
| 에너지 소비 | 범용 필드 `useEnergy`(10당 피해 +x%, `stunAt` 이상이면 끝에 기절, `halfUse`, `energyShield`) — 지금 바이퍼 7스킬 중 **아무도 안 씀** | `MakeCast` 1374~1380 |
| 주사위 | 층이 바뀔 때 1개(4차~ 40%로 2개), 1 = 쿨 50% 감소, 2 피해감소, 3 공격력, 4 치명, 5 파티 피해, 6 경험치. 같은 눈 2배 | `TickDice` 2472 |
| 라이트닝 폼 | 자동 20초마다 8초, 파티 공격력 +15%·치명 +20%, 변신 동작 | `Spec.V27`, `TickAuto` 2339, `ApplyBuffSkill` 2071 |
| 끌어당김 | 가장 먼 대기 몬스터 n마리를 가까이 | `mgr:PullQueued` (`TowerRunManager` 919) |
| 기절 | 맨 앞 몬스터 공격 지연 + 기절 중 판정 `mgr:IsStunned()` | `HeroCombat.StunTarget` 2811, `TowerRunManager.HeroSetStun` 1600·`IsStunned` 3314 |

**표 설명과 코드가 다른 곳(이번 개편에서 바로잡음)**
- 스크류 펀치(V03): 툴팁은 "끌어당김 1마리"지만 코드는 넉백(`knock`)만 한다 → `V03_B3` 설명을 "끝날 때 3마리 끌어당김"으로 고침.
- 훅 봄버(V26): 툴팁은 "에너지 전부 소비"지만 코드는 기절 25%만 → 에너지 소비는 돌파 `V26_B1`이 붙인다.
- 넵투누스(V15): 툴팁의 "에너지 50 소비·파티 피해 -20%·마무리 400%"가 코드에 없다(`Spec.V15 = {}`). 그래서 옛 `V15_B4 에너지를 쓰지 않음`·`V15_B5 마나/쿨타임`(궁극기는 게이지라 무의미)은 효과가 없었다 → 교체.
- 이 툴팁 불일치(V03·V26·V15 기본 설명)는 스킬 표 쪽 정리 대상으로 남긴다(이번 산출물 범위 밖).

---

## 1. 빌드 5개

| # | 이름 | 한 줄 정체성 | 핵심 장치 | 보상 | 약점·대가 | 대표 아이콘 |
|---|---|---|---|---|---|---|
| 1 | **만충전 철벽** | 에너지를 100에 붙잡고 맨 앞에서 버틴다 | 충전 완료 상태(에너지 100) | 충전 시간 연장, 회복, 받는 피해 감소, 몬스터 공격력 감소 | 화력이 가장 낮다. 에너지를 쓰는 돌파(빌드 2)와 부딪힌다 | 스티뮬레이트 `V10` |
| 2 | **에너지 방출** | 모았다가 한 번에 쏟는다 | 에너지 소비량(10당 피해 증가) | 훅 봄버·넵투누스 큰 한 방, 50 이상 소비 시 기절, 여진 | 쏟은 직후엔 에너지 보너스(피해감소 5%·공격 6%·충전 회복)를 잃는다. 에너지가 낮을 때 약함 | 훅 봄버 `V26` |
| 3 | **럭키 다이스 도박** | 주사위를 많이 굴리고 눈 합에 건다 | 주사위 눈·같은 눈·덤 주사위 | 버프 겹치기, 눈 합만큼 주먹 피해, 고정 눈 | 결과가 무작위라 판마다 세기가 출렁인다 | 럭키 다이스 `V22` |
| 4 | **번개 변신 폭주** | 라이트닝 폼을 자주·길게 켠다 | 라이트닝 폼 켜짐 여부 | 변신 순간 충격파·번개 구체, 변신 중 연타·쿨 감소 | 변신이 꺼진 동안 화력이 크게 떨어지는 파도형 | 라이트닝 폼 `V27` |
| 5 | **기절 사슬** | 당겨 모으고 기절로 묶고 추격한다 | 맨 앞 몬스터 기절 여부 | 기절한 적에게 추격 피해, 기절 확률·마무리 기절·끌어당김 | 기절이 확률이라 운에 기대고, 기절이 끊기면 추격 피해가 0 | 스크류 펀치 `V03` |

빌드끼리의 관계
- 1 ↔ 2는 **정반대**(붙잡기 vs 쏟기). 스티뮬레이트 `과충전`(빌드 2)처럼 에너지를 채우는 돌파는 양쪽 다 쓸 수 있어 넘나들기가 생긴다.
- 4 ↔ 3: 변신할 때 덤 주사위(`V27_B5`)가 3으로 이어진다. 4 ↔ 5: 변신 충격(`V27_B4`)의 기절이 5의 추격 조건을 채운다.
- 5 ↔ 2: 에너지 폭발 50 이상이면 기절(`V26_B1`) → 기절 추격과 이어진다.

---

## 2. 스킬별 돌파 6개

Status: KEEP = 지금 OptionId·효과 그대로(비용 0) · CHANGED = 이름·설명만 바꾸거나 **기존 범용 필드만으로 `Breaks()` 한 줄 교체**(새 로직 없음) · NEW = 새 코드 필요.

### 피스트 인레이지 `V24` (액티브1 Main)
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| V24_B1 | 기절 추격 | 5 | 5 | NEW | 기절한 적에게 이 스킬 피해 +50% |
| V24_B2 | 버티기 | 1 | 1 | CHANGED | 시전 뒤 2초 받는 피해 -25% (`afterReduce`) |
| V24_B3 | 번개 연타 | 4 | 3 | NEW | 라이트닝 폼 중 7타 → 10타 |
| V24_B4 | 도박 주먹 | 3 | 1 | NEW | 지금 걸린 주사위 눈 합 × 6% 피해 증가 |
| V24_B5 | 에너지 순환 | 2 | 1 | KEEP | 추가 에너지 +5 → +15 |
| V24_B6 | 충격 | 5 | 7 | CHANGED(이름) | 맞은 몬스터 15% 확률로 1초 기절 (옛 이름 "기절 주먹") |

### 스크류 펀치 `V03` (액티브2 Sub)
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| V03_B1 | 기절 마무리 | 5 | 1 | CHANGED | 마지막 타에 맨 앞 몬스터 1초 기절 (`stunLast`) |
| V03_B2 | 번개 돌진 | 4 | 1 | NEW | 라이트닝 폼 중 쿨타임 4 → 2초 |
| V03_B3 | 큰 소용돌이 | 5 | 3 | CHANGED(설명) | 끝날 때 대기 몬스터 3마리 끌어당김 (`pullLast` 그대로) |
| V03_B4 | 에너지 순환 | 2 | 1 | CHANGED | 시전할 때 에너지 +20 (`res`) |
| V03_B5 | 흡수 | 1 | 5 | KEEP | 맞을 때마다 체력 0.5% 회복 |
| V03_B6 | 무장 해제 | 1 | 7 | CHANGED(이름) | 맞은 몬스터 공격력 -10% (4초) (옛 이름 "맥 끊기") |

### 훅 봄버 `V26` (액티브3 Tech)
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| V26_B1 | 에너지 폭발 | 2 | 1 | CHANGED | 에너지 전부 소비: 10당 피해 +12%, 50 이상이면 끝에 1.5초 기절 (`useEnergy`) |
| V26_B2 | 충격 | 5 | 5 | KEEP | 기절 확률 25% → 50% |
| V26_B3 | 절반 방출 | 2 | 3 | CHANGED | 에너지 폭발이 에너지를 절반만 소비 (피해는 전체 기준, `halfUse`) |
| V26_B4 | 기절 추격 | 5 | 1 | NEW | 기절한 적에게 이 스킬 피해 +40% |
| V26_B5 | 무장 해제 | 1 | 1 | KEEP | 맞은 몬스터 공격력 -15% (5초) |
| V26_B6 | 여진 | 2 | 7 | CHANGED | 끝난 뒤 첫 타 피해의 60%로 한 번 더 (`echo`, 에너지 폭발 보너스가 실린 첫 타 기준) |

### 럭키 다이스 `V22` (패시브1 P2)
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| V22_B1 | 더블 다이스 | 3 | 1 | KEEP | 주사위 2개 확률 40% → 70% (4차~) |
| V22_B2 | 장전의 눈 | 2 | 1 | NEW | 주사위를 굴릴 때 눈 합 × 8 에너지 |
| V22_B3 | 다시 굴리기 | 3 | 3 | KEEP | 1이 나오면 한 번 더 굴림 |
| V22_B4 | 숨 고르기 | 1 | 1 | KEEP | 주사위를 굴릴 때 파티 전원 체력 10% 회복 |
| V22_B5 | 트리플 행운 | 3 | 5 | KEEP | 같은 눈 효과 2배 → 3배 |
| V22_B6 | 로디드 다이스 | 3 | 7 | NEW | 층마다 상황에 맞는 눈 1개를 더함 (위기 2 · 정예·보스 5 · 그 외 4) |

### 라이트닝 폼 `V27` (패시브2 P3)
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| V27_B1 | 긴 변신 | 4 | 1 | KEEP | 지속 8 → 12초 |
| V27_B2 | 빠른 변신 | 4 | 1 | KEEP | 쿨타임 20 → 15초 |
| V27_B3 | 번개 충전 | 1 | 1 | CHANGED | 변신할 때 에너지 100 (`fillRes` → 곧바로 충전 완료) |
| V27_B4 | 변신 충격 | 4 | 5 | CHANGED | 변신할 때 앞 5명 300% 피해 + 1초 기절 (`quake`) |
| V27_B5 | 덤 주사위 | 3 | 3 | NEW | 변신할 때 덤 주사위 1개 (변신 동안) |
| V27_B6 | 에너지 오브 | 4 | 7 | NEW | 변신할 때 번개 구체: 0.5초마다 앞 3명 40% (8회) |

### 스티뮬레이트 `V10` (패시브3 P4)
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| V10_B1 | 과충전 | 2 | 1 | KEEP | 매초 에너지 +8 → +14 |
| V10_B2 | 충전 유지 | 1 | 1 | NEW | 충전 완료 8 → 14초 |
| V10_B3 | 번개 재촉 | 4 | 3 | CHANGED | 발동할 때 다른 스킬 남은 대기 30% 감소, 라이트닝 폼 포함 (`timeLeap`) |
| V10_B4 | 덤 주사위 | 3 | 1 | NEW | 발동할 때 덤 주사위 1개 (10초) |
| V10_B5 | 넘치는 힘 | 1 | 5 | KEEP | 지속 중 에너지가 100이면 직접 공격 피해 +25% |
| V10_B6 | 돌진 기절 | 5 | 7 | CHANGED | 발동할 때 앞 3명 200% 피해 + 1.5초 기절 (`dash`·`dashStun`) |

### 리버레이트 넵투누스 `V15` (궁극기)
| OptionId | 이름 | 빌드 | Lv | Status | 효과 |
|---|---|---|---|---|---|
| V15_B1 | 수룡 각성 | 4 | 1 | NEW | 궁극기를 쓰면 라이트닝 폼 즉시 발동 |
| V15_B2 | 바다의 가호 | 1 | 3 | CHANGED(설명) | 시전 중 파티 받는 피해 -35% (`partyReduce` 그대로, 기본값이 코드에 없어 "-20 →" 표기 삭제) |
| V15_B3 | 덤 주사위 | 3 | 1 | NEW | 궁극기를 쓰면 덤 주사위 2개 (10초) |
| V15_B4 | 에너지 폭발 | 2 | 5 | CHANGED | 에너지 전부 소비: 10당 피해 +10% (`useEnergy`) |
| V15_B5 | 소용돌이 해일 | 5 | 1 | CHANGED | 시전할 때 대기 몬스터 3마리 끌어당김 (`pull`) |
| V15_B6 | 충격 | 5 | 7 | CHANGED(이름) | 맞은 몬스터 20% 확률로 1초 기절 (옛 이름 "해일의 충격") |

### 분포 확인
| 빌드 | 개수 | 흩어진 스킬 |
|---|---|---|
| 1 만충전 철벽 | 9 | V24·V03·V26·V22·V27·V10·V15 (7) |
| 2 에너지 방출 | 8 | V24·V03·V26·V22·V10·V15 (6) |
| 3 럭키 다이스 도박 | 8 | V24·V22·V27·V10·V15 (5) |
| 4 번개 변신 폭주 | 8 | V24·V03·V27·V10·V15 (5) |
| 5 기절 사슬 | 9 | V24·V03·V26·V10·V15 (5) |

- 모든 스킬이 3개 이상 빌드로 갈라진다(피스트 인레이지는 5개 빌드 전부).
- 같은 이름 통일: **기절 추격**(V24·V26), **에너지 순환**(V24·V03), **에너지 폭발**(V26·V15), **덤 주사위**(V27·V10·V15), **충격**(V24·V26·V15, 기절 확률), **무장 해제**(V03·V26, 몬스터 공격력 감소).
- 버린 순수 수치 돌파: 송곳 주먹·파괴·대폭발(+60%), 날렵함 3종, 깊은 회전·열 번의 주먹·긴 소환(타수), 대해일(마무리), 긴 자극·빠른 자극·각성·자극의 극치, 분노·번개 감각·약점 간파·번개 걸음, 흉터 2종(자상은 히어로 장치), 불꽃 폭발, 행운의 기운, 해방의 완성.
- 개수: **NEW 13 · CHANGED 17(그중 이름·설명만 5) · KEEP 12**.

---

## 3. 이 판에서 노리는 돌파 조합 (예시)

판 안 돌파는 같은 스킬 3장마다 2종 중 1개라서, 한 판에 4~6개가 현실적이다.

1. **만충전 철벽** — 시작: `V10_B2 충전 유지` + `V27_B3 번개 충전`(변신마다 바로 충전 완료) → `V24_B2 버티기` · `V26_B5 무장 해제` → 특수: `V10_B5 넘치는 힘`, `V03_B5 흡수`, `V15_B2 바다의 가호`. 에너지 소비 돌파(`V26_B1`)는 피한다.
2. **에너지 방출** — 핵심: `V26_B1 에너지 폭발` → 재충전 `V24_B5`/`V03_B4 에너지 순환`, `V10_B1 과충전`, `V22_B2 장전의 눈` → 특수: `V26_B3 절반 방출`(Lv3), `V15_B4 에너지 폭발`(Lv5), `V26_B6 여진`(Lv7).
3. **럭키 다이스 도박** — `V22_B1 더블 다이스` + `V24_B4 도박 주먹` + `V10_B4 덤 주사위` → `V15_B3 덤 주사위`, `V27_B5 덤 주사위` → 특수: `V22_B3 다시 굴리기`, `V22_B5 트리플 행운`, `V22_B6 로디드 다이스`.
4. **번개 변신 폭주** — `V27_B1`·`V27_B2`(가동률 8/20 → 12/15) + `V15_B1 수룡 각성` + `V03_B2 번개 돌진` → 특수: `V24_B3 번개 연타`, `V10_B3 번개 재촉`, `V27_B4 변신 충격`, `V27_B6 에너지 오브`.
5. **기절 사슬** — `V03_B1 기절 마무리` + `V26_B4 기절 추격` + `V15_B5 소용돌이 해일` → 특수: `V03_B3 큰 소용돌이`, `V24_B1 기절 추격`, `V26_B2 충격`, `V10_B6 돌진 기절`, `V15_B6 충격`.

세기 균형 메모
- 빌드 2 완성 시 훅 봄버 1회 ≈ 380% × (1 + 1.2) + 여진 ≈ 약 960%/8초. 기본 훅 봄버(380%)의 약 2.5배지만, 에너지 보너스를 잃고 다른 스킬 돌파를 쓰지 않으므로 한 판 전체 화력은 다른 빌드의 1.5배를 넘지 않게 `useEnergy`를 12(+최대 120%)로 낮춰 잡았다. 시험에서 넘치면 10으로.
- 빌드 4는 변신 가동률이 80%까지 오르므로 Lv7 에너지 오브는 40% × 3명 × 8회로 약하게.
- 빌드 1은 화력 대신 생존. 파티 받는 피해 감소는 궁극기 시전 중에만이라 상시 무적이 되지 않는다.

---

## 4. NEW·CHANGED 구현 명세

### 4-1. `Breaks()` 표 교체 (JobCombat.mlua 276·283·288·296·298·300·301·307·308줄의 바이퍼 항목)

KEEP·이름만 바뀐 것은 그대로 두고 아래만 바꾼다. NEW는 `set`에 새 필드를 넣고 코드가 그 필드를 읽는다(아래 4-2).

```lua
V24_B1 = { set = { stunChase = 50 } }, V24_B2 = { set = { afterReduce = 25 } }, V24_B3 = { set = { formHits = 10 } }, V24_B4 = { set = { diceDmg = 6 } },
-- V24_B5 그대로, V24_B6 그대로(stun 15/1)
V03_B1 = { set = { stunLast = 1 } }, V03_B2 = { set = { formCd = 2 } }, V03_B4 = { set = { res = 20 } },
-- V03_B3·B5·B6 그대로
V26_B1 = { set = { useEnergy = 12, stunAt = 50, stunSec = 1.5 } }, V26_B3 = { set = { halfUse = true } }, V26_B4 = { set = { stunChase = 40 } }, V26_B6 = { echo = 60 },
-- V26_B2·B5 그대로
V22_B2 = { set = { diceEnergy = 8 } }, V22_B6 = { set = { diceLoaded = true } },
V27_B3 = { set = { fillRes = true } }, V27_B4 = { set = { quake = 300 } }, V27_B5 = { set = { bonusDice = 1 } }, V27_B6 = { flag = "energyOrb" },
V10_B2 = { flag = "chargeHold" }, V10_B3 = { set = { timeLeap = 30 } }, V10_B4 = { set = { bonusDice = 1 } }, V10_B6 = { set = { dash = 200, dashTargets = 3, dashStun = 1.5 } },
V15_B1 = { flag = "formWake" }, V15_B3 = { set = { bonusDice = 2 } }, V15_B4 = { set = { useEnergy = 10 } }, V15_B5 = { set = { pull = 3 } },
-- V15_B2·B6 그대로
```

CHANGED 확인 포인트(코드 경로는 이미 있음)
| 돌파 | 필드 | 실행 경로 | `[VRF]` 확인 |
|---|---|---|---|
| V24_B2 | `afterReduce` | `ApplyCast` 1792 `SetReduce("after"..id, 25, 2)` | 기존 `jobcombat cast V24` 뒤 `SelfReduce()` 25 이상 — 확인용 로그 추가 제안 `[VRF] viper brk afterReduce 25` |
| V03_B1 | `stunLast` | `ApplyEffects` 1256 | `HeroCombat.StunTarget` 로그(기절 별) |
| V03_B3 | `pullLast` | `ApplyCast` 1884 | 기존 `[VRF] pull queued n=3` |
| V03_B4 | `res` | `ApplyCast` 1873 `AddEnergy(20)` | `jobcombat cast V03 ... res=` 다음 시전에서 +20 |
| V26_B1 | `useEnergy`·`stunAt` | `MakeCast` 1374~1380, `ApplyCast` 1770·`stunEnd` 1880 | 기존 `jobcombat cast V26 ... res=100` 다음 `res=` 감소 |
| V26_B3 | `halfUse` | `MakeCast` 1377 | 소비 후 에너지 약 50 남음 |
| V26_B6 | `echo` | `ApplyCast` 1851 | 시전 끝 +0.35초 추가 숫자 1개 |
| V27_B3 | `fillRes` | `ApplyBuffSkill` 2131 | 기존 `[VRF] jobcombat viper charged` 가 `jobcombat buff V27` 직후 |
| V27_B4 | `quake` | `ApplyBuffSkill` 2164 | `jobcombat buff V27` 직후 피해 숫자 + 기절 별 |
| V10_B3 | `timeLeap` | `ApplyBuffSkill` 2134 | 제안 `[VRF] viper timeLeap cdV27=` (발동 전후 남은 대기) |
| V10_B6 | `dash`·`dashStun` | `ApplyBuffSkill` 2153 | `jobcombat buff V10` 직후 피해 + 기절. V10 행에 HitFx가 없으면 숫자만 뜬다 → `SkillActionTable` V10 HitFx에 V26 훅 봄버 hit(원본 `5121016/hit/0`) 재사용 권장 |
| V15_B4 | `useEnergy` | `MakeCast` 1374 (궁극기도 `MakeCast` 경유) | `ult cast job=Viper id=V15 res=` 뒤 에너지 0 |
| V15_B5 | `pull` | `ApplyCast` 1780 | `[VRF] pull queued n=3` |
| 이름·설명만 | V24_B6·V03_B3·V03_B6·V15_B2·V15_B6 | 표(`SkillBreakTable.csv`) Name·Desc만 | 돌파 상점 카드 글자 |

### 4-2. NEW 13개

공용 함수 하나를 먼저 만든다 — **`RollBonusDie(mgr, n, dur)`** (`TickDice` 2472 아래에 새 메서드, ServerOnly).
- 주사위 n개를 굴려 눈마다 `TickDice`와 같은 효과를 **태그 `v2vpBonus<눈>`·지속 dur초**로 `mgr:AddBuff` (층 주사위 버프를 지우지 않고 겹친다).
- 배율 = `V22` 돌파 `diceMul`(커진 행운은 이번 표에서 빠졌으므로 1) — 같은 눈 2배 규칙은 덤 주사위끼리만(2개 굴릴 때).
- 눈 1 = 이 캐릭터 액티브 남은 대기 50% 감소(그대로). **눈 6 = 짧은 지속에선 경험치가 무의미하므로 궁극기 게이지 +20%** (`self:AddUlt(self.UltMax * 0.2)`, 바이퍼 설계 문서 §4-5의 제안).
- 눈 그림: 기존 `DiceFxRUIDs`(원본 `5111007/affected/1~7`) 그대로, 캐릭터에 붙여 재생.
- 지금 살아 있는 덤 주사위 눈을 `self._T.bonusEyes = { {eye, till}, ... }`에 기록(도박 주먹이 읽음).
- 로그: `[VRF] viper bonus dice src=<스킬> eyes=3,5 dur=10`.

| # | 돌파 | 발동 시점 · 수치 | 걸 곳 (함수·줄) | 이펙트 | `[VRF]` |
|---|---|---|---|---|---|
| 1 | V24_B1 기절 추격 (+50) | 시전 계산 때 `mgr:IsStunned()`이면 `bonus += p.stunChase` | `MakeCast` 1383 `-- 조건부 피해` 바로 아래 (범용 필드라 #5와 같은 한 줄) | 없음(피해만) | `[VRF] viper stunChase id=V24 +50` |
| 2 | V24_B3 번개 연타 | `Params` 끝에서 `p.formHits`가 있고 `self:On("V27")`이면 `p.hits = p.formHits` | `Params` 742 `return p` 직전 | 기존 V24 연출(타 간격 그대로 늘어남) | `[VRF] viper formHits V24 hits=10` |
| 3 | V24_B4 도박 주먹 (×6) | 시전 계산 때 `bonus += p.diceDmg × (층 주사위 눈 합 + 살아 있는 덤 주사위 눈 합)` | `MakeCast` 1383 아래. 층 주사위 합은 `TickDice` 2492 직후 `self._T.diceSum = 합`으로 저장 | 없음 | `[VRF] viper diceDmg sum=9 +54` |
| 4 | V03_B2 번개 돌진 | `Params` 끝에서 `p.formCd`가 있고 `On("V27")`이면 `p.cd = math.min(p.cd, p.formCd)` (`Cooldown()`이 `Params`를 읽어 자동 반영) | `Params` 742 직전 | 없음 | `[VRF] viper formCd V03 cd=2` |
| 5 | V26_B4 기절 추격 (+40) | #1과 같은 코드(`stunChase` 범용) | 같음 | 없음 | `[VRF] viper stunChase id=V26 +40` |
| 6 | V22_B2 장전의 눈 | 층 주사위를 굴린 뒤 `self:AddEnergy(눈 합 × dp.diceEnergy)` | `TickDice` 2508(`diceHeal` 앞) | 없음(에너지 줄 HUD) | `[VRF] viper diceEnergy +56` |
| 7 | V22_B6 로디드 다이스 | 층 주사위 뒤 고정 눈 1개 추가: 파티원 중 체력 50% 미만이 있으면 2, 이번 스테이지가 정예·보스(`mgr:StageKindFor(현재 스테이지 번호)` = `elite`/`boss`, 번호 속성은 구현 때 확인)면 5, 그 외 4. 태그 `v2vpDiceL`, 지속 600, 배율 `diceMul`. 같은 눈과 겹치면 따로 더해짐 | `TickDice` 2506 부근(눈 효과 적용 루프 뒤) | 원본 `_Resources/Skill/_Canvas/40005.img/skill/400051000/specialAffected0` (MSW RUID 미확보 → msw-search로 찾고, 없으면 원본 PNG 업로드. 고르면 `output/preview/` 원본·MSW 나란히 미리보기) | `[VRF] viper loaded eye=5 reason=boss` |
| 8 | V27_B5 덤 주사위 (1개, 변신 동안) | 라이트닝 폼 발동 때 `RollBonusDie(mgr, p.bonusDice, p.dur)` | `ApplyBuffSkill` 2130 `if sk.id == "V10"` 줄 옆에 `if (p.bonusDice or 0) > 0 then ... end` (V10·V27 공용, dur = 버프 지속) | 주사위 눈 그림 | `[VRF] viper bonus dice src=V27 ...` |
| 9 | V27_B6 에너지 오브 | 라이트닝 폼 발동 때 0.5초 간격 8회 `_TimerService:SetTimerOnce`: `Strike("V27", 40, 0)` → `DealTo(맨 앞, dmg, crit, 오브hit, 3, …)`. 전투가 FIGHT가 아니면 중단 | `ApplyBuffSkill` 2130 부근 `if sk.id == "V27" and self:Flag("V27", "energyOrb")` | 원본 `400051003/shootobj`(구체)·`hit`(5종 중 무작위) — MSW RUID 미확보, msw-search 후 미리보기. 구체 이동 대신 캐릭터 앞 1유닛에 붙여 재생 | `[VRF] viper energy orb k=1..8` |
| 10 | V10_B2 충전 유지 | 충전 완료 시간 `dur = 14` | `AddEnergy` 1498~1499 (`energyPlus` 12초 줄 뒤에 `if self:Flag("V10", "chargeHold") then dur = 14 end`) | 없음 | 기존 `[VRF] jobcombat viper charged` 에 `dur=` 덧붙임 |
| 11 | V10_B4 덤 주사위 (1개, 10초) | 스티뮬레이트 발동 때 `RollBonusDie(mgr, 1, 10)` | #8과 같은 줄(공용) — V10 dur는 버프 지속 10초(긴 자극을 뺐으므로 10 고정) | 주사위 눈 그림 | `[VRF] viper bonus dice src=V10 ...` |
| 12 | V15_B1 수룡 각성 | 궁극기를 넣을 때 `self._T.cd.V27 = 0` → 다음 `TickAuto`에서 라이트닝 폼 발동(이미 변신 중이면 다시 발동해 지속 갱신) | `TryUltCast` 1635 `table.insert(list, self:MakeCast(usk))` 뒤, `uid == "V15" and self:Flag("V15", "formWake")` | 기존 라이트닝 폼 연출(`BuffIntros`) | `[VRF] viper formWake` 다음 `jobcombat buff V27` |
| 13 | V15_B3 덤 주사위 (2개, 10초) | 궁극기를 넣을 때 `RollBonusDie(mgr, 2, 10)` (2개라 같은 눈 2배 가능) | #12와 같은 자리, `Params(usk).bonusDice` | 주사위 눈 그림 2개(0.5초 간격) | `[VRF] viper bonus dice src=V15 eyes=a,b` |

### 4-3. 시험 방법 (짧게, 기능만)

- 기존 `DebugLearn`(579)·`DebugAudit`(616)·`mgr:DebugClearBreaks` 흐름으로 바이퍼 7스킬을 배우고 돌파를 하나씩 켠 뒤, `maker_execute_script` 한 번으로 상황을 만든다: 에너지 100 세팅(`AddEnergy(100)`), 맨 앞 몬스터 기절(`mgr:HeroSetStun(3)`), `self._T.cd.V27 = 0`, 궁극기 게이지 가득.
- 한 번의 플레이에서 위 표 `[VRF]` 문구가 모두 찍히는지만 확인한다(밸런스 장시간 측정 없음).
- 덤 주사위 눈 6 → 궁극기 게이지 증가, 로디드 다이스 이유 문자열(위기·보스·기본) 세 가지를 각각 한 번씩.

### 4-4. 구현 순서 제안
1. `Breaks()` 표 교체 + CHANGED 확인(코드 로직 없음).
2. `Params` 끝 2줄(formHits·formCd), `MakeCast` 조건부 피해 2줄(stunChase·diceDmg), `AddEnergy` 1줄(chargeHold).
3. `RollBonusDie` 공용 함수 → V27_B5·V10_B4·V15_B3, `TickDice` 3곳(diceSum 저장·diceEnergy·로디드).
4. `TryUltCast` 수룡 각성.
5. 에너지 오브·로디드 다이스 그림 RUID 찾기(msw-search) → 미리보기 → 연결.

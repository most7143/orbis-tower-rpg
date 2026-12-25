> 최신 기준: 2026-12-25 · 상태: 구현·짧은 확인 완료 (커밋 전). 현재 수치의 기준 문서는 `../Character-Skill-System.md` '고유 패시브 3단계'

# 직업 고유 패시브 5종 개편 — 구현 기록

사용자 방향(2026-12-25): "기본 효과" 표기가 이상하다, 단계가 오를 때 확실히 강해지는 느낌이 필요하다. 1단계 기본 / 2단계 강화 / 3단계 강력한 새 효과. 스택을 무조건 늘리는 방식은 피한다(히어로 10은 유지). 직업끼리 비슷하지 않게, 해적은 특정 스킬에 종속되지 않게.

## 1. 확정 수치

| 직업 | 1단계 | 2단계 (Lv.9) | 3단계 (Lv.21) |
|---|---|---|---|
| 히어로 콤보 어택 | 콤보당 공격력 +2%, 최대 5, 획득 30% | +2.5%, 최대 10, 40% | +4%, 최대 10, 50% + 콤보를 쓰면 쓴 양의 절반(내림) 환급 |
| 비숍 성수 | 성수당 파티 공격력 +1%, 최대 5, 획득 30% | +1.5%, 최대 5, 40% | +2%, 최대 10, 40% + 성수를 쓰면 1개당 파티 전원 최대 HP 2% 회복 |
| 나이트로드 표식 | 표식 적 받는 피해 +8%, 부착 40%, 약점 노출 표창 60% × 3 | +12%, 50%, 120% × 3, 다크 사이트 습득 | +18%, 50%, 200% × 3 + 표식 적 처치 시 가까운 표식 없는 적에게 전이 |
| 보우마스터 퀴버 | 화살당 치명타 피해 +2%, 화살 폭풍 50% × 5 | +4%, 110% × 5, 닷지 습득 | +6%, 150% × 5 + 폭풍 뒤 화살 5개 환급 |
| 바이퍼 에너지 | 50 이상 받는 피해 −8%, 100이면 공격력 +10% | −12%, +20%, 인듀어런스 습득 | −15%, +35%, 타격당 에너지 +3 + 충전 완료 중 모든 스킬 쿨타임 30% 빠름 |

- 보우마스터 화살 최대는 10 고정(A12 돌파 5로 15). 옛 `ResMax15`·죽은 `ResMax8` 플래그는 삭제.
- 판 안 상점 전용 패시브 카드(장당 패시브 레벨 +2, `ShopPassiveLvPerStar`)는 그대로. 레벨 11 초과분은 2→3단계 기울기로 계속 오른다(예: 히어로 Lv13 = +4.75%).

## 2. 데이터

`RootDesk/MyDesk/Data/CharPassiveTable.csv` — 열 `JobId,Tier,PassiveLv,Grant,Extra,V1,V2,Chance,Max,#Desc`.
- `V1`·`V2`: 직업별 수치 2개(위 표). 레벨 보간 대상.
- `Chance`(획득·부착 확률 %), `Max`(스택 최대), `Extra`(3단계 효과 플래그, `|`로 여러 개), `Grant`(흡수 스킬)는 단계 기준.
- 플래그: `ComboRefund` · `HolyHeal` · `MarkSpread` · `QuiverRefund` · `EnergyPlus3` · `ChargeHaste`.

## 3. 코드

| 파일 | 내용 |
|---|---|
| `Tower/TowerRunManager.mlua` | `LoadPassive`(새 열 읽기, `[VRF] passive row`), `PassiveVal(job, key, lv)`(보간), `DebugPassiveVals()`, `SetAuraBuff(tag, key, value)`(값이 바뀔 때만 파티 버프 갱신), `LiveMonsters()`, `PassiveOnKill(e)`(대기열·맨 앞 처치 양쪽에서 호출), `PassiveCritDmg(actor)` → `ActorCritDmg`에 가산 |
| `Tower/HeroCombat.mlua` | `ComboAtkPerStack` = `PassiveVal V1`, `ComboCap` = 표 `Max`, `RollComboGain` = 표 `Chance`, `UseCombo`에 환급 |
| `Tower/BishopCombat.mlua` | `HolyAtkPct` = 성수 × `V1`, `SyncHolyAura`(파티 버프 `bishopHolyAtk`), `OnHolySpent`(3단계 회복, `UseHoly`와 성수 샘 경로 둘 다). 본인 전용 곱(`DirectMul`·`Strike`)은 제거 |
| `Tower/JobCombat.mlua` | `PVal`, 표식 취약·부착 확률·약점 노출 표창을 단계 기준으로, `OnMarkedKill`(전이), `QuiverCritDmg`, 화살 폭풍 `V2`·환급, 바이퍼 `SelfReduce`·`ResAtkPct`·`Tick` 쿨타임 가속 |
| `Character/CharacterUILogic.mlua` | `PassiveDef` 소개 글, `PassiveParts`·`PassiveLine`(현재 단계 전체 / 다음 단계 바뀌는 것 / 목록 짧은 한 줄), 테스트 훅 `_T.debugStep` |
| `Tower/BattleHUDLogic.mlua`, `Skill/HeroSkillUILogic.mlua` | 소개 글을 같은 문장으로 |

## 4. 더해지는 방식 (체감)

- 히어로 콤보, 바이퍼 에너지 100 공격력: 스킬 피해식에서 따로 곱해지는 괄호 → 다른 공격력 %와 **곱**. 히어로 3단계 10콤보 = ×1.40, 바이퍼 3단계 = ×1.35.
- 비숍 성수: 파티 버프 `AtkPct` → 판 안 공격력 % 합에 **더해짐**(판 밖 7축과는 곱). 3단계 성수 10개 = 파티 전원 +20%p.
- 나이트로드 표식: 받는 피해 증가(`AddVuln "mark"`), 다른 종류 취약과 곱, 상한 `V2VulnCap`.
- 보우마스터: 치명타 피해에 %p 가산. 3단계 화살 10개 = +60%p.
- 파티 전투력(`Account/PowerCalc.mlua`)에는 고유 패시브가 들어가지 않는다 → 전투력 숫자 변화 없음.

## 5. 바뀐 동작 (주의)

- 비숍: 성수 사용 때 모든 단계에서 주던 회복(1개당 1.5%)을 없애고 3단계 전용 2%로 바꿨다. 1·2단계는 성수를 써도 회복이 없다.
- 보우마스터: 화살당 공격력이 없어졌다. 화살 개수에 기대는 돌파(A06 만궁·정조준, A08 만궁의 눈, A12 풀버스트, A15 만궁 폭발)는 개수·가득 여부만 봐서 영향 없음.
- 나이트로드: 표식 폭발 표창(2~3개, 100/130%)과 표식 그림은 전직 4차 기준 그대로.
- `Skill/HeroSkillUILogic.mlua`(옛 스킬 화면)는 문장만 맞췄고 레벨당 수치 표기는 옛 식이다.

## 6. 확인 (2026-12-25, Maker 플레이, 디버그 판)

| 항목 | 결과 |
|---|---|
| `python3 tools/check_csv.py` | 통과 |
| Maker 빌드 로그 error | 0건 |
| `[VRF] passive row` 15줄 | 표 값과 일치 |
| `DebugPassiveVals()` Lv1·7·11 | 히어로 2/2.5/4, 비숍 1/1.5/2, 나이트로드 8·60/12·120/18·200, 보우마스터 2·50/4·110/6·150, 바이퍼 8·10/12·20/15·35 |
| 히어로 환급 | `combo refund used=5 back=2 combo=7` |
| 비숍 파티 버프·회복 | 성수 5개(2단계) 공격력 214 → 230(+7.5%), `holy heal n=3 pct=6.0`(플래그 주입) |
| 나이트로드 전이 | `mark spread from=… to=… ok=true`(주입 1회 + 실제 처치 2회), 2단계 취약 ×1.12 |
| 보우마스터 | 화살 최대 10, 가득일 때 치명타 피해 +40%p(2단계), `arrow storm n=5 pct=110`, `quiver refund res=5`(플래그 주입) |
| 바이퍼 | 에너지 100에서 받는 피해 −12%·공격력 +20%(2단계), `charge haste cd x1.3`(플래그 주입) |
| 화면 | `output/verification/passive_1225/` 12장 |

테스트 방법: 서버 `m:DebugPassiveVals()`, 화면은 클라 `_CharacterUILogic._T.debugStep = 1~3`(끝나면 nil). 판 안 효과는 `h._T.pExtra.<플래그> = true`로 주입.

테스트 주의: 편성 직업(`PlayerEngrave.CompJob` 등)을 서버 메모리에서 잠깐 바꾸면 `PlayerGear.CheckEquip`이 직업이 안 맞는 장비를 자동 해제하고 **저장**한다. 다른 직업을 판에 넣어 볼 때는 편성을 건드리지 말 것.

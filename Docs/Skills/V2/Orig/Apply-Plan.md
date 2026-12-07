> 최신 기준: 2026-12-08 · 상태: 참고 자료 — 원본 스킬 데이터 → 게임 적용 규칙. '몬스터 3칸' 전제는 `../../../Combat-NoCell-Plan.md`로 바뀜

# B단계 적용 설계 (원본 스킬 데이터 → 게임)

작성 2026-11-26 · 구현 에이전트. 근거: `Field-Meaning.md` 부록 A·B, `Resources.md`/`resources.json`, `Docs/Monster/Frame-Data.md`.
유지하는 확정 규칙: 몬스터는 3칸(`HitZoneCells`) 안에서만 피해(`TowerRunManager.InHitZone`), 오라 블레이드 검기 수평 일직선, 1칸 = `MonsterPos.x`, `CellWidth` 1.0.

## (a) 사거리 px → 칸

원본 범위는 캐릭터가 왼쪽을 볼 때 기준. **앞 거리 = `-lt.x`**, lt가 없는 원거리·발사체는 **`range`**.
대상 5직업 공격 스킬 73개(전체 화면 1200px 궁극기 제외)의 앞 거리를 줄 세우면 1/3 지점 ≈ 300px, 2/3 지점 ≈ 420px이다. 이 두 값으로 나눠 세 칸이 고르게 나오게 한다.

| 원본 앞 거리 | 칸 | 예 (원본 px) |
|---|---|---|
| ≤ 300px | **1칸** | 슬래시 블러스트 285, 브랜디쉬 290, 샤이닝 레이 250, 써머솔트 킥 170, 럭키 세븐 300 |
| 301 ~ 420px | **2칸** | 브레이브 슬래시 320, 레이징 블로우 350, 인사이징 380, 레이지 업라이징 420, 에너지 볼트 340 |
| > 420px, 1200px(전체 화면) | **3칸** | 콤보 데스폴트 690, 홀리 애로우 440, 엔젤레이 500, 스크류 펀치 450 |
| 범위 값 없음 (shootobj 발사체·소환·버프) | 3칸 (빈칸 = 지금처럼 피해 구역 끝까지) | 오라 블레이드, 소드 오브 버닝 소울 |

- 기하로 바로 바꾸지 않은 이유: 캐릭터(x −1.0)에서 1칸 몬스터(x −0.4)까지 60px뿐이라, 원본 px를 그대로 재면 거의 모든 스킬이 3칸이 되어 차이가 없다. 그래서 **원본 스킬끼리의 상대 길이**로 나눈다.
- 뜻: `SkillActionTable.RangeCells` = 이 스킬이 닿는 **몬스터 칸 수**. 맨 앞 대상 + 그 칸 안의 대기열 몬스터까지만 범위 피해(`SplashTargetsIn`), 발사체는 그 칸 안의 몬스터만 맞힌다. **시전 가능 여부는 지금처럼 직업 사거리(`JobRanges`)** 그대로(칸 전투 규칙·당기기 유지). 3칸 피해 구역 규칙이 항상 먼저다.
- **대상 수·타수**: 게임 값(`SkillActionTable.Targets`, `HitCount`, `JobSkillTable.ProcHits`)을 그대로 쓴다. 원본 `mobCount`·`attackCount`는 V2 설계 때 이미 줄여 반영했고, 그대로 넣으면 15명·14타 같은 값이 밸런스를 깬다(참고 값은 `SkillOrigTable.csv`).

## (b) 쿨타임·지속시간 경량화

| 원본 값 | 게임 값 (상한) |
|---|---|
| 쿨 없음·≤ 10초 (일반 공격) | 4 ~ 8초 (원본보다 길게 하지 않음) |
| 쿨 11 ~ 60초 | 10 ~ 18초 |
| 쿨 > 60초 (하이퍼 버프·5차·궁극기) | 18 ~ 30초 |
| 지속 ≥ 60초 (상시 버프 200초 등) | 10 ~ 15초 |
| 지속 20 ~ 59초 (소환·5차 버프) | 10 ~ 15초 |
| 지속 < 20초 | 원본 그대로 또는 짧게 |

- 히어로는 V2 설계(사용자 확정)에서 이미 짧게 정해 대부분 표 안이다: 발할라 원본 쿨 120/지속 30 → 18/12, 스카링 소드·스피릿 블레이드 지속 200 → 10, 콤보 데스폴트 쿨 25 → 12, 소드 오브 버닝 소울 지속 20 → 15.
- 표를 벗어난 것(원본보다 김): 오라 블레이드 10초(원본 7), 레이지 업라이징 28초(원본 10). V2 확정 값이라 이번에는 바꾸지 않고 결정 요청으로 남긴다.

## (c) 데이터 흐름

`SkillOrigTable.csv`·`skill_orig.json`(원본) → **`SkillActionTable`(스킬당 1행) / `SkillFxTable`(시간표)** → 코드.

| 원본 | 게임 표·열 | 코드 |
|---|---|---|
| `lt`/`range` → 칸 | `SkillActionTable.RangeCells` (새 열) | `TowerRunManager.SplashTargetsIn`, 발사체 적중 칸 |
| `hit/n` 그림 | `SkillActionTable.HitFx` (`|`로 변형) | 직업 `ApplyHit` |
| `hit.randomHitOrigin`(px) | `SkillActionTable.HitJitterPx` (새 열) | 적중 위치 ±px 흔들기 |
| `hit.randomHitAngle` | `SkillActionTable.HitAngle` (새 열, 1 = 회전) | 적중 이펙트 무작위 회전 |
| `effect` (z ≥ 0) | `SkillFxTable` Kind `cast`, Layer `front` | `TowerPlayer.PlayFxRow` (캐릭터 발밑에 붙음) |
| `effect0…` (z < 0) / `fix=1` | Layer `back` / Kind `castFix` | 같은 함수 (뒤 층 / 시전 위치 고정) |
| `screen` | Kind `screen` (새 종류, 카메라 중앙·맨 위 층) | 같은 함수 |
| `trembleEffect` force·time | Kind `shake`: Scale = force × 0.04 (최대 0.75, C5에서 0.008 → 0.04: 실측 화면 이동이 1px 안팎이라 안 보였음), DurMs = time (최대 800ms), AtMs = 첫 타(`HitMs`) | `ShakeCamera` |
| `ball` / `shootobj/b1` | 발사체 그림 (히어로 `ShotRUIDs`), 없으면 기본 발사체 | 수평 일직선, **공용 속도 `TowerRunManager.BallSpeed` = 12(초당 1200px)** |
| `mob` (pos 2) | 머리 위 상태 그림 | 몬스터 `head` 위치 |
| `special`·`summon`·`affected` 등 스킬 고유 | 직업 코드 속성 | 직업 코드 |

### 몬스터 lt/rb·head 사용 (`MonsterBodyTable` + `.userdataset` 새로 등록)

- `TowerRunManager.MonHitPos(e, jitterPx)`: **몸 상자(lt/rb) 가운데**(월드, Scale 반영, 오른쪽을 보면 x 반전) + ±jitter. 적중 이펙트는 이 자리에.
- `MonBodyX(e)`: 몸 상자 좌우 끝 x → 발사체가 이 구간과 겹칠 때 적중.
- `MonHeadY(e)`: 머리(head) 높이(로컬, 붙는 그림용) → 상태 아이콘·자상·흉터 그림.
- 값이 없으면 지금처럼 대기 그림 높이로 잰 값(`monMid`/`monTop`)을 쓴다.
- 지금은 몬스터당 대표값(stand 0번 프레임 = `BodyLt/BodyRb/BodyHead`)을 쓴다. 프레임마다 따라가는 것(`MonsterFrameTable`)은 몬스터 애니메이션 프레임 번호를 서버가 모르므로 이번에는 하지 않는다.

## 추가 (구현 중 확정)

- 쿨타임: 메인 세션 결정으로 **V2 값이 원본 cooltime보다 길면 원본 값으로 줄인다**(원본이 3초 미만이면 3초). 목록은 `Orig-Progress.md` 'B단계 — 쿨타임 경량화'.
- 발사체: `SkillActionTable.BallClip`(원본 ball/shootobj RUID, `default` = 직업 기본 발사체). 대상 = 원본 `info.type 2`(원거리 발사) 또는 ball/shootobj 있음. 타마다 발사체 1개, `TowerPlayer.LaunchBall`이 수평으로 날려 칸마다 몸에 닿을 때 그 몬스터만 맞힌다(히어로 오라 블레이드는 `HeroCombat` 자체 발사체로 같은 규칙).
- 원본에 trembleEffect가 없는 스킬의 흔들기 행은 지웠다(H13·N07·N10·B10·V12·V15).

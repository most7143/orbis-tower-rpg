> 최신 기준: 2026-12-25 · 상태: 구현 완료, Maker 실행 확인 전 (작성 시점에 사용자가 Maker에서 플레이 중이라 refresh·play 를 하지 않았다)

# 전투 템포 개편 (2026-12-25 사용자 확정)

## 1. 목표
- 기본 공격을 1초에 한 번으로(주기 = 동작 길이).
- 몬스터는 모두 맨 앞까지 걸어와 한 덩어리로 선다. 사거리는 "파티 몇 번째 자리까지 때리는지"에만 쓴다.
- 캐릭터 체력 30% 감소.
- 초반(1·2층) 템포 2배: 몬스터 체력 초반 배율, 대기 시간 단축, 걷는 속도 상향.
- 나이트로드 기본 공격이 표창을 던지는 동작으로 보이게.
- 밸런스 측정은 하지 않는다(사용자가 직접 플레이).

## 2. 바뀐 값

| 항목 | 전 | 후 | 위치 |
|---|---|---|---|
| 기본 공격 주기·동작 길이 | 1.2초 | **1.0초** | `RunConfig.csv` `BasicAttackTime`(새 키) · `TowerRunManager.BasicAttackTime` |
| 기본 공격 피해 배율 | 0.45 | 0.45 (그대로. 화력 약 +20% 는 의도) | `TowerRunManager.BasicDmgMul` |
| 몬스터 서는 자리 | 사거리 칸(1·2·3) + 흩어짐 | **모두 1칸** + 흩어짐 0~0.4 | `TowerRunManager.MonStandCell`·`LayoutWave` |
| 웨이브 4·5번째 원거리 취급 | `RangedRatio` 0.34 | **삭제** | `IsRangedSlot`·`RangedRatio` 속성·RunConfig 줄 삭제 |
| 몬스터 사거리 | 서는 칸 + 대상 선택 | **대상 선택(`PickTarget`)만**. `MonsterTable.AttackRange` 그대로 | `TowerRunManager.MonRange` |
| 캐릭터 BaseHp (히어로/비숍/나이트로드/보우마스터/바이퍼) | 180 / 135 / 143 / 143 / 165 | **126 / 94.5 / 100.1 / 100.1 / 115.5** | `CharJobTable.csv` |
| 캐릭터 HpPerLv (같은 순서) | 18 / 13.5 / 14.25 / 14.25 / 16.5 | **12.6 / 9.45 / 9.98 / 9.98 / 11.55** | `CharJobTable.csv` |
| 초반 층 몬스터 체력 배율 | 없음 | **1층 ×0.5 · 2층 ×0.75 · 3층부터 ×1** | `RunConfig.csv` `EarlyFloorHpMul` = `0.5|0.75`(새 키) · `TowerRunManager.EarlyHpMul()` |
| 스테이지 사이 상점 휴식 | 6초 | **3초** | `RunConfig.csv` `ShopRestSec`(새 키) |
| 처치 뒤 다음 몬스터 대기 | 0.3초 | **0.1초** | `RunConfig.csv` `NextSpawnDelay`(새 키) |
| 몬스터 걷는 속도 | 2.25 | **3.5** | `RunConfig.csv` `MonsterWalkSpeed` |
| 나이트로드 기본 공격 동작 | 아바타 기본 ATTACK(휘두르기) | **`swingO1` 3프레임 0.6초**(표창 던지기) | `TowerPlayer.BasicActionByJob` |

- 코드 속성 기본값도 RunConfig 와 같게 맞췄다(`SpawnOffsetX` 3.2 → 6.0, `MonsterWalkSpeed` 2.6 → 3.5 포함. 둘은 표가 늘 덮어쓰던 값이라 실제 동작은 표 값 그대로).
- `MeleeGap`·`RangedOffset`·`RangedGap` 은 옛 줄 서기 값으로 코드에서 쓰지 않는다(RunConfig 설명에 "사용 안 함" 표시).

## 3. 규칙 상세

### 3-1. 몬스터 자리
- `MonStandCell(monster)` = 1. 예외는 `_T.standOf[monster]` 에 적힌 칸.
  - 보스 소환물: 예전처럼 2·3칸(`BossSummon` 이 `standOf` 에 기록).
  - 날아오른 보스: `BossFrontRange(칸, true)` 가 기믹 칸을 기록하고, 내려올 때 `BossFrontRange(이전 사거리, false)` 가 지운다 → 내려오면 맨 앞 칸.
  - `standOf` 는 `BossClearSummons`(보스 처치·판 끝·새 판)에서 비운다.
- 자리 = `CellX(서는 칸) + SlotJitter(0~MonsterSpread 0.4)`. 5마리가 0.4 폭 안에 흩어져 선다.
- 몬스터 사거리 `MonRange` = `MonsterTable.AttackRange`(1~3). `PickTarget(range)` 이 살아 있는 구성원 앞에서 range 번째까지 위치 확률(50·35·15)로 고른다.
- `MonsterTable.Ranged` 열·`TowerMonster.IsRanged` 는 이제 동작에 영향이 없다(값만 남음).

### 3-2. 닿지 않음·범위 판정 확인 결과
- `CanReach` = 몬스터의 **지금 위치 칸**(`CellAt`) ≤ 캐릭터 사거리. 1칸 범위는 `MonsterPos.x + 0.5` 까지라, 흩어짐 0.4 안의 몬스터는 모두 1칸 → 히어로·바이퍼도 도착한 몬스터는 전부 닿는다.
- `PullIfUnreachable`: 2칸 이상에 멈춘 대상만 당긴다. 일반 몬스터는 이제 해당 없음. 날아오른 보스는 예전처럼 당기지 않는다.
- 피해 판정(스킬·발사체·범위)은 `InHitZone`(등장 자리 + 0.3 까지 = 화면에 보이면 맞음)만 쓰고 칸 계산을 쓰지 않는다. `SplashReach` 는 쓰는 곳이 없다.
- 단일 대상 고르기(`NearestQueueIndex`·`RetargetFocus`)는 x 위치 기준이라 그대로 동작한다.

### 3-3. 걷는 속도
- 걷기는 위치만 옮기고(`TowerMonster.OnUpdate`), 이동 그림은 속도와 무관하게 같은 클립을 재생한다. 도착 판정은 한 프레임 이동량 이하(`|dx| <= step`)라 속도가 올라도 지나치지 않는다.
- 출발 간격은 거리 기준(`SpawnSpacing` 0.35 + 0~0.15)이라 도착 간격이 0.16~0.22초 → 0.10~0.14초로 줄어든다. 등장 자리(6.0)에서 맨 앞까지 약 2.7초 → 1.7초.
- 몬스터 첫 공격 대기 = 공격 간격 + 걷는 시간이라 걷는 시간이 줄어든 만큼 첫 공격도 빨라진다.

### 3-4. 직업별 기본 공격 동작
- `TowerPlayer.BasicActionByJob` = `직업=프레임@길이` 를 쉼표로 잇는다. 여기 없는 직업은 아바타 기본 ATTACK.
  - 지금 값: `Bowmaster=shoot1:0:-150|shoot1:1:-150|shoot1:2:300@0.6,NightLord=swingO1:0:-150|swingO1:1:-150|swingO1:2:300@0.6`
- 재생 경로: `QueueHit` → `PlayAttackMotion` → `PlayAction`. 조작 캐릭터와 2·3번 구성원이 같은 경로다(구성원도 상태 머신 `MemberAttackState` 를 타지 않는다. 지금까지 보우마스터 구성원이 쓰던 경로).
- 타격·발사체 출발 = `HitTimeOf`(음수 프레임 합 0.3초) ÷ 배속. 아바타 ATTACK 때의 `HitSyncDelay` 0.3초와 같은 시점이다.
- 나이트로드 후보(속성 값만 바꿔 시험. 모두 한손 O 계열 그림이 있는 동작):
  1. `swingO1:0:-150|swingO1:1:-150|swingO1:2:300@0.6` — 지금 값. 럭키 세븐(N01)과 같은 던지기 동작
  2. `swingO2:0:-180|swingO2:1:-180|swingO2:2:300@0.66` — 팔을 뒤로 크게 뺐다가 내미는 동작(트리플 스로우 N06)
  3. `stabO1:0:-180|stabO1:1:300@0.48` — 앞으로 내미는 2프레임
  4. `swingO3:0:-150|swingO3:1:-150|swingO3:2:300@0.6` — 위에서 아래로

## 4. 완료 조건 (Maker 확인 항목)

| # | 확인 | 방법·로그 |
|---|---|---|
| 1 | 설정이 읽힘 | 부팅 로그 `[VRF] tempo config basicAtk=1 shopRest=3 nextSpawn=0.1 walk=3.5 spawnX=6.0 earlyHp=0.5|0.75` (숫자 표기는 `1`/`1.0` 처럼 다를 수 있음) |
| 2 | 기본 공격 1초 | 1티어 무기·공속 보너스 0 이면 캐릭터가 1초마다 기본 공격. `hit apply reason=` 간격 약 1.0초 |
| 3 | 몬스터가 모두 맨 앞에 | `[VRF] front layout 이름@c1r사거리x위치 ...` 에서 모든 일반·정예가 `@c1`, x 가 맨 앞 자리 +0~0.4. 화면에서 5마리가 한 덩어리 |
| 4 | 사거리는 대상에만 | `[VRF] nocell monster attack ... range=N target=...` — range 1 몬스터는 1번 자리만, range 2·3 은 2·3번 자리도 맞음 |
| 5 | 근거리 직업이 닿음 | 히어로·바이퍼만 살아 있어도 전투가 멈추지 않음. `front monster unreachable` 로그가 일반 몬스터에서 나오지 않음 |
| 6 | 보스 날아오르기 | `[VRF] boss mech fly start` 뒤 `[VRF] boss stand cell fly=true cell=2(또는 3)`, 끝나면 `fly=false cell=1`. 나는 동안 근거리 직업 공격 불가 |
| 7 | 보스 소환물 | 소환물이 보스 뒤 2·3칸에 섬(`front layout` 의 `TowerSummon_*@c2`/`@c3`) |
| 8 | 캐릭터 체력 | 1차 Lv1 히어로 139 · 비숍 104 · 나이트로드 110 (로비 캐릭터 창·판 안 체력바). 로비 전투력이 내려감 |
| 9 | 초반 몬스터 체력 | 1층 로그 `... earlyHpMul=0.50 ... hp=60`(스테이지 1 밸런스형 일반), 2층 `earlyHpMul=0.75`, 3층 `1.00`. 심연·보스전 `1.00` |
| 10 | 휴식·대기 | `[VRF] shop rest start sec=3`, 처치 뒤 다음 몬스터가 거의 바로 나옴 |
| 11 | 걷기 | 몬스터가 약 1.7초에 맨 앞까지 옴. 걷기 그림·도착 자리 떨림 없음 |
| 12 | 나이트로드 동작 | `[VRF] basic action job=NightLord frames=swingO1... time=0.6 hitAt=0.30`, `[VRF] basic action play ... member=true/false`. 조작 캐릭터일 때와 2·3번 구성원일 때 모두 던지는 동작, 무기(아대)가 사라지지 않음, 표창이 팔을 내미는 순간 출발 |
| 13 | 보우마스터 회귀 | 활 쏘기 동작·화살 출발 시점이 전과 같음 (`basic action job=Bowmaster`) |

## 구현 기록 (2026-12-25)

### 바꾼 파일
- `RootDesk/MyDesk/Tower/TowerRunManager.mlua`
  - 속성: `BasicAttackTime` 1.0, `ShopRestSec` 3, `NextSpawnDelay` 0.1, `MonsterWalkSpeed` 3.5, `SpawnOffsetX` 6.0, 새 `EarlyFloorHpMul`. `RangedRatio` 삭제.
  - `LoadRunConfig`: `BasicAttackTime`·`ShopRestSec`·`NextSpawnDelay`(숫자)·`EarlyFloorHpMul`(문자열) 읽기 추가, `[VRF] tempo config` 로그.
  - 새 함수 `EarlyHpMul()`(몬스터 최대 체력 식 두 곳 `SpawnMonster`·`MonsterBaseHp` 에 곱함), `MonStandCell(monster)`.
  - `MonRange`: 원거리 자리 최소 2칸 규칙 삭제. `IsRangedSlot` 삭제. `LayoutWave`·`SpawnMonster` 의 자리 계산을 `MonStandCell` 로.
  - `BossFrontRange(r, fly)`: 두 번째 인자 추가(서는 칸 기록). `BossSummon`·`BossClearSummons` 에 `standOf` 처리.
- `RootDesk/MyDesk/Tower/BossMechanics.mlua`: `BossFrontRange` 호출 두 곳에 `true`/`false`.
- `RootDesk/MyDesk/Tower/TowerPlayer.mlua`: `ShootJobs`·`ShootFrames`·`ShootTime`·`IsShooterJob` → `BasicActionByJob`·`BasicActionOf()`.
- `RootDesk/MyDesk/Data/RunConfig.csv`: 새 키 4개, `MonsterWalkSpeed` 3.5, `RangedRatio` 줄 삭제, 안 쓰는 키 설명.
- `RootDesk/MyDesk/Data/CharJobTable.csv`: BaseHp·HpPerLv ×0.7.
- 문서: `Docs/Combat/Basic-Attack-Rule.md`, `Docs/Combat-NoCell-Plan.md`, `Docs/Combat/Difficulty-Floor1.md`, `Docs/Economy-Balance-Year.md`, `Docs/README.md`, `Archive/As-built.md`.

### 확인한 것
- mlua LSP 진단: `TowerRunManager`·`TowerPlayer` 0건, `BossMechanics` 오류 0·경고 0(정보 25건은 전부터 있던 다른 스크립트 참조 안내).
- `python3 tools/check_csv.py`: CSV 문제 없음.
- 캐릭터 체력을 따로 적어 둔 코드는 없다(`PlayerRoster.CharStat` 이 표에서 읽고, 로비 표시·`PowerCalc` 전투력이 이 값을 쓴다).

### 디버그 방법
- 층 지정 판: `DebugStartFloor(1)` / `(2)` / `(3)` → 첫 몬스터 로그의 `earlyHpMul`·`hp` 비교.
- 나이트로드 동작 후보: `TowerPlayer.BasicActionByJob` 속성 값의 `NightLord=` 부분만 바꿔 refresh.
- 값 되돌리기: RunConfig 의 `EarlyFloorHpMul` 을 `1` 로 두면 초반 배율 끔.

### 알려진 한계·걱정
- Maker 실행 확인을 하지 않았다(위 표 전체).
- 나이트로드 조작 캐릭터는 이제 상태 머신 ATTACK 을 타지 않으므로 엔진 무기 공격 소리가 나지 않는다(보우마스터와 같은 상태). 표창 발사·피격 소리는 그대로.
- 몬스터 5마리가 0.4 폭 안에 겹쳐 서므로 머리 위 체력바·이름표가 겹쳐 보일 수 있다. 넓히려면 `MonsterSpread`(코드 속성)를 0.5 미만에서 조정(0.5 를 넘으면 2칸 판정이 되어 근거리 직업이 닿지 않는다).
- 사거리 2·3 보스도 평소에는 맨 앞에 선다(예전에는 자기 사거리 칸에 서서 근거리 파티면 당겨 왔다).
- `TowerPlayer` 의 옛 속성(`ShootJobs` 등)을 모델에서 따로 덮어쓴 값이 있었다면 refresh 때 버려진다.
- 캐릭터 체력 30% 감소와 기본 공격 +20%, 1·2층 몬스터 체력 감소가 함께 들어가 3층 이후 체감 난이도가 오른다(의도된 방향인지 플레이로 확인 필요). `Docs/Combat/Difficulty-Floor1.md` 4절 실측 표는 감소 전 기록이다.

## 2차 조정 (2026-12-25, 사용자 확정 뒤 Maker 실측)

| 항목 | 1차 | 2차(현재) |
|---|---|---|
| 기본 공격 주기·동작 길이 `BasicAttackTime` | 1.0초 | **0.7초** |
| 캐릭터 체력 `CharJobTable` BaseHp / HpPerLv | 원래의 0.7배 | **원래의 0.5배** (히어로 90 / 9, 비숍 67.5 / 6.75, 나이트로드·보우마스터 71.5 / 7.13, 바이퍼 82.5 / 8.25) |
| 초반 층 몬스터 공격력 `EarlyFloorAtkMul` (새 키) | 없음 | **1층 0.7배, 2층 0.85배** (`EarlyAtkMul()`, 심연·보스전 제외) |

실측(1레벨 파티, 아무것도 사지 않음, 1층):

| 스테이지 | 바꾸기 전 | 1차 | 2차 |
|---|---|---|---|
| 1~4 (일반) | 47~52초 | 22~26초 | 19~22초 |
| 5 (정예) | 재지 않음(문서 기준 약 60초) | 전멸 | 37초, 클리어 |

- 아바타 굳음: 2·3번 구성원 계속 감시(`StartAvatarWatchdog`, 로그 `[VRF] avatar stuck(idle) -> rebuild`)가 5스테이지 클리어 직후 1회 잡아 복구함. 굳는 것 자체는 아직 남아 있음(원인 미확정).
- 받는 피해 숫자: 구성원이 맞을 때도 보라색 스킨(`ShowTakenDamage`).

## 3차 조정 (2026-12-26, 사용자 확정)

액션이 너무 빨라 보여 기본 공격을 늦추고, 템포가 다시 느려지지 않게 몬스터 체력을 함께 낮췄다.

| 항목 | 2차 | 3차 |
|---|---|---|
| `BasicAttackTime` | 0.7 | 0.9 |
| `MonsterWalkSpeed` | 3.5 | 2.8 |
| `MonsterHpBase` / `MonsterHpPerLevel` | 80 / 40 | 56 / 28 (×0.7, 모든 층·정예·보스 공통) |

`EarlyFloorHpMul`(0.5|0.75)·`EarlyFloorAtkMul`(0.7|0.85)·캐릭터 체력은 그대로.

### 난이도 목표: 1레벨 계정은 1층 절반쯤에서 실패 (2026-12-26, 사용자 확정)

오토 모드(상점 자동 구매)로 1레벨 파티를 1층에 넣어 잰 결과다. 판마다 한 번씩만 쟀다.

| 설정 | 결과 |
|---|---|
| `EarlyFloorAtkMul` 0.7 | 25스테이지 통과 |
| `EarlyFloorAtkMul` 1.6 | 22스테이지 통과 (리더만 깎임) |
| `EarlyFloorAtkMul` 1.2 + `StageAtkLast` 5 | 24스테이지 진행 중 리더만 쓰러짐 |
| **`EarlyFloorAtkMul` 1.2\|1.1 + `StageAtkLast` 12 (적용)** | **15스테이지(정예)에서 전멸**, 스테이지당 10~20초 |

- `StageAtkLast`(신규): 몬스터 공격력에만 곱하는 층 안 직선 곡선(스테이지 1 = 1배 → 마지막 = 이 값). 체력에는 곱하지 않아 템포는 그대로다. **모든 층에 적용**되므로 2층 이후 중·후반 스테이지도 함께 아파졌다 — 높은 층 난이도는 따로 재지 않았다.
- 파티가 약할 때는 몬스터가 맞기 전에 죽어 피해가 거의 없다가, 15 정예에서 한꺼번에 무너지는 모양이다(14스테이지까지 체력 거의 가득).

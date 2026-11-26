# 전투 개편 C단계 실측 결과 5차 — 남은 미확인 5개 (2026-11-26)

작성: 테스트 에이전트. 커밋 없음. 이전: `Test-Result-C1~C4.md`.
실측 맵 `map://skilllab`(`SkillLabManager`), 실전 `OrbisTower` 5층. 런타임 오류 0(`attempt to`·`LEA-` 0건), 빌드 오류 0.

## 결과 표

| 항목 | 결과 | 증거 | 고친 파일 |
|---|---|---|---|
| 1. 작은 몬스터 상대 발사체 높이 | **확인(실측 맵)**. 발사체 비행 높이 = 맨 앞 몬스터 몸 가운데. 주황버섯(몸 58px) y 0.25, 돼지(몸 40px) y 0.16, 스톤 마스크 y 0.31. B01 구슬·A01 화살이 버섯·돼지 몸 가운데로 날아가 몸에서 맞음. 실전 5층은 비행 장면을 못 찍음(로그만: B02 y 0.34/0.22) | `[VRF] ball launch B01 ... y=0.25`, `A01 ... y=0.16`, `N14 ... y=0.25` / `skilllab_C5_B01_slow_5~8`, `skilllab_C5_A01_small_7~10`, `stage_C5_f5_1~4` | `TowerPlayer.mlua`(발사 로그에 y 추가) |
| 2. B32 리저렉션 | **확인**. 테스트 함수로 아군을 쓰러뜨리면 HP 40%로 부활 + 2초 막기, 같은 층 두 번째는 부활 안 함(층마다 1번). 시전 그림·affected(앞)·affected0(뒤) 재생 | `[VRF] SkillLab down -> revived pct=40 hp=4000.0 block=true`, `[VRF] SkillLab down -> not revived` / `skilllab_C5_B32_1~5` | `SkillLabManager.mlua`(`DownAlly()` 추가) |
| 3. N14 shootobj e1(끝 그림) | **확인(이미 구현돼 있었음)**. 발사체가 칸 끝(x≈2.1)에서 사라질 때 e1(a5958d56) 재생, 발사체 5개 모두 | `[VRF] ball end fx N14 clip=a5958d56 x=2.12 y=0.25 left=3 serial=...` 20건 / `skilllab_C5_N14_1~7` | `TowerPlayer.mlua`(e1 재생 로그) |
| 4. 홀리 매직쉘 repeat0 | **확인 + 버그 2개 수정**. repeat0(fc941b17)이 보호막 동안 반복, 12초 뒤 지워짐. (1) 보호막이 먼저 깨져도 repeat0가 12초 남던 것 → 막기가 없어지면 바로 지움. (2) 먼저 깨진 보호막의 12초 끝 타이머가 새로 건 보호막을 지우고 HP 8% 회복까지 하던 것 → 시전 번호로 막음 | `repeat0 on serial=... dur=12.0`, `repeat0 off (block gone)`, `repeat0 off (time)`, `old end timer skipped tok=1` / `skilllab_C5_B04_repeat0_1~4` | `BishopCombat.mlua`(`TickShell`·`PlayBack` 반환값) |
| 5. 화면 흔들림 세기 | **흔들리지만 거의 안 보였음 → 세기 5배로 조정**. 화면 가운데 월드 좌표 최대 이동: 기존 H06 0.007(0.7px)·H09 0.011·V25 첫 줄 0.000 → 조정 뒤 H06 0.035·H09 0.053·V25 0.004/0.053. 시간은 최대 800ms 그대로 | `[VRF] shake scale=0.280 dur=0.72 cam=true` → `shake measured maxMove=0.035` 등 | `SkillFxTable.csv`(shake 4행 Scale), `TowerPlayer.mlua`(측정 로그), `Apply-Plan.md`(규칙 0.008→0.04) |

## 자세한 내용

### 1. 발사체 높이
- 실측 맵 기본 탄속(12)으로는 1칸까지 0.06초라 스크린샷에 안 잡혀, 테스트 중에만 `lab.BallSpeed = 1.2`로 늦춰 찍었다(코드 값은 그대로).
- `_UtilLogic:SetClientTimeScale(0.3)`은 효과가 보이지 않았다(발사체 그림이 `ElapsedSeconds` 기준으로 움직임). 테스트 뒤 1로 되돌림.
- 1칸 몬스터 키를 따라가므로 1칸이 돼지면 2칸 버섯에는 몸 아래쪽을 지나간다(그래도 몸 범위 안).
- 실전 5층: `DebugStartFloor(5)` + 탄속 1.5로 돌렸으나 찍은 시점에 비숍 창비(낙하 연출)만 잡히고 수평 비행 장면은 없었다. 로그상 B02 발사 높이 0.34·0.22(맨 앞 몬스터에 따라 바뀜).

### 2. 리저렉션 시험 방법
```lua
local lab = _EntityService:GetEntityByPath("/maps/SkillLab"):GetComponent("script.SkillLabManager")
lab:Equip("Bishop", "B04,B32")
lab:DownAlly()   -- 쓰러짐 흉내: TowerRunManager와 같은 순서로 Bishop:ResurrectPct 호출
```
- 주의(남은 문제): 리저렉션의 2초 무적 막기(`AddBlockFor(e, 99, 2, "", nil)`)가 같은 대상의 매직쉘 막기를 **덮어쓴다**. 실측에서 부활 2초 뒤 매직쉘도 같이 사라졌다(`repeat0 off (block gone)`). 막기가 대상당 1개만 저장되는 구조(`TowerRunManager.AddBlockFor`) 때문. 이번에는 고치지 않았다.

### 4. 매직쉘
- 실측 맵 쿨타임 10초 < 보호막 12초라 먼저 깨진 보호막의 끝 타이머가 새 보호막을 지우는 문제가 드러났다(실전도 막기 5번을 다 쓰면 같은 일이 생길 수 있음). 수정 뒤 `old end timer skipped tok=1` 확인.
- 실측 맵은 몬스터가 공격하지 않아 막기를 시험할 때 `blocks[p].n = 0`으로 강제로 깼다. 이 경우 앞쪽 보호막 그림(repeat, AddBlockFor가 붙인 것)은 실측 맵 쪽 처리 한계로 남는다(실전 `TowerRunManager`는 막기를 다 쓰면 그 그림도 지움).

### 5. 흔들림
- 원본에 trembleEffect가 있는데 표에 흔들기 행이 없는 스킬: H24(force 7), H25(6·18), N29(30·30), V29(1·12), V31(20·10·5·45…). H25는 H09 동작을 같이 써서 흔들리고, 나머지는 흔들기 없음. 이번에는 추가하지 않았다(세기만 조정).

## 남은 것

| 심각도 | 내용 |
|---|---|
| ~~중~~ 해결 | 리저렉션 2초 무적이 매직쉘 막기를 덮어씀 → 무적을 막기와 따로 저장(`AddGuard`/`InGuard`, `TryBlock`이 무적 먼저 확인). 실측: 매직쉘 → 쓰러짐 → 부활(`block=true guard=true`) → 3초 뒤 `shell=true guard=false` |
| 하 | trembleEffect 있는 H24·N29·V29·V31 흔들기 행 없음 |
| 미확인 | 실전 작은 몬스터 상대 수평 발사체 장면 스크린샷(로그로는 몸 가운데 높이) |

## 스크린샷 (`output/verification/`)
- `skilllab_C5_B01_slow_5~8.jpg` — B01 구슬이 주황버섯 몸 가운데 높이로 비행·적중(탄속 1.2).
- `skilllab_C5_A01_small_7~10.jpg` — A01 화살이 돼지 몸 가운데 높이로 비행, 3칸 돼지 몸에서 적중.
- `skilllab_C5_N14_1~7.jpg` — N14 표창 비행(탄속을 늦춰 여러 개가 겹쳐 보임).
- `skilllab_C5_B32_1~5.jpg` — 리저렉션 시전·affected 연출.
- `skilllab_C5_B04_repeat0_1~4.jpg` — 매직쉘 보호막.
- `stage_C5_f5_1~4.jpg` — 실전 5층(비숍 창비·전사 검기, 수평 발사체 장면 없음).

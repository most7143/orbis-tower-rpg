# C7 — 자동 발동 스킬 3개 원본 캐릭터 동작 (2026-11-26)

대상: B04 홀리 매직쉘(Guard), B12 프레이(Instinct / 실전은 궁극기), V27 라이트닝 폼(Auto).
그동안 `SkillActionTable`의 `ActionFrames`가 비어 있어 발동해도 캐릭터가 움직이지 않았다.

## 1. 원본에서 뽑은 동작

뽑는 법(기존 행과 같음): 원본 몸 동작 `Character/00002000.img/<action>`의 프레임 노드(`action`·`frame`·`delay`)를 순서대로 `동작:프레임:지연ms`로 잇는다. 음수 지연 = 타격(적용) 전 프레임, 재생 시간은 절댓값. `ActionTime` = 지연 절댓값 합.
예: H06 `incising` = `alert:2:0|swingT1:0:-90|swingT1:0:-600|swingT1:2:30` (원본과 일치 확인).
원본 위치: `/Volumes/P7/MapleStoryWorld/최신메이플데이터/Character/Character/_root.xml` (00002000.img).

| 스킬 | 원본 action | ActionFrames | ActionTime |
|---|---|---|---|
| B04 | `holyshield` | `stabO1:0:-300\|stabO1:1:420` | 0.72 |
| B12 | `5thPray_Pre` | `alert:0:120\|alert:1:120\|alert:2:120` | 0.36 |
| V27 | `5thTransform` | `alert:0:240\|alert:1:240\|alert:2:240` | 0.72 |

- 세 동작 모두 원본 자체가 기본 동작 프레임(stabO1·alert)으로 풀려 있어 아바타가 그대로 재생한다(따로 풀어 쓸 필요 없음).
- `Action` 열도 원본 이름(`holyshield`·`5thPray_Pre`·`5thTransform`)으로 바꿨다(정보용, 코드는 안 읽음).
- B04 음수 합 300ms = 기존 보호막 적용 타이머(0.3초)와 같다. 판정 시각은 바뀌지 않는다.

## 2. 코드

| 파일 | 내용 |
|---|---|
| `Tower/TowerPlayer.mlua` | `PlayAutoMotion(skillId, frames, duration)` (Client) 추가 — 일반 시전과 같은 `PlayAction` 경로. 같은 순간 오는 공격 동작을 먼저 받도록 `AutoMotionGrace`(0.1초) 기다리고, 공격·스킬 동작이 진행 중이면 끝난 뒤 재생, `AutoMotionWait`(1.5초) 안에 빈틈이 없으면 건너뜀. `PlayAttackMotion`이 동작 끝 시각(`_T.motionEnd`, 프레임 없는 기본 공격은 `BasicMotionTime` 0.5초)을 기록. 타격 요청·판정 타이머는 건드리지 않음 |
| `Tower/BishopCombat.mlua` | `AutoMotionSkills = "B04,B12"`, `PlayAutoMotion(sk)` 추가. 보호막 발동(TickShell, 매직쉘 경로만 — B20 힐 변형은 제외)과 프레이 Instinct 발동 순간에 호출 |
| `Tower/JobCombat.mlua` | `AutoMotionSkills = "V27"`, `PlayAutoMotion(sk)` 추가. `TickAuto`의 Auto 발동 순간에 호출 (목록에 든 스킬만) |
| `Data/SkillActionTable.csv` | 세 행 `Action`·`ActionFrames`·`ActionTime` |

- 버프 동작은 공격 속도 배율을 받지 않는다(HeroCombat 버프·소환·충전 예외와 같은 규칙): 자동 발동은 표 프레임·시간을 그대로 보낸다.
- 프레이가 궁극기일 때(실전 칸 구성: `CharSkillSlotTable` Bishop Ult 5 = B12)는 원래 일반 시전 경로(`MakeCast` → `PlayAttackMotion`)라서, 표에 프레임이 생기면서 자동으로 동작이 재생된다. Instinct 경로는 숨은 장착 등 궁극기가 아닐 때만 쓰인다.

## 3. 실측 (map://skilllab)

| 항목 | 결과 | 근거 |
|---|---|---|
| V27 자동 발동 동작 | 재생 확인 | `[VRF] auto motion send job=Viper id=V27` → 클라 `auto motion play skill=V27 … waited=0.12`. 2번 연속 발동 때 두 번째는 첫 동작이 끝난 뒤(`waited=0.77`) 재생 |
| B04 보호막 발동 동작 | 재생 확인 | `auto motion send job=Bishop id=B04` (TickShell). 몸 동작 감시 로그: `stabO1 f=0` → 0.31초 뒤 `stabO1 f=1` → 0.42초 뒤 `stand1` 복귀 (원본 300+420ms) |
| B12 Instinct 발동 동작 | 재생 확인 | `ultId`를 비운 시험(`AutoFight`) — `auto motion send id=B12` 3회, 클라 재생 `waited=0.10 / 0.41 / 0.63` (기본 공격 동작이 끝난 뒤 재생) |
| B12 궁극기 시전 동작 | 재생 확인 | `AutoFight(16,0.7)` 12.6초 `casts=B01,B12` → `TowerPlayer.PlayAttackMotion` → `skill action frames=alert:0:120…` |
| 공격 흐름 | 끊김 없음 | 같은 시험에서 B01·B12light 타격·결과 로그 정상(`result cell1=…/20`), 건너뜀(`skip`) 0 |
| 런타임 오류 | 0 (실측 맵) | `LEA` 오류 없음 |

스크린샷(`output/verification/`):
- `skilllab_C7_V27_1~3.jpg` — V27 발동(1은 발동 사이 대기, 2·3은 발동 이펙트). 원본 시전 이펙트가 캐릭터를 덮어 동작 자체는 잘 안 보인다.
- `skilllab_C7_B04_1~4.jpg` — 매직쉘 반복 발동. 보호막 그림이 캐릭터를 덮는다.
- `skilllab_C7_pose_1~7.jpg`, `skilllab_C7_pose_strip.jpg` — 이펙트 없이 같은 `PlayAutoMotion` 경로로 세 동작만 반복(로비 복귀 뒤라 외형은 영웅). 찌르기(stabO1) 자세·alert 자세가 보인다.

## 4. 실전 한 판

`DebugStartFloor(5)` (영웅·비숍(2차, B02·B04)·바이퍼(1차)). 5층 1스테이지 클리어까지 진행, 전투 스크립트 오류 0.
- 오류 1건: `[LEA-2007] BattleHUDLogic.MonsterTop` TransformComponent nil — 판을 다시 시작하는 순간(DebugStartFloor) HUD가 사라진 몬스터를 잰 것. 이번 변경과 무관(BattleHUDLogic 미수정).
- 이 판의 비숍은 2차라 B04 칸이 힐(B20) 변형이었고 V27·B12는 장착 전이라 실전 자동 발동 동작은 실측 맵으로만 확인했다.

## 5. 남은 문제

- 매직쉘·라이트닝 폼은 원본 시전 이펙트가 캐릭터를 크게 덮어서 동작이 화면에서 잘 안 보인다(원본도 같은 구성).
- 기본 공격 간격이 동작 길이와 비슷하면 자동 발동 동작이 다음 공격 동작에 곧 덮인다(공격 우선, 1.5초 안에 빈틈 없으면 건너뜀).
- B20 힐(같은 Guard 칸의 힐 변형)은 이번 범위가 아니라 동작 없음.
- 비숍·바이퍼 일반 시전(`MakeCast`)은 별 강화(StarTempo)로 `ActionTime`만 줄고 프레임은 그대로 — 버프 스킬 일반 시전에서 동작이 일찍 끝날 수 있다(HeroCombat처럼 예외 처리 안 됨, 이번 범위 밖).
- 실측 맵 시험용 조작(쿨 0·막기 초기화 반복)으로 매직쉘 반복 그림이 남아 덮였던 것은 시험 부작용이며 코드 문제 아님.

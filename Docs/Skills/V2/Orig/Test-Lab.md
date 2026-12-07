> 최신 기준: 2026-12-08 · 상태: 현재 유효 — 스킬 실측 맵(`map/SkillLab`) 사용법. 테스트 전용 맵(출시 전 정리 대상)

# 스킬 실측 맵 (SkillLab) 사용법 — 전투 개편 C단계

작성 2026-11-26 · 테스트 에이전트.

전투 스테이지가 아닌 **실측 전용 맵**이다. 단색 배경, 바닥 한 줄, 캐릭터 1명(동료 없음), 몬스터 칸 1·2·3에 몬스터 1마리씩(고정, 체력 무한).
스킬은 실제 전투 컴포넌트(`HeroCombat`·`BishopCombat`·`JobCombat`)로 시전되므로 판정·연출은 실제 전투와 같다.

## 1. 파일

| 파일 | 내용 |
|---|---|
| `map/SkillLab.map` | 실측 맵. `SkillTest.map`을 복제, 배경 단색(회청색), 타일 그림 숨김(발판은 그대로, 바닥 y = -0.04) |
| `RootDesk/MyDesk/SkillTest/SkillLabManager.mlua` | 맵 컴포넌트. 자리 잡기·몬스터·칸 표시·시전·기록, TowerRunManager 대신 전투 정보 제공 |
| `Global/SectorConfig.config` | `map://skilllab` 등록 |

기존 `SkillTest` 맵·UI·버튼 흐름은 건드리지 않았다.

## 2. 화면 구성

- 캐릭터: x = -1.0 (탑과 같음), 오른쪽을 봄, 이동·점프 막음.
- 몬스터: 칸 1 x=-0.4, 칸 2 x=0.6, 칸 3 x=1.6 (TowerRunManager `MonsterPos`·`CellWidth` 1.0과 같음). 1칸 = 맨 앞(전투 대상), 2·3칸 = 줄 선 몬스터(`IsQueued`, 범위 대상).
- 바닥 표시(글자 없음): 짙은 회색 바닥 줄 / 파란 눈금 = 칸 중심 / 회색 작은 눈금 = 칸 경계 / **빨간 눈금 = 피해 구역 끝**(x = 2.1, 3칸 바깥 반 칸) / 초록 눈금 = 캐릭터 자리.
- **주황 사각형 = 몬스터 몸 범위(lt/rb)**, **분홍 점 = 머리(head)**. `MonsterBodyTable`의 `BodyLt/BodyRb/BodyHead`로 그린다(표에 없는 몬스터는 안 그림).
- 기본 몬스터: 39 스톤 마스크 (몸 75×75px). 체력 100만, 0이 되면 다시 가득(죽지 않음). 공격하지 않음.

## 3. 맵 들어가기 (메이커)

1. `stop` → `refresh` → `play` (시작 맵은 로비).
2. `maker_execute_script` (context = `server_main`):

```lua
for _, u in ipairs(_UserService.UserEntities.Values) do _TeleportService:TeleportToMapPosition(u, Vector3(-1.0, 0.2, 0), "SkillLab") end
```

3. 로그 `[VRF] SkillLab player setup` 이 나오면 준비 끝.

## 4. 함수 (전부 서버, context = `server_main`)

```lua
local lab = _EntityService:GetEntityByPath("/maps/SkillLab"):GetComponent("script.SkillLabManager")
lab:Cast("Hero", "H07")                -- 스킬 하나 시전
lab:CastRepeat("Hero", "H07", 12, 1.0) -- 1초 간격 12번 (스크린샷용)
lab:SetMonster(2, "45")                -- 2칸 몬스터를 몬스터 표 id 45로
lab:SetMonsters("39,45,64")            -- 세 칸 한 번에 (하나만 주면 세 칸 모두)
lab:DebugGiveBreaks("H07_1,H07_2")     -- 돌파 켜기 (다음 Cast부터) / lab:DebugClearBreaks()
lab:Report()                           -- 칸별 피해 요약 다시 출력
lab:DownAlly()                         -- C5: 아군(플레이어) 쓰러짐 흉내 → 리저렉션(B32) 발동 시험 (Equip("Bishop","B32") 뒤)
lab:GoLobby()                          -- 로비로
```

- `Cast(직업, 스킬Id)`: 직업 전환 → `CharSkillSlotTable`에서 그 스킬의 칸·가장 높은 차수를 찾아 **그 스킬만** 장착(`BeginRun`) → 마나 가득·쿨 무시 → `MakeCast` → `PlayAttackMotion`(실제 동작·시전 연출) → 타격 시각(`HitMs` 있으면 그 값, 없으면 동작 프레임 타격 시점)에 `ApplyCast`. 3초 뒤 칸별 요약.
- 표에 칸이 없는 스킬은 Main 칸·5차로 장착한다. 고유 패시브 흡수 스킬(숨은 장착)은 넣지 않는다.
- 직업 외형은 로스터 차수 외형(`PlayerRoster:ApplyOutfitForJob`)을 입힌다.
- 메이커 스크립트 전달이 **3~5초 늦다**. 스크린샷은 `CastRepeat`로 반복시켜 놓고 찍는다.

## 5. 로그 이름 (`maker_console_logs`, search = `SkillLab`)

| 로그 | 뜻 |
|---|---|
| `[VRF] SkillLab cast job= skill= as= name= slot= tier= hits= targets= hitAt= shot= fx= caster= fxId=` | 시전 내용. `as` = 실제 장착된 동작 Id(Base 별칭), `shot` = 발사체 그림 RUID(없으면 빈칸) |
| `[VRF] SkillLab fxpos cell= x= y= body=` | 적중 이펙트 자리(`MonHitPos`). body=true 면 몸 범위 가운데 기준 |
| `[VRF] SkillLab hit cell= dmg= t= x= y= yOff= via=` | 한 대 피해. t = 시전부터 초, via = front(1칸 매니저 체력) / splash(범위) |
| `[VRF] SkillLab shot sid= t= x= cell= dirY= hits=` | 발사체 위치 0.1초마다 (피해 구역 밖으로 나가면 한 번만). dirY ≠ 0 이면 수평 비행 아님 |
| `[VRF] SkillLab result 직업.스킬 cell1=피해/타수 cell2= cell3=` | 3초 뒤 칸별 합계 |
| `[VRF] SkillLab buff / vuln / heal / block / stun` | 버프·받는 피해 증가·회복·보호막·기절 기록 |
| 전투 컴포넌트 자체 로그 | `hero cast`, `hero shot launch/hit`, `slots run` 등 그대로 나온다 |

## 6. 스크린샷 찍는 법

1. `lab:CastRepeat(직업, 스킬, 12, 1.0)` 실행 → 로그 `SkillLab cast`가 보이면
2. `maker_run_command("screenshot")` 를 연달아 2~3번 (각 0.2초 정도 간격으로 찍힘).
3. 저장: `output/verification/skilllab_<스킬Id>_<번호>.jpg` (예: `sips -s format jpeg -Z 1600 <png> --out output/verification/skilllab_H07_1.jpg`).

## 7. 스킬마다 확인 체크리스트

| 항목 | 보는 법 | 통과 기준 |
|---|---|---|
| 사거리 칸 | `result` 로그의 cell1~3 타수 | 스킬 표의 사거리 칸(1·2·3)까지만 타수가 있고 그 너머 칸은 0 |
| 대상 수 | `hit` 로그 수 / `cast`의 targets | 대상 수만큼만 맞음 |
| 발사체 그림 | 스크린샷, `cast`의 shot | 원본에 ball 이 있으면 ball 그림(없으면 shootobj, 둘 다 없으면 기본 발사체) |
| 발사체 수평 비행 | `shot` 로그 dirY, 스크린샷 | dirY = 0, 캐릭터 몸 높이에서 오른쪽으로 일직선 |
| 발사체 적중 순서 | `shot` x 와 `hit` t 비교 | 발사체가 그 칸 몸 범위(주황 사각형)에 닿은 뒤에 그 칸 피해 |
| 시전 이펙트 위치 | 스크린샷 | 캐릭터 기준 원본 origin 자리, 왼쪽/오른쪽 반전 맞음 |
| 시전 이펙트 앞뒤 | 스크린샷 | z<0 노드는 캐릭터 뒤, 나머지는 앞 |
| 적중 이펙트 위치 | `fxpos` 로그, 스크린샷 | body=true, 주황 사각형 안(가운데 ± randomHitOrigin) |
| 상태 아이콘 | 스크린샷 | 분홍 점(head) 위에 표시 |
| 화면 흔들림 | 플레이 화면 | trembleEffect 있는 스킬만, 세기·시간 원본 비율대로 |
| 다단 타격 간격 | `hit` 로그 t 간격 | multiAttackInfo/attackTime 또는 HitGapMs 와 같음 |

## 8. 처음 확인 결과 (2026-11-26)

- 스크린샷: `output/verification/skilllab_layout.jpg`(배치), `skilllab_hero_H07_1~3.jpg`(오라 블레이드: 검기 수평 비행, 칸 1·2·3 적중 이펙트).
- H01 슬래시 블러스트: `targets=3` 인데 **1칸만 맞음**(cell1=130/1, 2·3칸 0). 사거리 칸 값 확인 필요(B단계).
- H07 오라 블레이드: 발사체 dirY=0 수평 비행 정상. 다만 발사체가 1칸 몸에 닿는 순간(x≈-0.69) **2·3칸도 같은 순간 범위 피해**를 받음 — 발사체가 2·3칸에 도착하기 전에 피해가 들어간다. 관통 발사체면 칸별 도착 시각에 맞추는 것이 맞는지 B단계 확인 필요.
- 5직업 시전 경로 모두 오류 없이 동작 (각 직업 첫 스킬): N01 럭키 세븐 cell1=240/3만(대상 1) · B01 에너지 볼트 1·2·3칸 각 1타 · V01 써머솔트 킥 1·2·3칸 각 2타(근접인데 3칸까지 맞음 — 사거리 칸 확인 필요) · A01 애로우 블로우 1·2·3칸 각 3타, **발사체 없음**(shot 빈칸, 직업 공용 전투에 발사체 처리가 아직 없음).
- 시전 타격 시각: `hitAt=0.30`(동작 프레임 기준)으로 예약했지만 실제 피해는 t≈0.5초 (서버 타이머 지연 포함).

## 9. 주의

- `SkillLabManager`는 TowerRunManager의 전투 정보 함수를 같은 이름으로 흉내 낸다. 전투 컴포넌트가 **새 `mgr:` 함수를 부르기 시작하면 여기에도 추가**해야 한다(없으면 `LEA-2011 ... nil` 오류). 확인 방법: 세 전투 스크립트의 `mgr:이름` 목록과 SkillLabManager 함수 목록 비교.
- 각인·장신구·별·유물·속성 상성·방어 배율은 모두 0/1 (공격력 100 → 피해 숫자 ≈ 계수%).
- 몬스터 이동·공격·처치 흐름(끌어당김·넉백·처치 보상)은 실측 대상이 아니다(위치 고정).

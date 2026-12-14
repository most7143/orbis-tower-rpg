> 최신 기준: 2026-12-08 · 상태: 참고 자료 — 몬스터 프레임별 피격 범위(lt/rb)·머리 위치(head) 데이터

# 몬스터 프레임 데이터 (lt/rb 피격 범위 · head 상태 표시 위치)

작성 2026-11-26 · 데이터 에이전트 2 (A2 단계)

- `lt`/`rb` = 그 프레임에서 **실제로 맞을 수 있는 몸통 범위**(사각형).
- `head` = 그 프레임의 **머리 위치**. 버프·디버프 아이콘을 매 애니메이션 프레임마다 따라 붙이는 기준점.

## 파일

| 파일 | 내용 |
|---|---|
| `RootDesk/MyDesk/Data/MonsterFrameTable.csv` | 몬스터 × 동작 × 프레임 1행 (25,866행) |
| `RootDesk/MyDesk/Data/MonsterBodyTable.csv` | 몬스터당 1행 요약 (725행) |

둘 다 UTF-8 BOM csv. `.userdataset`은 만들지 않았다(구현 단계에서 필요하면 등록).

### MonsterFrameTable 열
`MonsterId`(우리 id), `OrigMobId`(원본 7자리), `Action`(원본 동작 이름), `Frame`, `DelayMs`, `OriginX/Y`, `LtX/Y`, `RbX/Y`, `HeadX/Y`, `W/H`(그 프레임 PNG 크기). 원본에 값이 없으면 빈칸.

- 일반 몬스터: `stand`, `move`, `fly`, `attack1`, `hit1`, `die1` 중 원본에 있는 것.
- 보스(BossTable 5종)와 필드보스(FloorTable.FieldBossId 27종 추가): 그림이 있는 **모든 동작**(attack2~4, skill1~4, skillAfter3, jump, regen 등).

### MonsterBodyTable 열
- `StandAction`: 기준 동작(stand, 없으면 fly, 없으면 move). `StandLt`/`StandRb`/`HeadStand`: 그 동작 0번 프레임 원본 값(`x|y`).
- `UnionLt`/`UnionRb`: 표에 넣은 모든 동작 lt/rb의 합집합. `ActionLtRb`: 동작별 합집합 `동작:ltx|lty|rbx|rby;...`.
- `IsBoss`: 1 = BossTable 보스, 2 = 필드보스, 0 = 일반.
- `BodyLt`/`BodyRb`/`BodyHead`: **구현에서 바로 쓸 최종값**(원본이 없으면 아래 대체 규칙 적용), `#BodySource`에 출처(`범위출처/머리출처`).
- `#OrigName`(원본 이름), `#MatchNote`(매칭 근거), `#InFloor`(FloorTable에 실제 등장 1/0).

## 원본 몬스터 매칭

원본: `/Volumes/P7/MapleStoryWorld/메이플데이터/2026_KMS_v1.2.421/Packs/Mob/Mob/_root.xml` (`<img name="<id>.img">` 아래 동작 노드 → canvas마다 origin/lt/rb/head/delay). 그림 크기는 `_outlink` 경로의 `_Resources/...png` 헤더에서 읽었다(XML의 width/height는 모두 1이라 쓸 수 없음).

우선순위:
1. BossTable 보스 → `MobId` (마뇽은 PackId가 2600022지만 info/link=8180000이라 같은 그림).
2. MonsterTable `PackRUID`가 `mob/<id>.img` → 그 id (보스 제외 681행). 이 팩이 실제 게임 그림이므로 이름이 달라도 이것을 따른다. 예: 주황버섯 → 9010026(추억의 주황버섯), `[★] 불독` 같은 별 표시 판 등 38종은 원본 이름이 우리 이름과 다르다.
3. `orig/<id>` (713~725 탈라하트·기어드락) → `output/floor_bg/monsters_manifest.json`과 일치.
4. 팩이 비어 있는 26행 → `_Strings/Mob.xml` 이름 일치, 후보가 여럿이면 프레임 그림이 있고 레벨이 가장 가까운 쪽. 13종 매칭.
- `info/link`로 그림을 빌리는 몬스터는 링크를 따라가 동작을 채웠다(`#MatchNote`에 "그림 링크" 표시). 프레임 안의 `_inlink`도 따라갔다.

### 매칭 못 한 몬스터 (13종, 모두 FloorTable 미사용·그림 RUID 없음)
126 붉은 도마뱀, 130 토이로보, 132 쉐도우아이, 133 다크아이, 175 변신하는 주니어 예티, 190 주니어 미믹, 201 변신하는 다크 주니어 예티, 216 분리된 페페, 239 분리된 다크 페페, 257 분리된 다크 예티, 267 다크스타 (1층), 292 다크스타 (2층), 293 다크 예티와 다크 페페
- 이유: `Mob.xml`에 같은 이름이 없음(우리 쪽에서 붙인 이름이거나 이벤트 변형). 표에는 빈 행으로만 남겼다. 게임에 넣게 되면 팩을 먼저 정한 뒤 다시 뽑는다.

## 좌표계 (구현 단계 B 필독)

- 값은 **원본 픽셀**, **origin(발밑 기준점) 기준 상대 좌표**, **x 오른쪽 +, y 아래쪽 +** (메이플 좌표). lt는 왼쪽 위, rb는 오른쪽 아래. 보통 rb.y ≈ 0(발바닥), lt.y·head.y는 음수.
- 원본 그림은 **왼쪽을 보는 것**이 기본이다. 몬스터가 오른쪽을 볼 때(좌우 반전) x 부호를 뒤집는다: `lt' = (-rb.x, lt.y)`, `rb' = (-lt.x, rb.y)`, `head' = (-head.x, head.y)`.
- 우리 월드 좌표(1 unit = 100 px, y 위쪽 +)로 바꾸기:
  - `worldX = 엔티티X + px.x / 100 * |Scale.x| * (오른쪽을 보면 -1)`
  - `worldY = 엔티티Y - px.y / 100 * |Scale.y|`
  - `Scale` = 엔티티 실제 `TransformComponent.Scale` (일반 몬스터는 MonsterTable `Scale` 열, 비어 있으면 1 / 보스는 `BossScale(1.5) × BossTable.Scale`). 엔티티 위치가 그림 origin(발밑)과 같다는 전제이므로, 피벗을 다르게 두었다면 그 차이만큼 더한다.
- `W/H`, `OriginX/Y`는 그림 자체의 크기·기준점(그림 왼쪽 위에서 origin까지). 그림 박스 = `(-OriginX, -OriginY) ~ (W-OriginX, H-OriginY)`.
- `DelayMs` 빈칸 = 원본에 delay 없음(주로 die1 뒷프레임·stand 첫 프레임). 예전 클립 업로드(`output/floor_bg/tools/mobmeta.py`)와 같게 **100ms**로 본다.

## lt/rb·head가 없을 때 대체 규칙

프레임 단위(런타임에서 프레임별로 쓸 때):
1. 그 프레임에 값이 없으면 **같은 동작의 가장 가까운 이전 프레임**, 없으면 다음 프레임 값.
2. 동작 전체에 없으면(예: die1은 대부분 lt/rb 없음 — 죽는 중엔 피격 안 됨이 원본 의도) **stand 0번 프레임 값**(= MonsterBodyTable `BodyLt/BodyRb/BodyHead`). die1은 피격 판정 대상에서 빼고, 상태 아이콘만 stand head를 쓴다.

몬스터 단위(`BodyLt/BodyRb/BodyHead`에 이미 반영):
- 범위: stand 0프레임 원본 → 없으면 동작 합집합 → 없으면 그림 박스.
- 머리: stand의 첫 head → 없으면 다른 동작의 첫 head → 없으면 범위 윗변 가운데 `((lt.x+rb.x)/2, lt.y)`.

원본에 lt/rb 또는 head가 하나도 없는 몬스터(17종):
- 둘 다 없음(12종, 모두 층 미사용): 12·16·23·46·67·97·112·141·179·266 코-크 계열(그림이 1×1 빈 이미지라 사실상 쓸 수 없음), 104 로랑, 170 클랑.
- lt/rb 없음, head 있음(층 사용): 497 강철 제네로이드 A, 499 고철 제네로이드 A(stand 그림이 29×36으로 작아 그림 박스 대체값이 몸통보다 작을 수 있음 — 실측 확인 필요), 498·500 제네로이드 B는 stand만 없고 다른 동작 합집합 사용.
- head 없음, lt/rb 있음(층 사용): 626 시그너스 병사, 627 레지스탕스 병사.
- 둘 다 없음(층 사용): 636 흑태양 궁병 → 그림 박스 + 윗변 가운데.

## 다시 뽑는 방법
스크립트는 세션 임시 폴더에 두었다(`idx.py` 색인 → `build.py` 생성). 같은 방식: `_root.xml`을 통째로 읽어 `\n  <img name="(\d+)\.img"` 위치를 색인하고 필요한 블록만 `ElementTree`로 파싱한다. 필요하면 `output/floor_bg/tools/`에 옮겨 둔다.

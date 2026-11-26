# 전투 개편 — 원본 스킬 데이터 기준 연출·판정 (2026-11-26 시작)

사용자 요청(2026-11-26):
1. 원본 스킬 데이터를 우선 테이블에 전부 넣는다.
2. 스킬 설명과 데이터를 분석해 각 값이 무엇인지 유추한다 (한 스킬로 모르겠으면 같은 값이 있는 다른 스킬과 비교).
3. 리소스(그림)가 있는 것은 빠짐없이 적용한다. 발사체형은 ball 그림이 있으면 그 그림이 날아가고, 없으면 기본 발사체. 적중 이펙트 등 원본 데이터(포스 값 포함)를 최대한 참조.
4. 데이터 연동이 끝나면 스킬 범위·사거리를 규격화해 우리 프로젝트(1·2·3칸 사거리)로 변환. 쿨타임·지속시간은 대부분 가볍고 짧게.
5. 끝났다 싶으면 플레이로 테스트.
6. 5시간 한도까지 계속, 한도가 되면 초기화까지 기다렸다 이어서.
7. 서브에이전트를 꼭 쓴다. 테스트는 캐릭터 1명 + 칸마다 몬스터 1마리, 전투 스테이지가 아닌 실측용 테스트 맵(최대한 단순한 배경)에서 스킬·발사체가 날아가는 것을 직접 본다.

대상 직업: Hero, Bishop, NightLord, Bowmaster, Viper (JobSkillTable의 OriginalId 기준).

## 단계

| 단계 | 담당 | 상태 |
|---|---|---|
| A. 원본 데이터 수집·분석·리소스 목록/업로드 | 데이터 에이전트 | 완료 (2026-11-26) |
| B. 1~3칸 규격화·발사체(ball/기본)·시전/적중 이펙트 위치 적용 | 구현 에이전트 | 완료 (5직업, 2026-11-26) |
| A2. 몬스터 프레임별 lt/rb(피격 범위)·head(버프·디버프 표시 위치) 표 (MonsterFrameTable·MonsterBodyTable) | 데이터 에이전트 2 | 완료 |
| C. 실측 테스트 맵에서 스킬별 확인 → 문제는 B로 | 테스트 에이전트 | 5차 완료 (Test-Result-C1~C5.md) |

- 사용자 추가 요구(2026-11-26): 몬스터 lt/rb = 실제 피격 가능 범위, head = 매 애니메이션 버프·디버프 표시 위치. B단계에서 피격 판정·적중 이펙트·상태 아이콘 위치에 쓴다.

## 기록

(각 에이전트가 여기에 결과·다음 시작점을 적는다)

- 2026-11-26 C7(테스트 에이전트): 자동 발동 3개 원본 동작 적용 — B04 `holyshield`(stabO1:0:-300|stabO1:1:420, 0.72), B12 `5thPray_Pre`(alert 0~2 각 120, 0.36), V27 `5thTransform`(alert 0~2 각 240, 0.72)을 `SkillActionTable`에 채우고, 발동 순간 `TowerPlayer.PlayAutoMotion`(PlayAction 경로, 진행 중 동작 끝난 뒤 재생, 판정 불변)으로 재생. 실측 맵에서 세 경로 + 프레이 궁극기 재생 로그 확인, 오류 0. 결과 `Docs/Skills/V2/Orig/Test-Result-C7.md`, 스크린샷 `skilllab_C7_*`.

- 2026-11-26 C단계 5차 완료(테스트 에이전트): 남은 미확인 5개. 작은 몬스터(버섯·돼지) 상대 B01·A01·N14 발사체가 몸 가운데 높이로 비행·적중 확인(실측 맵, 실전 5층은 로그만), B32 리저렉션 부활 40%·층당 1번·연출 확인(`SkillLabManager:DownAlly()` 추가), N14 e1 재생 확인, 매직쉘 repeat0 확인 + 먼저 깨진 보호막 처리 버그 2개 수정(`BishopCombat`), 화면 흔들림이 1px 안팎이라 세기 5배(force×0.04)로 조정(`SkillFxTable`). 남은 것: 리저렉션 2초 무적이 매직쉘 막기를 덮어씀, H24·N29·V29·V31 흔들기 행 없음. 결과 `Docs/Skills/V2/Orig/Test-Result-C5.md`, 스크린샷 `skilllab_C5_*`·`stage_C5_*`.

- 2026-11-26 C5 후속: 리저렉션 2초 무적을 보호막(막기)과 따로 저장(`TowerRunManager`·`SkillLabManager` `AddGuard`/`InGuard`, `BishopCombat.ResurrectPct`). 매직쉘이 부활 뒤에도 남는 것 실측 확인, 오류 0.
- 2026-11-26 C단계 4차(최종) 완료(테스트 에이전트): B4 확인 — V27 사각형 사라짐, B21 1·2칸 각 5타, 실측 맵 1칸이 맨 앞. maskMode·가산 합성 전수 조사(resources.json·skill_orig.json·원본 덤프): V27 effect1·2 두 개뿐이고 지금은 안 그려짐. 마지막 회귀 132행 오류 0·칸 전부 일치·몸 밖 적중 0. 실전 25층에서 발사체가 몬스터 몸 높이로 비행 확인, 작은 몬스터 장면은 전투가 빨라 못 찍음(미확인). 결과 `Docs/Skills/V2/Orig/Test-Result-C4.md`, 스크린샷 `skilllab_C4_*`·`stage_C4_*`.

- 2026-11-26 C단계 3차 완료(테스트 에이전트): B3 확인 — 제네시스 기둥·풍마수리검 c1·프레이 반복·표식 10초 소멸·피아누스 표창 1칸 앞면 적중 확인, B12·H12·V27 발동 확인(B32는 실측 맵에서 불가). 새 문제: (상) V27 라이트닝 폼 반복 그림(BuffLoops 6bcf9c5d·179f97aa)이 불투명 파란 사각형으로 화면 절반을 덮음, (중) B21 대상 수 1(원본 mobCount 15) → 고칠 것 후보, (중) 실전에서 비숍 창이 작은 몬스터 머리 위로 지나감, (하) 비숍 B06 시전 중 1칸 몬스터가 앞에 그려짐(조건 기록). 실전 5층·10층·보스 B1 오류 0, 3칸 피해 구역 규칙 지킴, 스테이지 약 26~28초. 결과 `Docs/Skills/V2/Orig/Test-Result-C3.md`, 스크린샷 `output/verification/skilllab_C3_*.jpg`·`stage_C3_*.jpg`.

- 2026-11-26 C단계 2차 실측 완료(테스트 에이전트): B2 반영 확인. 132행 회귀 오류 0·칸 판정 전부 일치·적중 이펙트 몸 밖 0. 1차 상 8 전부 해결(대상 1 발사체 보임, 끊김 없음), 중 11 해결(몬스터 사라짐·N07 3칸·비숍 0타·V04·아이콘 head x·A29·spaced 등). 남은 것 하(B21 once, 큰 이펙트, 옛 행) + 미확인(흉터·패시브·흔들림), 새로 생김 하 2(피아누스에서 적중 지점이 2칸 자리까지, B01 x 0.4에서 사라짐). 결과 `Docs/Skills/V2/Orig/Test-Result-C2.md`, 스크린샷 `output/verification/skilllab_C2_*.jpg`.

- 2026-11-26 C단계 1차 실측 완료(테스트 에이전트): 5직업 132행 전부 시전 + 큰 몬스터(피아누스·주니어 발록). 문제 상 8·중 14·하 32, 확인 불가 23, 런타임 오류 0. 칸 판정은 N07·N27(3칸 추가타) 빼고 모두 일치, 적중 이펙트 몸 안 998/밖 3(V04·V30). 최우선: 발사체가 1칸까지 0.13칸뿐이라 생성 즉시 맞아 안 보임 + 서버 이동이라 끊김(클라이언트 그림 발사체 권장), 피격 중 몬스터 한 프레임 사라짐, 비숍 비공격 스킬 1타, 상태 아이콘 head x 무시. 결과·우선순위: `Docs/Skills/V2/Orig/Test-Result-C1.md`, 스크린샷 `output/verification/skilllab_C_*.jpg`. 실측 맵에 `CastList`·요약(`digest`) 추가.

- 2026-11-26 C단계 준비 완료(테스트 에이전트): 실측 맵 `map/SkillLab.map` + `SkillTest/SkillLabManager.mlua` (단색 배경·바닥 한 줄·캐릭터 1명·칸 1·2·3 몬스터 고정·몸 범위/머리 표시). 서버 스크립트 `lab:Cast(직업, 스킬)`·`CastRepeat`·`SetMonster(칸, id)`, 로그 `[VRF] SkillLab cast/hit/fxpos/shot/result`. 사용법·체크리스트: `Docs/Skills/V2/Orig/Test-Lab.md`. 첫 확인: H07 검기 수평 비행·3칸 적중 정상(단 2·3칸 피해가 발사체 도착 전에 들어감), H01 targets=3인데 1칸만, V01 근접인데 3칸 모두, A01 발사체 없음. 스크린샷 `output/verification/skilllab_*.jpg`.
- 2026-11-26 A2 완료(데이터 에이전트 2): `MonsterFrameTable.csv` 25,866행(몬스터×동작×프레임), `MonsterBodyTable.csv` 725행(몬스터당 1행, 최종값 `BodyLt/BodyRb/BodyHead`). 725종 중 712종 원본 매칭(보스 MobId 5·팩 이름 681·manifest 13·이름 일치 13), 13종 못 함(모두 층 미사용). 보스·필드보스는 모든 동작 포함. 좌표 = 원본 px, origin 기준, y 아래 +, 왼쪽 보기 기본 → 월드 = px/100 × |Scale|, y 부호 반전, 오른쪽 보면 x 반전. 자세한 규칙: `Docs/Monster/Frame-Data.md`. B단계 시작점: 피격 판정은 프레임 lt/rb(없으면 이웃 프레임→stand), 상태 아이콘은 프레임 head.

### A단계 결과 (데이터 에이전트, 2026-11-26 완료)

**만든 파일**
- `Docs/Skills/V2/Orig/skill_orig.json` — 스킬당 1항목(132). 원본 트리 전부: info, action, commonRaw(공식)·commonMax(만렙 계산), PVPcommon, otherNodes(trembleEffect·multiAttackInfo·finalAttack 등), anims(그림 노드마다 프레임별 w·h·origin·delay·z·a0/a1·_outlink, 노드 속성).
- `RootDesk/MyDesk/Data/SkillOrigTable.csv` — 64열 표(UTF-8 BOM). `.userdataset` 은 만들지 않음.
- `Docs/Skills/V2/Orig/Field-Meaning.md` — 노드·속성·common·info·연출 노드 뜻(비교 근거), 부록 A 스킬별 x·y… 뜻(설명 문장 #키), 부록 B 사거리 요약(앞/뒤/위아래 px, range).
- `Docs/Skills/V2/Orig/Resources.md` + `resources.json` — 그림 노드 943개 전부와 RUID·출처·상태·프로젝트 사용처.
- 도구: `Docs/Skills/V2/Orig/tools/` (dump_all.py, build_orig.py, fetch_packs.cjs, build_res.py, make_upload.py, getres2.py, step.sh, gen_meaning.py, uploaded.json=업로드 결과 "원본ID:노드"→클립 RUID, upload/b1~b10 배치 파일).
- 미리보기: `output/preview/orig_ball_nodes.png` (발사체 노드 23개 원본 그림).

**스킬 매칭** 132개 중 원본 데이터 있음 129. OriginalId 일치 106, 이름으로 찾음 15, 표기만 다름 3(A09 일루전 스탭 3120007, A11 컨센트레이션 3110012, V11 가드 크러쉬 5120014), 근사 5(H03 패닉·H04 코마 → 1111003 스카링 소드, N02 드레인 → 아란 21101005, V02 백 스핀 블로우 → 5111002 터닝 킥, V07 데몰리션 → 아델 151120009), 원본 없음 3(A03 인플레임, V05 트랜스폼, V06 드래곤 스트라이크 — _Strings 이름만 있거나 아예 없음). 다른 직업 원본으로 남은 것: A07 애로우 일루전 3221014(신궁), V09 언위어링 넥타 5221054(캡틴), A02 애로우 봄 80004000(특수).

**리소스** 그림 노드 943(프레임 7,727): 전투 연출 노드 532 전부 RUID 있음 — MSW 팩 229, 이번 업로드 202, 스킬 V2 때 올린 것 87, SkillFxTable 14. 아이콘 392(기본 아이콘 129는 JobSkillTable.IconRUID, 변형 182는 팩, 81은 보류), 버프 숫자(number) 19 보류. 업로드: 스프라이트 2,430장 + 클립 200개, 실패 0, 남은 업로드 0. 원본 PNG 수정 없음(수정한리소스 기록 불필요). 영상(screen/video) 6개(V15·H27·B26·N29·A29·V31)는 파일이 없어 업로드 불가.

**B단계가 알아야 할 핵심**
1. 원본 좌표는 캐릭터가 **왼쪽**을 볼 때 기준(px, 100px=1단위). 앞 거리 = `-lt.x`, 원거리는 `range`. 부록 B 표를 그대로 쓰면 된다.
2. 발사체 그림: ball 있음 B01·B06·A02·A05(+flipBall)·A06·A25·N21·V24·V28, shootobj(신형 발사체 그림) H07·B14·B22·N12·N14·N20·A01. 나머지 원거리(럭키 세븐·쿼드러플 스로우 등)는 기본 발사체. 탄속 값은 원본에 없음.
3. V24·V28 피스트 인레이지 `ball/front`·`ball/rear` 는 1프레임 검은 타원(마스크용으로 보임) — 그대로 그리면 검은 덩어리가 보이니 `ball/0`(12f)만 쓸 것.
4. 클립 RUID 찾는 법: `resources.json` 에서 (SkillId 또는 OrigId, node) → `ruid`. 출처가 `MSW팩`인 것은 예전 판이라 프레임 수는 같아도 그림이 다를 수 있음(프레임 수 다른 69개는 최신 원본으로 다시 올렸음).
5. 적중 이펙트 위치: 몬스터 중앙 + `randomHitOrigin`(px) 흔들기, `randomHitAngle=1`이면 회전. 노드 z<0 은 캐릭터 뒤, `fix=1` 은 시전 위치 고정.
6. "포스" = `trembleEffect(List)` 의 force(1~30)·time·delay·reduction(화면 흔들림). 데몬 `forceCon` 은 대상 직업에 없음.
7. 다단 타격 시각은 `multiAttackInfo/attackTime`(ms 간격) — 궁극기·에너지 버스트·제네시스 VI 등에 있음.
8. 같은 x·y·u·v 라도 스킬마다 뜻이 다름 → 부록 A 의 설명 문장 조각으로 확인.
9. `log10(x)` 류 공식(5차 강화 bdR·ignoreMobpdpR)은 계산 안 하고 원문 유지.

**다음 시작점**: B단계는 `resources.json` + 부록 B 로 SkillActionTable/SkillFxTable 를 채운다. 원본을 다시 뽑으려면 `python3 tools/dump_all.py <스크래치>/all.pickle && python3 tools/build_orig.py <스크래치>/all.pickle && python3 tools/build_res.py && python3 tools/gen_meaning.py`.

### B단계 — Hero (구현 에이전트, 2026-11-26)

설계: `Docs/Skills/V2/Orig/Apply-Plan.md` (칸 변환 ≤300px 1칸 / ≤420px 2칸 / 그 이상 3칸, 쿨·지속 경량화 표, 데이터 흐름).

**공용(다른 직업도 이어서 씀)**
- `MonsterBodyTable.userdataset` 새로 등록(serveronly). `TowerRunManager.LoadMonsterBodies` → 몬스터 정보에 `body {lt, rb, head}`(stand 0번 프레임 대표값).
- `TowerRunManager`: `MonBody`, `MonHitPos(e, jitterPx)`(몸 상자 가운데 + 흔들기), `MonBodyX`(몸 좌우 끝, 발사체 판정), `MonHeadY`(머리 높이, 상태 그림), `SplashTargetsIn(n, cells)`(스킬 칸 안의 대기열만 범위 대상), `BallSpeed = 12`(발사체 공용 속도, 초당 1200px). 공용 발동 타격 `ApplyProcHit` 적중 위치도 몸 가운데로.
- `SkillActionTable` 새 열 `RangeCells, HitJitterPx, HitAngle` (원본 사거리 칸, randomHitOrigin px, randomHitAngle).
- `SkillFxTable` 새 Kind `screen`(원본 screen 노드: 카메라 화면 가운데·맨 위 층, Scale = 기본 화면 폭 기준 배율 × 확대 비율) — `TowerPlayer.PlayFxRow`. 흔들기 행 = 원본 trembleEffect: Scale = force × 0.008, DurMs = time(최대 800).

**Hero 값**

| 스킬 | 원본 앞 거리 | 칸 | 적중 흔들기 px / 회전 | 바뀐 연출 |
|---|---|---|---|---|
| H01 슬래시 블러스트 | 285 | 1 | 20 / - | 적중 위치 = 몸 가운데 |
| H02 브랜디쉬 | 290 | 1 | 10 / - | 〃 |
| H21 브레이브 슬래시 | 320 | 2 | 25 / 회전 | 〃 |
| H08 레이징 블로우 | 350 | 2 | 25 / 회전 | 〃 |
| H06 인사이징 | 380 | 2 | 25 / - | 흔들기 force7 → 0.056·720ms (720ms 첫 타) |
| H07 오라 블레이드 | 발사체(shootobj b1) | 3 | 20 / 회전 | 공용 속도 12(예전 20), 몬스터 몸 좌우 끝과 겹칠 때 적중, 수평 일직선 유지 |
| H09 레이지 업라이징 | 420 | 2 | 30 / - | 흔들기 force12 → 0.096·800ms |
| H13 콤보 데스폴트 | 690 | 3 | 35 / - | 원본 screen(9aac6392) 화면 가운데 ×1.9 추가, special/0~3(쓴 콤보 0~1·2~3·4~5·6+ 단계) 첫 타 때 몬스터 몸 가운데, 원본에 없는 흔들기 행 삭제 |
| H22 스카링 소드 | 버프 | - | - | 흉터 mob 그림 = 몬스터 머리(head) |
| H33 콤보 인스팅트 | 패시브 | - | - | 공간의 상처 발동 때 캐릭터에 원본 effect(9614059b) |
| H12 소드 오브 버닝 소울 | 소환 | - | - | 검 공격 그림을 원본 최신 summon/attack1(559c09b3)로 |
| 상태 아이콘(자상·디버프 줄) | - | - | - | 머리(head) 높이 기준 |

- 쿨·지속: 히어로는 V2 확정 값이 이미 표 안. 벗어남(원본보다 김): H07 10초(원본 7), H09 28초(원본 10) — **바꾸지 않음, 결정 필요**.
- 대상 수·타수: 게임 값 유지(`Targets`, `HitCount`).
- 시전 가능 여부는 직업 사거리(히어로 1칸) 그대로. 칸 값은 "이 스킬이 맞히는 몬스터 칸"(맨 앞 대상 + 그 칸 안 대기열, 발사체는 그 칸 안 몬스터만).

**C단계에서 볼 점 (Hero)**
1. 적중 이펙트가 몬스터 몸 가운데(키 큰 몬스터는 더 위, 작은 몬스터는 아래)에 뜨고, 연타마다 원본 흔들기 폭만큼 조금씩 다른 자리 — 레이징 블로우·브레이브 슬래시·오라 블레이드는 각도도 바뀜.
2. 슬래시 블러스트·브랜디쉬(1칸): 1칸에 선 몬스터만 함께 맞음, 2칸 대기 몬스터는 안 맞음. 브레이브 슬래시·레이징 블로우·인사이징·레이지 업라이징(2칸): 2칸까지. 콤보 데스폴트·오라 블레이드(3칸): 3칸까지. 3칸 밖(피해 구역 밖) 몬스터는 어떤 스킬에도 안 맞음.
3. 오라 블레이드 검기가 수평으로, 예전보다 느리게(초당 12) 날아가 몬스터 몸 앞쪽 끝에 닿는 순간 적중.
4. 인사이징 720ms·레이지 업라이징 810ms에 화면 흔들림(약/중), 콤보 데스폴트는 흔들림 없이 화면 가운데에 공간 가르기 그림(약 1.1초 뒤 보이기 시작)과 몬스터 위 균열 그림(콤보 수 단계).
5. 흉터·상태 아이콘이 몬스터 머리 높이에 붙음(큰 몬스터·보스에서 확인).
6. 소드 오브 버닝 소울 검의 공격 그림이 새 그림으로 바뀌어도 크기·위치가 어색하지 않은지.
7. 로그: `[VRF] monster bodies loaded n=`(700 안팎), `[VRF] v2 deathfault special k=`, 클라이언트 `[VRF] fx screen clip=9aac6392`.

**Hero 실측 맵 확인 (구현 에이전트, 2026-11-26 01:27, SkillLab)**
- 실측 C에서 받은 문제 반영: **오라 블레이드 관통 검기**가 1칸에 닿는 순간 2·3칸도 같이 맞던 것 → 관통 발사체는 범위 피해를 한꺼번에 넣지 않고, 줄 선 몬스터는 검기가 그 몸(lt/rb)에 닿는 순간 따로 맞는다(`HeroCombat.ShotHitQueued`, 로그 `hero shot hit queued ... cell= x=`). 재발동 검기도 대상 수 그대로.
- 결과 로그: H07 `cell1=360/3 cell2=360/3 cell3=360/3`(재발동 시 각 6타), 2칸 적중 x=0.50·3칸 x=1.42(각 몸 왼쪽 끝 도착 시각), H01 `cell1만`(1칸 스킬 — 규칙대로, 대상 수 3은 같은 1칸 안에 몬스터가 여럿일 때만 쓰임), H08 `cell1·cell2`(2칸), H13 `cell1~3`(3칸) + `deathfault special k=` + 클라이언트 `fx screen clip=9aac6392 zf=0.67`. 적중 이펙트 `fxpos ... body=true`. 런타임 오류 0.
- 스크린샷: `output/verification/skilllab_B_hero_H07_1~3.jpg` (검기 수평 비행, 칸마다 몸 가운데 적중 그림·숫자).
- 다른 직업 문제(V01 근접인데 3칸, A01 발사체 없음)는 각 직업 차례에서 처리.

### B단계 — 쿨타임 경량화 (메인 세션 결정 2026-11-26: V2 값이 원본보다 길면 원본 이하로)

`JobSkillTable.Cooldown` + 실제 쓰는 `CharSkillSlotTable.CdSec` 둘 다 바꿈.

| 스킬 | 이전 | 원본 cooltime | 바꾼 값 | 비고 |
|---|---|---|---|---|
| H07 오라 블레이드 | 10 | 7 | 7 | |
| H09 레이지 업라이징 | 28 | 10 | 10 | |
| N10 포 시즌 | 25 | 14 | 14 | |
| A24 윈드 오브 프레이 | 40 | 15 | 15 | |
| V03 스크류 펀치 | 7 | 4 | 4 | |
| V14 퓨리어스 차지 | 10 | 0.5 | 3 | 원본 0.5초는 사실상 쿨 없음 → 최소 3초(기본 공격 간격) |
| B20 힐 | 25(칸 표 8) | 4 | 4 | 위기 자동(Guard) |

### B단계 — 공용 발사체 (Bowmaster 때 만듦, NightLord·Viper·Bishop 공용)

- `SkillActionTable.BallClip` 새 열: 원본 ball/shootobj 그림 RUID, `default` = 직업 기본 발사체(보우마스터 = 폭풍의 시 ball 화살 0e91274d, 나이트로드 = 기본 공격 표창 598f25c8, 비숍 = 기본 공격 에너지 볼트 d393500f). 빈칸 = 발사체 아님. 원본 `info.type = 2`(원거리 발사)이거나 ball/shootobj가 있는 스킬에 넣음.
- `TowerPlayer.LaunchBall/TickBalls`(서버): 타마다 발사체 1개(`towerprojectile` 모델 재사용), 캐릭터 몸 높이(`BallOrigin` 0.1,0.4)에서 수평 비행, 속도 `TowerRunManager.BallSpeed`(12). 맨 앞·줄 선 몬스터(스킬 칸·피해 구역 안)의 몸(lt/rb)에 닿는 순간 `owner:BallHit` → 그 몬스터만 피해(범위 피해 한꺼번에 X). 대상 수만큼 맞으면 사라짐. 로그 `[VRF] ball launch/hit`.
- `JobCombat`·`BishopCombat`: `BallHit`, `BallClipOf`, 칸 안 범위(`SplashTargetsIn`), 적중 위치 몸 가운데(`MonHitPos`)+흔들기·회전, 상태 그림 머리(`MonHeadY`). 설치형 애로우 플래터도 화살이 날아감.

### B단계 — Bowmaster (2026-11-26)

| 스킬 | 칸 | 발사체 | 바뀐 것 |
|---|---|---|---|
| A01 애로우 블로우 | 3 (type2, 거리 값 없음) | shootobj b1 64142d93 | hit/0 최신(5677a0a0), 흔들기 15 |
| A20 바람의 시 | 2 (420) | 기본 화살 | hit/0·1 최신(aca37715·b07ed4e7), 흔들기 20 |
| A06 폭풍의 시 | 2 (range 400) | ball 0e91274d | 시간표 prepare(0)→keydown 반복(540~1700)→keydownend(1700) |
| A05 애로우 플래터 | 1 (60) | ball e2a05bd4 (설치 자리에서) | hit/0 최신(0c9b3cf3) |
| A24 윈드 오브 프레이 | 2 (400) | - | hit/0 최신(7c06df24), 쿨 15 |
| A12 퀴버 풀버스트 | 3 (range 550) | - | 시간표 effect + effect0(z-2 뒤) |
| A15 잔영의 시 | 3 (600) | - | 시간표 special·special1(z4) 추가 |
| A04 피닉스 | - | - | hit/0 최신(2cf3e364), 유지 그림 최신 summon/stand(29faa744), 등장 summoned·사라짐 die 추가 |
| A10 애로우 레인 | - | - | 유지 그림 원본 repeat(a86541aa) |
| A08 샤프 아이즈 | - | - | 시전 그림 원본 effect(46accb45) |

- 실측(SkillLab): A01 cell1~3 각 3타(발사체가 칸 순서대로 x=-0.70·0.38·1.28에 닿음), A20 cell1·2, A06 cell1만(대상 1), A24 cell1·2, A12·A15·A04·A10 cell1~3, A05 cell1만(1칸). 런타임 오류 0. 스크린샷 `output/verification/skilllab_B_bowmaster_A01_1~3.jpg`, `..._A06_1~2.jpg`.
- 몬스터가 투명해지는지 확인: 피격 중 2칸 몬스터 `Visible=true, Color.a=1.00`, 그림만 hit 클립으로 바뀜(서버 값 정상). H07 스크린샷의 흐린 몬스터는 오라 블레이드 검기(492×356, 반투명 빛) 아래에 가려진 것. 고칠 것 없음.
- C단계 볼 점: 화살·발사체 그림이 캐릭터 몸 높이에서 수평으로 보이는지(서버가 옮기는 엔티티라 끊겨 보일 수 있음), 칸마다 순서대로 맞는지, 플래터 화살이 설치 자리 쪽에서 나가는지.
- 못 한 것: A14 실루엣 미라주 분신 그림(special/<동작>·special2·3)은 단순화 그대로.

### B단계 — NightLord (2026-11-26)

| 스킬 | 칸 | 발사체 | 바뀐 것 |
|---|---|---|---|
| N01 럭키 세븐 | 1 (300) | 기본 표창 | hit/0 최신(c5e3a589), 흔들기 15 |
| N03 트리플 스로우 / N06 쿼드러플 스로우 | 3 (type2, 거리 없음) | 기본 표창 | 흔들기 30 |
| N20 슈리켄 버스트 | 1 (170) | shootobj b1 5071165a | hit/0 최신(9a77f080) |
| N22 슈리켄 챌린지 | 2 (420) | - | hit/0 최신(4513a1d0) |
| N08 쇼다운 챌린지 | 3 (480) | - | 흔들기 30 |
| N07 써든레이드 | 2 (400) | - | effect0(z-1) 뒤 층 추가, 원본에 없는 흔들기 삭제 |
| N14 풍마수리검 | 3 | shootobj b1 564d5045 | 흔들기 25 |
| N10 포 시즌 | 1 (300) | - | 쿨 14, 원본에 없는 흔들기 삭제 |
| N05 다크 플레어 | - | - | 시간표 effect(z-1, fix) + 등장 summoned·사라짐 die |
| N30 스로우 블래스팅 | - | - | 발동 때 원본 effect |
| 표식(4100011/4120018 mob) | - | - | 머리(head) 높이로 (예전 1.1×Scale은 붙인 그림에 크기가 두 번 곱해져 너무 높았음) |

- 실측: N01 cell1 3타, N03 cell1 3타·N06 cell1 4타(대상 1), N20 cell1, N22 cell1·2, N08 1~3칸, N07 cell1·2(+3칸 1타는 표식 터뜨리기 추가타 — 예전 범위 규칙), N14 1~3칸, N10 cell1. 스크린샷 `skilllab_B_nightlord_N06_1~3.jpg`(표식이 머리 위, 적중 그림 몸 가운데).
- C단계 볼 점: 표창이 몸 높이에서 수평으로 날아가는지, 표식 위치(큰 몬스터·보스), 다크 플레어 등장·사라짐 그림 위치(캐릭터 앞 1.0).
- 못 한 것: N14 shootobj c1·e1(끝 폭발로 추정), N15 summon/die/info/hit, N04 분신 special 중 13동작(지금 24동작만).

### B단계 — Bishop (2026-11-26)

| 스킬 | 칸 | 발사체 | 바뀐 것 |
|---|---|---|---|
| B01 에너지 볼트 | 2 (range 340) | ball ff939477 | |
| B02 홀리 애로우 | 3 (440) | 기본(에너지 볼트 그림) | 흔들기 15·회전 |
| B03 샤이닝 레이 | 1 (250) | - | effect0(z-1) 뒤 층 |
| B06 엔젤레이 | 3 (range 500) | ball c8aeed11 | effect0(z-1) 뒤 층, 흔들기 20·회전 |
| B14 피스메이커 | 3 | shootobj b1 38becdc7 | 흔들기 20·회전 |
| B10 헤븐즈 도어 | 3 (550) | - | effect·effect0(z-1)·special0(z-1, 고정) 추가, 원본에 없는 흔들기 삭제 |
| B15 디바인 퍼니시먼트 | 3 (570) | - | prepare(0)·keydownend(2400, 고정) 추가 |
| B05 트라이엄프 페더 | - | - | effect0(z-1) 시간표 |
| B12 프레이 | - | - | effect0·effect1(z-1, 고정)·special·special0 시간표 |
| B20 힐 | - | - | 쿨 4(원본) |

- 실측: B01 cell1·2 각 1, B02 1~3칸 각 2, B03 cell1, B06 1~3칸 각 5, B14 1~3칸 각 2, B21(B07 동작) cell1, B15 1~3칸 각 12, B10 1~3칸 각 4. 스크린샷 `skilllab_B_bishop_B06_1~3.jpg`(엔젤레이 창이 수평으로 3칸까지, 칸마다 적중 그림).
- C단계 볼 점: 에너지 볼트·홀리 애로우·피스메이커 발사체 크기, 헤븐즈 도어 special0(1200px) 화면 덮음 정도.
- 못 한 것: B01 special, B06 affected(회복 대상), B20·B04 effect0·affected0·repeat0(위기 자동 발동은 시전 동작이 없어 시간표가 안 돎), B21 effect·tile/0~5(제네시스 기둥), B12 repeat·repeat0, B30·B31·B32 effect·tile·affected 일부.

### B단계 — Viper (2026-11-26)

| 스킬 | 칸 | 발사체 | 바뀐 것 |
|---|---|---|---|
| V01 써머솔트 킥 | 1 (170) | - | **실측 C 문제(3칸 다 맞음) 해결 → 1칸만** |
| V20 쇼크 웨이브 | 2 (325) | - | effect0(z-1) 뒤 층 |
| V24 피스트 인레이지 | 2 (320) | ball/0 88e1ace8 (front·rear 검은 마스크는 안 씀) | hit2(cdbd6ad5)를 적중 그림 변형에 추가 |
| V03 스크류 펀치 | 3 (450) | - | 쿨 4 |
| V14 퓨리어스 차지 | 3 (550) | - | 쿨 3 |
| V23 터닝 킥 | 1 (230) | - | effect0(z-1) 뒤 층, mob(4faa86a8) 머리 위 |
| V26 훅 봄버 | 2 (400) | - | hit/0 최신(4fb23240) |
| V12 하울링 피스트 | 2 (420) | - | prepare0·keydown0(z-1) 뒤 층, 원본에 없는 흔들기 삭제 |
| V25 전함 노틸러스 | 3 (500) | - | hit/0 최신(9a3aab71), 원본 screen(2fc09871, 화면 가운데 ×0.85), 흔들림 원본 2단(0ms force1 약·첫 타 1800ms force12) |
| V15 리버레이트 넵투누스 | 3 (1200) | - | 원본에 없는 흔들기 삭제 |
| V22 럭키 다이스 | - | - | 시전 effect + 나온 눈 affected/1~7 |
| V27 라이트닝 폼 | - | - | 발동 effect(806b9b9b) |

- 실측: V01 cell1만, V20 cell1·2, V24 cell1·2(주먹 발사체가 칸 순서대로), V03·V14 1~3칸, V23 cell1, V26 cell1·2, V12 cell1·2, V25 1~3칸 각 7타 + 클라이언트 `fx screen clip=2fc09871`, V15 1~3칸. 스크린샷 `skilllab_B_viper_V24_1~3.jpg`.
- C단계 볼 점: 피스트 인레이지 주먹 그림(548px 긴 꼬리)이 캐릭터 앞에서 수평으로, 전함 노틸러스 화면 연출 크기·흔들림 세기, 주사위 눈 그림.
- 못 한 것: V24 special, V27 effect1·effect2(가산 합성 반복)·special·special0.

### B단계 마무리 메모
- 전 직업 런타임 오류 0(`attempt to`·`LEA-` 0건). 메이커 잠금 지움, 플레이 멈춤.
- 남은 공통 과제: 몬스터 hit 클립 첫 재생 때 잠깐 빈 그림일 수 있음(미리 불러오기 없음, 서버 값은 정상) — C단계에서 보이면 몬스터 그림 미리 불러오기 추가.

### B2 — C단계 1차 결과 반영 (구현 에이전트, 2026-11-26)

| # | 문제 | 고친 것 | 실측 결과 |
|---|---|---|---|
| 1 | 발사체 안 보임·끊김 | `TowerPlayer`: 서버는 판정만(`TickBalls`, 엔티티 없음), 그림은 `ShowBall`(Multicast)로 클라이언트가 로컬 `heroshot` 엔티티를 출발점·속도로 매 프레임 이동(`UpdateBallVis`), 대상을 다 맞히면 `EndBall`로 숨김. 출발점 `BallOrigin` (−0.05, 0.38)(손 위치). 몬스터별 적중 지점 = max(몸 왼쪽 끝, min(출발 + 속도×`BallMinFlight` 0.12초, 몸 오른쪽 끝 −0.05)) → 큰 몬스터 몸이 캐릭터 뒤까지 있어도 날아간 뒤 맞고, 가까운 작은 몬스터는 지나치지 않음. 히어로 오라 블레이드 검기도 같은 적중 지점 규칙 | 클라이언트 `BallVis` 위치가 프레임마다 이어짐(−1.05 → −0.35 → −0.11…). 첫 적중 N01 0.52초·N03 0.83초·A06 0.77초, 칸 순서 A01 0.55/0.59/0.65초·H07 0.36/0.43/0.48초(예전 같은 순간) |
| 7 | 칸 1·2 발사체가 칸 밖까지 | 발사체는 자기 칸 끝(스킬 칸 바깥 반 칸)·피해 구역 끝 중 가까운 곳에서 사라짐(그림도 그 거리까지만) | |
| 2 | 피격 중 몬스터 한 프레임 사라짐 | `TowerMonster.ApplyLook` 뒤 0.3초에 `PreloadLook`(Multicast)으로 stand·attack·hit·die·move 클립을 클라이언트가 미리 불러옴 | 스크린샷에서 확인 필요(C2) |
| 3 | N07·N27 표식 추가타 3칸 | `MarkBurst` 범위를 터뜨린 스킬의 칸(`_T.lastCells`, 시전·타격 때 기록)으로 제한 | N07 cell1·2만(3칸 0) |
| 4 | 비숍 비공격 스킬 1타 | `BishopCombat.MakeCast`: 계수 0·Guard·Auto·Passive 스킬은 타격 0 | B04·B20·B30 0타 |
| 5 | 흔들기가 몸 밖 / 아이콘 x | `MonHitPos` 흔들기 폭을 몸 반 폭·반 높이×0.9 안으로 자름(TowerRunManager·SkillLabManager). 새 `MonHeadX`(head x) → 표식·mob 그림·자상·디버프 아이콘 줄이 머리 x를 따름 | V04 몸 안 3/밖 0 |
| 6 | A29 96타 | `JobSkillTable` A29 ProcHits 12 → 1 (0.36초 간격 반복 → 6초에 약 16타, 원본 14타 수준) | 3초에 칸마다 8타 |
| 7b | 다단 적중 그림 1번 | 새 HitPolicy `spaced`(타수가 많으면 최대 약 6번 고르게): A24·B03·B10·V14·V15·V25 | |

- 스크린샷: `output/verification/skilllab_B2_bowmaster_A01_1~4.jpg`(화살이 손에서 나와 1칸으로, 표식은 머리 위), `skilllab_B2_nightlord_N01_1~3.jpg`(표식 머리 위치).
- 런타임 오류 0. 메이커 잠금 지움.
- 못 한 것(8번): 비숍 위기 자동 발동 연출(B04·B20 effect0·affected0·repeat0), 제네시스 기둥 tile/0~5 — 이번에도 못 함.
- C2에서 볼 점: 발사체가 끊김 없이 날아가는지(특히 대상 1 표창·화살), 큰 몬스터(피아누스)에서 발사체가 날아간 뒤 맞는지, 표식·아이콘이 피아누스 head 위에 오는지, 피격 중 몬스터 사라짐이 없어졌는지.

### B3 — C단계 2차 결과 반영 (구현 에이전트, 2026-11-26)

| # | 문제 | 고친 것 | 실측 |
|---|---|---|---|
| 1 | 몬스터 머리 위 검은 덩어리(어두운 원 + 보라 눈) | 정체 = **나이트로드 표식**(4100011/4120018 mob, 정상 디버프 그림). 터뜨리기 전까지 영원히 남아 다음 직업 시험에도 보였음 → `JobCombat.MarkDuration` 10초 뒤 표식·그림·받는 피해 증가를 지움(그사이 새로 붙은 표식은 유지) | 마스크용 검은 타원(V24 ball/front·rear)은 처음부터 안 씀 |
| 2 | 큰 몬스터에서 표창이 2칸 자리까지 날아가 맞음 | 최소 비행을 시간(0.12초=1.44칸)이 아니라 **거리 `BallMinDist` 0.6**으로(히어로 검기도 0.6). 적중 지점 = max(몸 왼쪽 끝, min(출발 + 0.6, 몸 오른쪽 끝 − 0.05)) | 피아누스 N01 적중 x −0.41/−0.28/−0.23(1칸 자리, 예전 0.45~0.65) |
| 3 | 비숍 캐릭터가 1칸 몬스터 뒤 | 정렬 값 조사: 캐릭터 MapLayer0·OrderInLayer 3, 몬스터 MapLayer0·2, z 둘 다 0 → 캐릭터가 앞이 맞음. C2 장면은 뒤 층(z<0) 그림·회복 빛이 캐릭터를 덮은 것으로 판단, 코드 변경 없음 | `skilllab_B3_bishop_B06_1~2.jpg` |
| 4 | B21 적중 그림 1번 | B21이 쓰는 동작 행 B07: HitPolicy `spaced`, 칸 2(제네시스 400px), 흔들기 20·회전 | B21 적중 그림 5번 |
| 5 | 미완 노드 | 비숍: 힐 effect0·affected0, 홀리 매직쉘 effect0·affected·affected0·repeat0(보호막 동안 뒤 층 반복), 홀리 파운틴 effect·tile/0→tile/1, 홀리 워터 effect·effect0·tile/0→tile/1·2·affected0, 리저렉션 affected·affected0, 프레이 repeat·repeat0(기도 동안), **제네시스 effect + 기둥 tile/0~5**(540ms부터 60ms 간격, 앞 70~520px). 나이트로드 풍마수리검 shootobj c1(닿는 순간)·e1(사라질 때) — `BallClip`을 "몸통;적중;끝"으로. 바이퍼 피스트 인레이지 special, 라이트닝 폼 effect1·effect2(지속 동안 반복)·special·special0 | |
| 6 | 패시브·Instinct·위기 자동 실측 | `SkillLabManager.Equip(직업, "id,id")`(여러 칸 동시 장착·버프 유지, 이후 Cast도 다시 장착 안 함), `AutoFight(초, 간격)`(기본 공격 발동 판정 `RollCasts` + 시전 `RollSkillCasts`를 실제처럼 적용), `SetHp(%)` | 아래 표 |
| 7 | 큰 이펙트 | 원칙상 원본 크기 유지. 탑 전투 카메라가 확대(보이는 폭 8.5칸, 기본 12.8의 0.67배)라 원본보다 1.5배 크게 보이는 발사체만 조금 줄임: H07 검기·적중 FxScale 0.8, N14 수리검 0.8(`ShowBall`이 FxScale을 발사체 크기로 씀). H13·V25 화면 연출은 이미 확대 비율을 반영해 화면 폭에 맞춤 | |

**패시브·발동 실측 (Equip + AutoFight, 10초)** — 미확인 23개 중 V2 칸에 실제로 쓰이는 것:
- 확인: H22 흉터(`vuln scar 6% 5s`), H32 어드밴스드 파이널 어택(`final attack H32 after H08`), H33 공간의 상처(`v2 rift H33 n=3`), A08 샤프 아이즈(`party crit+12`), A14 실루엣 미라주, A12 퀴버 풀버스트 화살 폭풍(storm×5), N04 쉐도우 파트너(`partner copy N06 mul=0.7`), N30 스로우 블래스팅, B04 홀리 매직쉘(`blocks=5 dur=12`), B31 홀리 워터(체력 30%에서 자동 설치), B05 트라이엄프 페더(충전 5 → 5회 발동), V22 럭키 다이스(`dice 4,3`).
- 이번에도 못 봄: B12 프레이(궁극기 게이지), B32 리저렉션(아군이 쓰러져야 함), V27 라이트닝 폼(20초 쿨 첫 발동이 10초 안에 안 옴), H12(궁극기).
- 나머지(H15·A13·A21·N09·N11·N13·V08·V09·V10·V13·V32·A26)는 V2 칸 표에 없는 옛 행이라 실측 대상에서 뺌.
- 런타임 오류 0. 메이커 잠금 지움.

### B4 — C단계 3차 결과 반영 (구현 에이전트, 2026-11-26)

| # | 문제 | 조사·고친 것 | 실측 |
|---|---|---|---|
| 1 | V27 라이트닝 폼 파란 사각형 | 원본 `400051002/effect1·effect2` PNG를 직접 확인: 461×433 **전체가 단색 파랑**(effect1 RGB 34,187,255 알파 153~187 / effect2 RGB 0,68,187 알파 136~153), 노드 속성 `maskMode=1`(effect1은 `blendMode=1` 가산). 원본 클라이언트가 화면 가림 마스크로 쓰는 그림이라 MSW 일반 합성으로는 사각형이 된다 — 업로드 문제가 아님. 가공해도 원래 연출이 안 나오므로 **두 노드는 쓰지 않음**(`JobCombat.BuffLoops` 비움, 수정 리소스 없음) | V27 발동 중 스크린샷에 사각형 없음 `skilllab_B4_viper_V27_1.jpg` |
| 2 | 비숍 B06 시전 중 캐릭터가 몬스터 뒤 | 클라이언트에서 0.4초마다 30번 정렬 값 기록: 캐릭터 MapLayer0/**4**, 몬스터 MapLayer0/**2**, 피격 클립(d3e7f21d)으로 바뀌어도 그대로. 스크린샷(`skilllab_B4_bishop_B06_1~3`)에서 캐릭터를 덮는 것은 엔젤레이 시전 빛·1칸 적중 그림(반투명 빛 덩어리)이다 → 정렬 문제 아님, 코드 변경 없음 | |
| 3 | B21 제네시스 1칸만 | B21 전용 동작 행 추가(대상 7, 칸 2, spaced, 흔들기 20·회전, FxId B21). `BishopCombat.Alias`가 새 스킬에 자기 동작 행이 있으면 그 행을 쓰게. B07 빅뱅 행은 원래 값(칸 1·once)으로 되돌림 | B21 cell1·2 각 5타, 적중 그림 10 |
| 4 | 발사체가 작은 몬스터 머리 위로 | `TowerPlayer.LaunchBall` 비행 높이 = 맨 앞 몬스터 몸 lt/rb 세로 가운데(캐릭터 발밑+0.12 ~ 손 높이 사이로 자름) | |
| 5 | 겹친 큰 몬스터 뒤에 작은 몬스터 | 탑은 이미 맨 앞 2·대기열 1. 실측 맵은 소환 순서대로였음 → `SkillLabManager.SpawnCell`에서 칸 1·2·3 = OrderInLayer 2·1·0 | |
| 6 | 템포 26~28초 | 발사체 비행으로 늘어난 몫은 타당 약 0.05~0.1초뿐이고 B단계 쿨타임은 줄이기만 했다 → 스킬 쪽에서 더 줄일 것 없음. 웨이브 등장·걷기 시간이 대부분으로 보임(전투 개편 범위 밖) | |

- 런타임 오류 0. 메이커 잠금 지움.

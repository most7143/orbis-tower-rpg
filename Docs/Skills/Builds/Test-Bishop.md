> 최신 기준: 2026-12-09 · 상태: 테스트 결과 — 원본 이펙트 업로드(A) + 비숍 빌드 돌파 42개 기능 확인(B) (코드·표 수정 없음, finish.py의 RUID 기본값 교체만)

# 비숍 빌드 돌파 테스트 결과

## A. 원본 이펙트 업로드 (FX-Upload-Queue 1~5단계)
- upload_sprites → `finish.py sprites` → upload_animationclips → `finish.py clips` → Maker refresh 순서로 끝까지 실행했다.
- 클립 20개 모두 업로드 성공(Code 0). `finish.py` 출력은 "교체 …" 15줄과 "uploaded.json 기록 220"이다.
- 바뀐 RUID 기본값
  - `BishopCombat`: GuardShowRUID `60e89fb8…`, GuardRepeatRUID `0c73a790…`, MarkFxRUID `06368686…`, VengeanceRUID `94885208…`
  - `JobCombat`: EnergyOrbBall·Loop·Hit, FreezerIntro·Loop·Outro·Hit, RainTile·RainHit, ExposeMob, LoadedDiceRUIDs(6개를 `|`로 연결)
- 실행 중 값도 새 RUID다(서버에서 `MarkFxRUID` 등을 읽어 확인). 엔티티에 저장된 옛 값이 덮어쓰지 않는다.
- 진행 중 문제: `finish.py sprites` 입력 파일을 처음에 잘못 만들어 `json.loads` 오류가 한 번 났다. 업로드 결과 줄만 다시 뽑아 `fx_upload/sprite_out.txt`로 저장한 뒤 정상 처리됐다(절차 문제, 코드 문제 아님).

## B-0. 환경·방법
- play → 탑(OrbisTower) 이동 → 판 시작. 파티는 Hero(Lv30)·Viper(Lv17)·Bishop(Lv9, 단계 2)이다. 무적(`DebugGod`)·오토를 켰다.
- 비숍은 단계 2라 기본 장착이 B06·B15·B31뿐이다. `BishopCombat:DebugLearn("B06,B10,B11,B12,B15,B31,B32")`로 7개를 모두 배운 상태로 만들었다.
- 돌파는 빌드마다 `DebugClearBreaks` → `DebugGiveBreaks(빌드 목록)`로 줬다(빌드 4 → 1 → 2 → 3 → 5 순서).
- 확인 방법은 둘이다. (1) 자연 전투 `[VRF] bishop …` 로그. (2) 서버 스크립트로 `MakeCast`·`ApplyCast`·`ApplyBuffSkill`·`StartPray`·`ResurrectPct`·`UseDeathWard`·`OnRecast`를 직접 불러 값과 체력·보호막 변화를 비교했다.
- 빌드 4 시험 중 약 3분 동안 마나를 1초마다 가득 채웠다(시전 빈도 올리기). 몬스터 체력은 실행 중 값만 올렸다가 끝에는 아주 낮춰 1층 보스까지 빨리 진행했다(표는 안 바꿈, stop으로 원래대로).
- 무적 상태에서는 체력이 줄지 않는다. 체력 조건이 있는 돌파는 `PlayerHp`를 30~70%로 직접 낮추고, 쓰러짐은 `PlayerDown=true`로 흉내 냈다.

## B-1. 돌파 42개

| OptionId | 빌드 | 결과 | 근거·메모 |
|---|---|---|---|
| B31_B2 맑은 샘 | 1 | 통과 | 성배 로그 `pct=3` (기본 2) |
| B31_B3 아낌없는 성수 | 1 | 통과 | 성배 로그 `cost=2` (기본 3) |
| B31_B5 성스러운 막 | 1 | 통과 | 성배 로그 `shield=true` |
| B11_B4 넘치는 은혜 | 1 | 통과 | `bishop overheal shield to=Companion add=98 now=98` |
| B06_B3 천사의 은총 | 1 | 통과 | 엔젤레이 `lowHeal=4.0` (기본 2) |
| B06_B4 은총의 메아리 | 1 | 통과 | 재발동 처리 1번에 성수 0 → 2 (돌파 1 + 기본 성수 획득) |
| B12_B3 성스러운 막 | 1 | 통과 | 프레이 시작 시 보호막 +404(최대 체력 2693의 15%), 동료 +197(1313의 15%) |
| B12_B6 응답받은 기도 | 1 | 통과 | 프레이 시작 시 체력 807 → 1346 (+20%) |
| B32_B5 부활의 빛 | 1 | 통과 | 부활 1회에 다른 아군 체력 807 → 1413 (15% × 프레이 회복 증가) |
| B10_B1 신성 낙인 | 2 | 통과 | 헤븐즈 도어 `markPct=15 sec=8` |
| B11_B1 리인포스 | 2 | 통과 | `bishop bless atk+24.0 … dur=22` |
| B11_B2 퍼시스트 | 2 | 통과 | 같은 로그 `dur=22` |
| B11_B5 신성 낙인 | 2 | 통과 | `bishop holy mark pct=15 sec=22 src=B11` |
| B11_B6 신속의 축복 | 2 | 통과 | 버프 표 `bishopB11spd=Speed:10` |
| B12_B2 끝없는 기도 | 2 | 통과 | 프레이 끝 시각 − 지금 = 22초 |
| B06_B6 낙인의 잔향 | 2 | 통과 | 낙인 중 `echo=60`, `bishop echo B06 vuln=true pct=60` |
| B15_B6 낙인 처형 | 2 | 통과 | `execute=0.15 executeVuln=true` |
| B31_B6 성배의 용기 | 2 | 통과 | 성배 발동 직후 버프 표 `bishopB31atk=AtkPct:10/4.8` |
| B06_B1 심판의 빛 | 3 | 통과 | `lowHeal=0 guardHeal=false`, `bishop judge light B06 bonus=40 heal=0` |
| B06_B2 연속 재발동 | 3 | 통과 | 재발동 확률 35(코드값), 자연 전투 `bishop recast B06` 여러 번 |
| B10_B5 재발동의 탄력 | 3 | 통과 | B10 쿨타임 10 → `OnRecast` 1번 → 8, 등장 조건 `BreakAllowed=true` |
| B12_B4 기도의 빛 강화 | 3 | 통과(코드) | 기도의 빛 계수 분기만 확인. 이 판에서 B12가 궁극기가 아니라 확률 발동이라 수치 비교는 못 함 |
| B15_B1 심판의 철퇴 | 3 | 통과 | 성수 15개 전부 사용(`holyUse=15`), 개당 +20% 분기 |
| B15_B2 완전한 심판 | 3 | 통과 | `Cooldown(B15)=0` |
| B15_B5 홀리 워터 강화 | 3 | 통과 | `HolyMax()=15` |
| B31_B4 심판의 빛 | 3 | 통과 | 체력 가득에서도 성배 발동 `judge=true` |
| B32_B3 벤전스 오브 엔젤 | 3 | 통과 | `bishop vengeance dmg=40 healMul=0.4`, `HealMul()=0.4` |
| B06_B5 가호의 빛 | 4 | 통과 | `bishop guard heal B06 to=<Hero> pct=4.0` (가호 대상에게만 2배) |
| B10_B3 가호의 막 | 4 | 통과 | `bishop guard shield B10 to=<Hero> amt=718` (2394의 30%) |
| B11_B3 가호의 축복 | 4 | 통과 | `bishop bless guardian to=<Hero> atk=30.0 red=20.0` (2배) |
| B12_B5 가호의 기도 | 4 | 통과 | `bishop pray guardian to=<Hero> dur=15` |
| B15_B4 가호의 성역 | 4 | 통과 | 디바인 퍼니시먼트 시전 시 `guard <Hero> dur=3.3` |
| B31_B1 가호의 성배 | 4 | 통과 | 가호 대상 체력 70%(기준 60% 위)에서 발동 `guard=true first=30` (즉시 회복 2배) |
| B32_B2 수호천사 | 4 | 통과 | 같은 층 부활 3번 → `40, 100, 0`. 두 번째가 `v2 bishop resurrection guardian … pct=100` |
| B10_B2 기적 | 5 | 통과 | 기적 1~5개 → `bishop miracle buff partyDmg=6/12/18/24/30` |
| B10_B4 리저렉션 | 5 | 통과 | 쓰러진 상태에서 헤븐즈 도어 → 일어남(체력 0 → 1631), 기적 +1 |
| B10_B6 기적의 메아리 | 5 | 통과 | 기적 3개에서 `echo=60`, `bishop echo B10 miracle=3` |
| B12_B1 기적의 기도 | 5 | 통과 | 궁극기 프레이 처리에서 `bishop pray revive n=1`, 체력 0 → 898(30%) |
| B15_B3 최후의 심판 | 5 | 통과 | `bishop final judgment miracle=3 bonus=45`, 자연 전투에서 `miracle=5 bonus=75` |
| B32_B1 완전한 부활 | 5 | 통과 | 부활 체력 `70` |
| B32_B4 두 번째 기적 | 5 | 통과 | 같은 층 부활 3번 → `70, 70, 0` |
| B32_B6 부활의 분노 | 5 | 통과 | 부활 후 버프 표 `bishopB32atk=AtkPct:15` |

결과: 42개 모두 작동. B12_B4만 실제 수치 비교 없이 코드 분기 확인.

## B-2. 따로 본 항목
- **가호 대상 선정**: 공격력 Hero 381 · Viper 246 · Bishop 167 → `bishop guardian pick=<Hero> atk=381 key=1001 reason=stage`. 공격력이 가장 높은 아군(비숍 제외)이 맞게 정해졌다. 가호 관련 로그 대상이 모두 같은 Hero였다.
- **벤전스 오브 엔젤 회복 ×0.4**: `HealMul()=0.4`, 로그 `healMul=0.4` 확인. `BishopHeal`·`BishopShield` 둘 다 이 배율을 거친다(코드).
- **기적 층 초기화**: 아래 B-3 참고(같은 층 유지·판 끝 초기화 확인).
- **`duo death ward used by` → 기적**: `SetDeathWard` 후 `UseDeathWard` → `duo death ward used by <Hero>` 바로 뒤 `bishop miracle +1 why=ward n=3` 확인.
- **`actor buff slot=`**: 가호 축복·가호 기도의 개인 버프가 `AddActorBuff`로 들어갔다(가호 로그로 확인).
- **`guard <이름> dur=`**: B15_B4에서 `guard <Hero> dur=3.3 shell=false` 확인.

## B-3. 기적 층 초기화
- **같은 층에서는 유지된다**: 1층 18스테이지에서 기적 5개 → 29스테이지까지 `Miracle()=5` 그대로였다.
- **판이 끝나면 0이 된다**: 1층 보스(마노)를 잡자 판이 결과 화면(`RunState=RESULT`)으로 끝났고, 그때 `miracle=0`, `miracleFloor=-1`로 지워져 있었다.
- **같은 판 안에서 2층으로 넘어가는 경우**는 직접 보지 못했다. 이번 판은 1층 보스 뒤 바로 결과로 끝나서 판 안에서 층이 바뀌지 않았다. 코드상 `Miracle()`은 `miracleFloor ~= mgr.Floor`면 0을 돌려주고, `AddMiracle`도 층이 다르면 0부터 다시 센다. 결과 화면에서 층 값을 바꿔 흉내 내 보려 했으나 판이 끝나 매니저 연결이 풀려 있어(`Miracle()`이 항상 0) 의미 있는 값이 나오지 않았다.
- 판단: 층(=판) 단위 초기화는 정상. 판 안에서 층이 넘어가는 흐름이 생기면 그때 한 번 더 볼 것.

## B-4. 이펙트 판단 (스크린샷: `output/preview/build_test/Bishop/`)
- 실행 중 RUID는 새 값으로 바뀌어 있다.
- **가호 표시**(`guard_1.png`, `guard_2.png`): 가호 대상(Hero, 맨 앞) 주변에 빛 원과 구슬이 반복된다. 비숍 스킬 이펙트가 많이 겹치는 순간에는 대상이 반쯤 가려 보이지만, 가호 그림 자체는 뒤 층이라 캐릭터 몸을 덮지는 않았다. 문제 없음.
- **신성 낙인**(`mark_1.png`, `mark_2.png`, `fx_b.png`): 몬스터 위에 금빛 터짐이 뜬다. 높이가 몬스터 머리보다 약 1칸(100px) 위로 떠 있다. 슬라임처럼 작은 몬스터에서는 머리와 떨어져 보인다. FX-Upload-Queue가 걱정한 대로 **높게 뜬다**. `BishopCombat` 600줄 `MonHeadY(target, 0.5)`에서 y를 약 1.0 낮추거나 몸 가운데에 붙이는 것을 권한다. 크기는 몬스터보다 커서 2배 표시일 수 있다.
- **벤전스 오브 엔젤**(`vengeance_1.png`, `fx_b.png`): 비숍 위쪽에 큰 반투명 천사·원이 뒤 층으로 한 번 나온다. 캐릭터를 가리지 않는다. 다만 크기가 커서 화면 왼쪽 위를 꽤 덮는다(2배 표시 여부 확인 권장).
- 전반: 비숍 7스킬을 동시에 쓰면 이펙트가 매우 많이 겹쳐 앞쪽 캐릭터가 잘 안 보이는 순간이 있다(디바인 퍼니시먼트·성배·프레이가 겹칠 때).

## B-5. 오류
- 게임 코드 오류 없음. 빌드 로그도 Error 0건(Info·Warning만).
- 콘솔 오류 3건은 모두 내 시험 스크립트 실수다(게임 버그 아님).
  - `[LEA-2007] AttemptToIndex : 'b'을 인덱싱할 수 없습니다. 'b'은 nil입니다.` — 탑에 들어가기 전에 비숍을 찾아서 생긴 오류.
  - `[LEA-3005] InvalidArgument : TeleportToMapPosition의 인수가 잘못되었습니다.` (2건) — 이동 스크립트에 사용자 엔티티 대신 다른 값을 넣은 오류.

## B-6. 기획 피드백
1. **보호막이 쌓이는 상한이 없다.** 가호의 막(B10_B3, 최대 체력 30%)·성스러운 막(B12_B3·B31_B5)은 `AddShield`로 계속 더해진다. 시험에서 마나를 1초마다 채워 헤븐즈 도어를 1.5초마다 쓰게 했더니 Hero 보호막이 11,055(최대 체력의 약 4배)까지 쌓였다. 마나 방식이라 실제로는 쌓이는 속도가 느리지만, 마나 회복 장신구·유물이 붙으면 같은 일이 생길 수 있다. 넘치는 은혜(B11_B4)처럼 "최대 체력의 몇 %까지" 상한을 두는 것을 권한다.
2. **신성 낙인 그림이 높다.** 위 B-4 참고.
3. **가호 로그 이름이 숫자다.** 가호 대상이 플레이어 캐릭터면 `to=20372000939799125`처럼 엔티티 이름(숫자)이 찍혀 로그로 누구인지 알기 어렵다. 직업 이름을 같이 찍으면 검증이 쉽다.
4. **기적의 기도(B12_B1)·기도의 빛 강화(B12_B4)는 B12가 궁극기일 때만 의미가 있다.** 단계가 낮아 B12가 궁극기 칸이 아니면(이번 판: `ult=` 비어 있음) 확률 발동 프레이에서는 기적의 기도가 작동하지 않는다. 낮은 단계에서 이 돌파 카드가 나오지 않게 하거나 설명에 "궁극기일 때"를 넣는 것을 검토.
5. 무적 상태에서는 체력 조건 돌파(성배·부활·넘치는 은혜)가 자연히 거의 안 터진다. 실제 플레이 감각은 무적 없이 따로 봐야 한다.

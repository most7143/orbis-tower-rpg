> 최신 기준: 2026-12-09 · 상태: 현재 유효 (직업별 빌드·돌파의 기준 문서)

# 직업별 빌드 5개 — 돌파를 빌드 중심으로 재편

- 사용자 확정(2026-12-09): 직업마다 핵심 빌드 5개. 돌파는 "그 스킬을 세게"가 아니라 **어떤 빌드를 위한 옵션**이 여러 스킬에 흩어져 들어 있다.
- 스킬 7개·스킬당 돌파 6개(UnlockLv 1·1·1·3·5·7) 구조는 그대로(`../../Character-Skill-System.md`). 돌파 42개 전부 빌드 번호 1~5 하나를 가진다.

## 데이터
| 표 | 내용 |
|---|---|
| `Data/SkillBreakTable.csv` | 돌파. `Build` 열 = 빌드 번호(1~5) |
| `Data/SkillBuildTable.csv` | 직업×빌드 25줄: 이름·대표 스킬(IconSkillId)·색·요약 |

- 빌드 색은 번호마다 고정: 1 빨강 `#E04646` · 2 파랑 `#3B7BE0` · 3 노랑 `#E8B81E` · 4 보라 `#9B59D0` · 5 초록 `#2FB37A`.

## 판 안 동작 (`Tower/TowerRunManager.mlua`, `Tower/RunShopUILogic.mlua`)
- 돌파 상점·돌파 선택은 남은 돌파 중 **이미 고른 빌드의 돌파일수록 잘 나온다**: 가중치 = 1 + (그 직업·빌드로 고른 돌파 수 × 1.5). `PickBuildWeighted`, 기록 `_T.buildPicks`(판 시작·`DebugClearBreaks` 때 초기화).
- 돌파 카드 모서리 = 빌드 대표 스킬 아이콘 + 빌드 색 바탕, 툴팁 마지막 줄 "빌드: 이름". 카드 문자열 끝 3칸(`BuildCardTail`).

## 직업별 빌드 (상세·구현 명세는 각 문서)
| 직업 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| [히어로](Hero.md) | 흉터 폭발 | 연속 재발동 | 꺼지지 않는 투지 (콤보 유지) | 투지 해방 (콤보 최대 폭발) | 소환검 군단 |
| [비숍](Bishop.md) | 성배의 수호 (회복·보호막) | 축복과 낙인 (버프·디버프) | 벤전스 (회복→피해, 회복 ×0.4) | 수호천사 (아군 1명 몰아주기) | 기적 (쓰러짐 극복 중첩) |
| [보우마스터](Bowmaster.md) | 만궁 (순간 화력) | 흉터 화살비 (누적) | 불새 편대 (소환수) | 화살 진지 (설치형 제어) | 환영 사수 |
| [나이트로드](NightLord.md) | 표식 수확 | 맹독 누적 | 그림자 군단 | 약점 사냥 | 부적 탄막 |
| [바이퍼](Viper.md) | 만충전 철벽 | 에너지 방출 | 럭키 다이스 도박 | 번개 변신 폭주 | 기절 사슬 |

- 히어로 빌드 3·4는 반대 방향이라 `BreakAllowed` 로 한 판에 한쪽 핵심 돌파만 나온다.
- 비숍 수호천사 대상 = 비숍을 뺀 살아 있는 파티원 중 공격력 최고 1명(스테이지마다, 쓰러지면 다시). 비숍 보호막 합계는 대상 최대 체력의 60%까지.

## 테스트 기록
- `Test-Hero.md`, `Test-Bishop.md`, `Test-NightLord.md`, `Test-Viper.md`, `Test-Bowmaster.md` — 1-1에서 `DebugGiveBreaks` 로 빌드별 돌파를 넣고 `[VRF] brk <OptionId>` 로그·수치·스크린샷(`output/preview/build_test/<Job>/`)으로 확인.
- 원본 이펙트 업로드: `FX-Upload-Queue.md`, 준비물 `fx_upload/`.

## 작업 문서 (참고)
- `_BRIEF.md`(기획 지시) · `_IMPL_BRIEF.md`(구현 지시) · `_TEST_BRIEF.md`(테스트 지시) · `<Job>-breaks.csv`·`<Job>-builds.csv`(기획 산출, 실제 표에 합쳐짐 — 합치기 `.builder-work/merge_breaks.py <Job>`).

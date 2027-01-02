> 최신 기준: 2027-01-01 (스킬 개편 1·2차) · 상태: 현재 유효 (직업별 빌드·돌파의 기준 문서)

# 직업별 빌드 — 돌파를 빌드 중심으로 재편

- **빌드는 직업마다 3개다**(2027-01-01 스킬 개편). 화면과 코드는 `SkillBuildTable` 줄 수를 그대로 따른다.
- 사용자 확정(2026-12-09): 돌파는 "그 스킬을 세게"가 아니라 **어떤 빌드를 위한 옵션**이 여러 스킬에 흩어져 들어 있다.
- 스킬 7개, 스킬마다 고유 돌파 8개(UnlockLv 1·1·2·3·4·5·6·7)이고 고유 돌파는 모두 빌드 번호 하나를 가진다. 공통 돌파와 전용 패시브 돌파는 빌드가 없다(2026-12-30, `../../Plans/20261230-Break-Expansion.md`).

## 데이터
| 표 | 내용 |
|---|---|
| `Data/SkillBreakTable.csv` | 돌파. `Build` 열 = 빌드 번호, `Kind` 열 = unique(고유)·common(공통)·passive(전용 패시브) |
| `Data/SkillBuildTable.csv` | 직업×빌드 15줄: 이름·대표 스킬(IconSkillId)·색·요약 |

- 빌드 색은 번호마다 고정: 1 빨강 `#E04646` · 2 파랑 `#3B7BE0` · 3 노랑 `#E8B81E` · 4 보라 `#9B59D0` · 5 초록 `#2FB37A`.

## 판 안 동작 (`Tower/TowerRunManager.mlua`, `Tower/RunShopUILogic.mlua`)
- 돌파 선택은 남은 돌파를 **모두 같은 확률**로 뽑는다(2026-12-30, 고른 빌드 보정 없음). 한 번에 보이는 카드 중 공통은 최대 2장. `PickBreakSet`. 빌드 이름·색은 종류 표시로만 쓴다.
- 돌파 카드 모서리 = 빌드 대표 스킬 아이콘 + 빌드 색 바탕, 툴팁 마지막 줄 "빌드: 이름". 카드 문자열 끝 5칸(`BuildCardTail`: 빌드 색·아이콘·이름·종류·맛보기).

## 직업별 빌드 (상세·구현 명세는 각 문서)
| 직업 | 1 | 2 | 3 |
|---|---|---|---|
| [히어로](Hero.md) | 투지 해방 (콤보 최대 폭발) | 꺼지지 않는 투지 (콤보 유지) | 쉬지 않는 추가타 (추가타·자상) |
| [비숍](Bishop.md) | 수호의 샘 (성수·회복·보호막) | 축복의 기도 (버프 겹치기) | 벤전스 (회복 ×0.4, 피해 ×1.3) |
| [보우마스터](Bowmaster.md) | 만궁 (화살촉을 아꼈다 한 번에) | 화살촉 탄막 (쓰고 채우며 연사) | 약점 저격 (둔화·치명타) |
| [나이트로드](NightLord.md) | 표식 수확 | 맹독 누적 | 그림자 군단 |
| [바이퍼](Viper.md) | 에너지 방출 (기절·큰 한 방) | 수룡 사냥 (연타·포격) | 럭키 폭주 (주사위) |

- 히어로 빌드 1·2는 반대 방향이라 `BreakAllowed` 로 한 판에 한쪽 핵심 돌파만 나온다.

## 테스트 기록
- `Test-Hero.md`, `Test-Bishop.md`, `Test-NightLord.md`, `Test-Viper.md`, `Test-Bowmaster.md` — 1-1에서 `DebugGiveBreaks` 로 빌드별 돌파를 넣고 `[VRF] brk <OptionId>` 로그·수치·스크린샷(`output/preview/build_test/<Job>/`)으로 확인.
- 원본 이펙트 업로드: `FX-Upload-Queue.md`, 준비물 `fx_upload/`.

## 작업 문서 (참고)
- `_BRIEF.md`(기획 지시) · `_IMPL_BRIEF.md`(구현 지시) · `_TEST_BRIEF.md`(테스트 지시) · `<Job>-breaks.csv`·`<Job>-builds.csv`(기획 산출, 실제 표에 합쳐짐 — 합치기 `.builder-work/merge_breaks.py <Job>`).

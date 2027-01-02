> 최신 기준: 2026-12-22 · 상태: 현재 유효 (Docs 색인)

# 오르비스탑 RPG 문서 색인

- ★ = 그 주제의 **기준 문서**. 문서끼리 다르면 ★ 문서 → 코드·표(`RootDesk/MyDesk/Data/*.csv`) 순으로 믿는다. 코드·표가 최종 기준이다.
- 모든 문서 맨 위 줄에 `최신 기준 · 상태`가 있다. 상태: **현재 유효** / **일부 유효**(낡은 부분을 머리말에 적음) / **참고 자료**(조사·원본 데이터) / **구현 기록(이력)**(`Plans/`, 현재 규칙은 ★ 문서).
- 사용자 확정 규칙은 `CLAUDE.md`·`AGENTS.md`가 문서보다 우선한다. 구현 현황 지도는 `Archive/As-built.md`(이름과 달리 현재 유효).

## 0. 에이전트 인계
| 문서 | 내용 |
|---|---|
| ★ [Agents/Team-Handbook.md](Agents/Team-Handbook.md) | 기획자·개발자·테스트 에이전트 공용 인계서(규칙·흐름·MSW 함정) |
| [Agents/Planner.md](Agents/Planner.md) · [Developer.md](Agents/Developer.md) · [Tester.md](Agents/Tester.md) · [Economist.md](Agents/Economist.md)(재화 밸런스 점검) | 역할별 할 일·산출물. 설계 문서는 `Plans/` |

### 설계·구현 기록 (`Plans/`) — **이력 문서**
`Plans/<날짜>-<주제>.md`는 기획 → 구현 기록 → 테스트 결과를 남긴 **이력**이다. 본문 수치는 계획 당시 값이라 최종 구현과 다를 수 있다. **현재 규칙은 ★ 기준 문서**(판 안 경제 = [Run-Shop-Redesign.md](Run-Shop-Redesign.md) 2-1절)를 본다. 디버그 방법·주의점을 찾을 때 쓴다.

| 문서 | 내용 | 상태 |
|---|---|---|
| [Plans/20261210-Save-Spend-Jackpot.md](Plans/20261210-Save-Spend-Jackpot.md) | 1단계: 이자 보이기 + 황금 진열(행운 리롤)·행운 막대·금테 연출 | 구현·테스트 완료 |
| [Plans/20261210-Save-Spend-Jackpot-P2.md](Plans/20261210-Save-Spend-Jackpot-P2.md) | 2단계: 돼지 저금통·탐욕 카드·황금 결과 3갈래(삼연·메소 비)·각인 '대박' | 구현·테스트 완료 (저금통은 2026-12-27, 탐욕 카드는 2026-12-28 삭제) |
| [Plans/20261210-Save-Spend-Jackpot-P3.md](Plans/20261210-Save-Spend-Jackpot-P3.md) | 3단계: 각인 재물 길 → 판 안 경제, 도박꾼 안전/대박(2026-12-28 슬롯머신으로 개편 — 같은 문서 8절), 레벨업 기다림 할인, 황금 소모품 등급 보장, 툴팁 갱신, 도박꾼 창 여백 | 구현·테스트 완료 |
| [Plans/20261210-Dead-Effects-Cleanup.md](Plans/20261210-Dead-Effects-Cleanup.md) | 상점 판에서 0이던 영구 효과 정리(메소 획득 %·무료 리롤·높은 등급·돌파 상점·돌발 미션, 각인·계정·은총·유물·펫 표) + 2차(슬롯 단계 보상 17줄·카드 글자 두 줄·리롤 비활성 색) | 구현·테스트 완료. 마법의 서·거래 정리는 결정 필요 |
| [Plans/20261210-Simplicity-Review.md](Plans/20261210-Simplicity-Review.md) | "안은 깊게, 겉은 단순하게" 점검 + 다듬기: 머리 위 알림·배너, 무료 리롤 초록 0, 오토 황금 연출 대기, 자연 레벨업 할인 초기화, 붉은 길 포탈 수정본, `patch_gold.cjs` 멱등 | 구현·확인 완료 |
| [Plans/20261210-Integrated-Test.md](Plans/20261210-Integrated-Test.md) | 위 4개를 디버그 값 없이 실제 판 22스테이지로 통합 테스트(이상 A~F) | 테스트 결과(A·B·E는 Simplicity-Review에서 해결) |
| [Plans/20261212-Abyss-Accessory-Set.md](Plans/20261212-Abyss-Accessory-Set.md) | 장신구 63종·별 합성·세트 10개, 심연 모드(지역 선택 [심연] 탭·깊이 14·구역 맵), 심연 전투 화면(6-8 A안), 재화 탭 심연 상점, 장신구 뽑기 폐지 | 구현 완료, 일부 수치 확인은 tester 차례 |
| [Plans/20261212-Grade-Unify.md](Plans/20261212-Grade-Unify.md) | 등급 5단계 통일(일반·레어·에픽·유니크·레전더리) | 구현·확인 완료 |
| [Plans/20261215-Nickname.md](Plans/20261215-Nickname.md) | 닉네임: 첫 입장 이프 대화창(이름 입력·검사·중복 금지), 저장 키·랭킹이 읽는 함수(5-6절), 이름 없으면 판 입장 거절 | 구현·Maker 확인 완료(한글 입력은 사람 확인 필요) |
| [Plans/20270101-First-Hour-Growth.md](Plans/20270101-First-Hour-Growth.md) | 첫 1시간 성장 · 전직 재배치 · 특성(다이아 해금·계정 레벨) 개편 |
| [Plans/20270101-Hyper.md](Plans/20270101-Hyper.md) | 하이퍼 21~25레벨: 하이퍼 성장의 비약·확률 강화·능력치·외형 (1차 구현·확인 완료, 스킬은 Skill-Reform 5-2) |
| [Plans/20270101-Weekly-Monthly-Packages.md](Plans/20270101-Weekly-Monthly-Packages.md) | 주간·월간 패키지 |
| [Plans/20261222-Growth-Feel.md](Plans/20261222-Growth-Feel.md) | 판 밖 성장 체감 개편: A 파티 전투력 판(`PowerCalc`·`PowerUI`, 강화창 초록 빛 판 C안, 오를 때 굴림·▲N/▼N) · B 판 밖 공격력 % 축별 곱(`OutAxisRate` 0.42, 레벨 효과 축 1.0) · C 레벨업은 작게·전직 때 크게(`LvAtkRateAfter` 0.32, 차수 `AtkPct` 10/44/57/82/101, 전직 띠) + 스킬 레벨 위력 표 `LvDmgList` (D 소탕·E 허수아비는 사용자 결정으로 삭제). 환산 표·디버그 방법 | 구현·통합 테스트 완료, 소탕·허수아비 삭제 |

## 1. 게임 개요·로드맵
| 문서 | 내용 |
|---|---|
| ★ [OrbisTower-M2-GDD.md](OrbisTower-M2-GDD.md) | M2 기획서. §2 핵심 결정, §4 앞 기준 문서 목록, §6 Phase 상태(⬜/🟡/✅), §9 변경 기록 |
| [OrbisTower-Roadmap.md](OrbisTower-Roadmap.md) | 마일스톤(M1 완료·M2 진행·M3 후보)과 Backlog |
| [OrbisTower-M2-Phase1.md](OrbisTower-M2-Phase1.md) | 완료된 Phase 1 상세 기록(🟡 5개 사용자 테스트 대기) |
| [../Archive/As-built.md](../Archive/As-built.md) | 시스템별 구현 위치·주의점 지도 |

## 2. 판(런)·전투·층
| 문서 | 내용 |
|---|---|
| ★ [Run-Shop-Redesign.md](Run-Shop-Redesign.md) | 판 구조(층당 스테이지 30, 스테이지당 몬스터 10, 정예 5배수·30 보스), **판 종류**(보통·보스전·심연), 하단 상점(롤토체스), **2-1절 판 안 경제**(이자·황금 진열·특수 카드·슬롯머신·판 안 미션·무료 리롤·레벨업 기다림·돌파·오토·알림 배너), 장비 드롭 |
| ★ [Floor/Region-Floor-Redesign.md](Floor/Region-Floor-Redesign.md) | 층 = 지역, 층별 맵 선택 |
| [Run-Variety-Plan.md](Run-Variety-Plan.md) | 보물 방·연출, 꺼 둔 돌발 미션·미스터리 기록 (2026-12-28 판 안 미션·특수 카드로 대체 → `Run-Shop-Redesign.md` 2-1절. 갈림길 포탈은 2026-12-26 폐지 → `Stage-Route-Portal-Design.md`, 4절 스킬 뽑기는 폐지) |
| [Stage-Route-Portal-Design.md](Stage-Route-Portal-Design.md) | 층 안 스테이지 진행(갈림길 포탈 폐지): 정예 뒤 일정(정예 5곳 모두 축복 3택 — 정예 뒤 돌파 상점과 돌파석은 2026-12-28 꺼 둠, 2절은 그 기록과 되살리는 방법), 꺼 둔 돌발 사건(물음표·여신의 제안·붉은 길) 기록, 디버그·로그 |
| ★ [Combat-NoCell-Plan.md](Combat-NoCell-Plan.md) | 몬스터 칸 없는 전투 배치·대상·피해 구역 |
| ★ [Combat/Difficulty-Floor1.md](Combat/Difficulty-Floor1.md) | 1층 난이도: 몬스터 체력 ×4·공격력, 스테이지당 몬스터 10마리, 빈 계정이 쓰러지는 지점·한 판 시간 |
| [Combat/Stat-Redesign-Spec.md](Combat/Stat-Redesign-Spec.md) | 물리/마법·속성·명중/회피 능력치 |
| [Combat/Monster-Attack-Feedback.md](Combat/Monster-Attack-Feedback.md) | 몬스터 공격 연출: 근접 몬스터 짧은 돌진 + 캐릭터 피격 반응(히트 이펙트·붉은 깜빡임·밀림), 화면 전용, RunConfig `MobLunge*`·`Hurt*` (2026-12-28, Maker 실측 전) |
| [Boss/Boss-Stage-Spec.md](Boss/Boss-Stage-Spec.md) | 보스 탭 보스전(보스 도전권)·필드보스 규칙 |
| [Boss/Field-Boss-Map.md](Boss/Field-Boss-Map.md) · `Boss/field_boss_map.csv` | 원본 필드보스 표(참고) |
| [Monster/Frame-Data.md](Monster/Frame-Data.md) | 몬스터 프레임 피격 범위·머리 위치(참고) |

## 3. 재화·상점·밸런스
| 문서 | 내용 |
|---|---|
| ★ [Economy-Balance-Year.md](Economy-Balance-Year.md) | 1년 25층 밸런스: 층 난이도 표, 판 보상, 재화 수급(7절 적용 완료), 캐릭터 공격력 식(0-6), 전투력 정의(3-1, 화면 전투력 = `PowerCalc`) |
| ★ [Currency-Shop-Design.md](Currency-Shop-Design.md) | 재화 탭 [상점][패키지][심연][펫][유물], 일일 상점·메소/다이아 구매·레드 다이아(월드샵)·3배/5배 패키지 |
| [Offline/Offline-Reward-Spec.md](Offline/Offline-Reward-Spec.md) | 파견(오프라인) 보상 |

남은 재화: 메소(금색)·다이아·레드 다이아·성장의 비약·하이퍼 성장의 비약(2027-01-01)·심연 코인(2026-12-12 혼돈의 주문서 대체)·큐브 F/R/B/P·탑의 열쇠·유물·여신의 깃털·펫 뽑기권·보스 도전권·에너지(600초당 1, 입장 5×배수, 기본 최대 30). 폐지: 스킬 포인트·각성서·각성석·스킬북·공용 카드·교환 포인트·주문서(2026-12-13).

## 4. 캐릭터·스킬
| 문서 | 내용 |
|---|---|
| ★ [Character-Skill-System.md](Character-Skill-System.md) | 직업당 스킬 7개 고정, 최대 Lv7, 메소 확률 강화(실패 보정 +5%p), 스킬 레벨 위력 표 `LvDmgList`(Lv3·5·7에 몰림), 고유 돌파 8개 해금 Lv 1·1·2·3·4·5·6·7, 공통·전용 패시브 돌파, 캐릭터 공격력·전직 점프 |
| ★ [Skills/Builds/README.md](Skills/Builds/README.md) | 직업별 빌드 3개, 직업별 현재 돌파 목록·카드 빌드 색 (2027-01-01) |
| [Skills/V2/Jobs-Hero-Bishop-NightLord.md](Skills/V2/Jobs-Hero-Bishop-NightLord.md) · [Jobs-Bowmaster-Viper.md](Skills/V2/Jobs-Bowmaster-Viper.md) | 직업별 스킬 효과·원본 근거(참고) |
| [Skills/V2/Skill-FX-Tech.md](Skills/V2/Skill-FX-Tech.md) | 스킬 이펙트 기술(참고) |
| [Skills/V2/Orig/Field-Meaning.md](Skills/V2/Orig/Field-Meaning.md) · [Resources.md](Skills/V2/Orig/Resources.md) · [Apply-Plan.md](Skills/V2/Orig/Apply-Plan.md) | 원본 스킬 데이터 뜻·그림·적용 규칙(참고). 도구는 `Skills/V2/Orig/tools/` |
| [Skills/V2/Orig/Test-Lab.md](Skills/V2/Orig/Test-Lab.md) | 스킬 실측 맵 사용법 |

## 5. 장비·장신구·펫·유물·각인
| 문서 | 내용 |
|---|---|
| [Equip-Gacha-Fusion-Design.md](Equip-Gacha-Fusion-Design.md) | 장비 합성·단계 (장비 뽑기 폐지, 장비 = 탑 드롭) |
| ★ [Potential-Maple-Like-Design.md](Potential-Maple-Like-Design.md) | 잠재능력·큐브 |
| [Pet/Pet-Spec.md](Pet/Pet-Spec.md) | 펫 31종·30레벨 강화(개수+메소)·스킬·말풍선·천장. 구현 기록 [Plans/20261231-Pet-Rework.md](Plans/20261231-Pet-Rework.md) |
| [Relic-Draw-Animation.md](Relic-Draw-Animation.md) | 유물 뽑기 연출 |
| [Engrave/Engrave-Redesign-Spec.md](Engrave/Engrave-Redesign-Spec.md) | 특성(각인) 현재 기준: 탭 3 × 길 2(공격 상태이상·전투, 방어 생존·회복, 특수 재물·운명) × 4단 × 2칸 = 48칸, 길 안 왼쪽·오른쪽 = 상반되는 두 갈래, 4단 핵심은 같은 갈래 아래 2칸 이상, 계정 2레벨마다 1점, 저장 `OrbisTalentV4`, 규칙 칸(`TalentTable`) |
| [Plans/20261225-Combat-Tempo.md](Plans/20261225-Combat-Tempo.md) | 전투 템포 개편: 기본 공격 1초, 몬스터 모두 맨 앞 칸(사거리는 대상 선택만), 캐릭터 체력 −30%, 1·2층 몬스터 체력 ×0.5·×0.75, 휴식 3초·걷는 속도 3.5, 직업별 기본 공격 동작(나이트로드 표창 던지기) — 구현 완료, Maker 확인 전 |
| [Plans/20261225-Book-Shop.md](Plans/20261225-Book-Shop.md) | **(2026-12-28 꺼 둠 — 이력)** 돌파 상점 = 하단 띠 "LIMIT BREAK": 10·20·25 정예를 깬 그 자리에서 띠가 금색 상점으로 바뀐다(포탈 선택 폐지). 캐릭터 카드 3장 중 하나를 고르면 그 캐릭터로 고정(2026-12-28, 옛 초상 버튼 전환 폐지), 돌파석으로 구매(값 4 → 6 → 8 …), 돌파석 1개로 다시 뽑기, [출발], 거래·물음표·붉은 길은 일반 스테이지 뒤 돌발 사건 | 구현 완료 · Maker 확인 전 |
| [Plans/20261227-Star-Checkpoints.md](Plans/20261227-Star-Checkpoints.md) | **별 = 구간 도달**: ★1·★2·★3 = 10·20·30 스테이지 클리어(깬 순간 기록), 구간 계단 난이도, 별 첫 달성 보상(다이아만, 층 첫 클리어 보상 폐지), 누적 별 상자(다이아 600 + 상자별 추가 보상 1종, 안 열린 콘텐츠면 열쇠), 옛 기록 변환, 다음 층은 ★3 — 구현 기록·디버그 방법 |
| [Plans/20261228-Result-Party-Stats.md](Plans/20261228-Result-Party-Stats.md) | **결과 화면 3차(현재)**: 창 1080×1000·별 48·캐릭터 줄 3개(게이지 3줄 + 올린 스킬·찍은 능력치)·판 안 장비 줄·가운데 정렬 보상 판·같은 폭 버튼, 누적 별 줄 없음. 서버 집계 `ResultPartyStats`·`ResultExtras`. §6 확정안·§7 구현 기록(§2·§5는 2차 이력) |
| [Plans/20261225-Bless-20.md](Plans/20261225-Bless-20.md) | 판 안 축복 20종(공격 8·방어 6·특수 6)과 받는 시점(정예 5·10·15·20·25 클리어 직후, 2026-12-28~): 효과 키·발동 위치·디버그 방법 — 구현 완료, Maker 확인 전 |
| [Plans/20261215-Talent-Build.md](Plans/20261215-Talent-Build.md) | 특성 빌드 개편 1차(축복 다시 뽑기·덤·축복의 손·아슬아슬·복리·금빛 축복 등 14칸) — 구현·확인 완료 |
| [Plans/20261216-Status-Talent-V3.md](Plans/20261216-Status-Talent-V3.md) | 상태이상 시스템(화상·독·출혈 / 둔화·약화·취약·기절, 레벨제) + 특성 3차(계정 2레벨마다 1점, 12길×4단×2칸, 맞수 길 — **B절은 V4로 대체됨**) — 구현·Maker 통합 테스트 완료(결과 [Plans/20261216-Integrated-Test.md](Plans/20261216-Integrated-Test.md)) |
| [Plans/20261216-Talent-V4-Branch.md](Plans/20261216-Talent-V4-Branch.md) | 특성 4차 설계: 탭마다 3길(9길) × 4단 × 2칸 = 72칸, 길 안 상반되는 두 갈래(왼쪽 A·오른쪽 B, 예 상태이상 = 지속 피해 / 디버프), 4단 핵심은 같은 갈래 아래 2칸 이상, 맞수 규칙 없음, 저장 `OrbisTalentV3` — 구현·Maker 확인 완료. 끝 변경 기록에 2026-12-17 6길로 줄이기(현재 기준) |
| [Plans/20261216-Pet-Skills.md](Plans/20261216-Pet-Skills.md) | 펫 유니크·레전더리 스킬(장착 시 판 안 자동 발동 8종 + 레전더리 고유 패시브, 머리 위 아이콘·원본 이펙트·배너, 펫 화면 스킬 칸·툴팁) — 구현·Maker 통합 테스트 완료 |
| [Plans/20261216-Integrated-Test.md](Plans/20261216-Integrated-Test.md) | 특성 3차·상태이상·펫 스킬 통합 테스트와 1~4차 수정 기록 — 완료 |
| [Plans/20261225-Job-Passive-Rework.md](Plans/20261225-Job-Passive-Rework.md) | 직업 고유 패시브 5종 개편(1·2·3단계 수치, 3단계 새 효과, `CharPassiveTable` 새 열) 구현 기록 — 현재 수치 기준은 `Character-Skill-System.md` |

## 6. 퀘스트·해금·계정
| 문서 | 내용 |
|---|---|
| [Plans/20261222-Growth-Feel.md](Plans/20261222-Growth-Feel.md) A절 | **파티 전투력**(로비·캐릭터·성장 화면 판, 판 밖 성장만, `PlayerRoster.PartyPower`). 식은 4절, 현재 화면 모양·위치는 맨 아래 "허수아비 삭제·전투력 UI C안 교체" 절 |
| ★ [Quest-System-Design.md](Quest-System-Design.md) | 퀘스트·미션 구조 |
| [Account-System-UI-Implementation-Handoff.md](Account-System-UI-Implementation-Handoff.md) | 계정 레벨·계정 정보 UI 구현 기록 |

콘텐츠 해금(`Data/UnlockTable.csv`, 메인 퀘스트 층 클리어 기준): 시작 튜토리얼(슬롯·유물·출석·파견 보상·상점, 순서는 Quest-System-Design.md) · 특성 5 · 심연 6 · 펫 12 · 축복 15 · 큐브 20층. 잠긴 콘텐츠는 메뉴·탭·재화 모두 숨김. 첫 퀘스트 달성 전(시작 구간)에는 로비에 플레이·퀘스트 버튼만 남기고 퀘스트 버튼 → 플레이 → 입장 순서로 강조한다(Quest-System-Design.md "시작 구간"). 첫 판 전투 전에는 하단 상점 설명 3걸음이 한 번 나온다(같은 문서 "상점 튜토리얼").

## 7. UI 기준
| 문서 | 내용 |
|---|---|
| ★ [UI-Design-System.md](UI-Design-System.md) | 공통 UI 디자인·구현 규칙, §14 반복 지적 체크리스트 (CLAUDE.md 링크, 경로 고정) |
| ★ [UI/UI-Kit-Guide.md](UI/UI-Kit-Guide.md) | 원본 메이플 리소스 UI 키트·UI 소리 기준(소리 RUID 표, ogg 업로드 방법) |
| [UI/Common-Button-Apply.md](UI/Common-Button-Apply.md) | 공용 버튼 적용 표 |
| [Tooltip/Tooltip-Spec.md](Tooltip/Tooltip-Spec.md) | 툴팁 규칙 |
| [Main-Bottom-Navigation.md](Main-Bottom-Navigation.md) | 하단 메뉴(로비·캐릭터·성장·재화) |
| [UI-Orig-Survey.md](UI-Orig-Survey.md) | 원본 UI 그림 후보 조사(참고) |

기타: `web/DecisionSheet.html`은 msw-planning 결정 안내용 양식이다(직접 고치지 않음).

## 8. 보관 문서 (`Archive/Docs-20261208/`, 2026-12-08 정리)
폐지된 시스템·옛 초안·끝난 인계·진행·테스트 기록. 새 작업의 기준으로 쓰지 않는다. 폴더 구조는 옛 `Docs/`와 같다.
- 스킬 옛 체계: `Skill-Point-System.md`(스킬 포인트) · `Character-Skill-Deck-Redesign.md`(스킬 뽑기) · `Skills/Skill-Overhaul-*`·`Break-Fill-1201.md`·`skill_overhaul_data.json` · `Skills/V2/Impl-Progress.md`·`Orig-Progress.md`·`Orig/Test-Result-*.md` · `Hero-Skill-*`·`Bishop-NightLord-Skill-Draft.md`·`Bowmaster-Viper-Skill-Draft.md`
- 직업·파티 옛 개편: `Job-Redesign/`(캐릭터 뽑기 포함 1~5단계 요구사항·테스트 보고) · `Job-Roles-Multiplayer.md` · `Solo-Duo-Combat-*.md` · `Combat/Stat-Redesign-Progress.md`
- 층 옛 구성: `FloorPlan_Draft.md/.csv` · `Floor/Floor-Expansion.md` · `Floor/Floor-Regroup-Draft.md` · `BossCandidates_Draft.md` · `Boss/Boss-Impl-Progress.md` · `Boss/Map-Import-Test.md`
- UI 옛 작업: `StageSelect-Result-UI-*.md`(옛 테마) · `UI/Battle-HUD-Orig-Plan.md` · `UI/Orig-UI-Overhaul-Progress.md`·`Review.md` · `Overnight/`(12-06 밤샘 점검·배정 기록, `01-Repeated-Fixes.md`는 UI-Design-System §14의 근거)
- 기타: `Account-Level-Progression-UI-Plan.md` · `Game-Design-Review-2026-12-03.md`
- M1 기획서: `Archive/OrbisTower-M1-GDD.md`

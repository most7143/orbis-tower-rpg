> 최신 기준: 2026-12-08 · 상태: 현재 유효 (Docs 색인)

# 오르비스탑 RPG 문서 색인

- ★ = 그 주제의 **기준 문서**. 문서끼리 다르면 ★ 문서 → 코드·표(`RootDesk/MyDesk/Data/*.csv`) 순으로 믿는다. 코드·표가 최종 기준이다.
- 모든 문서 맨 위 줄에 `최신 기준 · 상태`가 있다. 상태: **현재 유효** / **일부 유효**(낡은 부분을 머리말에 적음) / **참고 자료**(조사·원본 데이터).
- 사용자 확정 규칙은 `CLAUDE.md`·`AGENTS.md`가 문서보다 우선한다. 구현 현황 지도는 `Archive/As-built.md`(이름과 달리 현재 유효).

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
| ★ [Run-Shop-Redesign.md](Run-Shop-Redesign.md) | 판 구조(층당 스테이지 30, 정예 5배수·30 보스), 하단 상점(롤토체스), 장비 드롭 |
| ★ [Floor/Region-Floor-Redesign.md](Floor/Region-Floor-Redesign.md) | 층 = 지역, 층별 맵 선택 |
| [Run-Variety-Plan.md](Run-Variety-Plan.md) | 돌발 미션·보물 방·갈림길·미스터리·연출 (4절 스킬 뽑기는 폐지) |
| [Stage-Route-Portal-Design.md](Stage-Route-Portal-Design.md) | 포탈 RUID·마법의 서 참고 (정비소 규칙 폐지) |
| ★ [Combat-NoCell-Plan.md](Combat-NoCell-Plan.md) | 몬스터 칸 없는 전투 배치·대상·피해 구역 |
| [Combat/Stat-Redesign-Spec.md](Combat/Stat-Redesign-Spec.md) | 물리/마법·속성·명중/회피 능력치 |
| [Boss/Boss-Stage-Spec.md](Boss/Boss-Stage-Spec.md) | 보스 탭 보스전(보스 도전권)·필드보스 규칙 |
| [Boss/Field-Boss-Map.md](Boss/Field-Boss-Map.md) · `Boss/field_boss_map.csv` | 원본 필드보스 표(참고) |
| [Monster/Frame-Data.md](Monster/Frame-Data.md) | 몬스터 프레임 피격 범위·머리 위치(참고) |

## 3. 재화·상점·밸런스
| 문서 | 내용 |
|---|---|
| ★ [Economy-Balance-Year.md](Economy-Balance-Year.md) | 1년 25층 밸런스: 층 난이도 표, 판 보상, 재화 수급(7절 적용 완료) |
| ★ [Currency-Shop-Design.md](Currency-Shop-Design.md) | 재화 탭 [상점][패키지][장신구][펫][유물], 일일 상점·메소/다이아 구매·레드 다이아(월드샵)·3배/5배 패키지 |
| [Offline/Offline-Reward-Spec.md](Offline/Offline-Reward-Spec.md) | 파견(오프라인) 보상 |

남은 재화: 메소(금색)·다이아·레드 다이아·성장의 비약·혼돈의 주문서·큐브 F/R/B/P·탑의 열쇠·유물·여신의 깃털·펫 뽑기권·보스 도전권·에너지(600초당 1, 입장 5×배수, 기본 최대 30). 폐지: 스킬 포인트·각성서·각성석·스킬북·공용 카드·교환 포인트.

## 4. 캐릭터·스킬
| 문서 | 내용 |
|---|---|
| ★ [Character-Skill-System.md](Character-Skill-System.md) | 직업당 스킬 7개 고정, 최대 Lv7, 메소 확률 강화(실패 보정 +10%p), 돌파 해금 Lv 1·3·5·7 |
| [Skills/V2/Jobs-Hero-Bishop-NightLord.md](Skills/V2/Jobs-Hero-Bishop-NightLord.md) · [Jobs-Bowmaster-Viper.md](Skills/V2/Jobs-Bowmaster-Viper.md) | 직업별 스킬 효과·원본 근거(참고) |
| [Skills/V2/Skill-FX-Tech.md](Skills/V2/Skill-FX-Tech.md) | 스킬 이펙트 기술(참고) |
| [Skills/V2/Orig/Field-Meaning.md](Skills/V2/Orig/Field-Meaning.md) · [Resources.md](Skills/V2/Orig/Resources.md) · [Apply-Plan.md](Skills/V2/Orig/Apply-Plan.md) | 원본 스킬 데이터 뜻·그림·적용 규칙(참고). 도구는 `Skills/V2/Orig/tools/` |
| [Skills/V2/Orig/Test-Lab.md](Skills/V2/Orig/Test-Lab.md) | 스킬 실측 맵 사용법 |

## 5. 장비·장신구·펫·유물·각인
| 문서 | 내용 |
|---|---|
| [Equip-Gacha-Fusion-Design.md](Equip-Gacha-Fusion-Design.md) | 장비 합성·단계 (장비 뽑기 폐지, 장비 = 탑 드롭) |
| ★ [Potential-Maple-Like-Design.md](Potential-Maple-Like-Design.md) | 잠재능력·큐브 |
| [Pet/Pet-Spec.md](Pet/Pet-Spec.md) | 펫 등급·효과 |
| [Relic-Draw-Animation.md](Relic-Draw-Animation.md) | 유물 뽑기 연출 |
| [Engrave/Engrave-Redesign-Spec.md](Engrave/Engrave-Redesign-Spec.md) | 각인 루트 구조 |

## 6. 퀘스트·해금·계정
| 문서 | 내용 |
|---|---|
| ★ [Quest-System-Design.md](Quest-System-Design.md) | 퀘스트·미션 구조 |
| [Account-System-UI-Implementation-Handoff.md](Account-System-UI-Implementation-Handoff.md) | 계정 레벨·계정 정보 UI 구현 기록 |

콘텐츠 해금(`Data/UnlockTable.csv`, 메인 퀘스트 층 클리어 기준): 슬롯 3 · 각인 5 · 유물 8 · 펫 12 · 축복 15 · 큐브 20층. 잠긴 콘텐츠는 메뉴·탭·재화 모두 숨김.

## 7. UI 기준
| 문서 | 내용 |
|---|---|
| ★ [UI-Design-System.md](UI-Design-System.md) | 공통 UI 디자인·구현 규칙, §14 반복 지적 체크리스트 (CLAUDE.md 링크, 경로 고정) |
| ★ [UI/UI-Kit-Guide.md](UI/UI-Kit-Guide.md) | 원본 메이플 리소스 UI 키트·UI 소리 기준 |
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

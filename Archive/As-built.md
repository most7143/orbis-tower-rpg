# 오르비스탑 RPG — As-built log

> 월드 구현의 현재 상태 기록. 마일스톤이 바뀌어도 유지된다. ⚠️확인 = 조사 추정, 사용자 확인 필요.

## Current state (by system)   (2026-12-07 갱신)
| System | Built | Where (key files) | Notes / gotchas |
|---|---|---|---|
| 맵 | `.map` 6개, 모두 MapleTile(0) | `map/Lobby` · `OrbisTower` · `SkillTest` · `SkillLab` · `FloorLookTest` · `MapImportTest` | 월드 시작 = Lobby. SkillTest·SkillLab·FloorLookTest·MapImportTest는 테스트용(출시 전 정리 대상, 로드맵 M3) |
| 로비·하단 메뉴 | `@Logic` + UI | `Lobby/LobbyManager`·`LobbyUILogic`·`MainNavUILogic`·`RegionSelectLogic`·`BossSelectLogic` · `ui/LobbyUI`·`MainNavUI` | 하단 탭(로비·캐릭터·성장·뽑기). 잠긴 콘텐츠는 메뉴·탭·재화 모두 숨김(`Account/UnlockRules`) |
| 판 진행 | 맵 `@Component` | `Tower/TowerRunManager` (OrbisTower) · `AutoRunLogic` · `FloorBackdrop`·`FloorGround` | 지역 스테이지 20개(정예 5·10·15, 20 보스), 별 3개 결과. 보상 배수·자동 진행. 디버그 판(`DebugStartFloor`/`DebugStartBoss`)은 저장·지급 없음 |
| 5직업 파티 전투 | 직업별 컴포넌트 | `Tower/HeroCombat`·`BishopCombat`·`JobCombat`(나이트로드·보우마스터·바이퍼)·`HeroCombatLogic`·`BossMechanics` | 직업 스킬·돌파는 `Data/CharSkillPoolTable`·`SkillBreakTable`. JobCombat는 `Breaks()` 선언 표, 히어로·비숍은 스킬별 코드(`Has(id,n)`) |
| 판 안 성장 | `@Logic` + UI | `Tower/MainPanelLogic`·`RunShopUILogic`(하단 상점)·`WorkshopUILogic`(장신구 공방)·`MysteryUILogic`·`Tarot/TarotLogic`(돌파·축복 카드)·`DealUILogic`(여신의 제안)·`MagicBookUILogic` · `AccessoryHUDLogic` | 하단 상점 롤토체스식, 장비 드롭, 장신구 공방, 돌파는 스킬 레벨 3배수마다. 덱의 `breakLv`로 Lv.3·5·7 특수 돌파 거름 |
| 판 다양화 | TowerRunManager 안 | `Data/SurpriseMissionTable` · 보물 방·갈림길 포탈·미스터리 | 돌발 미션 25%(판당 최대 4), 보물 방 9·16 중 하나 |
| 캐릭터 (영구) | 서버 컴포넌트 + UI | `Character/PlayerRoster`(레벨·성장의 비약)·`PlayerSkillDeck`(스킬 레벨·SP)·`PlayerGear`·`PlayerTalent`·`CharacterUILogic` · `ui/CharacterUI` | 탭 5개(배치·정보·레벨·스킬·장신구). 스킬 8칸 고정, SP = 계정 공용 재화(`Docs/Skill-Point-System.md`). 덱 저장 v3 |
| 장비·장신구·펫·유물 (영구) | 서버 컴포넌트 + UI | `Character/PlayerGear`·`PlayerPet` · `Equip/*` (뽑기·합성·잠재) · `Lobby/RelicUILogic`·`GrowthUILogic` · `Slot/*`(큐브) | 뽑기 5종(장신구·펫·유물 + 캐릭터·장비). 스킬 뽑기 탭은 숨김 |
| 각인·심볼·은총 | 서버 컴포넌트 + UI | `Engrave/*` · `Symbol/SymbolUILogic` · `Grace/GraceUILogic` | 성장 탭 3번이 유물로 바뀌어 옛 심볼 창은 진입 경로 없음 |
| 계정·퀘스트·출석·파견·에너지 | 서버 컴포넌트 + UI | `Account/*` · `Quest/*` · `Attendance/*` · `Offline/*` · `EnergyShop/*` | 콘텐츠 해금 = 메인 퀘스트 층 클리어 기준 |
| 툴팁·아이콘·사운드 공용 | `@Logic` | `Tooltip/TooltipLogic` · `UI/IconLogic`(`_IconLogic:Set`) · `Game/UISoundLogic`·`ScreenFadeLogic` | 아이콘은 반드시 `_IconLogic:Set`, 피벗 (0.5,0.5) |
| UI 테마 | `.ui` 38개 | `ui/*.ui`, 기준 `Docs/UI-Design-System.md` | 검정·차콜 외곽 + 밝은 안쪽, 공용 버튼(초록·파랑·회색). 일부 화면 전환 중 |
| 테스트 도구 | 맵·로직 | `SkillTest/*` · 메이커 전용 버튼(`Environment:IsMakerPlay()`) | 출시 월드 숨김은 사용자 테스트 필요(M2 Phase 1-2) |
| 저장소 | Git + GitHub | `github.com/most7143/orbis-tower-rpg` (공개) | main에 바로 커밋. `.mcp.json`·`.mswai/`·`.claude/` 제외 |

## Standing issues & handoff rules   (update in place — never re-append)
| Issue / rule | Workaround / rule | Count | First → last seen |
|---|---|---|---|
| 테스트 플래그가 켜진 채 남음 | `TowerRunManager`의 테스트 플래그는 false 유지(M2 Phase 1-1에서 해제 확인). 새 테스트 플래그를 만들면 출시 전 끄기 | 1 | 10-14 → 10-20 |
| UITransform의 UIScale만으로는 화면에 반영 안 됨 | Scale에도 같은 값 지정 | 1 | 10-17 → 10-17 |
| 스크롤 목록 안 줄의 WorldPosition에 스크롤 이동량 미반영 | 정규화 스크롤 위치 × 스크롤 범위를 직접 더함 | 1 | 10-17 → 10-17 |
| ScreenToUIPosition이 비16:9에서 실제 UI 배율과 다름 | `BattleHUDLogic.ToUI` 보정 사용 | 1 | 10-17 → 10-17 |
| 회색 아트 위 색 틴트는 곱해져 탁해짐 | 강조는 라벨 색으로, 버튼 틴트는 흰색/회색만 | 1 | 10-20 → 10-20 |
| 자식 있는 UI 엔티티를 지웠다 같은 이름으로 다시 만들면 Maker에서 자식이 빠짐 | 새 이름으로 만들기 | 1 | 12월 |
| 처음 꺼진 창 안의 늘림 앵커 글자 레이어는 크기 0 → 한 글자씩 줄바꿈 | 버튼 글자 레이어는 고정 크기 | 2 | 12-04 → 12-05 |
| 메이커 실행 스크립트(execute_script)는 다음 틱에 돌고, 곧바로 다른 스크립트를 보내면 앞의 것이 중단됨. DataStorage 저장이 겹치면 멈춘 듯 보임 | 스크립트 하나 보내고 기다린 뒤 로그 확인, 저장 호출은 한 스크립트에 1번 | 1 | 12-07 → 12-07 |

## Log
### 2026-10-20 Seed — 기존 작업 조사로 기록 시작
M1 GDD·코드·데이터·맵 구조를 조사해 위 현재 상태를 작성. M1 체크리스트에 없던 시스템(특성·거래·각인·심볼·은총)은 구현돼 있으나 검증 기록이 없어 M2 Phase 1 검증 항목으로 등록.

### 2026-10-20 Milestone M1 complete — summary
- 출시물: 자동전투 → 층 상승 → 메소·경험치 → 장비 강화(6부위) → 패배 시 1층 초기화, 로비·결과 팝업·최고 기록 저장, 몬스터 315종 테이블화.
- 범위 축소: '스킬 강화'를 M1 컨셉에서 제외하고, 미검증 항목은 M2 Phase 1로 이관 (보관된 M1 GDD §9 2026-10-20).
- M1 진행 중 계획 밖으로 추가된 시스템: 특성 발현·전직·직업 스킬, 보스 거래, 각인, 심볼, 은총, 중단하기, 가로 화면 전환, 회색 UI 테마.
- 상세 기록: `Archive/OrbisTower-M1-GDD.md`.

### 2026-12-07 M2 범위 재정의 — 실제 구현 반영
- 10-28 이후 사용자 결정으로 게임 구조가 크게 바뀌어 M2 옛 Phase 2~4(조건 해금 유물·탑의 조각·카드 뒤집기·보스 뒤 갈림길)를 삭제하고, 실제 구현을 새 Phase 2(10개)로 기록(GDD §9).
- 주요 변화: 전사 1명 → 5직업 파티, 층 무한 → 지역 스테이지 20개, 카드 선택 → 하단 상점, 유물 조건 해금 → 뽑기+강화, 스킬 뽑기 → 스킬 고정 + 스킬 포인트.
- 현재 상태 표를 위처럼 다시 씀. 세부 설계는 GDD §4 앞 문서 목록.

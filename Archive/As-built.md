# 오르비스탑 RPG — As-built log

> 최신 기준: 2026-12-08 · 상태: 현재 유효
> 월드 구현의 현재 상태 기록. 마일스톤이 바뀌어도 유지된다. ⚠️확인 = 조사 추정, 사용자 확인 필요. 문서 색인: `Docs/README.md`.

## Current state (by system)   (2026-12-08 갱신)
| System | Built | Where (key files) | Notes / gotchas |
|---|---|---|---|
| 맵 | `.map` 6개, 모두 MapleTile(0) | `map/Lobby` · `OrbisTower` · `SkillTest` · `SkillLab` · `FloorLookTest` · `MapImportTest` | 월드 시작 = Lobby. SkillTest·SkillLab·FloorLookTest·MapImportTest는 테스트용(출시 전 정리 대상, 로드맵 M3) |
| 로비·하단 메뉴 | `@Logic` + UI | `Lobby/LobbyManager`·`LobbyUILogic`·`MainNavUILogic`·`RegionSelectLogic`·`BossSelectLogic` · `ui/LobbyUI`·`MainNavUI` | 하단 탭(로비·캐릭터·성장·재화). 로비 지갑 메소·다이아·레드 다이아. 지역 선택 배수는 패키지 단계까지(`PlayerRoster.MaxMul`). 잠긴 콘텐츠는 메뉴·탭·재화 모두 숨김(`Account/UnlockRules`, `Data/UnlockTable`: 슬롯 3·각인 5·유물 8·펫 12·축복 15·큐브 20층) |
| 판 진행 | 맵 `@Component` | `Tower/TowerRunManager` (OrbisTower) · `AutoRunLogic` · `FloorBackdrop`·`FloorGround` | 층 = 지역, 스테이지 30개(정예 5배수, 30 보스, `RunConfig.StagesPerFloor`), 별 3개 결과(`StarTimeLimit` 1200). 층 난이도 `FloorDiffList`(1년 25층 설계). 입장 에너지 5×배수, 600초당 1, 기본 최대 30(패키지 45·60, `PlayerEngrave.EnergyCap`). 디버그 판(`DebugStartFloor`/`DebugStartBoss`)은 저장·지급 없음 |
| 5직업 파티 전투 | 직업별 컴포넌트 | `Tower/HeroCombat`·`BishopCombat`·`JobCombat`(나이트로드·보우마스터·바이퍼)·`HeroCombatLogic`·`BossMechanics` | 직업 스킬·돌파는 `Data/CharSkillPoolTable`·`SkillBreakTable`. JobCombat는 `Breaks()` 선언 표, 히어로·비숍은 스킬별 코드(`Has(id,n)`) |
| 판 안 성장 | `@Logic` + UI | `Tower/MainPanelLogic`·`RunShopUILogic`(하단 상점)·`WorkshopUILogic`(장신구 공방)·`MysteryUILogic`·`Tarot/TarotLogic`(돌파·축복 카드)·`DealUILogic`(여신의 제안)·`MagicBookUILogic` · `AccessoryHUDLogic` | 하단 상점 롤토체스식, 장비 드롭, 장신구 공방, 돌파는 스킬 레벨 3배수마다. 덱의 `breakLv`로 Lv.3·5·7 특수 돌파 거름 |
| 판 다양화 | TowerRunManager 안 | `Data/SurpriseMissionTable` · 보물 방·갈림길 포탈·미스터리 | 돌발 미션 25%(판당 최대 4), 보물 방 9·16 중 하나 |
| 캐릭터 (영구) | 서버 컴포넌트 + UI | `Character/PlayerRoster`(레벨·성장의 비약)·`PlayerSkillDeck`(스킬 레벨·강화 보정)·`PlayerGear`·`PlayerTalent`·`CharacterUILogic` · `ui/CharacterUI` | 탭 5개(배치·정보·레벨·스킬·장신구). 스킬 7개 고정(+고유 패시브), 최대 Lv7, 강화 = 메소 + 확률(100→30%) + 실패 보정 +10%p, 초기화 없음. 덱 저장 v4(직업별 "p" 보정). `Docs/Character-Skill-System.md` |
| 장비·장신구·펫·유물 (영구) | 서버 컴포넌트 + UI | `Character/PlayerGear`·`PlayerPet` · `Equip/*` (뽑기·합성·잠재) · `Lobby/RelicUILogic`·`GrowthUILogic` · `Slot/*`(큐브) | 장비 = 탑 드롭(일반 1%·정예 35%·보스 100%) + 합성·잠재(큐브 F/R/B/P). 뽑기 3종 = 장신구·펫(펫 뽑기권)·유물(탑의 열쇠). 장비·캐릭터·스킬 뽑기는 폐지(코드 일부 남음, 탭 숨김). 주문서는 들어오는 즉시 장비 뽑기 경험치 |
| 각인·심볼·은총 | 서버 컴포넌트 + UI | `Engrave/*` · `Symbol/SymbolUILogic` · `Grace/GraceUILogic` | 축복(옛 은총) 비용 20/20. 성장 탭 3번이 유물로 바뀌어 옛 심볼 창은 진입 경로 없음 |
| 계정·퀘스트·출석·파견·에너지 | 서버 컴포넌트 + UI | `Account/*` · `Quest/*` · `Attendance/*` · `Offline/*` · `EnergyShop/*` | 콘텐츠 해금 = 메인 퀘스트 층 클리어 기준 |
| 재화 탭·상점·패키지 | `@Logic` + 서버 | `Shop/ShopUILogic`·`WorldShopLogic` · `Equip/EquipGachaUILogic`(재화 탭 위 탭) · `Character/PlayerRoster`(`RollShop`·`ShopGrant`·`DoShopPkg`) · `Data/ShopTable` · `ui/CharGachaUI` | 위 탭 [상점][패키지][장신구][펫][유물]. 일일 6칸·새로고침 하루 3번(2,000/4,000/6,000 메소), 메소·다이아 구매, 레드 다이아 충전(월드샵 `ProductId` 미등록). 패키지 3배/5배(레드 3,000/5,000, 저장 키 `pk`). `Docs/Currency-Shop-Design.md` |
| 재화·밸런스 | 표 | `Data/RunConfig`·`CharConfig`·`GearConfig`·`CharLevelTable` | 1년 25층 설계(`Docs/Economy-Balance-Year.md`) 7절 적용: 금색 메소 층당 5, 비약 일반0·정예2·보스6, 깃털 처치 1.5%·정예/보스 0~1·층 클리어 0.25×층, 큐브F 클리어 15%, 큐브 메소가 6k/20k/40k, 첫 클리어 다이아 200+40×층. 폐지 재화: 스킬 포인트·각성서·각성석·스킬북·공용 카드·교환 포인트 |
| 툴팁·아이콘·사운드 공용 | `@Logic` | `Tooltip/TooltipLogic` · `UI/IconLogic`(`_IconLogic:Set`) · `Game/UISoundLogic`·`ScreenFadeLogic` | 아이콘은 반드시 `_IconLogic:Set`, 피벗 (0.5,0.5) |
| UI 테마 | `.ui` 약 39개 | `ui/*.ui`, 기준 `Docs/UI-Design-System.md` | 검정·차콜 외곽 + 밝은 안쪽, 공용 버튼(초록·파랑·회색). 일부 화면 전환 중 |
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

### 2026-12-08 재화 정리·상점·패키지·1년 밸런스
- 스킬 포인트 등 6개 재화 폐지, 스킬 강화를 메소 확률 강화로(덱 v4). 재화 탭(상점·패키지)·레드 다이아 추가. 1년 25층 밸런스 7절 적용.
- 문서 정리: 폐지·완료 문서를 `Archive/Docs-20261208/`로 보관하고 `Docs/README.md` 색인을 만듦.
- 합쳐서 Maker 확인 뒤 다듬기(01시대): 패키지 탭 누리가 하늘 그림에 가려지던 문제(Maker가 복제 NPC의 그리기 순서를 옛 값으로 들고 있음) → `ShopUILogic.OnShowPkg`가 열 때 형제 순서를 맞춤. 잠긴 배수(×3/×5)면 입장 버튼 비활성. 고유 패시브 칸·문구를 "Lv.11" 대신 1~3단계로 표시(`CharLevelEffectTable` 라벨, `CharacterUILogic.PassiveLine`). 최고 레벨(Lv.30)이면 비약 게이지·레벨업 버튼 숨김. 퀘스트 Q004·Q011과 "draw" 진행 문구를 장신구 뽑기 기준으로 바꿈(집계는 원래 장신구 뽑기). MagicBookUI 초상 그림 값 형식 오류(LEA-3044 3건) 수정.
- 1년 밸런스 문서와 데이터·코드 기본값 전수 대조: csv는 문서와 일치, 어긋난 코드 기본값 13건(보스 선택 메소·로비 깃털 미리보기·첫 클리어 블랙 큐브·펫권 간격과 가격·큐브 메소 가격·장비 드롭 단계·판 구조 키)을 csv 값으로 맞춤. 판 중 주문서 드롭(`DropScrolls`)은 장비 뽑기 폐지로 중지(결과창·HUD는 0이면 안 보임).
- 주문서 보상 완전 중지: 판 중 `DropScrolls`, 보스 정산(`PlayerBoss` 보상 표 ScrollLow/Mid/High → 0), 보스 미리보기 "뽑기 경험치" 줄 제거. 지역 선택 보상 줄의 주문서 칸은 성장의 비약 아이콘·툴팁으로 바꿈, 금색 메소 툴팁을 현재 쓰임새(레벨업·스킬 강화·큐브)로. 로비 층 문구 "15스테이지 · 3구간" → "30스테이지".
- 방치 비약 절반(`OfflineConfig` ExpBase 150·ExpPerFloor 15): 1년 비약이 5명 만렙 필요량보다 많아 9달 뒤 쓸 곳이 없던 문제. 검산상 25층 338일 유지, 5명 만렙 271→337일. 1년 밸런스 문서 계산 오류(다이아 합계·방치 가정·몬스터 수·옛 값) 정리.
- 2026-12-08 재화 탭 점검 반영: 상점 칸 아이콘 100→116(칸의 70%), 패키지 보상·에너지 줄 툴팁, 상점 스크롤 여백, 대화 페이지 표시 위치, 툴팁 클릭음. 패키지 구매 버튼은 레드 다이아 구매 색 통일로 파랑 유지.
- 2026-12-08 오전: 미션 저장 LEA-3001 수정(빈 표가 섞이면 `JSONEncode` 실패 → `MissionEncode` 문자열 직접 조립, 덱 `Encode`·여신 거래 `RollDeals`도 빈 표 방지). 입장 에너지 최대치는 자연 충전 한도로만 쓰고 출석·미션·다이아 구매 보상은 넘겨서 지급(가득 참 거절 제거). 상점·패키지 NPC 배경을 하늘·땅 색면에서 어두운 무대 + 원본 `ScenarioDialogTheme.img/0/backgrnd`(RUID 7dfed454741849a38b5970c89b09893b)로 교체.
- 2026-12-08 오전: 상점 카드 수량을 원본 Basic.img/ItemNo 숫자 그림(4배 32×44, 오른쪽 아래 정렬)으로 교체 — ShopUILogic.SetQty, 칸마다 Box/Qty/D1~D6. 숫자만 있어 쉼표·× 표기 없음. TextSpriteSetId 방식은 Maker에서 반영되지 않아 쓰지 않음.
- 2026-12-08 오전: 출석 보상 메소·다이아만(3일 메소 15,000 · 6일 다이아 100 · 10일 메소 40,000 · 13일 다이아 200), 날짜 칸 122×164·간격 16, 배지·아이콘·수량 축소(.builder-work/attendance/spacing.cjs).
- 2026-12-08 오전(2차): 출석 칸 배지 54×49 위로·아이콘 44(특별 52) 아래로, 7·14일 굵은 테두리 끄고 칸 슬롯 그림에 금·초록 색, 받은 칸 덮개를 둥근 번짐 대신 칸 슬롯 그림 반투명 흰색으로.
- 2026-12-08 성장 장비창: 빈 칸 표기를 글자만 남긴 그림(원본 3배, `SlotUILogic.SlotLabelRUIDs`)으로 칸 가운데에. 하단 파티 칸(3·2·1, 오른쪽=1번 맨 앞)은 아래 모서리 둥근 `kit_chip`(UIButtonLogic.KitSets) + 직업 초상(`Party#/FaceMask/Img`, CharJobTable.IconRUID) + 차콜 원 번호 배지(`Party#/Badge/Digit`). 빌더 `.builder-work/gear_slot/`.
- 2026-12-08 성장 장비창 보유 격자: 복제형 `Equip/Grid`(ScrollLayoutGroup) 삭제 → 영역 배경 `Equip/GridArea`(growth panel_inner) + 고정 칸 `C1..C27`(9열×3줄) + 얇은 막대 `Track/Thumb`(밝은 막대·차콜 손잡이). 스크롤은 `_T.gridTop` 한 줄씩 바꾸고 `PaintGrid`가 칸 안 그림만 교체(휠=격자 위에서만, 드래그 60px=1줄, 드래그 뒤 클릭 무시). 부위·편성 칸·직업이 바뀌면 맨 위로. 앞으로 칸 많은 스크롤은 모두 이 방식(사용자 확정).
- 2026-12-08 성장 장비창: 오른쪽 정보 글자 `Slot/Info`를 850×190·중심 y214(위쪽 정렬)로 옮겨 글자 윗선을 미리보기 칸 윗선에 맞춤. 부위 칸 선택 표시에 굵은 파랑+안쪽 흰 선 테두리 `Slot_*/SelRing`(RUID 8d3b050ece9c49abb0f588d3bcb9ff90, 9-slice 16) 추가 — 파란 등급 배경과 구분. 빌더 `.builder-work/gear_slot/align_sel.cjs`.
- 2026-12-08 성장 장비창 정보 카드(A안, 비교 없음): `Slot/Info` 글자 끄고 `Slot/EqCard`(Name 34 굵게 → Tier·Grade 알약 칩(RUID d63a11063b824981adf16044e0b9976b, 폭은 글자 폭) → StatName 20 회색 → StatVal 46 굵게 + Pot 초록 칩). `SlotUILogic.PaintEqCard`/`SetChip`. 고른 보유 장비 비교·직업 경고 글자는 없앰(자동 장착 사용). 빌더 `.builder-work/gear_slot/eq_card.cjs`.

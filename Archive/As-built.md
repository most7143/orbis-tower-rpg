# 오르비스탑 RPG — As-built log

> 최신 기준: 2026-12-22 · 상태: 현재 유효
> 월드 구현의 현재 상태 기록. 마일스톤이 바뀌어도 유지된다. ⚠️확인 = 조사 추정, 사용자 확인 필요. 문서 색인: `Docs/README.md`.

## Current state (by system)   (2026-12-22 갱신)
| System | Built | Where (key files) | Notes / gotchas |
|---|---|---|---|
| 맵 | `.map` 6개, 모두 MapleTile(0) | `map/Lobby` · `OrbisTower` · `SkillTest` · `SkillLab` · `FloorLookTest` · `MapImportTest` | 월드 시작 = Lobby. SkillTest·SkillLab·FloorLookTest·MapImportTest는 테스트용(출시 전 정리 대상, 로드맵 M3) |
| 로비·하단 메뉴 | `@Logic` + UI | `Lobby/LobbyManager`·`LobbyUILogic`·`MainNavUILogic`·`RegionSelectLogic`·`BossSelectLogic` · `ui/LobbyUI`·`MainNavUI` | 하단 탭(로비·캐릭터·성장·재화). 로비 지갑 메소·다이아·레드 다이아. 지역 선택 배수는 패키지 단계까지(`PlayerRoster.MaxMul`). 누적 별 보상: 누적 별 15·30·45 … 단계(최대 층 수×3/15 = 9단계), 단계마다 다이아 300·깃털 35·블랙 큐브 3·플래티넘 큐브 1·펫 뽑기권 5. 상자를 누르면 별 보상 창(`StarRewardLogic`·`ui/StarRewardUI`)이 열리고 단계별 [받기]·[모두 받기]로 받는다(`PlayerEngrave.RequestClaimStarStage(단계)` → 그 단계까지 연속 지급, 받은·미달 단계 거절, 저장은 받은 개수 하나 그대로). 축복·펫 해금 전에도 받는다(깃털은 쌓아 두고, 펫 뽑기권은 펫 해금 뒤 지급 — 2026-12-13). 옛 `RequestClaimStarChest`는 다음 1단계 수령으로 남김. 잠긴 콘텐츠는 메뉴·탭·재화 모두 숨김(`Account/UnlockRules`, `Data/UnlockTable`: 슬롯 3·각인 5·유물 8·펫 12·축복 15·큐브 20층) |
| 판 진행 | 맵 `@Component` | `Tower/TowerRunManager` (OrbisTower) · `AutoRunLogic` · `FloorBackdrop`·`FloorGround` | 층 = 지역, 스테이지 30개(정예 5배수, 30 보스, `RunConfig.StagesPerFloor`), 별 3개 = 10·20·30 스테이지 도달(`RunConfig StarStages`, 깬 순간 기록·첫 달성 보상, 구간 계단 난이도 `StarSegHpMul`·`StarSegAtkMul`, 서버 `StarCheckpoint`·`StarSegMul`, 기록 `PlayerEngrave.RecordStarLevel` 저장 `OrbisStar` v2). 층 난이도 `FloorDiffList`(1년 25층 설계). 입장 에너지 5×배수, 600초당 1, 기본 최대 30(패키지 45·60, `PlayerEngrave.EnergyCap`). 디버그 판(`DebugStartFloor`/`DebugStartBoss`)은 저장·지급 없음. 판 종류 `RunMode` = normal·boss·abyss(`SetupRunMode`, 표는 `Docs/Run-Shop-Redesign.md` 0절) |
| 5직업 파티 전투 | 직업별 컴포넌트 | `Tower/HeroCombat`·`BishopCombat`·`JobCombat`(나이트로드·보우마스터·바이퍼)·`HeroCombatLogic`·`BossMechanics` | 직업 스킬·돌파는 `Data/CharSkillPoolTable`·`SkillBreakTable`. JobCombat는 `Breaks()` 선언 표, 히어로·비숍은 스킬별 코드(`Has(id,n)`) |
| 판 안 성장 | `@Logic` + UI | `Tower/MainPanelLogic`·`RunShopUILogic`(하단 상점)·`WorkshopUILogic`(장신구 공방)·`MysteryUILogic`·`Tarot/TarotLogic`(돌파·축복 카드)·`DealUILogic`(여신의 제안)·`MagicBookUILogic`(마법의 서 = 직업 선택 → 돌파석으로 사는 돌파 상점, 2026-12-25) · `AccessoryHUDLogic` | 하단 상점 롤토체스식(이자 `+n`·점 10개, 리롤 행운 막대, 황금 진열 `ShopGoldMask`/`ShopLuckPct`/`ShopGoldSeq`, `RunConfig` `Gold*`, UI 패치 `.builder-work/run_shop/gold_shop/patch_gold.cjs`; 2단계: 황금 결과 `ShopGoldKind`(1 기본/2 삼연/3 메소 비), `RunConfig` `GoldTriple*`·`GoldRain*`; 3단계: 레벨업 기다림 할인 `ShopLevelUpBaseCost`·`ShopLevelWaitStep`·`ShopLevelUpMinCost`, 도박꾼 `RequestGamble`/`DoGamble`·`MysteryBet`·`GambleSeq`·`Gamble*`(UI `.builder-work/mystery/gamble2.cjs` → `Win/Bet2`), 재물 길 각인 효과 키 `StartMeso`·`StageMeso`·`InterestMax`·`PiggyGrowUp`·`PiggyBigUp`·`GoldStageUp`·`ShopXpUp`, 행운 툴팁 `ShopGoldLuckBonus`; 마지막 다듬기: 무료 리롤 표시 `ShopFreeRerollSeq`(가격 칸 0.5초 초록 0), 오토 황금 연출 대기 `ShopAutoBuyLater`·`GoldAutoBuyDelay`·`_T.autoBuyToken`, 깨달음 배너 `@Sync BreakBothFx`="순번|아이콘", 큰 순간 배너 `_BattleHUDLogic:ShowRuleBanner`·낮은 배너 `SetBannerCompact`. 현재 규칙 요약 = `Docs/Run-Shop-Redesign.md` 2-1절), 장비 드롭, 장신구 공방, 돌파는 스킬 레벨 3배수마다. 덱의 `breakLv`로 Lv.3·5·7 특수 돌파 거름 |
| 판 안 장비 (2026-12-26~27 개편 1~4단계, 옛 층 장비 대체. 화면 이름 탑 장비) | TowerRunManager 안 + `@Logic` UI | **4단계 판 밖 해금·강화·편성**: 규칙 `Tower/RunGearRules`(서버·화면 공용: 등장 층 `OpenFloor`·필요 조각·판 밖 배율·등급 확률·천장·자동 채움) · 계정 `Engrave/PlayerEngrave`(유물 저장 `OrbisRelicV2` 의 `g`·`gl`·`gp`·`gf` 칸, 열쇠 뽑기 `DoRelicDraw` 가 유물 또는 탑 장비를 굴림, 편성 `RequestRunGearPick`, 판 시작 값 `RunGearRunData`, 디버그 `DebugRunGear*`) · 판 `TowerRunManager.FloorGearAllowed`·`FloorGearOutMul`·`FloorGearOutSync`·`DebugRunGearAll` · 화면 `Lobby/RunGearUILogic` + `ui/RunGearUI`(성장 > 유물 탭의 알약 버튼 [유물] [탑 장비], 빌드 `.builder-work/run_gear_v2/build_dex.cjs`) · 뽑기 결과는 `Lobby/RelicUILogic`·`Equip/PetRelicGachaUILogic` 이 토큰 `G.Id.N|U3|C` 를 풀어 보여 줌 · 해금 `UnlockTable` `RunGear`(Q005 완료) · 퀘스트 Q027(`rungear`). 1~3단계: 서버 `TowerRunManager.FloorGear*` · 표 `Data/FloorGearTable`(39개: 어깨 장식·벨트·신발 × 일반·레어·에픽 × 2종 + 유니크 × 3종 + 레전더리 × 4종. 유니크·레전더리는 `Proc`·`ProcName`·`ProcDesc` 열의 효과 — 유니크 9종 2단계, 레전더리 12종과 원본 이펙트 21클립(`GearFx*` 속성, 소환수는 엔티티 없이 리더에게 붙인 반복 이펙트) 3단계. 직업 전투 3종 `ApplyCast`·`Tick` 에 시전·쿨타임 연결) · HUD `Tower/FloorGearHUDLogic` · 칸 `ui/BattleHUD/GearSlots`(빌드 `.builder-work/floor_gear/build.cjs` → `.builder-work/run_gear_v2/build.cjs`) | 상점 카드 종류 `gear`(가중치 12) → 파티 공용 3칸, 같은 장비 강화 +1(최대 +2, ×1.15·×1.3)·같은 등급 다른 장비/윗등급 교체(반값 환급)·낮은 등급과 풀강 장비는 진열 제외, 등급별 최소 상점 레벨 1·2·4, 효과는 `Bonus` 경로, 판 시작 `ShopReset`·층 오름에서 비움. 기록 `Docs/Plans/20261226-Run-Gear-V2.md` |
| 판 밖 공격력 곱 계층·파티 전투력 (2026-12-22) | `@Logic` + 서버 속성 + UI | 공용 식 `Account/PowerCalc.mlua`(`AxisKeys`·`AxisRate`·`AxisMul`·`OutMulOf`·`AxisSum`·`AxisText`·`AxisOn`·`LoadCfg`/`Cfg`·서버 `Calc(player)`) · `Character/PlayerRoster`(동기화 `PartyPower`·`PowerData`("직업:판밖공격력|…")·`PowerTipData`, `RefreshPower`·`DebugPowerDump`) · 판 `TowerRunManager.ActorAtk`·`OutAxes`·`LogPowerRun`·`DebugAtkSplit` · 화면 `UI/PowerUILogic.mlua` + `ui/PowerUI`(그룹 43, 원본 강화창 초록 빛 판 C안 · "전투력" + 숫자 굴림 · 숫자 오른쪽 ▲N/▼N · 판 빛 · 툴팁), 빌드 `.builder-work/power_ui_c/build_PowerUI.cjs --write`, 리소스 `output/ui/power_plate_c/manifest.json` | 구성원 공격력 = `A0` × (1 + 판 안 %) × `OutMul` + 체력→공격. `OutMul` = Π 7축(장비·장신구·유물·축복·특성·펫·레벨 효과) (1 + R × 축 안 `AtkPct`/100), `RunConfig` `OutAxisRate` 0.42 · `OutAxisRateList` `Level=1` · `OutAxisOn` 1(0 = 옛 합산). 전투력 = Σ(공격 × `PowerAtkW` 10 + 체력 × `PowerHpW` 1 + 방어 × `PowerDefW` 5), 로비 맵에서만 `PowerRecalcSec` 0.5초마다, 판 밖 성장만. 판 자리: 로비 (0,−137) 416×60 플레이 버튼 위 / 캐릭터 (453,457) 400×60 · 성장 (583,457) 298×60 탭 줄 오른쪽(성장 상위 탭 폭 320 → 272, `.builder-work/growth_feel/growth_tabs.cjs`), 재화 탭·탑 맵·팝업에서는 숨김(`MainPanelLogic.PopupStayGroups`에 `PowerUI`). 저장 없음. 소탕·허수아비는 같은 날 사용자 결정으로 삭제. `Docs/Plans/20261222-Growth-Feel.md` |
| 캐릭터 공격력·전직 점프·스킬 위력 표 (2026-12-22) | 서버 컴포넌트 + 표 + UI | `PlayerRoster.CharStat`·`AddExp`·`PushTierUp`·`TierAtkMul`·`TierStartLevel`(동기화 `TierUpSeq`·`TierUpData`) · `Account/LevelUpUILogic`(`SetTierMode`·`ShowTier`) + `ui/LevelUpUI` `TierRow`(빌드 `.builder-work/growth_feel/levelup_tier.cjs`) · `CharacterUILogic`(`NextTier` 눈금, `ShowMulFloat`) · `PlayerSkillDeck.LvDmgList`·`LvMulOf` | 공격력만 = (기본 + 레벨당 × (min(Lv−1,5) + `CharConfig.LvAtkRateAfter` 0.32 × max(0,Lv−6))) × (1 + `CharTierTable.AtkPct` 10/44/57/82/101 %), 체력·방어는 `StatPct` 그대로. 차수 2단계 이상 한꺼번에 오르면 한 단계씩 띠. 스킬 위력 `LvDmgList` = 1/1.08/1.30/1.38/1.62/1.70/1.90(비면 옛 `LvDmgPct` 직선). `Docs/Character-Skill-System.md` |
| 판 다양화 (2026-12-28: 돌발 미션·돌발 사건은 꺼 두고 판 안 미션 `RunMissionTable`·특수 카드 `SurpriseCardTable` 로 대체) | TowerRunManager 안 | `Data/SurpriseMissionTable` · 보물 방·돌발 사건(물음표·여신의 제안·붉은 길) | 돌발 미션 25% + 각인 `MysteryUp`(판당 최대 4), 보물 방 9·16 중 하나, 돌발 사건 = 일반 스테이지 뒤 `StageEventChance` 10%(판당 최대 2). 갈림길 포탈은 2026-12-26 폐지 |
| 캐릭터 (영구) | 서버 컴포넌트 + UI | `Character/PlayerRoster`(레벨·성장의 비약)·`PlayerSkillDeck`(스킬 레벨·강화 보정)·`PlayerGear`·`PlayerTalent`·`CharacterUILogic` · `ui/CharacterUI` | 탭 5개(배치·정보·레벨·스킬·장신구). 스킬 7개 고정(+고유 패시브), 최대 Lv7, 강화 = 메소 + 확률(100→30%) + 실패 보정 +10%p, 초기화 없음. 덱 저장 v4(직업별 "p" 보정). `Docs/Character-Skill-System.md` |
| 장비·장신구·펫·유물 (영구) | 서버 컴포넌트 + UI | `Character/PlayerGear`·`PlayerPet` · `Equip/*` (뽑기·합성·잠재) · `Lobby/RelicUILogic`·`GrowthUILogic` · `Slot/*`(큐브) | 장비 = 탑 드롭(일반 1%·정예 35%·보스 100%) + 합성·잠재(큐브 F/R/B/P). 뽑기 3종 = 장신구·펫(펫 뽑기권)·유물(탑의 열쇠). 펫 스킬(2026-12-16): 유니크 액티브 1·레전더리 고유 패시브+액티브, 장착 펫만 판 안 자동 발동(`Data/PetSkillTable`, `TowerRunManager` `PetSkill*`). 장비·캐릭터·스킬 뽑기는 폐지(코드 일부 남음, 탭 숨김). 주문서는 들어오는 즉시 장비 뽑기 경험치 |
| 각인·심볼·은총 | 서버 컴포넌트 + UI | `Engrave/*` · `Symbol/SymbolUILogic` · `Grace/GraceUILogic` | 축복(옛 은총) 비용 20/20. 성장 탭 3번이 유물로 바뀌어 옛 심볼 창은 진입 경로 없음 |
| 계정·퀘스트·출석·파견·에너지 | 서버 컴포넌트 + UI | `Account/*` · `Quest/*` · `Attendance/*` · `Offline/*` · `EnergyShop/*` | 콘텐츠 해금 = 메인 퀘스트 층 클리어 기준 |
| 닉네임 (2026-12-15) | 서버 컴포넌트 + `@Logic` + UI | `Account/PlayerNickname`(DefaultPlayer 부착, 사용자 키 `OrbisNickV1`) · `Account/NicknameLogic`(규칙·금칙어·랭킹용 `GetNameAndWait`/`GetNamesAndWait`) · `Account/NicknameUILogic` · `ui/NicknameUI`(빌드 `.builder-work/nickname/build_NicknameUI.cjs`) | 이름 없으면 로비에서 이프 대화창(그룹 39, 닫기 없음), 판 입장 거절(`LobbyManager.NickMissing`), 출석 자동 팝업은 `IsBlocking()` 동안 대기. 전역 저장소 `OrbisNickOwner`(소문자 이름 → ProfileCode)·`OrbisNickByProfile`(ProfileCode → 이름). 디버그 `DebugClearNick()`. `Docs/Plans/20261215-Nickname.md` |
| 재화 탭·상점·패키지 | `@Logic` + 서버 | `Shop/ShopUILogic`·`WorldShopLogic` · `Equip/EquipGachaUILogic`(재화 탭 위 탭) · `Character/PlayerRoster`(`RollShop`·`ShopGrant`·`DoShopPkg`) · `Data/ShopTable` · `ui/CharGachaUI` | 위 탭 [상점][패키지][장신구][펫][유물]. 일일 6칸·새로고침 하루 3번(2,000/4,000/6,000 메소), 메소·다이아 구매, 레드 다이아 충전(월드샵 `ProductId` 미등록). 패키지 3배/5배(레드 3,000/5,000, 저장 키 `pk`). `Docs/Currency-Shop-Design.md` |
| 재화·밸런스 | 표 | `Data/RunConfig`·`CharConfig`·`GearConfig`·`CharLevelTable`·`CharTierTable` | 1년 25층 설계(`Docs/Economy-Balance-Year.md`) 7절 적용(2026-12-22 캐릭터 공격력 식·판 밖 축별 곱 반영): 메소 층당 5, 비약 일반0·정예2·보스6, 깃털 처치 1.5%·정예/보스 0~1·층 클리어 0.25×층, 큐브F 클리어 15%, 큐브 메소가 6k/20k/40k, 첫 클리어 다이아 200+40×층. 폐지 재화: 스킬 포인트·각성서·각성석·스킬북·공용 카드·교환 포인트 |
| 툴팁·아이콘·사운드 공용 | `@Logic` | `Tooltip/TooltipLogic` · `UI/IconLogic`(`_IconLogic:Set`) · `Game/UISoundLogic`·`ScreenFadeLogic` | 아이콘은 반드시 `_IconLogic:Set`, 피벗 (0.5,0.5) |
| UI 테마 | `.ui` 약 39개 | `ui/*.ui`, 기준 `Docs/UI-Design-System.md` | 검정·차콜 외곽 + 밝은 안쪽, 공용 버튼(초록·파랑·회색). 일부 화면 전환 중 |
| 테스트 도구 | 맵·로직 | `SkillTest/*` · 메이커 전용 버튼(`Environment:IsMakerPlay()`) | 출시 월드 숨김은 사용자 테스트 필요(M2 Phase 1-2) |
| 저장소 | Git + GitHub | `github.com/most7143/orbis-tower-rpg` (공개) | main에 바로 커밋. `.mcp.json`·`.mswai/`·`.claude/` 제외 |

## Standing issues & handoff rules   (update in place — never re-append)
| Issue / rule | Workaround / rule | Count | First → last seen |
|---|---|---|---|
| 판 안 알림 `SetEnhanceMsg`가 예전 장비·스킬 탭 칸(판 안에서 늘 닫힘)으로만 가서 안 보임 | 상점 판(`ShopOn()`)이면 `SetEnhanceMsg`가 머리 위 글자(`ShowPlayerText`)로도 보낸다. 큰 순간은 `_BattleHUDLogic:ShowRuleBanner`. 판 안 알림은 스크린샷으로 확인 | 1 | 12-10 → 12-10 |
| 원본 소리 mp3 직접 올리기가 2단계(`fileUrl`)에서 "unexpected error" | ogg로 바꿔 올린다(`Docs/UI/UI-Kit-Guide.md` "UI 소리 기준" 끝). 2단계 `fileUrl`은 쿼리 없는 경로로 됨 | 1 | 12-10 → 12-10 |
| MSW 공용 소리 RUID(검색으로 찾은 것)는 재생해도 들리지 않음 | 전투·UI 소리를 전부 원본 mp3 → ogg 직접 올린 RUID로 교체(몬스터 피격·사망 784종+보스 23, 스킬·펫·`HeroCombat` 소리, 직업 무기 휘두르는 소리 `CharJobTable.AttackSoundRUID` → `TowerPlayer.SwingSoundOf`). 기록 `output/sound/combat/manifest.json`, 도구 `.builder-work/combat_sound/`, 규칙 `Docs/UI/UI-Kit-Guide.md` "UI 소리 기준" | 1 | 12-27 → 12-27 |
| `DebugSetBonus`는 다음 틱 타이머에서 값을 넣어, 같은 스크립트에서 곧바로 확인하면 반영 전 값이 보임 | 다음 스크립트(또는 0.1초 이상 뒤)에서 확인하거나 `_T.debugBonus`에 직접 넣기 | 1 | 12-10 → 12-10 |
| 테스트 플래그가 켜진 채 남음 | `TowerRunManager`의 테스트 플래그는 false 유지(M2 Phase 1-1에서 해제 확인). 새 테스트 플래그를 만들면 출시 전 끄기 | 1 | 10-14 → 10-20 |
| UITransform의 UIScale만으로는 화면에 반영 안 됨 | Scale에도 같은 값 지정 | 1 | 10-17 → 10-17 |
| 스크롤 목록 안 줄의 WorldPosition에 스크롤 이동량 미반영 | 정규화 스크롤 위치 × 스크롤 범위를 직접 더함 | 1 | 10-17 → 10-17 |
| ScreenToUIPosition이 비16:9에서 실제 UI 배율과 다름 | `BattleHUDLogic.ToUI` 보정 사용 | 1 | 10-17 → 10-17 |
| 회색 아트 위 색 틴트는 곱해져 탁해짐 | 강조는 라벨 색으로, 버튼 틴트는 흰색/회색만 | 1 | 10-20 → 10-20 |
| 자식 있는 UI 엔티티를 지웠다 같은 이름으로 다시 만들면 Maker에서 자식이 빠짐 | 새 이름으로 만들기 | 1 | 12월 |
| 처음 꺼진 창 안의 늘림 앵커 글자 레이어는 크기 0 → 한 글자씩 줄바꿈 | 버튼 글자 레이어는 고정 크기 | 2 | 12-04 → 12-05 |
| 빌더 기본 RUID(`2860136c…`)로 만든 반투명 검정 딤이 실행 화면에 안 보임(퀘스트·랭킹 창 딤도 같은 방식) | 딤은 `image_ruid: ""`(이미지 없음)로 빌드. 닉네임 창에서 확인(`output/preview/nickname/06_dim_after_rebuild.png`) | 1 | 12-15 → 12-15 |
| Maker 로컬 DataStorage는 없는·지운 키를 `1000002`가 아니라 코드 0 + 값 nil로 돌려줄 때가 있음. 없는 키에 `UpdateAndWait(키, "", 값)`은 1000002로 실패(원자적 새 예약 불가) | 불러오기는 두 경우 모두 "없음"으로 처리. 중복 예약은 쓰기 → 다시 읽기 | 1 | 12-15 → 12-15 |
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
- 주문서 보상 완전 중지: 판 중 `DropScrolls`, 보스 정산(`PlayerBoss` 보상 표 ScrollLow/Mid/High → 0), 보스 미리보기 "뽑기 경험치" 줄 제거. 지역 선택 보상 줄의 주문서 칸은 성장의 비약 아이콘·툴팁으로 바꿈, 메소 툴팁을 현재 쓰임새(레벨업·스킬 강화·큐브)로. 로비 층 문구 "15스테이지 · 3구간" → "30스테이지".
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
- 2026-12-13 성장 장비창 선택 하나: 장착 칸을 누르면 `_T.selId=0`(보유 선택 해제), 보유 장비를 고르면 장착 칸 `Selected` 빛 끔. `Preview`·`EqCard`는 고른 보유 장비 우선, 없으면 장착 장비(`SlotUILogic.Refresh`/`RefreshEquip`, 로그 `[VRF] slot select one`). 장신구 탭 보유 목록에서 어느 캐릭터든 장착 중인 장신구 제외(`CharacterUILogic.AccFiltered`), 이름 띠 `OwnerBg` 끔. 장비 장착·해제·자동 장착 이펙트(`fx_execute`·`fx_success`) 제거.
- 2026-12-09 빌드 개편: 직업별 빌드 5개(`Docs/Skills/Builds/`), 돌파 210개 재편(`SkillBreakTable.Build`), 새 표 `SkillBuildTable`, 상점 빌드 가중치(`PickBuildWeighted`)·카드 모서리 빌드 아이콘·색. 비숍 가호 대상(`AddActorBuff`)·기적·회복 배율(`HealMul`), 보우마스터 추가 소환물(`TickSummons` def 일반화)·환영 자원, 나이트로드 약점 노출 호출 복구·분신 돌파 패시브화, 바이퍼 넵투누스 기본 효과·덤 주사위. 원본 이펙트 20개 업로드(`Docs/Skills/Builds/FX-Upload-Queue.md`).
- 2026-12-09 1층 난이도: 몬스터 체력 ×4(80+40/Lv), 공격 2.5(2+0.5/Lv), 스테이지당 10마리(2무리×5), 드롭률 보정 — `Docs/Combat/Difficulty-Floor1.md`.
### 2026-12-10 죽은 영구 효과 정리 1차 ([Docs/Plans/20261210-Dead-Effects-Cleanup.md](../Docs/Plans/20261210-Dead-Effects-Cleanup.md))
상점 판에서 0이던 효과를 판 안 경제로 연결. `TowerRunManager`: 클리어 메소 + `Bonus("MesoPct")`×`ShopMesoPctRate`%, 리롤 무료 확률(`ShopDiscount`+펫, 상한 `ShopFreeRerollCap`), `ShopRollTier`의 `ShopEpic`, `ShopRollCard`의 `SkillKindUp`, 돌발 미션 `MysteryUp`, 돌파 상점 `ShopOpenBreak`(n장·`BreakMeso`)·`ShopFillBreakCards`·`ShopBreakReroll`(`Rerolls`)·`ShopPickBreak`(`BreakBoth`, `@Sync BreakBothSeq`), `ShopGoldResult`의 `GoldTripleUp`, `Bonus` 펫 `GoldStageUp`. `RunShopUILogic`: 돌파 상점 중 리롤 버튼(가격 0 초록은 다시 굴리기 가능할 때만, 비활성은 처음 색 + 글자 알파 0.35), 카드 효과 글자 `WrapTag`(한 줄에 안 들어가면 가운뎃점·띄어쓰기 자리에서 두 줄, 색 태그 빼고 셈). 표: Talent·TalentRoute·GraceOption·Relic·Pet·RunConfig, `AccountRules` 5줄, **2차: `SlotMilestoneTable` 17줄**(5·10·25단계 + 투구 30·망토 15를 부위 성격별 `Bonus` 키로 — 무기 `AtkPct`, 투구 `HpPct`·`ShopXpUp`·`ClearHeal`, 옷 `DefPct`·`PiggyGrowUp`·`InterestMax`, 장갑 `GoldLuck`·`GoldStageUp`·`ShopDiscount`, 망토 `MesoPct`·`StageMeso`. 경제 키는 1칸 장비 단계 기준 `_T.slotBonus`). `PlayerPet.LoadTables`는 `_T.cfg`를 먼저 채움. 저장 형식 그대로. 남은 것: 마법의 서·거래 정리(결정 필요).
### 2026-12-10 밤샘 — 판 안 경제(모으기·쓰기·대박) 1~3단계 + 죽은 효과 2차 + 단순함 다듬기
- 무엇이 바뀌었나(현재 규칙 요약은 `Docs/Run-Shop-Redesign.md` 2-1절, 이력은 `Docs/Plans/20261210-*.md` 6개):
  - 1단계: 이자 보이기(메소 칩 `+n`·점 10개·"다음 +1까지 n메소" 툴팁), 황금 진열(리롤 k번째 `min(2k,30)%`, 클리어 진열 1%, 금테 등급 +1·가격 1, 행운 막대, 금테 연출·`gold_star1~5`/`gold_jackpot`/`gold_buy` 소리).
  - 2단계: 돼지 저금통(클리어마다 3,4,5… 상한 40, 깰 때 ×2 12%·×4 3%), 탐욕 카드(보유 10당 등급×1%, 최대 50%, 2026-12-28 삭제), 황금 결과 3갈래(기본·삼연 15%·메소 비 8%), 각인 '대박' `GoldLuck`.
  - 3단계: 각인 재물 길 9칸을 판 안 경제 키로 교체, 도박꾼 두 갈래(안전 70% 두 배 / 대박 30% 다섯 배, 상한 25, `Win/Bet2`), 레벨업 기다림 할인(−1씩 최소 2), 황금 소모품 같은 등급 보장, 툴팁 다시 띄우기. **도박꾼은 2026-12-28 슬롯머신으로 개편**(두 갈래·`Win/Bet2` 폐지 → `ui/MysteryUI/Slot`, [동전 넣기]·[닫기], 서버 확률표 `GambleSlotChances`·`GambleSlotMuls`, `MysteryUILogic` `Slot*` 함수, 그림 `output/ui/gamble_slot/`).
  - 죽은 효과 정리 1·2차: `MesoPct`·`ShopDiscount`(무료 리롤)·`ShopEpic`·`SkillKindUp`·`MysteryUp`·돌파 상점(선택지 +1·다시 굴리기·장학금·깨달음·삼연 감각) 연결, 각인 돌파·탐험 루트·계정 5줄·은총·유물·펫 표 교체, 슬롯 단계 보상 17줄(부위 성격별), 카드 글자 두 줄 나눔 `WrapTag`.
  - 단순함 다듬기: 판 안 알림을 머리 위 글자로, 큰 순간 배너("황금 진열"·"황금 삼연"·"메소 비 +20"·"저금통 ×4 +n"·"돌파 2개"·"대박 +n", 설명 없으면 낮은 배너), 무료 리롤 = 가격 칸 0.5초 초록 0, 돌파 상점 리롤 가격 `×남은 횟수`, 행운 막대를 리롤 버튼 위에 붙임, 자연 레벨업 때도 기다림 할인 초기화(통합 테스트 이상 B), 오토 황금 연출 1.5초 대기(이상 A), 붉은 길 포탈 검은 조각 수정본 14프레임 업로드(`TowerPortal.TrialFrameRUIDs`, 보스 포탈은 원본 유지).
  - 통합 테스트(디버그 값 없이 실제 판 22스테이지): 오류·LEA 0, 프레임 약 50. 남은 관찰: 오토는 메소를 거의 다 써서 이자·몰아 리롤이 잘 안 일어남(이상 C), 오토 돌파 상점은 화면에 안 보임(이상 D, 의도로 둠).
- 주의점:
  - **판 안 알림 경로**: `SetEnhanceMsg`는 상점 판이면 머리 위 글자(한 번에 하나, 같은 프레임이면 마지막 것만). 예전 장비·스킬 탭 칸으로만 보내면 안 보인다. 배너는 하나라 정예·층의 기운 배너와 겹치면 나중 것이 이김. 순번과 내용은 `BreakBothFx`처럼 **한 값으로 묶어** 동기화(따로 보내면 도착 순서가 어긋남. `GambleSeq`/`GambleGain`은 아직 따로).
  - **ogg 소리 업로드**: mp3는 업로드 2단계 실패 → `ffmpeg -c:a vorbis -strict -2 -ac 2`로 ogg. 원본 `EnchantStar1`·`EnchantStar2`는 같은 파일이라 같은 RUID.
  - **`patch_gold.cjs` 멱등**: `.builder-work/run_shop/gold_shop/patch_gold.cjs`는 지금 `ui/RunShopUI`와 엔티티별로 비교해 차이가 없으면 쓰지 않는다(`IDEMPOTENT 변경 없음`). 뒤 단계 패치(`simplicity/luck_bar_f4.cjs` 등)를 덮어쓰지 않게 하려는 것이니, 값을 바꿀 때는 두 스크립트를 같이 고친다. 도박꾼 창은 `.builder-work/mystery/gamble2.cjs --write`(멱등, 흰 안쪽 기준 안전 검사).
  - **오토 구매 지연 토큰**: 황금이 터지면 오토 구매를 `GoldAutoBuyDelay` 1.5초 뒤로 미루고, `_T.autoBuyToken`을 미룰 때와 매 `ShopStageClear`마다 올린다. 타이머 때 토큰이 다르면 `skip reason=token`, 판 상태가 바뀌었거나 오토가 꺼졌으면 `skip reason=state`. 오토 관련 코드를 고칠 때 이 토큰을 우회하는 새 구매 경로를 만들지 않는다.
  - 오늘 표 교체는 모두 Id·최대 레벨을 유지해 저장 형식 변화 없음(효과만 표에서 다시 계산).

### 2026-12-15 닉네임 시스템 ([Docs/Plans/20261215-Nickname.md](../Docs/Plans/20261215-Nickname.md))
  - 첫 입장 이프 대화창 → 이름 입력(2~8자, 한글·영문·숫자, 숫자만·금칙어 금지, 대소문자 무시 중복 금지) → 저장 → 로비. 재접속 시 안 뜸. 계정 창·로비 칩 이름 = 닉네임.
  - 랭킹 등 다른 시스템은 `player:GetComponent("script.PlayerNickname").Nick` 또는 서버 `_NicknameLogic:GetNameAndWait(ProfileCode)`/`GetNamesAndWait(목록)`만 쓴다.
  - 실행 중 `[LWA-3048] DuplicateComponent`('PlayerQuest'가 있는데 'PlayerNickname' 추가) 경고가 play마다 1번 나오지만 두 컴포넌트 모두 정상 동작(원인 미확인).

### 2026-12-22 판 밖 성장 체감 개편 ([Docs/Plans/20261222-Growth-Feel.md](../Docs/Plans/20261222-Growth-Feel.md), 1~8단계 완료)
  - 새 파일: `Account/PowerCalc.mlua`(@Logic, 축 공용 식·`Calc`), `UI/PowerUILogic.mlua`(전투력 판), 화면 `ui/PowerUI.ui`.
  - 새 데이터 키: `RunConfig` `OutAxisRate` 0.42 · `OutAxisRateList` `Level=1` · `OutAxisOn` 1 · `PowerAtkW` 10 · `PowerHpW` 1 · `PowerDefW` 5 · `PowerRecalcSec` 0.5, `CharConfig` `LvAtkRateAfter` 0.32, `CharTierTable` 새 열 `AtkPct` 10/44/57/82/101(맨 끝), `PlayerSkillDeck.LvDmgList` = `1,1.08,1.3,1.38,1.62,1.7,1.9`.
  - 바뀐 함수: `TowerRunManager.ActorAtk`(판 밖 7축 곱), `StartRun`(판 시작 특성 공격력 스냅숏 `_T.talentOutAtk`), `PlayerRoster.CharStat`·`AddExp`, `PlayerSkillDeck.LvMulOf`, `MainPanelLogic.PopupStayGroups`(+`PowerUI`), `PlayerTalent`·`PlayerGear`(전투력 재계산 중 `[VRF]` 로그 끔 `_PowerCalc._T.quiet`).
  - 화면: 성장 상위 탭 폭 320 → 272, 레벨업 창 전직 띠 `TierRow`, 캐릭터 정보 `NextTier`·스킬 `MulFloat`.
  - 같은 날 D 예전 층 소탕(7절)과 E 허수아비(9절)는 사용자 결정으로 삭제했다(코드·데이터·화면·문서 모두 제거, 기록은 Plans 문서 맨 아래 "소탕 삭제"·"허수아비 삭제·전투력 UI C안 교체" 절). 전투력 판은 같은 때 원본 강화창 초록 빛 판(C안)으로 바꿨다.
  - 주의점: 첫 불러오기 때 전투력이 2~3번 연달아 바뀌므로(구성 요소가 차례로 불러와짐) 처음 값은 연출 없이 첫 값으로 본다. `maker_execute_script`에서 `PowerCalc.Calc`를 부르는 큰 함수를 바로 부르면 실행이 끊길 수 있어 `_TimerService:SetTimerOnce`로 감싼다. 판 시작(1스테이지) 큰 계정은 옛 식보다 약 0.85배, 15스테이지 1.0, 30스테이지 1.04~1.07(손잡이 `OutAxisRate`·`OutAxisRateList`).

### 2026-12-17 특성 6길로 줄이기 ([Docs/Plans/20261216-Talent-V4-Branch.md](../Docs/Plans/20261216-Talent-V4-Branch.md) 끝 변경 기록, 현재 기준 [Docs/Engrave/Engrave-Redesign-Spec.md](../Docs/Engrave/Engrave-Redesign-Spec.md))
  - 구조: 탭 3 × 길 2(공격 상태이상·전투 / 방어 생존·회복 / 특수 재물·운명) × 4단 × 2칸 = 48칸. 전투 `Combat` = 옛 타격+사냥감(휩쓸기 / 일점 집중). 동료·탐험 길 삭제.
  - 저장 키 `OrbisTalentV4`(모두 0점부터). 표 생성 `.builder-work/talent_v5/gen_tables.cjs --write`, 화면 `.builder-work/talent_v5/build.cjs --write`(Route1·2 너비 440, Route3 끔), `EngraveUILogic.RouteCount = 2`.
  - 회오리 일격 `BasicAoe`가 3레벨 칸이 되어 기본 공격 총 대상 = 1 + 레벨(`BasicAoeCount`).

### 2026-12-16 특성 4차 개편 — 9길 × 두 갈래 (6길로 대체됨, 아래는 기록용) ([Docs/Plans/20261216-Talent-V4-Branch.md](../Docs/Plans/20261216-Talent-V4-Branch.md), Maker 확인 완료)
  - 구조: 탭 3 × 길 3(공격 상태이상·타격·사냥감 / 방어 생존·회복·동료 / 특수 재물·운명·탐험) × 4단 × 2칸 = 72칸. 길 안 왼쪽 열 = 갈래 A, 오른쪽 열 = 갈래 B(상반, 예 상태이상 = 지속 피해 / 디버프). 짝 규칙·단 해금 0·3·6·9·길 보너스 4·7·10 그대로, 맞수 규칙 삭제.
  - `PlayerTalent`: 저장 키 `OrbisTalentV3`(머리 `v=3`, V2는 읽지도 지우지도 않음 → 모두 0점부터), 4단 핵심은 같은 열 1~3단 중 `BranchNeed` 2칸 이상(`err_branch`, 불러오기 때 `refund locked node`로 환급), `BranchCount`.
  - 표: `TalentTable` 72칸(Id `길_단_칸`)·`TalentRouteTable` 9길(`Rival` 열 삭제, `BranchA,BranchB,DescA,DescB` 추가), 생성 `.builder-work/talent_v4/gen_tables.cjs --write`(아이콘 RUID 직접 기입).
  - 새 효과 3개: `StatusLv`(`StatusLogic.FinalLv` 모든 상태이상 레벨 +), `DotSpread`(역병 전이: 쓰러질 때 화상·출혈·독을 가장 가까운 적에게, `[VRF] status dot spread`), `KillSplash`(연쇄 처치: `TowerRunManager.KillSplashFrom`, 처치 때 가장 가까운 적에게 공격력 % 범위 피해, 연쇄 없음, `[VRF] talent kill splash`).
  - 화면: `EngraveUI` 길 3열(너비 360), 길마다 갈래 이름 `BranchA/B`(조건 채우면 초록, 아니면 회색) + 툴팁 `BranchAHit/BHit`. `Route4`·맞수 사슬 `Left/Rival1·2`는 지우지 않고 꺼 둠. 빌드 `.builder-work/talent_v4/build.cjs --write`. 확인 스크린샷 `output/verification/talent_v4/`.

### 2026-12-16 특성 3차 개편 ([Docs/Plans/20261216-Status-Talent-V3.md](../Docs/Plans/20261216-Status-Talent-V3.md) B절 — 4차로 대체됨, 아래는 기록용)
  - `PlayerTalent`: 저장 키 `OrbisTalentV2`(V1 그대로 → 모두 0점부터), 총점 = floor(계정 레벨 ÷ `LvPerPoint` 2), 4단(`TierNeed` 0·3·6·9, 길 보너스 4·7·10), 모든 단 짝 규칙, 맞수 규칙 `RivalTier` 3(`TalentRouteTable.Rival`, `err_rival`, `FixLocked` 환급), `TalentRunData().status`·`[VRF] talent status`, `DebugPoints`.
  - 표: `TalentTable` 96칸(Id `길_단_칸`)·`TalentRouteTable` 12길(+`Rival` 열), 생성 `.builder-work/talent_v3/gen_tables.cjs`. 새 효과 키 18개는 아직 0 효과(상태이상 엔진·`TowerRunManager` 몫).
  - 화면: `EngraveUI` 길 4열×4단(`Route4` 새로, `Node_5_1`·`Link4` 꺼 둠), 맞수 사슬 `Left/Rival1·2`, 점수 툴팁 `Right/PointsBox/Hit` — 빌드 `.builder-work/talent_v3/build.cjs`. 계정 레벨업 띠 특성 +N(`LevelUpUILogic.LayoutTalent`, `ui/LevelUpUI` `Rewards/TalentIcon·TalentText`, 빌드 `.builder-work/talent_v3/levelup.cjs`).

### 2026-12-15 특성 빌드 개편 1차 ([Docs/Plans/20261215-Talent-Build.md](../Docs/Plans/20261215-Talent-Build.md))
  - 광기(파괴)·재물·운명(돌파) 루트 13칸을 '판의 규칙을 바꾸는 칸'으로 교체(옛 Id는 영구 결번, 저장 포인트 자동 환급). 처리는 `TowerRunManager`의 `Talent*` 함수 묶음, 수치는 `RunConfig`.
  - 3차(2026-12-15): 넓은 축복(축복 카드 4장 확률)·한 장 바꾸기(카드별 리롤 버튼), 욕심쟁이 두 번째는 열린 상자, 오토가 보물 포탈을 먼저 고름, 포탈 4개면 작게 배치.
  - 축복 3택 다시 뽑기(`Rerolls` 공유)·축복의 손(2장)·덤(무료 리롤)·개업 할인·복리·금빛 축복·아슬아슬(확정 황금)·붉은 길 개척·붉은 전리품·피의 대가·축복 한 번 더·축복 강화.
  - 다듬기(2026-12-15, [Docs/Plans/20261215-Polish.md](../Docs/Plans/20261215-Polish.md)): 축복 카드에 축복 강화 적용 수치 초록(`TarotLogic.BlessPowerDesc`, `@Sync BlessPowerNow`), 판 시작 핵심 특성 배너(`@Sync TalentCoreBanner` → `BattleHUDLogic.UpdateRunBanners`), 칸 교체 `Explore32R` 장비 감정·`Haste31R` 쿨타임 감각·`Tough42R` 가시·`Recover41R` 치명 회복(옛 Id 결번), 특성 창 루트 이름 툴팁(`NameHit`)·규칙 칸 금색 테두리(`RuleRing`, 표 `Rule` 열, 빌드 `.builder-work/talent_polish/build.cjs`)·설명 설정값 자리표 `{c:키=기본값}`, 층 장비 S01·A05·A07 수치 보정과 L07 진열 제외(`FloorGearLegendDup`).
  - **축복 20종·시점 개편(2026-12-25, [Docs/Plans/20261225-Bless-20.md](../Docs/Plans/20261225-Bless-20.md))**: `Data/BlessTable.csv` 12 → 20종(이름 단순화 + 선제공격·연승·올인·약점·부활·뒷심·선불·동전 던지기). 받는 시점 = 5·15·25 정예 클리어 직후(`BlessAfterStages`, `TowerRunManager.MaybeOfferBlessAfter` → `PickBless` → `ContinueAfterReward`), 옛 1·11 시작 전 축복 없음, 특성 "한 번 더 축복"은 20 클리어 뒤. 새 효과 처리 `BlessStageStart`·`BlessTick`·`BlessOnKill`·`BlessDynAtk`(→ `ActorAtk`)·`BlessLastOne`/`BlessLastCheck`/`BlessLastGuard`·`BlessReviveTry`·`BlessNoInterestNow`, 강화 제외 키 `BlessNoPowerKeys`. 디버그 `DebugGiveBless(id)`·`DebugOfferBless()`. 새 아이콘 8종 `output/ui/bless20/manifest.json`.
  - 축복 선택 화면 새 모양(2026-12-25): 원본 잠재능력 선택 상자 카드, 누르면 바로 선택. `Tarot/TarotLogic`(`FillBlessCard`·`HiNums`·`StartBlessPick`/`UpdateBlessPick`·`SyncBlessDim`·`CardPath`) + `ui/TarotUI` `Choice/BlessPick`(제목 `Head`, 카드 `BCard1~4`)·`Choice/BlessDim`. 스킬·돌파·보물 상자는 옛 카드 `Choice/Pick/Card1~4` 그대로. 빌드 `.builder-work/bless_pick/`(`make.py` → `upload_sprites` → `build.cjs --write`), 그림 `output/ui/bless_pick/manifest.json`, 규칙 `Docs/UI-Design-System.md` "판 안 선택 카드". 카드 바탕 종류 색(`BlessCards`)·별 간격(`BlessStarGap`)·원본 등급 상승 연출(고름 + 별 3개 등장, `PlayBlessFx`/`UpdateBlessFx`/`StopBlessFx`, 겹 `BlessPick/FxBack1~4`·`BCard/FxFront`, 그림 `make_bg_fx.py`)

### 2026-12-25 전투 템포 개편 ([Docs/Plans/20261225-Combat-Tempo.md](../Docs/Plans/20261225-Combat-Tempo.md), Maker 확인 전)
  - 기본 공격 주기 1.2 → 1.0초(`RunConfig.BasicAttackTime`), 상점 휴식 6 → 3초(`ShopRestSec`), 다음 몬스터 대기 0.3 → 0.1초(`NextSpawnDelay`), 몬스터 걷는 속도 2.25 → 3.5.
  - 몬스터는 모두 맨 앞 칸에 흩어져 선다(`TowerRunManager.MonStandCell`, 예외 = 보스 소환물·날아오른 보스 `_T.standOf`). 사거리(`MonRange`)는 `PickTarget` 대상 범위에만 쓴다. 웨이브 4·5번째 원거리 취급(`IsRangedSlot`·`RangedRatio`) 삭제.
  - 초반 층 몬스터 체력 배율 `RunConfig.EarlyFloorHpMul` `0.5|0.75`(`EarlyHpMul()`, 체력만, 심연·보스전 제외). 캐릭터 체력 ×0.7(`CharJobTable` BaseHp·HpPerLv).
  - 직업별 기본 공격 동작 `TowerPlayer.BasicActionByJob`(보우마스터 활 쏘기, 나이트로드 표창 던지기 `swingO1`). 옛 `ShootJobs`·`ShootFrames`·`ShootTime` 삭제.

### 2026-12-26 갈림길 포탈 폐지 · 돌파 상점 = 하단 띠 "LIMIT BREAK" ([Docs/Plans/20261225-Book-Shop.md](../Docs/Plans/20261225-Book-Shop.md), Maker 확인 전)
- **포탈 선택 삭제**(사용자 확정 A안): 정예 뒤 마법의 서·거래·물음표 포탈, 7·13 뒤 붉은 길 포탈, `ROUTE` 상태, 포탈 누르기 안내를 없앴다. 정예 뒤 일정 = 5·15·25 축복 / 10·20·25 돌파 상점(`BookAfterStages`), 20 은 특성 '축복 한 번 더' 당첨 시 축복 먼저.
- **돌파 상점**: 정예를 깬 그 자리에서 하단 상점 띠가 아래로 내려갔다가 금색 상점(윗변 금색 선·흐르는 빛·LIMIT BREAK 이름표·금테 카드)으로 올라온다. 카드 자리의 캐릭터 카드 3장 중 하나를 고르면 그 캐릭터로 고정(2026-12-28, 옛 초상 버튼 전환·구성원별 진열 기억 폐지 — 화면 `RunShopUILogic.DrawPick`·`BookPickChar`·`UpdateBookPicked`, 서버 `RequestBookPick`·`DoBookPick`, 칩 `Root/BookPicked`), 돌파석으로 구매, 리롤 = 돌파석 1개로 고른 캐릭터의 진열, [출발](초록)로 닫고 상점 정비 → 다음 스테이지. 큰 캐릭터 카드 화면(MagicBookUI)·[뒤로]·직업 색 띠는 쓰지 않는다.
- **돌발 사건**: 일반 스테이지를 깨면 `StageEventChance` 10% 로 그 자리에서 물음표 창(8종)·여신의 제안(한 층 1번)·붉은 길(다음 스테이지 강화·보상 2배) 중 하나. 한 판 최대 2번·간격 3스테이지·3스테이지부터(`StageEventMax/Gap/MinStage/Pool`). 모의 한 판 평균 1.49번.
- 재화 이름 스킬석 → **돌파석**(내부 키 `SkillStone` 그대로). 값 = min(`BookCostMax` 12, `BookCostBase` 4 + `BookCostStep` 2 × 이번 판 구매 수), 다시 뽑기 `BookRerollCost` 1.
- `TowerRunManager`: 새 `PlanAfterStage`·`BookAfterHere`·`AfterRewards`·`RollStageEvent`·`OpenStageEvent`·`AfterEvent`·`GoNextStage`·`LoadNextStage`·`RequestBookPick`/`DoBookPick`(2026-12-28, 옛 `BookShopShow`·`BookShelfSave`·`RequestBookWho`/`DoBookWho` 대체), `@Sync BookWho`, `DebugOpenBook`·`DebugStageEvent`. 삭제 `OfferRoute`·`PlaceRoutePortals`·`RequestPortal`·`DoPortal`·`AutoRoute`·`SpawnShopNpcs`·`RequestBookJob`·`RequestBookBack`·`TalentRouteKinds`·`TalentEnterChestRoom`·`TalentTrialExtra`·`LoadChosenStage` 와 포탈 속성. 죽은 효과 키 `TreasurePortal`·`TrialMore`, RunConfig `TrialMoreStages` 삭제.
- `RunShopUILogic.UpdateBook`·`DrawPick`·`BookPickChar`·`UpdateBookPicked`·`BookApplyLook`·`BookRootPose` + `ui/RunShopUI` `Root/BookFx`·`Root/BookNav/Leave`·`Root/BookPicked`·`Root/BookTag`(`Root/BookWho/P1~P3` 은 꺼 둔 채 남김). 장비 카드 구매 = 다른 카드와 같은 빛 구슬이 장비 칸으로(`CardFlyLogic.FlyToUI`, `ui/FlyFxUI/Orb4~6`, 2026-12-28). `MagicBookUILogic` 은 화면을 켜지 않는다. `TowerPortal` 은 펫 그림 전용(누르기 무반응).

### 2026-12-27 상점 카드 능력치 기호 · 메소 판에 돌파석 (Maker 확인 전)
  - 같은 날 추가(Maker 확인 전): 메소 판의 이자 구슬 10개를 화면에서 뺌(`Mp/Pips` 꺼 둠, 판 372 → 298, 위 줄 이동 150 → 76, `RunShopUILogic` 구슬 코드 삭제). 판 안 장비 빈 칸을 글자 없는 64×64 판 + 글자만 그림(`Empty/Txt`)으로 분리, 탑 장비 화면 부위 표기도 같은 방식(`.builder-work/gear_slot_label/`, 기록 `Docs/Plans/20261226-Run-Gear-V2.md` 3.7절).
  - 하단 상점 카드 오른쪽 위 = 어두운 사각 판 + 능력치 기호(2012 원본 버프 아이템 8종, 표 `RunShopUILogic.StatBadgeMap`), 스킬·돌파는 그 아이콘, 물약·저금통은 판 없음. 띠 위 줄을 60 으로 올리고 메소 판(`RunShopUI/Root/Left/Mp`) 안에 메소·이자 | 돌파석을 함께, 띠 위에 떠 있던 `BattleHUD/Wallet`은 상점 판에서 끔. 기준 `Docs/Run-Shop-Redesign.md`, 빌드 `.builder-work/shop_badge/`, 그림 `output/ui/shop_stat_icons/manifest.json`.
  - 같은 날 추가: 오른쪽 위 판을 40×40(안 그림 34)으로 줄임. 카드 큰 그림 7번째 장(아이콘으로만 나오던 스킬 4종·전용 패시브 5종·옛 아이콘 칸 3종, `.builder-work/shop_art_fill/make.py`, `output/ui/shop_card_art_fill/manifest.json`), 디버그 `TowerRunManager.ShopDebugSkill(칸, id)`.

### 2026-12-27 보물 상자·돌파 선택 화면 = 새 카드 + 위쪽 제목 (Maker 확인 전)
  - 보물 상자(TREASURE)·카드 돌파 선택(BREAK)을 옛 ChipmunkSweepers 카드에서 축복과 같은 원본 잠재능력 선택 상자 카드(`ui/TarotUI` `Choice/BlessPick`, 화면 파일 변경 없음)로 옮기고 위쪽 제목(`TarotLogic.NewHeads`)을 넣음. 보물 상자는 못 고른 카드가 위로 사라지고 고른 카드에 보상 아이콘·이름·수치(`TowerRunManager.TreasureAmount`, 지급도 같은 값), 디버그 `DebugOfferTreasure("meso,gear,heal")`. 패치 기록 `.builder-work/treasure_card/`, 전수 조사 `scan_old.cjs`. 기준 `Docs/UI-Design-System.md` 판 안 선택 카드 항목 · `Docs/Run-Variety-Plan.md` A8.
  - 스킬 3장 돌파 선택을 큰 붉은 카드로(2026-12-28 사용자 확정): 하단 띠 대신 카드 팝업(BREAK)에서 고른다. 서버 `TowerRunManager` `BreakPickBig`·`BreakPickBigBase`(RunConfig)·`BigBreakQueue`(전투 중이면 예약, 정비 중이면 바로)·`BigBreakOpenNext`(`AfterRewards` 에서 정비 전)·`BigBreakFill`·`BigBreakReroll`·`BigBreakPick`(옛 `ShopPickBreak` 와 같은 결과)·`DebugBreakPick`, `@Sync BreakBigOpen`·`BreakBigRerollable`. 화면 `Tarot/TarotLogic` `FillBreakCard`(붉은 카드)·`SetBreakParts`·`SetBreakChip`·`BreakFxClipOf`·`BuildBreakFxClip`·`UpdateBreakFx`(스킬 이펙트 2초마다 한 번, 창 한가운데 — 같은 스킬 이펙트가 세 카드에 겹쳐 보여 `BreakCardFx` false 로 꺼 둠). 시안 3(같은 날 확정): 제목에 스킬 아이콘 + "〈스킬〉 돌파"(`SetBreakHead`), 카드는 빌드 아이콘 칸·빌드 이름 알약(타입)·보유 점(`SetBreakBuild`, `SkillBuildTable`), 검사 `.builder-work/break_pick/check_build.py`. 그림 10장 `output/ui/break_pick/`, 부품 `.builder-work/break_pick/build.cjs`(`ui/TarotUI` `BCard1~4/Bk*`). 옛 띠 방식은 `BreakPickBig` 0·마지막 스테이지·보스·심연 판에서 그대로 쓴다. Maker 실행 확인은 메인 세션 몫(구현 시점에는 사용자가 플레이 중이라 실행하지 못함)

### 2026-12-27 돼지 저금통 삭제 (Maker 확인 전)
  - 상점 카드 종류 `piggy`·`ShopPiggy*` 함수·동기화 값·`RunConfig` `Piggy*` 11줄·화면 처리(`RunShopUILogic.OnPiggyBreak` 등)를 지움. `ShopKindWeights` = 스킬 50·능력치 35·소모품 15·판 안 장비 12(탐욕 4는 2026-12-28 삭제). 저금통에 걸려 있던 효과는 특성 재물 길 2단 = 개업 할인(`OpenSale` 1×3), 3단 = 보물 지도(`TreasureExtra` 34×3), 옷 10단계 = 보물 상자 메소 +20%(`MysteryGain`)로 바꿈. 기준 `Docs/Run-Shop-Redesign.md` 2-1절.

### 2026-12-16 통합 테스트 수정 ([Docs/Plans/20261216-Integrated-Test.md](../Docs/Plans/20261216-Integrated-Test.md) "수정 결과" 절)
  - 판 배너 대기열(`BattleHUDLogic.EnqueueBanner`/`DrainBanners`, 최소 1.6초, 레전더리 펫 맨 앞, 판 재시작·결과에서 비움), 배너 바탕 차콜·흰 글자·윗줄 색, 위치를 피해 숫자 위로. 미션 알림 칸을 스테이지 띠 오른쪽으로.
  - 상태이상 아이콘 0.22→0.34(보스 ×1.4, 숫자 비례), 히어로 한 방 처치 때 상태이상 다음 몬스터로 넘김, N11 맹독이 기본 공격·스킬 첫 타에 실제로 걸리게.
  - 스테이지 입장 거리 `EntryDist` 3.0→0.6(캐릭터가 왼쪽 파티 칸 밑으로 숨지 않게), `DebugMonHpMul` 디버그 추가.
  - 특성 창: 탭 이름 "특성", 점수 용어 "특성 점수", 맞수 조사 받침 처리, 사슬 아이콘 불투명 자물쇠·크게, 해금 조건 줄 회색 칸 안, 사슬 툴팁 아래로.

### 2026-12-27 새 유저 시작 구간: 이름 확정 성공음 삭제 + 상점 튜토리얼
  - 이름 창 확정 성공음(`success`) 삭제(`Account/NicknameUILogic.HandleReply`). 새 유저 첫 판 몬스터 등장 전 하단 상점 설명 3걸음(카드 → 메소 판 → 레벨업·리롤, 화면 아무 곳이나 눌러 진행): 서버 `TowerRunManager.ShopTut*`(`AfterPartyWalk`에서 대기, 60초 제한) · 화면 `Quest/EquipTutorialLogic`(걸음 21~23, `Root/TapAll` 빌드 `.builder-work/shop_tutorial/build.cjs`) · 저장 `PlayerQuest.TutShop` · 기준 [Docs/Quest-System-Design.md](../Docs/Quest-System-Design.md) "상점 튜토리얼". Maker 실행 확인은 아직 안 함.

### 2026-12-28 판 결과 화면 3차: 게이지 3줄·올린 스킬·찍은 능력치·판 안 장비 (Maker 확인 전)
  - 결과 창 1080×1000, 별 48. 캐릭터 줄 3개(`PRow1~3`)를 세로로 쌓아 준 피해·회복량·받은 피해를 색 게이지(길이 = 파티 안 비중, 폭으로 조절)로 보이고 색 설명은 위에 한 번(`Legend`). 줄 왼쪽에 이번 판에 올린 스킬(레벨)과 상점에서 찍은 능력치(횟수·오른 수치), 아래에 판 안 장비 줄(`GearRow`: 칸 3 + 장비로 오른 능력치), 보상은 회색 판 가운데 정렬 + 계정 레벨 글자(경험치 게이지 없음). 누적 별 보상 줄은 결과 창에서 뺌(로비 별 보상 창에만). 지역 선택·다시 도전은 같은 폭(공용 long 426), 다시 도전 글자는 가운데·비용은 글자 오른쪽. 서버 새 Sync `TowerRunManager.ResultExtras`(`ResultExtrasPublish`, 로그 `[VRF] result extras`), 층을 깬 판은 장비 칸을 비우기 직전 값을 남겨 보낸다. 2차의 가로 카드 `PCard1~3`·`AccountExp`·누적 별 줄 엔티티는 꺼 둠. 설계·구현 기록 [Docs/Plans/20261228-Result-Party-Stats.md](../Docs/Plans/20261228-Result-Party-Stats.md) §6·§7, 배치 기준 `Docs/UI-Design-System.md` §9. 아래 2차 항목의 배치는 이 항목으로 대체됨.

### 2026-12-28 판 결과 화면 2차: 폭 900·작은 별·캐릭터 카드 (Maker 확인 전)
  - 결과 창을 900×810으로 줄이고 별을 72로(간격 180), 캐릭터 카드 3장(`PCard1~3`: 초상·직업 이름·피해 비중 %·준 피해·회복량·받은 피해)을 추가. 보상 칸 78, 줄이 빠지는 변형(보스전·심연)은 창 높이를 줄인다(`ResultPopupLogic.Relayout`). 서버가 판 동안 캐릭터별로 집계해 결과 진입 때 `TowerRunManager.ResultPartyStats`로 보내고 `[VRF] party stats` 로그를 남긴다. 설계·구현 기록 [Docs/Plans/20261228-Result-Party-Stats.md](../Docs/Plans/20261228-Result-Party-Stats.md), 배치 기준 `Docs/UI-Design-System.md` §9. 아래 12-27 항목의 1170×804 배치는 이 항목으로 대체됨.

### 2026-12-27 판 결과 화면(클리어·도전 실패) 개편 (Maker 확인 전)
  - 사용자 확정 시안대로 결과 화면(ResultPopup `Root/Result2`)을 가운데 1170×804 창(돌발 사건 창과 같은 차콜 제목 띠 + 밝은 본문)으로 줄이고, 별 3개 + 짧은 값(클리어·걸린 시간·체력) / 보상 칸 + 칸 아래 숫자 / 계정 경험치(Lv·+획득량·막대·현재/필요) / 누적 별 한 줄 + 상자 칸 / 회색 "지역 선택"·초록 "다시 도전"으로 다시 배치. 조건 3줄·알약 2개·띠 제목 2개·보상 이름 글자·"잠김" 글자는 없애고 설명은 누르면 툴팁. 열림·닫힘은 공용 `PopupOpen`/`PopupClose`. 로직 `Tower/ResultPopupLogic`(빠져 있던 `ShowEntryNotice` 추가), 빌드 `.builder-work/result_popup/build.cjs --write`, 기준 문서 `Docs/UI-Design-System.md` §9.

### 2026-12-27 별 = 구간 도달 (Maker 확인 전)
  - 별을 10·20·30 스테이지 클리어(★1·★2·★3)로 바꿈: 깬 순간 서버가 기록·저장(`TowerRunManager.StarCheckpoint` → `PlayerEngrave.RecordStarLevel`, 저장 값 1·3·7, `OrbisStar` 형식 v2 — 옛 기록은 클리어 비트가 있으면 ★3·없으면 0 으로 한 번 변환), 별 첫 달성 보상(다이아만: 20|50|200 + 층 × 2|4|40, `PlayerRoster.AddStarDiamonds`. 층 첫 클리어 다이아·블랙 큐브·펫 뽑기권은 폐지 — ★3 다이아가 대신함), 구간 계단 난이도(`StarSegHpMul` 1|1.25|1.6 · `StarSegAtkMul` 1|1.3|1.7), 10·20 달성 배너, 결과 화면 값 "10·20·30"·제목 "<지역> ★N", 지역 선택 별 툴팁, 누적 별 상자 = 다이아 600 + 상자별 추가 보상 1종(`RunConfig StarChestExtra`: 열쇠 3·열쇠 5·펫 뽑기권 10·깃털 70·블랙 6·플래티넘 2, 7번째부터 3~6 반복, 안 열린 콘텐츠면 열쇠 3. `PlayerEngrave.StarChestReward`·`ClaimStarUpTo` 가 바로 지급, 옛 소급 지급 `GrantSectionDiamonds`·`CheckCubeRewards` 삭제, 보상 창 2칸 `.builder-work/star_chest_two/build.cjs`). 옛 조건(`StarTimeLimit`·`StarHpRatio`) 삭제, 심연 판 "별 3개 추가 장신구"(`AbyssConfig DropStar3`)는 0. 디버그 `TowerRunManager.DebugClearStage(n)`·`PlayerEngrave.DebugStarSet(층, 별)`·`DebugStarChest(별 수, 받은 상자 수)`·`DebugStarOldSave(json)`. 기록 `Docs/Plans/20261227-Star-Checkpoints.md`.

### 2026-12-28 정예 뒤 = 축복만 · 돌파 상점과 돌파석 끔 (Maker 확인 전)
  - 사용자 확정: 정예 뒤 돌파 상점을 없애고 돌파석(판 안 재화)을 판 안에서 제거, 정예 처치 = 축복 3택. 코드·화면은 지우지 않고 설정으로 껐다.
  - `Data/RunConfig.csv`: `BlessAfterStages` `5|10|15|20|25`(한 판 5번), 새 키 `BookEnabled` 0(정예 뒤 돌파 상점 안 열림 — `TowerRunManager.BookAfterHere`) · `StoneEnabled` 0(돌파석 지급 안 함 — 판 시작·`DropSkillStone`·스테이지 클리어 +1).
  - 특성 '한 번 더 축복'(`BlessExtraStage`): 20 정예의 축복을 고른 직후 확률로 3택 한 번 더(`PickBless`). `TalentTable` `Fate_3_1` 설명 수정.
  - 화면: `ui/RunShopUI` 메소 판 = 메소(왼쪽)·예상 수입(오른쪽 끝)만, 돌파석 칸은 꺼 둠(`.builder-work/shop_layout/build.cjs` `STONE`). 전투 HUD `Wallet/Stone` 은 `StoneEnabled` 0 이면 숨김.
  - 스킬 카드 3장 돌파 선택(상점 띠, 무료)은 그대로. 되살리는 방법 = `Docs/Stage-Route-Portal-Design.md` 2절.

### 2026-12-28 은메소·특수 카드·판 안 미션 ([Docs/Run-Shop-Redesign.md](../Docs/Run-Shop-Redesign.md) 2-1절, Maker 확인 전)
- **재화 이름 분리**: 판 안 = 은메소(새 그림), 계정 = 메소("금색" 뗌). 수량·가격·저장 키는 그대로.
- **특수 카드 3차 9종**(2026-12-30, Maker 확인 전): 슬라임 변신·운석 낙하·눈덩이·처형·핑크빈 소환·축복 룰렛·시간 정지·황금 손·전설 상점. 표 `On` 1, 해금 7~22층. 서버 `TowerRunManager` 의 `SpRun*`·`Slime*`·`TimeStop*`·`Bean*`·`BlessGive`·`LegendShopUse`, `TowerMonster.Freeze`. 저장 형식 변화 없음.
- **특수 카드 11종**(2026-12-30 다시 만듦): 진열이 10번 바뀔 때마다 5번 칸에 한 장, 등급별 유료(3·5·8·12), 층 클리어로 해금(1·3·4층). 옛 외상·폭탄 세일·집중 모집·복사·등급 상승·버서크·축복 소환은 삭제. 서버 `TowerRunManager` 끝의 `Surprise*`·`Bomb*`, 새 스크립트 `Tower/SpecialCardLogic`, 저장은 `PlayerEngrave` JSON 의 `n`(새로 열린 카드 목록)만 추가. 옛 돌발 사건은 `StageEventEnabled` 0.
- **판 안 미션 16종**: 공통 2·11·21, 직업 4·13·22. `RunMis*`, 집계 훅 = `HeroCombat.AddCombo`·`BishopCombat.GainHoly`·`JobCombat.ArrowGain/AddEnergy`·`TowerMonster` 치명타 주인. 옛 돌발 미션은 `OldMissionEnabled` 0.
- 테스트 맵 매니저(`SkillLabManager`·`SkillTestManager`)에는 같은 이름의 빈 `RunMisNote` 가 있어야 한다(전투 컴포넌트가 부른다).

### 2026-12-30 돌파 확장 1차 ([Docs/Plans/20261230-Break-Expansion.md](../Docs/Plans/20261230-Break-Expansion.md), Maker 확인 전)
  - 뽑기: 빌드 보정 삭제, 같은 확률, 공통 최대 2장(`TowerRunManager.PickBreakSet`), 맛보기(`BreakChoicePool`).
  - 표: `SkillBreakTable` `Kind` 열, 공통 151행, 전용 패시브 20행, 고유 280행 해금 재배치. 보우마스터 빌드 5 이름 "환영".
  - 전투: 공통 8종과 전용 패시브 돌파, 묶음 함수는 새 `Tower/BreakLogic`. 신규 70개·교체 15개는 아래 2차에서.
  - 화면: 공통 돌파 회색 카드, 맛보기 자물쇠, 캐릭터 창 돌파 8줄.

### 2026-12-30 돌파 확장 2차 (같은 문서 12절, Maker 확인 전)
  - 신규 70개·교체 15개의 효과를 새 `Tower/BreakNewLogic`에 구현. 전투 스크립트는 `HeroStrikes`·`BishopCast`·`JobCast`·`OnJobHit` 등을 부르기만 한다.
  - `BreakLogic`: 처치 직후 대기에도 진행, 스테이지 끝·패배·새 판에 그림과 예약 모두 정리, 적중 그림 0.1초 10장 상한.
  - 그림 52개 새 업로드(`output/ui/break_new_fx/manifest.json`), 시험 `_BreakLogic:TestNew`·`TestNewAll`(로그 `[BK2]`).

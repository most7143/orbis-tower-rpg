> 최신 기준: 2026-12-16 01:15~01:35 · 테스트 에이전트 · 코드는 고치지 않음(테스트만) · 커밋 안 함

# 2026-12-16 통합 테스트 — 특성 3차 · 상태이상 · 펫 스킬

대상 문서
- [20261216-Status-Talent-V3.md](20261216-Status-Talent-V3.md): A절 상태이상, B절 특성 3차, 구현 기록 "Maker에서 확인할 항목"
- [20261216-Pet-Skills.md](20261216-Pet-Skills.md): 6절 완료 조건 중 회귀·레전더리 배너

환경
- Maker 1회차: 01:15 refresh, 빌드 오류 0건(LWA 경고 121건은 예전부터 있던 것), play.
- Maker 2회차: 01:20 stop/play(재접속 확인용).
- 판 진입: 서버 `TeleportToMapPosition(..., "OrbisTower")` → `PickBless(1)` → `DebugStartFloor(1)` → `DebugGod(true)`. 디버그 판이라 재화 소모·저장은 없다.
- 스크린샷 위치: `output/verification/integrated_1216/` (가로 1400).

## 1. 결과 표

### 1-1. 특성 3차 (B절, 구현 기록 8개 항목)
| # | 항목 | 결과 | 근거 |
|---|---|---|---|
| T1 | 점수 계산(조건 12) | 통과 | 로그 `lv10=5 lv11=5 lv12=6 now=25:12` |
| T2 | 탭 3개, 4번째 길 표시(조건 14) | 통과 | `01_talent_atk` `02_talent_def` `03_talent_util`. 4길×4단×2칸이 겹치지 않고 알림 점도 보인다(`engrave notify nodes=32`) |
| T3 | Route4 칸 클릭 | 통과 | `talent node select Assassin_1_1`, `04_route4_select` |
| T4 | 길 이름·사슬·점수 툴팁 | 통과(문구 메모 있음) | `05_route4_name_tip` `06_rival_tip` `07_points_tip` |
| T5 | 맞수 잠금(조건 15) | 통과 | Dot 3단 + Hex 1·2단일 때 Hex_3_x는 `err_rival`, `DoTalentUp Hex_3_1` = `err_locked`. `08_rival_lock`(덮개 "맞수", 빨간 사유, 빨간 사슬) |
| T6 | 레벨업 띠 +1 | 통과 | `09_levelup_even`(Lv26 메소·다이아·특성 +1, 3칸), `10_levelup_odd`(Lv27, 2칸) |
| T7 | 저장·재접속(조건 13) | 통과 | 맞수 위반 상태를 저장하고 stop/play → `[VRF] talent refund rival Hex_3_1`, 원문 `v=2;n=Dot_1_1:3,Dot_2_1:3,Dot_3_1:1,Hex_1_1:3,Hex_2_1:3` |
| T8 | 판 시작 로그(조건 8) | 통과 | `talent status BurnLv=3,BleedLv=3,BurnNova=3,DotLv=1,DotDmg=39`, `talent run data ... cores=BurnNova,FirstCrit,Thorns,FinalDouble` |
| T9 | 핵심 배너 4개(조건 16) | **부분 실패** | `talent core banner n=4`. 업화 번짐·그림자 암살·최후의 일타·응징의 갑옷 화면 확인(`16_run_combat_c` `21_boss_status` `24_integrated_legend_banner`). 다만 판을 다시 시작할 때마다 대기열에 4개씩 더 쌓인다 → 실패 F2 |

### 1-2. 상태이상 (A절)
| # | 항목 | 결과 | 근거 |
|---|---|---|---|
| S1 | 히어로 실전 부여 | 통과(조건부) | 3회차 판(히어로·나이트로드·보우마스터): `DotBurn<H06`, `DotBleed<H09`. 1회차 판(히어로·바이퍼·비숍)에서는 히어로가 H06·H08·H09를 15번 넘게 썼는데 히어로 부여가 0건이었다 → 메모 A1 |
| S2 | 비숍 실전 부여 | 통과 | `BishopCombat.ApplySkillStatus` → `DebWeak lv=2`(B06), 보스에도 `boss=true val=6.25`(보스 절반) |
| S3 | 바이퍼 실전 부여 | 통과 | `JobCombat.BallHit` → `DebWeak lv=1`(V24), `JobCombat.ApplyHit` → `DebSlow lv=2 val=25`(V03) |
| S4 | 나이트로드 실전 부여 | 통과 | `DotPoison<N07`(써든레이드) |
| S5 | 보우마스터 실전 부여 | 통과 | `DotBleed<A06`(폭풍의 시) |
| S6 | 블리딩 톡신(N11) 실전 | 미확인 | 짧은 판에서 `skill=N11` 독이 잡히지 않았다. 코드상 경로 `JobCombat.mlua:1393` |
| S7 | 윈드 오브 프레이(A24) 실전 | 미확인 | 보우마스터 둔화가 잡히지 않았다. 개발자 디버그(`DebugStatusSkill`)에서는 `DebSlow lv=3 val=30` 확인됨(01:10) |
| S8 | 업화 번짐(BurnNova) | 통과 | 보스 판에서 화상 1.5초를 걸고 끝나게 함 → `[VRF] status burn nova lv=7 n=0`(보스 혼자라 번질 대상 0). 일반 판에서는 화상이 끝나기 전에 몬스터가 죽어 발동 장면을 못 봤다 |
| S9 | 역병 전이(PoisonSpread) | 통과 | `status poison spread n=2 from=TowerMonster_246 to=TowerMonster_247`, 자연 발생 `n=1 ... to=TowerMonster_250`도 찍힘 |
| S10 | 보스 판 | 통과 | `DebugStartBoss("B1",3)` 머쉬맘 3단계, 보스 약화 절반(`val=6.25`), 23초 처치, 결과창 "테스트 판: 저장 안 됨"(`23_boss_pet_banner`) |
| S11 | 머리 위 아이콘 | 통과(어색함 메모) | 일반 몬스터 머리 위 아이콘 확인(`17_status_icons_combat`). 보스는 이펙트에 묻혀 거의 안 보임(`22_boss_status_zoom`) → 메모 A3 |

### 1-3. 펫 스킬 (회귀)
| # | 항목 | 결과 | 근거 |
|---|---|---|---|
| P1 | 펫 스킬 발동 | 통과 | P21(쁘띠 초롱)·P16(초용) 장착 판에서 `pet skill cast id=PS21 v=15.0 targets=3`, `id=PS16 v=120.0` 가 12~20초 간격으로 계속 찍힘 |
| P2 | 보스 등장 시 바로 발동 | 통과 | 보스 판 시작 01:31:37 `PS21`, 01:31:38 `PS16` |
| P3 | 펫 화면 상세 | 통과 | `11_petui_legend`: 레전더리 상세에 스킬 칸 2개, 툴팁 "쁘띠 초롱 · 초롱불 축제 / 20초마다 아군 피해 +15% (6초) / 보스 등장 시 바로 발동 / Lv.10: 30%" |
| P4 | 레전더리 배너 | **실패** | 서버는 01:22:37·01:29:41·01:31:37·01:32:34에 배너를 보냈는데 클라이언트 표시(`pet skill banner shown`)는 0번. 조용할 때 강제로 쏜 01:33:57·01:34:09에는 표시 로그가 찍혔지만 화면에는 다른 배너(황금 진열·붉은 길)가 곧바로 덮어 스크린샷을 못 얻었다 → 실패 F1. 가독성은 판단하지 못함 |

### 1-4. 세 시스템 동시 판(1층)과 회귀
| # | 항목 | 결과 | 근거 |
|---|---|---|---|
| I1 | 1층 진행(특성 핵심 4 + 상태이상 + 펫 2) | 통과(어색함 메모) | 1-1~1-14 자동 진행, 오류 로그(`attempt to`) 0건. `13`~`19`, `24`~`27` 스크린샷 |
| I2 | 겹침·화면 밖 | 어색함 있음 | 메모 A2·A4·A5 |
| I3 | 성능(틱 많은 상황) | 통과(체감) | 피해 숫자·이펙트가 많은 장면에서도 스크립트 응답·스크린샷이 늦지 않았다. 수치 측정은 안 함 |
| R1 | JobSkillTable V03 `Mana` 0→14 | 통과(의도와 맞음) | 아래 2절 |

## 2. V03 마나 회귀 판단
- 커밋 4655314(12-10)부터 9cec083·HEAD까지 V03 Desc에 따옴표 없이 쉼표("공격하고, 끝날 때")가 들어 있어 열이 한 칸씩 밀렸다. 그래서 Mana 칸에 글자가 들어가 0으로 읽혔다(의도와 다른 버그).
- 지금 파일은 Desc를 따옴표로 감싸 Mana가 제자리로 돌아왔다. 런타임 확인: `[TST] mana V03{mana=14} ... csvMana=14 status=DebSlow:2:50`.
- 판단: 표를 쓴 사람의 의도(14)와 맞는 정상 수정이다. 참고로 `#BaseDesc`에는 원본 "마나 15"라고 적혀 있어 1 차이가 있다(밸런스 판단은 기획자 몫).

## 3. 실패 (재현·원인 추정·관련 위치)

### F1. 레전더리 펫 배너가 다른 배너에 밀려 사라진다 (우선순위 높음)
- 증상: 특성 핵심 배너(판 시작 4개)·붉은 길·황금 진열 배너가 떠 있는 동안 레전더리 첫 발동이 오면 배너를 건너뛰고, 다시 띄우지 않는다. 특성 핵심 특성을 찍은 계정은 판 시작·보스 등장 때 거의 항상 핵심 배너와 겹치므로 "층마다 첫 발동에 이름 배너"(펫 문서 완료 조건 8)가 사실상 안 보인다.
- 재현: 특성 4단 핵심 칸 하나 이상 + P21 장착 → `DebugStartFloor(1)` 또는 `DebugStartBoss`. 서버 `[VRF] pet skill banner 초롱불 축제`는 찍히지만 클라이언트 `[VRF] pet skill banner shown`이 없다. 클라이언트에서 `_BattleHUDLogic._T.petSkillMsgLast`는 새 번호로 바뀌어 있다(받았지만 버림).
- 원인: `RootDesk/MyDesk/Tower/BattleHUDLogic.mlua` `UpdateRunBanners`(1344~1353행 근처). `pm ~= petSkillMsgLast`면 `petSkillMsgLast`를 먼저 바꾸고, `symbolTimer > 0`이면 그냥 지나간다(대기열에 넣지 않음). 같은 함수의 핵심 특성 배너는 `_T.blessBanners` 대기열에 넣는데 펫 배너만 "덮지 않고 건너뜀"이다. 서버 쪽 `TowerRunManager.PetSkillBanner`(4425행)는 `floorBanner`로 층당 1번만 보내므로 다시 기회도 없다.

### F2. 핵심 특성 배너가 판을 다시 시작할 때마다 대기열에 계속 쌓인다 (우선순위 중간)
- 증상: 판을 연달아 시작하면 `talent core banner queued n=4`가 시작마다 찍히고, 이전 판에서 못 보여 준 배너가 남아 새 판에서 핵심 배너가 2~3바퀴 반복된다(01:22:46 업화 번짐, 01:22:56 그림자 암살이 4개를 다 보여 준 뒤 다시 뜸). 반복 배너가 F1을 더 악화시킨다.
- 재현: 핵심 칸 4개 저장 → `DebugStartFloor(1)`를 3번 연달아 → 클라이언트 `[VRF] talent core banner queued n=4` 3줄, 이후 배너 반복.
- 원인: `BattleHUDLogic.UpdateRunBanners` 앞부분. `TalentCoreBanner` 문자열이 바뀔 때마다 `_T.blessBanners` 앞쪽에 4개를 끼워 넣는데, 새 판 시작 때 이전 판의 남은 대기열을 비우지 않는다. 실제 게임에서도 "다시 도전"·빠른 재시작 때 생길 수 있다.

## 4. 어색한 점 (우선순위 순)
- A1(중간). 히어로 상태이상이 판에 따라 0건. 1회차 판에서 히어로 시전은 계속 있었는데 히어로 부여 로그가 0이었다. 피해가 매우 커서(한 타 67만) 첫 타에 몬스터가 죽으면 `HeroCombat.ApplyStrikes` 끝(2587행)의 `self:Alive(target)`이 거짓이라 안 걸리는 구조로 보인다(설계 의도 "그사이 쓰러졌으면 걸지 않음"). 같은 장면에서 비숍·바이퍼는 공 적중 시점에 걸어서 부여가 찍힌다. 직업마다 조건이 달라 강한 히어로일수록 화상·출혈을 못 보는 차이가 생긴다. 직접 호출(`hc:ApplySkillStatus("H06", HeroMonster)`)은 정상(화상 5·출혈 6).
- A2(중간). 큰 규칙 배너(가운데 위, y 145~265)가 몬스터 머리 위 피해 숫자와 겹친다. 배너가 반투명이라 뒤 숫자가 비쳐 지저분하다(`24_integrated_legend_banner`: "그림자 암살" 뒤에 774·538). 맞수·핵심·펫·붉은 길 배너가 모두 같은 자리를 쓴다.
- A3(중간). 상태이상 머리 위 아이콘이 작다(`StatusIconW 0.22` → 화면 약 24px). 보스는 몸이 크고 이펙트가 많아 아이콘이 거의 보이지 않는다(`22_boss_status_zoom`).
- A4(낮음). 오른쪽 위 작은 알림 칸("3/10", "유지")이 피해 숫자 기둥에 덮인다(`17_status_icons_combat`, `18_status_icons_tank`).
- A5(낮음). 스테이지 넘어갈 때 캐릭터가 잠깐 왼쪽 파티 칸 밑으로 들어가 가려진다(01:32:48 장면).
- A6(낮음). 문구: 성장 탭 이름이 아직 "각인", 오른쪽 위 "남은 포인트"(툴팁은 "특성 점수"). 맞수 사유 "맞수 길 〈지속 피해〉이 3단…"의 조사("가"가 맞음).
- A7(낮음). 맞수 사슬 아이콘이 약 24px로 작고 흐리다(임시 그림).
- A8(낮음). 상세 칸의 "해금 조건 없음 (1단)" 줄이 회색 칸 밖에 있다. 사슬 툴팁이 위쪽 성장 탭 줄을 덮는다.
- A9(참고). 디버그로 총점보다 많이 찍으면 "공격 13"처럼 쓴 점수가 총점보다 크게 보인다(디버그 상황에서만).
- A10(참고, 이번 범위 밖). 보스 결과창 보상 칸의 "×900" 숫자가 칸 테두리에 걸친다(`23_boss_pet_banner`).

## 5. 테스트 방법 한계
- 몬스터 체력을 크게 만들려고 `TowerMonster.Hp/MaxHp`를 바꿨지만 실제 체력은 다른 곳에서 계산돼 효과가 없었다(01:31:14 맨 앞 몬스터가 1초 만에 죽음). 그래서 업화 번짐은 보스 판에서만 확인했다.
- 블리딩 톡신·윈드 오브 프레이는 짧은 판에서 실전 부여를 잡지 못했다(미확인).
- 레전더리 배너 가독성 스크린샷은 F1 때문에 얻지 못했다.

## 6. 원상 복구
| 항목 | 테스트 중 바꾼 값 | 복구 | 확인 |
|---|---|---|---|
| 특성(OrbisTalentV2) | 핵심 4개 세트·맞수 위반 세트 저장 | `DebugTalentRestore("<none>")` | `[VRF] talent debug restore none code=0`, `[VRF] talent raw <none>` (01:34:52) |
| 펫(PlayerPet) | P21 Lv1·P16 Lv1 지급·장착 저장 | `DebugPetRestore(원문)` | `[VRF] pet debug restore ok=true`, `pet dump` 원문과 같음 (01:34:52) |
| 파티(PlayerEngrave) | CompJob·Comp2Job을 메모리에서 NightLord·Bowmaster로 | Viper·Bishop으로 되돌림 | `[TST] restore called party=Hero,Viper,Bishop` |
| 닉네임·탭 해금 | 클라이언트 메모리만 | stop으로 원복 | 저장 호출 없음 |
| 판 디버그 값(AtkPct·PoisonSpread·AutoMode) | 판 메모리만 | stop으로 원복 | — |
| 재화 | 디버그 판이라 소모·지급 없음 | — | 보스 결과 "테스트 판: 저장 안 됨" |
- Maker는 01:35에 stop 했다. save·maker_clear_logs는 쓰지 않았다.

## 7. 수정 결과 (2026-12-16 02:13, 개발자)

Maker에서 stop → refresh → 빌드 오류 0건을 확인한 뒤 play 했다(오늘 refresh 6번, 매번 오류 0건). 스크린샷은 `output/verification/fix_1216/`에 있다.

| 항목 | 고친 방법 | 확인 결과 | 스크린샷 |
|---|---|---|---|
| F1 펫 배너 사라짐 | `BattleHUDLogic`에 배너 대기열을 넣었다(`EnqueueBanner`·`DrainBanners`·`BannerBusy`). 다른 배너가 뜬 지 `BannerMinShow` 1.6초가 안 됐으면 줄을 서고, 레전더리 펫 배너는 줄 맨 앞에 선다. `ShowRuleBanner`도 같은 줄을 쓴다. 배너 바탕은 차콜 `panel_outer`, 흰 글자, 윗줄 `Edge`(펫 = 초록, 핵심 특성 = 금색)로 바꿨다. | 통과. 업화 번짐 → 그림자 암살 → 초롱불 축제(펫) → 응징의 갑옷 → 최후의 일타가 약 2초 간격으로 하나씩 떴다. | `F1_A2_banner_before.png` / `F1_A2_banner_after.png` |
| F2 판 재시작 때 배너 쌓임 | 핵심 특성 문자열이 바뀌면(새 판) 대기열을 비우고 다시 채운다. 결과·패배 화면에서도 비운다. | 통과. 로그 `[VRF] banner queue reset old=3 keep=0`가 찍혔다. | — |
| A1 히어로 한 방 처치 때 상태이상 없음 | `HeroCombat.ApplyStrikes` 끝: 첫 타에 맞은 몬스터가 모두 쓰러졌으면, 같은 시전의 상태이상을 다음 맨 앞 몬스터에게 넘긴다. 그 몬스터가 이미 있으면 바로, 없으면 0.25초 뒤(`StatusCarryDelay`)에 건다. 범위로 같이 맞은 몬스터도 살아 있는 것만 센다(예전에는 같이 쓰러진 몬스터만 있어도 넘기지 않았다). | 통과. 실전 로그 `[VRF] hero status carry H06 to=TowerMonster_16 at=0.25`(02:12:26). 다음 몬스터가 없으면 `carry miss`가 찍힌다. | — |
| A2 배너와 피해 숫자 겹침 | 배너를 위쪽 스테이지 띠 바로 밑으로 올렸다(`BannerTopY` 112, 보스 156, 경고 206). 너비는 스테이지 띠와 같은 904다. 반투명을 없앤 차콜 바탕이라 뒤가 비치지 않는다. | 통과. 배너는 화면 y 90~210, 피해 숫자는 y 380~440이다. | `F1_A2_banner_before.png` / `F1_A2_banner_after.png` |
| A3 상태이상 아이콘 작음 | `StatusIconW` 0.22 → 0.34, 보스·보스급은 ×1.4(`StatusIconBossMul`). 숫자 크기·간격도 아이콘 폭에 비례(`NumBaseW` 0.22 기준)해 커지고, 아이콘이 커진 만큼 줄을 위로 올렸다. | 통과(일반 몬스터). 화상·독·출혈·둔화 아이콘과 숫자가 머리 위에서 또렷하다(화면 약 37px). 보스 장면은 다시 찍지 못했다(7-1 참고). | `A3_status_icon_before.png` / `A3_status_icon_after.png`·`A3_status_icon_after2.png` |
| A4 작은 알림 칸이 숫자에 덮임 | 전투 HUD의 `Surprise` 칸을 스테이지 띠 오른쪽 끝 위로 옮겼다([246,-146] → [584,-16], 빌더). 바탕은 `panel_outer`. 시스템 버튼 금지 영역(x≥740) 밖이다. | 통과. 화면 x 1105~1258 맨 위 줄이라 피해 숫자 기둥과 겹치지 않는다. | `A4_surprise_before.png` / `A4_surprise_after.png` |
| A5 입장 때 파티 칸 밑에 가려짐 | `TowerRunManager.EntryDist` 3.0 → 0.6. 다음 스테이지로 걸어 들어오는 시작점이 왼쪽 파티 칸 밖이 됐다. | 통과. 걷는 장면·도착 장면 모두 펫·캐릭터가 파티 칸·장비 칸(x≤250) 오른쪽에 있다. | `A5_entry_walk_before.png` / `A5_entry_walk_after.png`·`A5_entry_arrive_after.png`·`A5_party_entry_after.png` |
| A6 용어 | 성장 탭 "각인" → "특성"(GrowthUI `Tab2`), 오른쪽 위 "특성 점수", 해금표·퀘스트·오류 문구의 "각인"도 "특성"으로. 맞수 사유 조사는 받침을 보고 고른다(`EngraveUILogic.JosaIGa`). | 통과. "〈지속 피해〉가 3단…", "특성 점수", 실행 중 탭 글자 "특성" 확인. | `A6_A8_talent_before.png` / `A6_A8_talent_after.png` |
| A7 맞수 사슬 아이콘 | 원본 `lock_small`은 그림 자체가 반투명(알파 최대 128)이라 흐렸다. 불투명 원형 자물쇠(`16d9eaa87f914252a5e4b3c47b5684f5`)로 바꾸고 버튼 44×52·아이콘 30×30으로 키웠다. 꺼짐 = 밝은 회색, 켜짐 = 빨강. | 통과. 원 안의 빨간 자물쇠가 선명하다. | `A6_rival_lock_before.png` / `A7_A8_rival_tip_after.png` |
| A8 해금 조건 줄·사슬 툴팁 | 상세 칸 `EffectBox` 아래 끝을 −174로 늘려 "해금 조건" 줄을 회색 칸 안에 넣었다. 사슬 툴팁은 `ShowTextSide(..., "below")`로 사슬 아래에 뜬다. | 통과. 조건 줄은 칸 안, 툴팁은 탭 줄을 덮지 않는다. | `A7_A8_rival_tip_before.png` / `A7_A8_rival_tip_after.png` |
| 9-1 블리딩 톡신(N11) 실전 부여 | 원인: 맹독을 시전 끝(`ApplyCast`)에서 시전 대상 1명에게만 걸었는데, 그 경로는 나이트로드 기본 공격(표창)에서 돌지 않았다. 지속 중 기본 공격 적중(`TowerPlayer.ResolveHit`)과 스킬 첫 타 적중(`JobCombat.ApplyHit`, 분신·추가타 제외)마다 맞은 적에게 맹독 1을 걸도록 옮겼다. | 통과. `[VRF] brk N11 toxin venom basic -> TowerMonster_21`, `[VRF] status src DotPoison skill=N11 lv=2 target=TowerMonster_23`(02:06:15). | — |
| 9-2 윈드 오브 프레이(A24) 실전 부여 | 코드는 그대로. `StatusLogic.Apply`에 어느 스킬이 걸었는지 남기는 로그(`[VRF] status src`, 스킬별 판마다 60줄)를 넣었다. | 통과. `[VRF] status src DebSlow skill=A24 lv=3`가 여러 몬스터에 찍혔다. | — |
| 9-3 몬스터 체력 디버그가 안 먹던 원인 | 실제 체력은 `TowerRunManager.MonsterHp`(맨 앞)와 대기열 `qhp`로 계산된다. `TowerMonster.Hp`를 바꾸면 화면 값만 바뀐다. `TowerRunManager:DebugMonHpMul(n)`을 새로 만들었다(다음 틱 적용, 새로 나오는 몬스터부터 체력 ×n, 로그 `[VRF] debug mon hp mul=`). | 통과. ×25 판에서 몬스터가 여러 번 맞으며 버텼고 상태이상 아이콘을 찍을 수 있었다. 이미 나와 있던 첫 몬스터에는 늦게 적용된다. | — |
| 10 지속 피해 숫자 색 | 화상·독·출혈 구분용 원본 데미지 스킨을 다시 찾았다. MSW 리소스 검색에 데미지 스킨 계열 결과가 없고(`damageskin` 필터는 422 오류), SSD 원본 데이터에도 `DamageSkin.img`가 없다. `DamageSkinService`에는 색 인자가 없다. 색 입힌 숫자 PNG는 MSW 데미지 스킨 묶음으로 등록할 수 없고, `EffectService`로 숫자를 직접 그리면 기존 숫자와 연출이 달라 어색하다. | **보류(사유 기록)**. 지금처럼 머리 위 아이콘(화상·독·출혈)으로 구분한다. | — |

### 7-1. 남은 문제
- A3 보스: 보스 아이콘 배율(×1.4)은 코드·로그(`w=` 값)로만 확인했고, 보스 화면 스크린샷은 다시 찍지 않았다. 다음 보스 테스트 때 `A3_boss_icon_after`를 찍는다.
- A9(디버그로만 생김)·A10(보스 결과창 "×900")은 이번 범위 밖이라 손대지 않았다.
- 10번 지속 피해 숫자 색은 보류다. 원본 데미지 스킨 리소스가 MSW에 생기면 다시 본다.
- `DebugMonHpMul`은 이미 나와 있는 맨 앞 몬스터에는 늦게 적용된다(테스트 전용이라 그대로 둠).

### 7-2. 원상 복구 (02:12:54)
| 항목 | 테스트 중 바꾼 값 | 복구 | 확인 |
|---|---|---|---|
| 특성 | 첫 세션에서 핵심 4개 세트 저장 | `DebugTalentRestore("<none>")` | `[VRF] talent debug restore none code=0` |
| 펫 | P21 지급·장착 | `DebugPetRestore(원문)` | `[VRF] pet debug restore ok=true` |
| 파티 | CompJob·Comp2Job = NightLord·Bowmaster | Viper·Bishop | `[FX] restore done party=Viper,Bishop` |
| 닉네임·출석창 | 클라이언트 메모리만(닉네임 "테스터", 출석 받기 누르지 않음) | stop으로 원복 | 저장 호출 없음 |
| 판 디버그 값(무적·미션·칸 교체·체력 배율·공격력·상점 구매) | 디버그 판 메모리만 | stop으로 원복 | — |
- Maker는 02:13에 stop 했다. save·maker_clear_logs는 쓰지 않았다.

## 8. 2차 회귀 (2026-12-16 02:15~02:30, 테스트)

7절 수정 뒤 회귀 확인과 실제 플레이 점검이다. Maker는 stop → refresh → 10초 → 빌드 오류 0건 → play 순서로 두 번 돌렸다(두 번째는 8-2 수정 2건 반영 뒤). 조합 A = 히어로·바이퍼·비숍(원래 파티), 조합 B = 히어로·나이트로드·보우마스터. 스크린샷은 `output/verification/regress_1216/`에 있다.

### 8-1. 결과
| 항목 | 결과 | 근거 | 스크린샷 |
|---|---|---|---|
| F1 펫 배너 | 통과 | 층 시작·보스 시작마다 `[VRF] pet skill banner shown 초롱불 축제`. 핵심 특성 배너(그림자 암살·최후의 일타·응징의 갑옷·업화 번짐)와 한 번에 하나씩 뜬다. | `R1_B_pet_legend_banner.png`, `R1_A_core_banner.png` |
| F2 새 판 배너 대기열 비우기 | 통과 | 새 판마다 `[VRF] banner queue reset old=4 keep=0`(02:23:38·02:24:08·02:24:58) | — |
| A1 히어로 한 방 처치 넘김 | 통과(부여) / 넘김 경로 재발생 없음 | `[VRF] status src DotBurn skill=H06 lv=5`가 보스·소환 몬스터에 정상. 이번 회차엔 H06이 한 방에 처치하는 장면이 없어 `hero status carry`는 02:12 기록만 있다. 코드 변경 없음. | — |
| A2 배너 위치 | 통과 | 스테이지 띠 바로 밑(보스는 보스 체력 띠 밑), 불투명 차콜. 피해 숫자와 겹치지 않는다. | `R1_A_core_banner.png`, `R3_boss_banner.png` |
| A3 아이콘(일반) | 통과 | 화상·독·출혈·둔화 아이콘과 숫자가 머리 위에 또렷하다. | `R2_status_icons_normal(_zoom).png` |
| A3 아이콘(보스 ×1.4) | **실패 → 고침 → 통과** | 8-2 ①. 고친 뒤 로그 `TowerMonster_46 ... w=0.48 es=1.50`(보스), 소환 몬스터 `w=0.34 es=1.00`. 화면에서 보스 아이콘이 일반의 약 1.4배다. | `A3_boss_icon_before.png` / `A3_boss_icon_after.png`·`A3_boss_icon_after_zoom.png` |
| A4 작은 알림 칸 | 이번 회차 미발생 | 깜짝 상자가 뜨지 않았다. | — |
| A5 입장 위치 | 통과 | 파티·펫이 파티 칸(x≤250) 오른쪽에 선다. | `R4_B_floor2_start.png` |
| A6~A8 특성 창 | 통과 + 작은 수정 | 용어 "특성", 사슬 아이콘·툴팁 그대로. 길 보너스 줄 여백은 8-2 ②. | `T3_*` |
| N11 블리딩 톡신 | 통과 | 칸 교체(`DebugSwapSlot NightLord Sub N11`) 뒤 `[VRF] status src DotPoison skill=N11 lv=2 target=TowerMonster_32`(02:26:00) | — |
| A24 윈드 오브 프레이 | 통과 | `[VRF] status src DebSlow skill=A24 lv=3 target=TowerMonster_24`(02:25:41) | — |
| 특성 점수 "0 / 총 12"인데 "공격 20 · 방어 20" | 버그 아님(디버그 상태) | 앞 테스트가 `DebugTalentSet`으로 40점을 넣은 상태(총점 12보다 많음). 설계(V3 문서)상 쓴 점수가 총점보다 많아도 판에는 반영하고 레벨업만 막는다. 실제 데이터에서는 "12 / 총 12, 공격 0·방어 0·특수 0", 12점 투자 뒤 "0 / 총 12, 공격 12"로 맞다. 계산(`TabSpent` 합, 총점 = 계정 레벨 ÷ 2)도 맞다. | `T3_talent_real_empty.png`, `T3_talent_real_12pt.png` |
| 특성 창 뒤로 다른 패널이 비침 | 버그 아님(테스트 방법 탓) | fix_1216 스크린샷은 장비 탭 위에서 `_EngraveUILogic:Open()`을 바로 불러 장비 탭이 같이 떠 있던 것이다. 실제 탭 전환(`SelectTab(2)`)에서는 회색 막대·장비 그림이 보이지 않는다(40점 디버그 상태로도 확인). | `T3_talent_debug_overspend_no_bleed.png` |
| 2층 초반(조합 B) | 통과 | 2-1 헤네시스 시작 펫 배너, 2-2 진행·상점 정상. | `R4_B_floor2_start.png` |
| 오류 로그 | 통과 | 이번 회차 `attempt to` 0건. `LEA-`는 02:12:53 `LEA-2007`(앞 개발자 수정 전 스크립트)과 02:22:15 `LEA-3051`(8-3) 2건뿐. | — |
| 빌드 오류 | 통과 | refresh 2번 모두 0건(Info·Warning만). | — |

### 8-2. 고친 것 (작은 수정)
| 번호 | 문제 | 고친 방법 | 파일 |
|---|---|---|---|
| ① | 보스 상태이상 아이콘이 일반 몬스터의 약 3배로 너무 컸다. 아이콘을 몬스터에 붙여(`PlayEffectAttached`) 재생해서, 보스 엔티티 크기(머쉬맘 Scale 1.5)가 아이콘·숫자·간격에 한 번 더 곱해졌다. | `StatusLogic.RefreshIcons`: 아이콘 줄을 화면 기준으로 계산한 뒤 위치·크기를 몬스터 Scale(x·y, 부호 포함)로 나눠 붙인다. 그래서 보스 배율은 설계대로 ×1.4만 남는다. 로그에 `es=`(몬스터 Scale)를 덧붙였다. | `RootDesk/MyDesk/Tower/StatusLogic.mlua` |
| ② | 특성 창 오른쪽 "길 보너스" 줄이 패널 오른쪽 끝에 붙어 창 안쪽 여백(16)을 벗어났다. | 빌더로 `Panel/Right/BonusHead`·`Bonus1~3` 너비를 627.12 → 589.68(위 `Cond` 줄과 같음)로 줄였다. 위치는 그대로. 스크립트 `.builder-work/regress_1216/talent_bonus_inset.cjs --write`. | `ui/EngraveUI.ui` |

### 8-3. 남은 문제 (기록만)
- **피해 숫자가 상태이상 아이콘을 덮는다.** 일반 몬스터·보스 모두 피해 숫자 기둥이 머리 위 아이콘 줄과 같은 높이에서 올라온다. 아이콘을 더 올리거나 숫자 시작점을 바꾸는 일이라 작은 수정 범위를 넘어 기록만 한다. (`R2_status_icons_normal.png`, `A3_boss_icon_after.png`)
- **스킬·펫 이펙트가 크다.** 보스 시작 때 여신 모양 큰 이펙트가 파티와 "탑의 도전자" 이름표를 다 덮고, 히어로 궁극기 폭발이 화면 가운데를 거의 다 가린다. 잠깐이라 막힘은 없지만 보스 아이콘·배너를 가린다. (`R5_B_boss_start_effects.png`)
- **보스 시전 막대 글자가 안 읽힌다.** 보스 패턴 시전 막대(전투 영역 아래 분홍 띠, 예: "버섯 소환 1초")의 주황 글자가 분홍 바탕 위라 거의 안 보인다. 앞 회차에 "정체 모를 분홍 막대"로 적은 것이 이것이다. 스테이지 띠 밑 주황 막대는 웨이브 진행 막대다.
- **`LEA-3051` 타이머 누수 경고**: `TowerPlayer.PlayFxRow` 38번째 줄 화면 흔들림 측정용 반복 타이머(0.02초)가 흔들림 도중 stop하면 남는다. 오늘 작업과 무관하고 스스로 끝나는 측정 타이머라 기록만 한다.
- **디버그 흐름 멈춤**: 탑 이동 직후 `DebugStartFloor` + 바로 `PickBless`를 부르면 `WAIT stage=1 front=nil`로 멈추고 HUD가 숨는 일이 2번 있었다. 다시 `DebugStartFloor`를 부르고 3초 뒤 `PickBless`(타이머)로 부르면 정상이다. 실제 플레이 경로 문제는 아니다.
- 몬스터 좌우 반전 때 아이콘 순서는 이번에 반전된 몬스터가 나오지 않아 못 봤다(①의 수정은 Scale 부호째 나눠 반전돼도 줄이 뒤집히지 않게 했다).
- A9·A10·10번(지속 피해 숫자 색)은 7-1 그대로다.

### 8-4. 원상 복구 (02:28:57~02:29:01)
| 항목 | 테스트 중 바꾼 값 | 복구 | 확인 |
|---|---|---|---|
| 특성 | 핵심 4개·48점 디버그 세트 저장 | `DebugTalentRestore("<none>")` | `[VRF] talent debug restore none code=0`(02:29:01) |
| 펫 | P21·P16 Lv1 지급·장착 저장 | `DebugPetRestore(원문)` | `[VRF] pet debug restore ok=true`(02:28:57) |
| 파티 | CompJob·Comp2Job = NightLord·Bowmaster(서버 메모리) | Viper·Bishop | `[RG2] party restore2 Viper,Bishop` |
| 닉네임·특성 탭 해금 우회 | 클라이언트 메모리만("테스터", `_UnlockRules` 덮어쓰기) | stop으로 원복 | 저장 호출 없음 |
| 판 디버그 값(무적·AtkPct·칸 교체·디버그 판) | 판 메모리만 | stop으로 원복 | 디버그 판이라 재화 소모·지급 없음 |
- Maker는 02:30에 stop 했다. save·maker_clear_logs는 쓰지 않았다. 커밋하지 않았다.

## 9. 3차 수정 (2026-12-16 02:35~02:46, 개발자)
8-3의 남은 문제를 고치고 Maker에서 전·후 화면을 찍었다. 재현은 탑 이동 → `PickBless(1)`·`DebugGod(true)`·`DebugMonHpMul(40)` → `DebugStartBoss("B1",1)`(머쉬맘 1단계 디버그 판, 저장·지급 없음). 스크린샷 폴더 `output/verification/fix2_1216/`.

### 9-1. 고친 것
| 번호 | 문제 | 원인 | 고친 방법 | 확인 | 스크린샷 |
|---|---|---|---|---|---|
| 1 | 핵심 특성 배너가 반투명 회색·흐린 글자로 보임 | 배너 그림 자체는 불투명 차콜(알파 246/255)·흰 글자였다. R5 화면은 **페이드 도중**이 찍힌 것. 대기열이 있으면 배너마다 등장 0.28초 + 사라짐 0.35초가 반복되고, 알파 곡선이 느려 반투명 구간이 길었다. 모든 판 배너(핵심 특성·펫·붉은 길·황금 진열·장신구 세트·정예·저금통·층 장비)는 같은 `SymbolBanner` 엔티티라 모양은 이미 같다. | `BattleHUDLogic`: `SymbolBannerInDur` 0.28→0.2, `SymbolBannerOutDur` 0.35→0.18. 등장 때 알파는 시간의 앞 60%에 1이 되고(위치는 끝까지 아래→위 미끄러짐), 사라짐 알파는 `1-q³`로 끝에서 빠르게 꺼진다. 위로+페이드 그대로, 크기 변화 없음. | 같은 측정(배너 2개 대기열, 0.05초 간격 80회): 알파<0.9 샘플 **8 → 6**. 화면에서 차콜 불투명·흰 글자·금색 윗줄 확인. | `F1_banner_before.png` → `F1_banner_after.png` |
| 2 | 피해 숫자가 머리 위 상태이상 아이콘을 덮음 | 피해 숫자(엔진 타격 숫자·`ShowProc*`/`ShowDot*`)는 몬스터 발에서 약 0.8 위에서 생겨 위로 올라가는데, 아이콘 줄은 머리(+0.3) 위에 있어 올라가는 숫자 기둥이 줄을 지나갔다. | `StatusLogic.RefreshIcons`: 아이콘 줄 위 끝을 **숫자 시작 높이(`NumStartY` 0.8, 발 기준 월드) − `IconY`(0.04)**에 둔다. 숫자는 줄 위에서 시작해 위로만 가므로 겹치지 않는다. 보스는 몸 윗부분, 일반 몬스터는 머리와 숫자 사이에 걸린다. `RunConfig.StatusIconY` 0.3→0.04(설명 갱신). 로그에 `rowTop=`. | 보스 전투 중 아이콘 3~4개 위로 숫자가 떠오르고 아이콘은 가려지지 않음. | `F2_icons_vs_damage_before.png` → `F2_icons_vs_damage_after.png`, `F2_icons_vs_damage_after2.png` |
| 3 | 보스 시작 때 이펙트가 파티를 덮음 | ① 여신 그림 = 펫 스킬 **PS21 초롱불 축제**의 시전 그림(메이플 용사 effect, 180×286)을 파티 가운데에 원본 크기로 그렸다. ② 흰 폭발 = 히어로 궁극기 **H12 소드 오브 버닝 소울**의 소환 등장 그림(`summon/summoned` 316×340, `SkillActionTable.CasterFx`). | ① `TowerRunManager`: 시전 위치가 `party`인 펫 스킬(PS19·PS21)은 `PetPartyFxScale` 0.6·`PetPartyFxAlpha` 0.85로 그린다. `PetSkillFx`에 알파 인자 추가. ② `SkillActionTable` H12 `FxScale` 1→0.6(등장 그림만, 칼 대기·공격 그림은 그대로). 원본 형태는 그대로 크기만 줄였다. 다른 펫 이펙트(PS17 0.6·PS22 0.8)는 이미 줄여 둔 값이라 그대로. | `[VRF] pet cast fx id=PS21 pos=party scale=0.6 alpha=0.85`. 여신이 파티 키 정도로 작아져 캐릭터·이름표가 보인다. | `F3_boss_start_effects_before.png` → `F3_pet_goddess_after.png`, `F3_boss_start_after.png` |
| 4 | 전투 영역 아래 분홍 띠 글자가 안 읽힘 | 이 띠는 보스 시전 막대가 아니라 **히어로 상태 줄**(`HeroRes/Status`, 예: "버닝 소울 13초")이다. 15px 기본 글꼴에 `<color=#FF8A4C>` 주황을 분홍 원본 띠 위에 써서 대비가 거의 없었다. | `BattleHUDLogic.UpdateHeroRes`: 색 태그를 빼고 흰 글자 하나로. 빌더 `.builder-work/fix2_1216/hud.cjs --write`: `HeroRes/Status` 20px 굵게·흰색·검은 외곽선 0.25·그림자 0.8, 높이 24→30. | 띠 위 "버닝 소울 13초" 흰 글자로 읽힘. | `F4_status_bar_before(_zoom).png` → `F4_status_bar_after(_zoom).png` |
| 5 | `LEA-3051` 타이머 누수 | `TowerPlayer.PlayFxRow`의 화면 흔들림 측정 반복 타이머(0.02초)가 흔들림 도중 stop하면 남았다. | 타이머 번호를 `_T.shakeTids`에 모으고 끝나면 지운다. 새 `OnEndPlay`에서 남은 것을 `ClearTimer`. | 02:41·02:43·02:45 play 시작 때 `LEA-3051` 0건(마지막 기록은 수정 전 02:22:15). | — |

- 빌드: refresh 2번 모두 오류 0건.

### 9-2. 남은 문제
- 배너는 대기열이 길면 여전히 짧은 반투명 구간(배너당 약 0.15초)이 있다. 등장·사라짐 연출을 없애지 않는 한 0이 될 수 없다.
- 큰 보스에서는 아이콘 줄이 몸 윗부분(갓)에 겹친다. 숫자와 겹치지 않는 대신 고른 위치다.
- 엔진 기본 타격 숫자가 여러 번 쌓이면 화면 위쪽(보스 이름 띠 근처)까지 기둥이 올라간다(엔진 동작, 위치 조정 불가).
- 히어로 궁극기 칼이 공격하는 그림(`summon/attack1` 652×292)과 비숍 이펙트는 크기를 바꾸지 않았다. 잠깐이고 원본 크기라 그대로 둔다.

### 9-3. 원상 복구
- 이번 테스트는 계정 데이터(특성·펫·파티·재화)를 바꾸지 않았다. 디버그 판·무적·몬스터 체력 배율·테스트 배너는 메모리만이라 stop으로 원복(02:46 stop).
- save·maker_clear_logs는 쓰지 않았다. 커밋하지 않았다.

## 10. 특성 효과 실전 확인 (2026-12-16 02:47~02:57, 테스트)

특성 3차 96칸의 효과 키가 코드에서 읽히는지 정적 점검하고, 디버그로 칸을 세팅한 판에서 실제로 작동하는지 확인했다. Maker는 stop → refresh → 10초 → 빌드 오류 0건 → play 순서로 두 번 돌렸다(두 번째는 아래 10-3 수정 반영). 파티는 원래 조합(히어로·바이퍼·비숍), 모든 판은 디버그 판(`DebugStartFloor(1)`, 저장·지급 없음). 스크린샷은 `output/verification/talent_fx_1216/`.

### 10-1. 방법
- 정적 점검: `TalentTable.csv` 96칸의 `EffectKey`(92종, `DefPct`·`DmgReduce`는 두 칸) + `TalentRouteTable.csv` 길 보너스 키(`AtkPct`·`Reroll`·`ExtraPick`·`BreakMeso`·`GoddessUp`·`LowHpAtk` 등)를 `RootDesk/MyDesk/**/*.mlua`에서 `"키"`로 검색(`PlayerTalent` 제외)하고, 각 위치가 `Bonus("키")`·`TalentValue`·`StatusLogic:Bonus` 등 실제 판정에 쓰이는지 읽었다. → **안 쓰이는 키 0개.** 이름 오타·옛 키 누락 없음.
- 실전: `PlayerTalent:DebugTalentSet`으로 길 묶음을 바꿔 판 4번(A~D) + 수정 확인 판(F). 짧게 보기 어려운 효과는 서버 스크립트로 판 상태를 만들어 그 함수를 직접 불렀다(표에 "탐침"으로 표시).
  - A: 운명(한 장 바꾸기·축복 증폭·금빛 축복·축복의 손) + 재물(알뜰 저축·출발 자금·복리 금고) + 가속(기세 타기·폭풍 해방) + 강인(응징의 갑옷) + 회복(어둠의 치유)
  - B: 탐험(보물 지도·수상한 발견·욕심쟁이) + 도박(행운의 알약·운명의 카드·세 장의 행운·벼랑 끝 광기) + 암살(숨통 끊기·그림자 암살) + 회피(옆걸음·한숨 돌리기·허상) + 협공(연계 공격·세 영웅의 맹세)
  - C: 운명(덤 한 번·깨달음의 행운·한 번 더 축복·넓은 축복) + 도박(피의 거래·도발의 포효·도박사의 패) + 가속(질풍 가속) + 강인(꺾이지 않는 의지) + 회복(축복의 방벽)
  - D: 맞수 위반 세트(재물 3단 + 도박 3단)
- 상태이상 길(지속 피해·디버프)은 같은 날 통합 테스트(1-2절)에서 확인한 결과를 옮겨 적었다.

### 10-2. 칸별 결과
"코드만" = 정적 점검으로 판정 코드에서 읽히는 것은 확인했지만 이번에 실전 장면·값을 따로 보지 않음. "판 값 반영" = 판 시작 `[VRF] talent run data`와 `Bonus(키)`에 그 값이 들어간 것까지 확인.

| 칸 | 이름 | 키 | 코드에서 읽는 곳 | 실전 결과 |
|---|---|---|---|---|
| Dot_1_1 | 불씨 키우기 | `BurnLv` | StatusLogic | 통과(12-16 통합 S1·T8) |
| Dot_1_2 | 독샘 | `PoisonLv` | StatusLogic | 통과(통합 S4) |
| Dot_2_1 | 깊은 상처 | `BleedLv` | StatusLogic | 통과(통합 T8·S5) |
| Dot_2_2 | 끈질긴 독 | `PoisonMax` | StatusLogic | 코드만 |
| Dot_3_1 | 진한 고통 | `DotDmg` | TowerRunManager | 통과(통합 T8 값) |
| Dot_3_2 | 긴 고통 | `DotTimePct` | StatusLogic | 코드만 |
| Dot_4_1 | 업화 번짐 (핵심) | `BurnNova` | StatusLogic | 통과(통합 S8) |
| Dot_4_2 | 역병 전이 (핵심) | `PoisonSpread` | StatusLogic | 통과(통합 S9) |
| Hex_1_1 | 무거운 족쇄 | `SlowLv` | StatusLogic | 통과(통합 S3) |
| Hex_1_2 | 기운 빼기 | `WeakLv` | StatusLogic | 통과(통합 S2) |
| Hex_2_1 | 약점 노출 | `VulnLv` | StatusLogic | 코드만 |
| Hex_2_2 | 뇌진탕 | `StunLv` | StatusLogic | 코드만 |
| Hex_3_1 | 약자 사냥 | `HexDmg` | StatusLogic | 코드만 |
| Hex_3_2 | 긴 저주 | `HexTimePct` | StatusLogic | 코드만 |
| Hex_4_1 | 약점 간파 (핵심) | `HexMulti` | StatusLogic | 코드만 |
| Hex_4_2 | 거인 족쇄 (핵심) | `HexBoss` | StatusLogic | 코드만(보스 절반 규칙은 통합 S2) |
| Haste_1_1 | 가벼운 몸놀림 | `CdReduce` | BishopCombat, HeroCombat, JobCombat, TowerRunManager | 코드만 |
| Haste_1_2 | 속도의 알약 | `Speed` | AccountRules, BishopCombat, HeroCombat, JobCombat, TowerRunManager | 판 값 반영(A: Speed=3) |
| Haste_2_1 | 기 모으기 | `UltGainPct` | TowerRunManager | 판 값 반영(B: 5→30) |
| Haste_2_2 | 연타 베기 | `DoubleHit` | TowerRunManager | 코드만 |
| Haste_3_1 | 기세 타기 | `ProcChance` | AccountRules, HeroCombat, TowerRunManager | 판 값 반영(A: 6) |
| Haste_3_2 | 넘치는 기운 | `SkillDmg` | AccountRules, BishopCombat, HeroCombat, JobCombat, TowerRunManager | 코드만 |
| Haste_4_1 | 질풍 가속 (핵심) | `CritCd` | TowerRunManager | **실패→고침→통과** (C·F) |
| Haste_4_2 | 폭풍 해방 (핵심) | `UltReset` | BishopCombat, HeroCombat, JobCombat, TowerRunManager | 통과(A: `talent ult reset job=Hero`) |
| Assassin_1_1 | 날카로운 눈 | `Crit` | AccountRules, HeroCombat, JobCombat, TowerRunManager | 판 값 반영(B: 2) |
| Assassin_1_2 | 갑옷 틈새 | `DefIgnore` | JobCombat, TowerRunManager | 코드만 |
| Assassin_2_1 | 급소 난도질 | `CritDmg` | AccountRules, HeroCombat, JobCombat, TowerRunManager | 코드만 |
| Assassin_2_2 | 기습 | `FirstHitDmg` | AccountRules, TowerRunManager | 코드만 |
| Assassin_3_1 | 숨통 끊기 | `LowHpDmg` | TowerRunManager | 판 값 반영(B: 15) |
| Assassin_3_2 | 거인 사냥 | `EliteDmg` | AccountRules, TowerRunManager | 코드만 |
| Assassin_4_1 | 그림자 암살 (핵심) | `FirstCrit` | TowerRunManager | 판 값 반영(B: Bonus=1), 핵심 배너 통과 |
| Assassin_4_2 | 연쇄 급소 (핵심) | `CritExtra` | TowerRunManager | 코드만 |
| Tough_1_1 | 단단한 체력 | `HpPct` | TowerRunManager | 코드만 |
| Tough_1_2 | 튼튼한 갑옷 | `DefPct` | TowerRunManager | 코드만 |
| Tough_2_1 | 막아내기 | `DmgReduce` | AccountRules, BishopCombat, HeroCombat, JobCombat, PlayerGear, TowerRunManager | 코드만 |
| Tough_2_2 | 기세 꺾기 | `EliteReduce` | TowerRunManager | 코드만 |
| Tough_3_1 | 철벽 방패 | `DefPct` | TowerRunManager | 코드만 |
| Tough_3_2 | 강철 피부 | `DmgReduce` | AccountRules, BishopCombat, HeroCombat, JobCombat, PlayerGear, TowerRunManager | 코드만 |
| Tough_4_1 | 응징의 갑옷 (핵심) | `Thorns` | TowerRunManager | 통과(A 탐침: 반사로 몬스터 124→0) |
| Tough_4_2 | 꺾이지 않는 의지 (핵심) | `LastStand` | TowerRunManager | 통과(C 탐침: 체력 10→819 = 30%) |
| Evasion_1_1 | 옆걸음 | `Evade` | JobCombat, TowerRunManager | 판 값 반영(B: 13.56) |
| Evasion_1_2 | 흐트러뜨리기 | `HighHpReduce` | TowerRunManager | 판 값 반영(B 길 보너스 3) |
| Evasion_2_1 | 느려지는 시간 | `MonSlow` | TowerRunManager | 코드만 |
| Evasion_2_2 | 연막 뿌리기 | `LowHpReduce` | TowerRunManager | 코드만 |
| Evasion_3_1 | 그림자 방벽 | `Bulwark` | TowerRunManager | 코드만 |
| Evasion_3_2 | 한숨 돌리기 | `EvadeHeal` | TowerRunManager | 통과(B: `talent evade heal pct=3` 여러 번) |
| Evasion_4_1 | 그림자 반격 (핵심) | `EvadeCounter` | JobCombat, TowerRunManager | 코드만 |
| Evasion_4_2 | 허상 (핵심) | `HitNullify` | TowerRunManager | 판 값 반영(B: 15), 핵심 배너 |
| Recover_1_1 | 처치 회복 | `KillHeal` | TowerRunManager | 코드만 |
| Recover_1_2 | 생명 흡수 | `LifestealPct` | TowerRunManager | 코드만 |
| Recover_2_1 | 정비 시간 | `ClearHeal` | TowerRunManager | 코드만 |
| Recover_2_2 | 생명력 증폭 | `HealRecv` | BishopCombat, PlayerGear, TowerRunManager | 코드만 |
| Recover_3_1 | 승리의 숨결 | `BossHeal` | TowerRunManager | 코드만 |
| Recover_3_2 | 응급 약제 | `HitHeal` | TowerRunManager | 코드만 |
| Recover_4_1 | 어둠의 치유 (핵심) | `CritHeal` | TowerRunManager | 통과(A 탐침: +49 = 3265×1.5%) |
| Recover_4_2 | 축복의 방벽 (핵심) | `HitShield` | TowerRunManager | 통과(C 탐침: 보호막 219 = 2733×8%) |
| Counter_1_1 | 앞줄 지키기 | `FrontLine` | TowerRunManager | 통과(통합 T8 값) |
| Counter_1_2 | 뒷줄 저격 | `BackLine` | TowerRunManager | 코드만 |
| Counter_2_1 | 치유의 오라 | `HealerAlly` | TowerRunManager | 통과(통합 T8 값) |
| Counter_2_2 | 결사의 눈 | `NoHealer` | TowerRunManager | 코드만 |
| Counter_3_1 | 연계 공격 | `LinkDmg` | TowerRunManager | 판 값 반영(B: 15) |
| Counter_3_2 | 합동 수련 | `EvenGrowth` | TowerRunManager | 코드만(삼위일체와 같은 함수) |
| Counter_4_1 | 최후의 일타 (핵심) | `FinalDouble` | TowerRunManager | 통과(통합 T9 배너·값) |
| Counter_4_2 | 세 영웅의 맹세 (핵심) | `Trinity` | TowerRunManager | 통과(B: 공격력 10→35, 궁극기 충전 5→30, "삼위일체" 배너는 클라이언트 로그만) |
| Wealth_1_1 | 알뜰 저축 | `InterestMax` | TowerRunManager | 통과(A: 이자 상한 10+3) |
| Wealth_1_2 | 출발 자금 | `StartMeso` | TowerRunManager | 통과(A: 판 시작 메소 반영, 값 8) |
| Wealth_2_1 | 잔돈 줍기 | `StageMeso` | TowerRunManager | 코드만 |
| Wealth_2_2 | 금빛 손길 | `GoldMesoPct` | TowerRunManager | 판 값 반영(A 길 보너스 10) |
| Wealth_3_1 | 황금 돼지 | `PiggyBigUp` | TowerRunManager | 판 값 반영(D: 6) |
| Wealth_3_2 | 장사 수완 | `ShopXpUp` | AccountRules, TowerRunManager | 코드만 |
| Wealth_4_1 | 개업 대박 (핵심) | `OpenSale` | TowerRunManager | 코드만 |
| Wealth_4_2 | 복리 금고 (핵심) | `Compound` | TowerRunManager | 통과(A: `cap=26` = (10+3)×2) |
| Gamble_1_1 | 피의 거래 | `BloodPrice` | TowerRunManager | 판 값 반영(C: 클리어 회복 감소 5%p) |
| Gamble_1_2 | 행운의 알약 | `GoldStageUp` | TowerRunManager | 판 값 반영(B: 5) |
| Gamble_2_1 | 도발의 포효 | `TrialMore` | TowerRunManager | 통과(C 탐침: 추가 붉은 길 ",17") |
| Gamble_2_2 | 운명의 카드 | `GoldLuck` | TowerRunManager | 판 값 반영(B: 5) |
| Gamble_3_1 | 핏빛 전리품 | `TrialMesoUp` | TowerRunManager | 코드만 |
| Gamble_3_2 | 세 장의 행운 | `GoldTripleUp` | TowerRunManager | 판 값 반영(B: 15), 맞수 잠금 확인(D) |
| Gamble_4_1 | 벼랑 끝 광기 (핵심) | `EdgeGold` | TowerRunManager | 통과(B: `edge check hit=true`→`edge gold`, 황금 진열 화면 B01. "아슬아슬" 배너는 클라이언트 로그만) |
| Gamble_4_2 | 도박사의 패 (핵심) | `MysteryLuck` | TowerRunManager | 통과(C 탐침: 도박꾼 성공 70→80%) |
| Break_1_1 | 덤 한 번 | `FreeReroll` | TowerRunManager | 통과(C: 무료 6회, 상점 리롤 `left=5`, 리롤 가격 0 표시) |
| Break_1_2 | 카드 바꿔치기 | `RerollOne` | TowerRunManager | 통과(A: 카드 한 장 `SharpEyes->Bargain`, 다시 뽑기 4→3) |
| Break_2_1 | 깨달음의 행운 | `BreakBoth` | TowerRunManager | 판 값 반영(C: 15) |
| Break_2_2 | 축복 증폭 | `BlessPower` | TowerRunManager | 통과(A: 축복 수치 ×1.6, 카드 표시 +32%) |
| Break_3_1 | 한 번 더 축복 | `BlessExtraStage` | TowerRunManager | 통과(C 탐침: 21스테이지 `hit=true`) |
| Break_3_2 | 금빛 축복 | `BlessGold` | TowerRunManager | 통과(A: `bless gold hit=true`→클리어 `bless gold used`, 황금 진열) |
| Break_4_1 | 넓은 축복 (핵심) | `BlessFour` | TowerRunManager | 통과(C: 축복 4장, 다시 뽑기 뒤에도 4장) |
| Break_4_2 | 축복의 손 (핵심) | `BlessDouble` | TowerRunManager | 통과(A: 첫 장 뒤 남은 2장 가운데 정렬, 두 번째 고르기) |
| Explore_1_1 | 단골손님 | `ShopDiscount` | TowerRunManager | 판 값 반영(B 길 보너스 5) |
| Explore_1_2 | 호기심 | `MysteryUp` | TowerRunManager | 판 값 반영(B 길 보너스 5) |
| Explore_2_1 | 감정안 | `ShopEpic` | TowerRunManager | 코드만 |
| Explore_2_2 | 수상한 발견 | `MysteryGain` | TowerRunManager | 판 값 반영(B: 60, 메소 상자 33→46) |
| Explore_3_1 | 보물 지도 | `TreasureExtra` | TowerRunManager | 통과(B: 9 외에 16도 보물 방 `mapAt=16`) |
| Explore_3_2 | 장비 감정 | `FloorGearEpic` | TowerRunManager | 코드만 |
| Explore_4_1 | 보물 포탈 (핵심) | `TreasurePortal` | TowerRunManager | 코드만 |
| Explore_4_2 | 욕심쟁이 (핵심) | `TreasureTwo` | TowerRunManager | 통과(B: `treasure two keep left=2`→`again`, 남은 상자 2개 열린 채 다시 고르기) |

규칙 칸 중 요청된 길별 4단 2칸 확인 현황: 운명 4/4단(넓은 축복·축복의 손 + 한 장 바꾸기·덤), 재물(복리·알뜰 저축), 도박(벼랑 끝 광기·도박사의 패, 황금 진열 확률 값), 탐험(욕심쟁이·보물 지도), 협공(세 영웅의 맹세·연계 공격 값), 회피(한숨 돌리기·허상 값), 가속(질풍 가속·폭풍 해방), 암살(그림자 암살 값·숨통 끊기 값), 강인(응징의 갑옷·꺾이지 않는 의지), 회복(어둠의 치유·축복의 방벽). 암살 `CritExtra`(연쇄 급소)와 탐험 `TreasurePortal`(보물 포탈)은 이번에 실전으로 보지 못했다.

### 10-3. 고친 것 (작은 수정)
| 문제 | 원인 | 고친 방법 | 확인 |
|---|---|---|---|
| 가속 4단 핵심 **질풍 가속(CritCd)** 이 아무 효과가 없었다 | `TowerRunManager.OnPlayerCrit`가 `ReduceCooldowns`로 판 관리자의 옛 쿨타임 표(`self._T.cd`)만 줄였다. 지금 스킬 쿨타임은 직업 전투 컴포넌트(`HeroCombat`·`JobCombat`·`BishopCombat`의 `h._T.cd`)에 있어 관리자 표는 비어 있다. 수정 전 탐침: `mgrcd=` 비어 있음, 히어로 `H22=2.57 → 2.57`(그대로) | `OnPlayerCrit`에서 치명타를 낸 캐릭터(`_T.hitSrc.actor`, 없으면 메인)의 `HeroOf(...)._T.cd`도 `CritCd`초 줄인다(옛 표 감소도 그대로 둠) | refresh 빌드 오류 0, 수정 뒤 `[TFXF1] critCd=0.15 main H22=7.77,H06=3.42,H09=3.42 -> H22=7.62,H06=3.27,H09=3.27` |
- 파일: `RootDesk/MyDesk/Tower/TowerRunManager.mlua` `OnPlayerCrit` (9줄).

### 10-4. 맞수 규칙과 판 효과 (D)
| 경우 | 결과 | 근거 |
|---|---|---|
| 맞수 위반을 디버그로 만든 직후 판 시작 | 두 길 3단 효과가 **모두 들어감** | `LockReason Gamble_3_2=err_rival`인데 판 값 `PiggyBigUp=6`, `GoldTripleUp=15` |
| 재접속(stop/play) 뒤 판 시작 | 나중 길(도박) 3단이 환급되고 효과 없음 | `[VRF] talent refund rival Gamble_3_2`, 판 값 `PiggyBigUp=6 triple=0` |
- 판단: 실제 플레이에서는 `DoTalentUp`이 맞수·해금을 막고 접속할 때 `FixLocked`가 다시 정리하므로 잠긴 칸 효과가 판에 들어갈 길이 없다. 디버그(`DebugTalentSet`)로만 생기는 상태라 고치지 않고 기록만 한다. (`TalentRunData`는 잠금 검사를 하지 않으므로, 표가 바뀌어 잠금 조건이 달라지는 경우도 접속 시 `FixLocked`에 기댄다.)

### 10-5. 화면 (스크린샷)
| 파일 | 내용 | 판단 |
|---|---|---|
| `A01_bless_offer_start.png` | 축복 3장, 카드마다 한 장 바꾸기 버튼, "다시 뽑기 (4)", 축복 증폭(+32%) | 자연스러움 |
| `A02_reroll_one_slot2.png` | 가운데 카드만 바뀜(매의 눈→흥정꾼), "다시 뽑기 (3)" | 자연스러움 |
| `A03_bless_double_first.png` | 축복의 손: 첫 장 뒤 남은 2장이 가운데로 모여 다시 고르기 | 자연스러움 |
| `A05_core_banner.png` | 금빛 축복으로 첫 클리어 진열 황금 + "황금 진열" 배너(스테이지 띠 밑) | 자연스러움 |
| `B01_edge_gold.png` | 벼랑 끝 광기: 체력 20%로 클리어 → 황금 진열 | 자연스러움 |
| `B03_treasure_offer.png` / `B04_treasure_two_second.png` | 보물 상자 3택 → 욕심쟁이로 남은 2개가 열린 채 다시 고르기 | 어색함 메모 ② |
| `C01_bless_four.png` | 넓은 축복 4장, 카드가 화면 안에 들어오고 겹치지 않음 | 자연스러움 |
| `C02_free_reroll.png` | 덤 한 번: 리롤 가격 0(초록) | 메모 ③ |
| `A04`·`A06`·`B02`·`B05` | 전투 중 화면(배너가 이미 지나간 순간) | — |

### 10-6. 어색한 점·남은 문제
1. (낮음) 축복 화면의 "다시 뽑기 (n)" 버튼이 아래 상점 카드 줄 위(화면 y 약 680)에 떠 있다. 상점이 어둡게 깔려 있어 막히지는 않지만 카드 이름 위에 겹친다(`A01`·`C01`).
2. (낮음) 욕심쟁이 두 번째 고르기에서 열린 상자 카드에 이름·그림만 있고 아래 설명 칸이 비어 있다(`B04`). 빈 회색 칸이 미완성처럼 보인다.
3. (낮음) 덤 한 번으로 남은 무료 리롤 횟수(이번엔 6→5)가 화면에 숫자로 보이지 않고 가격 0만 보인다.
4. (참고) "아슬아슬"·"삼위일체"·핵심 특성 배너는 클라이언트 로그(`[VRF] rule banner 아슬아슬`, `rule banner 삼위일체`, `rule banner 세 영웅의 맹세`)로만 확인했다. 배너가 1.6초 안팎이라 스크린샷 타이밍을 놓쳤다(핵심 배너 화면은 같은 날 8-1절 `R1_A_core_banner.png`에 있음).
5. (참고) 실전 미확인: 연쇄 급소(`CritExtra`), 보물 포탈(`TreasurePortal`), 개업 대박(`OpenSale`), 장사 수완(`ShopXpUp`), 깨달음의 행운 실제 발동(`BreakBoth`, 값만), 디버프 길 4단(`HexMulti`·`HexBoss`), 그 밖에 표의 "코드만" 칸. 모두 판정 코드에서 읽히는 것은 정적으로 확인했다.
6. 오류: 이번 회차 `attempt to` 0건, 새 `LEA-` 0건(남은 2건은 02:12·02:22 이전 기록). 빌드 오류 0건(refresh 2번).

### 10-7. 원상 복구 (02:56:57)
| 항목 | 테스트 중 바꾼 값 | 복구 | 확인 |
|---|---|---|---|
| 특성(OrbisTalentV2) | 시작 원문 `<none>` → 세트 A·B·C·D·F 저장 | `DebugTalentRestore("<none>")` | `[TFXZ] restored raw=<none>` |
| 파티 | 바꾸지 않음 | — | `party=Viper,Bishop`(시작과 같음) |
| 펫·닉네임·재화 | 바꾸지 않음(디버그 판이라 소모·지급 없음) | — | — |
| 일일 랭킹 | 탑으로 바로 이동할 때 첫 판(A, 02:48)과 재접속 뒤 첫 판(02:56)은 일반 판으로 시작돼 도달 기록을 보냈다 | 오늘 기록(p=105)보다 낮아 무시됨 | `[VRF] rank lower p ignored p=101~104 best=105` |
| 판 디버그 값(무적·`MysteryLuck` 디버그 보너스·스테이지 번호) | 판 메모리만 | stop으로 원복 | — |
- Maker는 02:57에 stop 했다. save·maker_clear_logs는 쓰지 않았다. 커밋하지 않았다.

## 11. 4차 수정 (2026-12-16 03:00~03:06, 개발자)

10-6절 남은 문제 1~3과 10-4절 맞수 판 효과를 고쳤다. Maker: 마지막 로그 02:56 확인 → stop → refresh → 10초 → 빌드 오류(error) 0건 → play. 스크린샷 `output/verification/fix3_1216/` (전 = 10절 스크린샷 복사본, 후 = 이번 실측).

| # | 문제 | 고친 방법 | 확인 | 스크린샷 (전 → 후) |
|---|---|---|---|---|
| 1 | 축복 화면 "다시 뽑기 (n)"가 아래 상점 카드 줄 위에 겹침 | 버튼을 공용 **파랑 medium(280×80)** 으로 맞추고(특수 기능), 제목이 없는 화면(축복·보물)에서는 **카드 묶음 위**(1920×1080 기준 화면 위에서 약 170~250px, 시스템 버튼 영역 밖)로 옮김. 4장일 때는 기존처럼 카드 묶음 가운데로 함께 밀림. 제목(LIMIT BREAK)이 있는 스킬 카드 화면은 예전 자리 그대로(`RerollTitleY`) | `[VRF] tarot layout ... rerollY=380`. 3장·4장 모두 카드·상점 줄과 겹치지 않음 | `F1_bless_reroll_before.png` → `F1_bless_reroll_after.png`, `F1_bless_four_before.png` → `F1_bless_four_after.png` |
| 2 | 욕심쟁이 두 번째 고르기에서 열린 상자 카드 설명 칸이 빔 | 열린 상자 카드(`chestopen`)와 상자 공개 화면에서 설명 칸에 보상 내용을 넣음(`TreasureDescs`: 메소 획득 / 축복 1장 고르기 / 장비 1개 / 체력 모두 회복·최대 체력 +5% / 여신의 깃털 획득). 공개 때 흐리게 한 이름·설명 알파는 다음 카드 화면에서 1로 되돌림 | `[VRF] treasure face open slot=2 kind=meso desc=메소 획득`, `slot=3 kind=gear desc=장비 1개` | `F2_treasure_second_before.png` → `F2_treasure_second_after.png` |
| 3 | 덤 무료 리롤 남은 횟수가 안 보임(가격 0만) | 무료 리롤이 남아 있으면 리롤 가격 자리에 **초록 "×n"**(남은 무료 횟수), 동전 아이콘 숨김. 돌파 상점의 "×n" 표기와 같음. 무료 리롤이 끝나면 원래 가격·동전 | `ShopFreeLeft=6` → 리롤 버튼 "×6"(초록) | `F3_free_reroll_before.png` → `F3_free_reroll_after.png` |
| 4 | 맞수 위반 상태로 판을 시작하면 두 길 3단 효과가 다 들어감 | `PlayerTalent.TalentRunData`가 저장 레벨을 복사해 `FixLocked`와 같은 규칙(맞수 → 짝 → 해금)으로 거른 값만 판에 넘김. 공용 함수 `PruneLevels(lv, tag)`로 묶었고 `FixLocked`도 이 함수를 씀. 판 시작에서 저장 데이터는 바꾸지 않음(접속 때 `FixLocked`가 정리) | 재물 3단 + 도박 3단 세트로 판 시작: `[VRF] talent run skip rival Gamble_3_2` → `talent run data ... PiggyBigUp=6 ...` (**GoldTripleUp 없음**) | — (로그) |

- 오류: 이번 회차 클라이언트 `attempt to` 0건(서버는 내 탐침 스크립트 실수 1건만, 게임 코드 아님). 빌드 오류 0건.
- 알려진 한계: 스킬 카드·돌파 카드처럼 제목(LIMIT BREAK)이 보이는 화면에서는 "다시 뽑기"가 예전 자리(화면 아래쪽)에 남는다. 상점 판에서는 돌파가 하단 상점으로 가서 이 화면이 거의 나오지 않는다.
- 디버그 흐름: 탑 이동 직후 `PickBless(1)`를 바로 부르면 10절과 같이 `WAIT stage=1`로 멈춤 → `DebugStartFloor(1)` 후 3초 타이머로 `PickBless(1)` 하면 정상.

### 11-1. 바꾼 파일
- `RootDesk/MyDesk/Tarot/TarotLogic.mlua`: `RerollTopY`(380)·`RerollTitleY`(−345)·`TreasureDescs` 속성, `FillChoice` 버튼 y 자리·이름/설명 알파 되돌림, `SetTreasureDesc` 추가, `ShowTreasureFace`·`ShowTreasureReward`·`FillChestCard` 설명 칸 처리.
- `ui/TarotUI.ui` (빌더 `.builder-work/fix3_1216/tarot_reroll.cjs --write`, 멱등): `Choice/Reroll` 280×80 공용 파랑 medium 4상태, 기본 자리 (0, 380), 글자 칸 248×60·글자 30.
- `RootDesk/MyDesk/Tower/RunShopUILogic.mlua`: 무료 리롤 "×n" 표시·동전 숨김, `[VRF] shop free reroll view` 로그.
- `RootDesk/MyDesk/Character/PlayerTalent.mlua`: `PruneLevels` 추가, `FixLocked`·`TalentRunData`가 사용.

### 11-2. 원상 복구 (03:05:36)
| 항목 | 테스트 중 바꾼 값 | 복구 | 확인 |
|---|---|---|---|
| 특성(OrbisTalentV2) | 시작 원문 `<none>` → 탐험·덤·재물·도박 세트 | `DebugTalentRestore("<none>")` | `[FX3Z] restored raw=<none>` |
| 일일 랭킹 | 탑 이동 첫 판(일반 판)이 도달 기록 전송 | 오늘 기록보다 낮아 무시 | `[VRF] rank lower p ignored p=101 best=105` |
| 판 디버그 값(무적·`BlessFour` 디버그 보너스·다시 뽑기 3회·보물 방 탐침) | 판 메모리만 | stop으로 원복 | — |
- 파티·펫·닉네임·재화는 바꾸지 않았다(디버그 판). save·maker_clear_logs는 쓰지 않았다. Maker는 03:06에 stop 했다. 커밋하지 않았다.

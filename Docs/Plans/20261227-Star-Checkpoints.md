# 별 = 구간 도달 (2026-12-27 사용자 확정)

사용자 요청: "별 보상을 바꾸자. 특정 스테이지에 진입해서 잘라서 … 그 분기를 기준으로 해당 층에서 더 어렵게 하고, 자체 별 클리어로 보상을 주고, 누적 별 보상도 좀 더 크게" → 초안 제시 뒤 "1-10, 1-20, 1-30으로 해줘"로 확정.

## 1. 규칙

| 별 | 조건 | 구간 | 맵 |
|---|---|---|---|
| ★1 | 그 층 10스테이지(정예) 클리어 | 1~10 쉬움 | 맵 1 |
| ★2 | 20스테이지(정예) 클리어 | 11~20 보통 | 맵 2 |
| ★3 | 30스테이지(보스) 클리어 = 층 클리어 | 21~30 어려움 | 맵 3 |

- 층은 30스테이지 그대로(맵 3개 × 10, 5배수 정예, 30 보스). 구간 경계가 맵 경계와 같다.
- 옛 조건(층 클리어 / 제한 시간 `StarTimeLimit` / 남은 체력 `StarHpRatio`)은 폐지한다. 관련 설정·코드·미션 글·툴팁을 없앤다.
- 별은 **도달 즉시 기록**한다(10·20·30 스테이지를 클리어한 순간 서버가 기록·저장). 그 뒤 전멸해도 남는다. 층별 기록은 "가장 높은 별"(0~3)이다.
- 결과 화면: 클리어(★3)면 "<지역> 클리어", 중간 전멸이면 "<지역> ★N"(N≥1) 또는 "<지역> 도전 실패"(N=0). 별 3개 아래 값은 "10", "20", "30"(도달 스테이지)로 바꾸고, 이번 판에 새로 딴 별은 지금처럼 반짝이는 별 + 초록 글자, 예전에 딴 별은 금색, 못 딴 별은 회색. 별 툴팁 = "N스테이지 클리어".
- 전투 중: 10·20 스테이지를 깨서 별을 따면 화면에 짧게 알린다(기존 안내 띠·토스트 재사용, 새 화면 금지).

## 2. 구간 난이도 (계단)

- 지금: 층 안 배율 = `1 + (LastStageStatMul-1) × 진행도^StageMulPow`(체력·공격), 공격력만 추가로 `StageAtkLast`까지 직선.
- 바꿈: 위 곡선은 유지하되 **구간 배율**을 곱한다. `RunConfig`에 `StarSegHpMul`·`StarSegAtkMul`("1|a|b" 형식, 구간 1·2·3)을 두고 11스테이지·21스테이지에서 계단처럼 오른다. 첫 값은 체력 `1|1.25|1.6`, 공격 `1|1.3|1.7`에서 시작해 아래 목표에 맞게 조정한다. 곡선(`StageMulPow`·`StageAtkLast`)도 필요하면 함께 조정한다.
- 목표(1층, 오토, 상점에서 직접 산 장비만, 판 밖 성장 없는 1레벨 계정): **★1은 대체로 딴다(10 통과), 20 전에 실패한다.** ★2·★3은 계정 성장이 필요하다.
- 측정은 짧게: 1레벨 계정 1층 오토 2판만. 긴 밸런스 측정은 하지 않는다(사용자가 직접 플레이).

## 3. 다음 층 해금

- **★3(30스테이지 보스 클리어 = 층 클리어)에서 다음 층이 열린다**(사용자 확정 2026-12-27 "다음층은 마지막 3별에서 열리도록"). 지금의 해금 조건(층 클리어)과 같으므로 해금 로직은 바꾸지 않는다.
- "층 클리어"를 조건으로 쓰는 다른 곳(탑 장비 등장 층, 퀘스트, 랭킹, 첫 클리어 보상, 휴식 보상 기준 층 등)도 그대로 ★3 기준이다. 옛 별 조건(시간·체력)에 기대던 곳이 있는지만 전수 확인해 보고한다.

## 4. 별 첫 달성 보상 — 다이아로 통일 (사용자 확정 2026-12-27 2차)

사용자: "1,2,3 별 보상은 다이아로 통일하고 누적 별 보상만 다이아 + 추가 보상". 앞선 구현(★3에 탑의 열쇠, 기존 층 첫 클리어 보상 별도 유지)은 "너무 막 했다 / 콘텐츠 해금에 맞춰야 / 보상이 다 같다"는 지적으로 폐기.

- 층마다 각 별을 처음 딸 때 **다이아만** 한 번 지급한다. 열쇠 등 다른 재화는 주지 않는다(`StarFirstKey` 삭제).
- 수량(`RunConfig`): `StarFirstDia` = "20|50|200", `StarFirstDiaPerFloor` = "2|4|40" (별마다 층 번호 × 값 추가, 내림). 1층 = 22 / 54 / 240, 25층 = 70 / 150 / 1200.
- **기존 층 첫 클리어 보상은 없앤다**: 다이아(`FirstClearDiaBase`·`FirstClearDiaPerFloor`)는 ★3 다이아로 합쳐졌고(같은 수량), 2층마다 주던 블랙 큐브(`FirstClearBlackEvery`)·펫 뽑기권(`FirstClearEvery`·`FirstClearTickets`)은 콘텐츠가 열리기 전에 나가던 보상이라 삭제한다(누적 별 상자의 추가 보상으로 옮김). 이미 첫 클리어 보상을 받은 층은 ★3 다이아를 다시 주지 않는다(옛 장부 유지 또는 변환된 ★3에는 보상 없음).

## 5. 누적 별 보상 — 다이아 + 추가 보상 1종

- 별 15개마다 상자 1개(구조·화면 그대로). 상자마다 **다이아 600 + 추가 보상 1종**. 지금의 5종 한꺼번에 지급(다이아·깃털·블랙 큐브·플래티넘 큐브·펫 뽑기권)은 없앤다.
- 추가 보상은 상자 번호로 정하고, 상자마다 달라 "다른 보상" 느낌을 준다. 상자 k는 별 15k개가 필요해 최소 5k층 근처까지 온 계정이므로 콘텐츠 해금 순서(탑 장비 2층·펫 12층·축복 15층·큐브 20층)에 맞춘다.

| 상자 | 필요 별 | 추가 보상 | 관련 콘텐츠(해금 층) |
|---|---|---|---|
| 1 | 15 | 탑의 열쇠 3 | 유물·탑 장비(처음·2층) |
| 2 | 30 | 탑의 열쇠 5 | 〃 |
| 3 | 45 | 펫 뽑기권 10 | 펫(12층) |
| 4 | 60 | 여신의 깃털 70 | 축복(15층) |
| 5 | 75 | 블랙 큐브 6 | 큐브(20층) |
| 6 | 90 | 플래티넘 큐브 2 | 큐브(20층) |
| 7 이후 | 15씩 | 3→4→5→6 순서로 반복 | |

- 받는 순간 그 콘텐츠가 아직 안 열린 계정이면 추가 보상을 **탑의 열쇠 3**으로 바꿔 준다(열리지 않은 콘텐츠의 재화는 주지 않는다).
- 표는 데이터로 둔다(새 CSV를 만들기 어렵으면 `RunConfig`의 `StarChestExtra` = "key:3|key:5|petticket:10|feather:70|blackcube:6|platinum:2", `StarChestExtraLoopFrom` = 3, `StarChestDia` = 600). 기존 `SectionLastDia`·`SectionBlack`·`SectionPlatinum`·`SectionTickets`·`StarChestFeathers` 등 흩어진 값은 정리한다.
- 누적 별 보상 창(`ui/StarRewardUI`)의 줄마다 보상 칸은 다이아 + 추가 보상 2칸만 보인다(나머지 칸 숨김). 결과 화면의 상자 툴팁도 같은 내용.

## 6. 기존 기록

- 저장 키 `OrbisStar`의 옛 별 기록(옛 조건 3비트)은 새 규칙과 뜻이 다르다. 출시 전이므로 **변환 규칙**: 옛 기록에 "층 클리어" 비트가 있으면 ★3, 없으면 0. 저장 형식 버전을 올려 한 번만 변환한다. 누적 별 수령 기록은 유지한다.

## 7. 완료 조건

| # | 조건 |
|---|---|
| 1 | 10·20·30 스테이지 클리어 순간 별이 기록·저장되고 첫 달성 보상이 한 번만 지급된다 |
| 2 | 10 통과 뒤 전멸하면 결과 화면에 ★1이 나오고 기록이 남는다 |
| 3 | 11·21 스테이지에서 몬스터 체력·공격 배율이 계단으로 오른다(로그로 확인) |
| 4 | 다음 층은 ★3(층 클리어)에서 열린다(기존과 같음) |
| 5 | 옛 조건(시간·체력) 글자·코드·설정이 남지 않는다 |
| 6 | 별 첫 달성 보상은 다이아만, 누적 별 상자는 다이아 600 + 상자별 추가 보상 1종(안 열린 콘텐츠면 열쇠로 대체), 기존 층 첫 클리어 보상은 없다 |
| 7 | 옛 별 기록이 규칙대로 변환된다 |
| 8 | 빌드 오류 0건, CSV 검사 통과 |

## 8. 구현 기록 (2026-12-27, 2차 확정 반영 · Maker 확인 전)

Maker 반영·실행 확인·난이도 측정은 하지 않았다(오케스트레이터가 한다). mlua 진단 오류 0건, `tools/check_csv.py` 통과, 화면 빌드 검사(ui_lint 오류 0)까지 확인.

### 8.1 바꾼 파일
| 파일 | 내용 |
|---|---|
| `Tower/TowerRunManager.mlua` | 속성 `StarStages`·`StarSegHpMul`·`StarSegAtkMul`·`StarFirstDia`·`StarFirstDiaPerFloor`(둘 다 "a\|b\|c" 글자)·`StarBannerIcon`, Sync `ResultStarRun`. 함수 `StarListVal`·`StarSegOf`·`StarOfStage`·`StarSegMul`·`StarBits`·`StarCheckpoint`(첫 달성 보상 = 다이아만), 디버그 `DebugClearStage`. 스테이지 클리어 직후 `StarCheckpoint(isBoss)` 호출. 옛 별 판정(시간·체력)·`StarTimeLimit`·`StarHpRatio` 삭제. 전멸 결과 `ResultStarsNow`. 몬스터 체력·공격력에 `StarSegMul`. **보스 처치 때 부르던 층 첫 클리어 다이아 지급 삭제.** 심연 `AbyssClear` 의 추가 드롭 기본값 0 |
| `Engrave/PlayerEngrave.mlua` | `StarVersion` 2, `LoadStars` 옛 기록 변환, `StarLevel`·`RecordStarLevel`. **누적 별 상자**: 속성 `StarChestDia`·`StarChestExtra`·`StarChestExtraLoopFrom`·`StarChestSwap`, 공용 함수 `StarChestCfg`(RunConfig 읽기)·`StarChestReward(번호, 지금 해금 반영)`·`StarChestUnlockId`·`StarChestKindName`·`StarChestText`, 서버 `StarChestGrant`·`ClaimStarUpTo`(그 자리에서 지급), 디버그 `DebugStarSet`·`DebugStarChest`·`DebugStarOldSave`. 삭제: `StarChestFeathers`·`StarChestSectionBase`·`SectionData`(Sync)·`SectionSize`·`SectionBooks`·`SectionFeathers`·`SectionStars`·`RequestClaimSection` |
| `Character/PlayerRoster.mlua` | `AddStarDiamonds(n, why)`(why = first·chest). 삭제: `FirstClearDia`·`GrantFirstClearDiamonds`·`GrantSectionDiamonds`·`DebugSetRewardMarks`·`DebugCheckSection` |
| `Character/PlayerGear.mlua` | 삭제: `CheckCubeRewards`(층 첫 클리어 블랙 큐브·별 상자 큐브 소급)와 그 호출 |
| `Character/PlayerPet.mlua` | `CheckPetRewards` 는 펫 해금 선물(처음 뽑기권)만 남김. 층 첫 클리어·별 상자 뽑기권 소급 삭제 |
| `Tower/ResultPopupLogic.mlua` | 별 아래 값 "10·20·30", 제목 "<지역> ★N", 별 색 규칙, 툴팁 "★N · N스테이지 클리어". 보상 칸의 탑의 열쇠(`RunKeys`)는 층 클리어 때 확률로 받은 것만. 잠긴 상자 툴팁 = 조건 + 다음 상자 보상(`StarChestText`). 안 쓰는 `SectionSize`·`SectionThresholds`·`SectionKeyBase`·`Threshold` 삭제 |
| `Lobby/RegionSelectLogic.mlua` | 별 툴팁 3줄, 수령 안내 글은 서버 글 그대로(`ClaimText`) |
| `Lobby/StarRewardLogic.mlua` | 줄마다 보상 2칸(다이아 + 추가 보상, `Rewards(상자 번호)` = `PlayerEngrave.StarChestReward`), 남는 칸 숨김, 대체된 보상은 툴팁에 사유, 열쇠 아이콘 `IconKey` |
| `Tower/BattleHUDLogic.mlua` | 보상 상자 갱신 키에 `RunKeys` |
| `Data/RunConfig.csv` | 8.2 |
| `Data/CharConfig.csv`·`GearConfig.csv`·`PetConfig.csv` | 8.2 삭제 키 |
| `Data/AbyssConfig.csv` | `DropStar3` 0 |
| `ui/ResultPopup` · `ui/LobbyUI` | 꺼진 채 남아 있던 옛 조건 글자 10곳을 비움. 빌드 `.builder-work/star_checkpoints/build.cjs --write`(멱등) |
| `ui/StarRewardUI` | 줄마다 `R2`~`R4` 숨김(엔티티는 그대로). 빌드 `.builder-work/star_chest_two/build.cjs --write`(멱등, 닫기 버튼 48×48 확인만 하고 건드리지 않음). 화면을 다시 만드는 `stage_select_fix/build_star_popup.cjs` 는 돌리지 않는다 |

### 8.2 설정 값
RunConfig (속성 기본값과 같음)
| 키 | 값 | 뜻 |
|---|---|---|
| `StarStages` | `10\|20\|30` | 별 스테이지. 마지막 값 = 층의 마지막 스테이지(보스) |
| `StarSegHpMul` | `1\|1.25\|1.6` | 구간 1·2·3 몬스터 체력 배율 |
| `StarSegAtkMul` | `1\|1.3\|1.7` | 구간 1·2·3 몬스터 공격력 배율 |
| `StarFirstDia` | `20\|50\|200` | 별 첫 달성 다이아(★1·★2·★3) |
| `StarFirstDiaPerFloor` | `2\|4\|40` | 별마다 내림(층 × 값) 다이아 추가 |
| `StarChestDia` | `600` | 누적 별 상자 1개의 다이아 |
| `StarChestExtra` | `key:3\|key:5\|petticket:10\|feather:70\|blackcube:6\|platinum:2` | 상자 번호별 추가 보상 1종(종류:수량) |
| `StarChestExtraLoopFrom` | `3` | 목록이 끝나면 이 번호 상자부터 반복 |
| `StarChestSwap` | `key:3` | 안 열린 콘텐츠의 재화 대신 주는 보상 |

삭제한 키
| 파일 | 키 |
|---|---|
| RunConfig | `StarFirstKey` (앞서 `StarTimeLimit`·`StarHpRatio`) |
| CharConfig | `FirstClearDiaBase`·`FirstClearDiaPerFloor`·`SectionLastDia`·`SectionLastTier` |
| GearConfig | `FirstClearBlackEvery`·`SectionBlack`·`SectionPlatinum`·`SectionLastTier` |
| PetConfig | `FirstClearEvery`·`FirstClearTickets`·`SectionTickets`·`SectionLastTier` |

층별 별 첫 달성 다이아
| 층 | ★1 | ★2 | ★3 | 합 |
|---|---|---|---|---|
| 1 | 22 | 54 | 240 | 316 |
| 10 | 40 | 90 | 600 | 730 |
| 25 | 70 | 150 | 1,200 | 1,420 |

상자별 보상(구현 값)
| 상자 | 필요 별 | 다이아 | 추가 보상 | 해금 판정 Id | 안 열렸으면 |
|---|---|---|---|---|---|
| 1 | 15 | 600 | 탑의 열쇠 3 | 없음 | — |
| 2 | 30 | 600 | 탑의 열쇠 5 | 없음 | — |
| 3 | 45 | 600 | 펫 뽑기권 10 | `Pet` | 탑의 열쇠 3 |
| 4 | 60 | 600 | 여신의 깃털 70 | `Grace` | 탑의 열쇠 3 |
| 5 | 75 | 600 | 블랙 큐브 6 | `Cube` | 탑의 열쇠 3 |
| 6 | 90 | 600 | 플래티넘 큐브 2 | `Cube` | 탑의 열쇠 3 |
| 7·8·9·10 … | 105부터 15씩 | 600 | 3·4·5·6번과 같은 순서로 반복 | 같음 | 같음 |

난이도는 `StarSegHpMul`·`StarSegAtkMul`(필요하면 `StageMulPow`·`StageAtkLast`)만 고치면 된다. 코드 수정 없음.

### 8.3 저장 형식
- `OrbisStar` = `{"v":2,"s":{"층":값},"c":{수령 기록}}`. 값은 **1·3·7 = ★1·★2·★3**(아래 별부터 채운 비트)이라 화면들은 예전처럼 비트 개수로 별을 센다(누적 별 합계 포함).
- `v`가 없는 옛 기록: 클리어 비트(1)가 있으면 7, 없으면 0 으로 한 번 변환하고 `v` 2 로 저장. 수령 기록(`c`)은 그대로. 깬 층(`ClearedFloor`까지)은 늘 7 로 채운다.
- 변환된 별에는 첫 달성 보상을 주지 않는다(기록이 오르는 순간에만 지급).
- 누적 별 상자 받은 개수 = `c["900"]` 그대로. 옛 표식 `c["1000+n"] = 4`(다른 컴포넌트가 소급 지급하던 표식)는 새로 쓰지 않는다. 저장에 남아 있는 옛 표식과 `PlayerRoster` `rf`·`rs`, `PlayerGear`·`PlayerPet` `bf`·`bs`(옛 지급 장부)는 읽는 곳이 없다(저장 형식은 건드리지 않았다).

### 8.4 층 첫 클리어 보상 폐지와 이중 지급 방지
- 층 첫 클리어 다이아(200 + 40 × 층)는 ★3 첫 달성 다이아와 같은 수량이라 ★3 으로 합쳤다. 보스 처치 때 부르던 지급과 1초마다 돌던 소급 지급(다이아·블랙 큐브·펫 뽑기권)을 모두 없앴다.
- 이미 첫 클리어 보상을 받은 층: 깬 층은 불러올 때 늘 ★3 으로 채워지고(8.3), 별 첫 달성 보상은 기록이 오르는 순간에만 나가므로 다시 받지 않는다.
- 별 보상은 다이아만이라 ★3 을 따도 열쇠는 주지 않는다. 결과 화면 보상 칸의 열쇠는 층 클리어 때 확률(`KeyDropChance`)로 받은 것만 보인다.

### 8.5 누적 별 상자 지급 방식
- `ClaimStarUpTo(단계)`: 계정 값(별·축복·유물·캐릭터·장비·펫)이 모두 불러와진 뒤에만 받는다 → 받은 개수를 먼저 올려 저장 → 상자마다 `StarChestReward(k, true)` 로 추가 보상을 정해 `StarChestGrant` 로 바로 지급(열쇠 `AddTowerKeys`·깃털 `AddFeathers`·큐브 `PlayerGear.AddCubes` B·P·펫 뽑기권 `PlayerPet.AddTickets`) → 다이아 합을 `PlayerRoster.AddStarDiamonds(합, "chest")`.
- 해금 판정은 `_UnlockRules:IsOpen(플레이어, "Pet"|"Grace"|"Cube")`(UnlockTable 의 해금 퀘스트 통과). 여러 상자를 한 번에 받으면 상자마다 따로 판정한다.
- 화면(보상 창·결과 화면 툴팁)은 같은 함수 `StarChestReward`·`StarChestText` 를 클라이언트에서 불러 서버 지급과 같은 값을 보여 준다. 받은 줄은 표 그대로, 안 받은 줄은 지금 해금 상태 기준이다.
- 응답 글: "보상 획득! 다이아 +600 · 탑의 열쇠 +3" (앞 글자 "보상 획득"으로 화면이 성공을 판정).

### 8.6 "층 클리어·별"을 쓰는 곳 전수
| 곳 | 기준 | 처리 |
|---|---|---|
| 별 기록·저장 `PlayerEngrave` | 별 | 바꿈(가장 높은 별, v2) |
| 판 별 판정 `TowerRunManager.StageClear` | 옛 시간·체력 | 바꿈(`StarCheckpoint`) |
| 결과 화면 `ResultPopupLogic` | 별 | 바꿈 |
| 지역 선택 층 목록 별·상세 별·툴팁 `RegionSelectLogic` | 별(비트 개수) | 툴팁 글자만 바꿈 |
| 누적 별 상자 `PlayerEngrave.ClaimStarUpTo`·`StarRewardLogic`·결과 화면 한 줄 | 별 합계 | 보상 바꿈(8.5) |
| 심연 추가 드롭 `AbyssClear` | 옛 시간·체력 별 3개 | 조건이 없어져 `DropStar3` 0(지급 없음) |
| 다음 층 해금 `PlayerEngrave.ReportCleared`·`ClearedFloor`·`LobbyManager` | 층 클리어 | 그대로(★3) |
| 콘텐츠 해금 `UnlockRules`·`UnlockTable`, 성장 탭 잠금 | 층 클리어 | 그대로 |
| 퀘스트 `PlayerQuest`(type floor) | 층 클리어 | 그대로 |
| 일일 랭킹 `RankReport(31)` | 층 클리어·스테이지 | 그대로 |
| 층 첫 클리어 다이아·큐브·펫 뽑기권 | 층 클리어 | **삭제**(8.4) |
| 휴식 보상 `PlayerOffline`, 심연 열린 깊이 `PlayerAbyss`, 탑 장비 등장, 직업 해금 `CheckJobUnlocks` | 층 클리어 | 그대로 |
| 계정 경험치 `AccountRules.RunExp` | 완료 스테이지 비율 | 그대로 |
| 전투 HUD | 별 표시 없음 | 10·20 첫 달성 때 기존 규칙 배너 "★N 달성" |
지역 선택·결과 화면에 "첫 클리어 보상"을 따로 보여 주던 표시는 없었다(화면 글자 전수 검사 0건).

### 8.7 디버그·확인 순서 (Maker)
호출 준비: `local m = _EntityService:GetEntityByPath("/maps/OrbisTower"):GetComponent("script.TowerRunManager")`, `local e = _UserService.UserEntities.Values[1]:GetComponent("script.PlayerEngrave")`

1. 빌드 오류 0건 → 플레이. 로그 `[VRF] star migrate v1->v2 star3= dropped=`(옛 기록이 있던 계정, 한 번만) · `[VRF] stars loaded`.
2. **별 보상 = 다이아만(조건 1·6)**: 지역 선택에서 실제로 입장(디버그 판 `DebugStartFloor`는 저장·지급 없음). 전투가 시작되면 `m:DebugClearStage(10)` → `[VRF] star reach floor=1 stage=10 star=1 first=true reward=dia22 from=0` · `[VRF] dia star first +22` · 배너 "★1 달성". 같은 층을 다시 하면 `first=false reward=dia0`.
3. **구간 배율(조건 3)**: 11스테이지 몬스터가 나오면 `[VRF] star seg stage=11 seg=2 hpMul=1.25 atkMul=1.3`. `m:DebugClearStage(20)` → `reward=dia54`, 21스테이지에서 `seg=3 hpMul=1.6 atkMul=1.7`.
4. **전멸 결과(조건 2)**: 10 을 넘긴 뒤 전멸 → `[VRF] star result fail ... star=1` · 결과 제목 "<지역> ★1".
5. **★3·해금(조건 4)**: `m:DebugClearStage(30)` → `star=3 first=true reward=dia240`(1층, 이미 ★2 였을 때. 한 판에 처음부터면 앞 별은 앞에서 따로 찍힌다) · 결과 "<지역> 클리어", 보상 칸 다이아 = 이번 판 별 다이아 합, 열쇠 칸은 `[VRF] floor key +1` 이 찍힌 판만. `dia first clear` 로그는 나오지 않아야 한다. 다음 층 열림.
6. **누적 별 창(조건 6)**: 로비에서 `e:DebugStarChest(90, 0)` → `[VRF] star chest debug total=90 claimed=0 dia=600 chests 1=key:3 2=key:5 3=petticket:10 4=feather:70 5=blackcube:6 6=platinum:2 7=petticket:10 8=feather:70`(안 열린 콘텐츠는 `key:3(swap)`). 지역 선택 왼쪽 위 상자 → 보상 창: 줄마다 2칸(다이아 600 + 추가 보상), 닫기 X 48. 줄 [받기] 또는 [모두 받기] → `[VRF] star chest claim k=1 dia=600 extra=key:3 swapped=false ok=true` … · `[VRF] dia star chest +3600` · 글 "보상 획득! 다이아 +3600 · 탑의 열쇠 +N · …". 대체 확인: 펫·축복·큐브가 안 열린 계정에서 3~6번 상자가 `extra=key:3 swapped=true`, 창의 그 줄 툴팁에 "… 콘텐츠가 열리기 전이라 대신 받습니다".
   - 다시 채우기: `e:DebugStarChest(90, 0)`(받은 개수만 0으로, 지급 없음). 되돌리기: 안 깬 층의 별은 `e:DebugStarSet(층, 0)`.
7. **결과 화면 상자 툴팁**: 별이 모자란 계정으로 판을 끝내고 잠긴 상자를 누르면 "별 N개를 모으면 열립니다 / 다이아 600 · 탑의 열쇠 3".
8. **옛 기록 변환(조건 7)**: `e:DebugStarOldSave('{"s":{"1":7,"2":1,"3":6},"c":{"900":1}}')` → `[VRF] star migrate v1->v2 star3=2 dropped=1`.
9. **심연**: 심연 판 클리어 로그에 `abyss drop +1 clear` 가 없어야 한다(정예 3 + 보스 2 = 5개).
10. 첫 달성 보상을 다시 보려면 `e:DebugStarSet(층, 0)`(저장됨, 보상 없음). 깬 층은 다음 접속 때 ★3 으로 다시 채워진다.

### 8.8 알려진 한계·확인하지 못한 것
- Maker 반영·빌드 로그·실행 로그·화면은 확인하지 않았다(코드 진단·CSV 검사·화면 빌드 검사만).
- 구간 배율은 문서의 첫 값 그대로다. 1레벨 계정 1층 2판 측정 뒤 `RunConfig`로 조정 필요.
- 10·20 달성 소리는 넣지 않았다(배너만).
- `DebugClearStage`는 맵 그림을 바꾸지 않는다(스테이지 번호·종류만).
- 3·5배 입장 배수는 별 첫 달성 보상에 곱하지 않는다(한 번뿐인 보상).
- 옛 방식에서 "펫 해금 전에 받은 누적 별 상자의 펫 뽑기권"은 해금 뒤에 주려고 표식만 남겨 두었는데, 소급 지급을 없애면서 그 밀린 뽑기권은 지급되지 않는다(출시 전 테스트 계정에만 해당).
- 이미 상자를 받은 계정은 받은 개수가 그대로라 새 표의 앞 번호 상자를 다시 받지 못한다(이중 지급 방지).
- 누적 별 창에서 이미 받은 줄은 표에 적힌 보상을 보여 준다(그때 대체해서 받았는지는 저장하지 않는다).
- 심연: 옛 규칙은 "제한 시간 + 체력 조건을 채운 클리어만 +1"이었다. 조건이 사라져 0 으로 두었으므로 조건을 채우던 판 기준으로는 판당 1개 줄어든다(늘어나지 않게 한 선택). 값은 `AbyssConfig DropStar3`.

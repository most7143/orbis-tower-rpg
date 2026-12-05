# 반응 연출·사운드·뽑기 리소스 개선 기획 (2026-12-06 밤샘)

> 대상 요청: (2) 클릭·잠깐 나왔다 사라지는 UI 반응 연출, (3) 어색한 사운드를 원본 메이플과 비슷한 사운드로 교체, (4) 뽑기 쪽 임시 리소스 전반 정리.
> 구현 에이전트는 이 문서만 보고 작업할 수 있게 썼다. 먼저 `CLAUDE.md`, `Docs/UI-Design-System.md`, `Docs/UI/UI-Kit-Guide.md §4`, `Docs/Overnight/01-Repeated-Fixes.md §1-8·§1-9`를 읽는다.

---

## 0. 꼭 지킬 결정 (사용자 반복 지적 반영)

| # | 규칙 | 근거 |
|---|---|---|
| 1 | **커졌다 작아졌다(스케일 펀치·펄스)와 동그랗게 번지는 원형 연출은 쓰지 않는다.** 웹 사례에 scale punch가 많아도 기본안이 아니다. 눌림은 공용 버튼의 Pressed 그림 + 글자 Y−2로 충분하고, 그림 없는 칸·카드 버튼만 아래로 2px 눌림(§1-2 `UiPress`)을 쓴다. 스케일은 최대 0.96까지만 허용하되 이번 작업에서는 쓰지 않는다. | 01-Repeated-Fixes §0 규칙 6, §1-8 (12-02·12-05) |
| 2 | 등장 = **아래에서 위로 살짝 이동 + 페이드 인(0.2~0.35초)**, 퇴장 = **위로 이동 + 페이드 아웃(0.15~0.25초)**. 등장과 퇴장을 **둘 다** 넣는다. | 같은 곳 |
| 3 | 반복 연출(강조 맥동·회전 빛)은 루프 경계가 끊기지 않게 사인 곡선·처음=끝 프레임으로 만든다. | 같은 곳 |
| 4 | 글자는 최소. 등급·상태는 테두리·색·아이콘. 설명은 `_TooltipLogic`. 카드처럼 골라야 하는 곳만 키워드 수준 글자. | CLAUDE.md, 01 §0 규칙 6(문서 표 327행) |
| 5 | `fx_burst`(HexaMatrix 강화 폭발)는 돌파 선택에서 "동그란 연출 없애" 지적을 받은 그림이다. **뽑기·상점에서는 쓰지 않는다.** `fx_reveal_*`·`fx_get`·`fx_levelup`은 구현 때 프레임 실루엣을 한 번 보고, 원형으로 퍼지는 그림이면 그 등급은 등급 배경(§4-0)+`UiPulse`만 쓴다. | UI-Kit-Guide §4 3-E, 01 §1-8 |
| 6 | UI 소리는 원본 `Sound/UI.img`·`Game.img`와 **길이·느낌이 가까운 MSW 소리**만 쓴다. MSW 분류 `mob`·`skill` 소리는 UI에 쓰지 않는다(`etc`·`item`만). 고른 소리는 RUID·용도·볼륨을 표로 보고하고 `[VRF]` 로그로 재생을 확인한다. | 01 §1-9 |
| 7 | 공용 연출 함수는 **새 FxLogic을 만들지 않고 `RootDesk/MyDesk/Tower/MainPanelLogic.mlua`(@Logic, 클라이언트)를 확장**한다. | 조정자 지시 |
| 8 | 아이콘은 `_IconLogic:Set(entity, ruid)`로만 넣는다(피벗 0.5,0.5). 글자 버튼은 공용 버튼(일반=초록, 특수=파랑, 보조=회색). | CLAUDE.md |
| 9 | 원본 그림을 MSW에 올렸으면 원본·MSW 썸네일을 나란히 둔 미리보기를 `output/preview/`에 만들고, 고쳐 쓴 원본은 SSD `수정한리소스/`에 같은 경로로 저장하고 `README.txt`에 기록한다. | CLAUDE.md, 메모리 |

---

## 1. 다른 게임 조사 요약

### 1-1. 반응 연출 시간
- 버튼 눌림 반응은 100~160ms, 대부분의 UI 움직임은 300ms 이내가 권장된다. 툴팁 125~200ms, 드롭다운 150~250ms, 모달 200~500ms. 변화 없이 상태만 즉시 바뀌는 버튼은 "죽어 보인다"는 지적이 공통이다. ([Emil Kowalski 애니메이션 기준](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/review-animations/STANDARDS.md), [NN/g 애니메이션 시간](https://nngroup.com/articles/animation-duration), [GitLab 피드백 애니메이션](https://design.gitlab.com/product-foundations/animation-feedback))
- "생각한 양의 60%만 넣어라"는 절제 원칙도 함께 나온다. ([Godot 트윈·피드백 강의](https://bjamba.github.io/teach-me-engineering/learn-godot/module-06-juice-polish/lesson-01-tweens-feedback.html), [반응형 UI 피드백 패턴](https://gamejuice.pages.dev/patterns/responsive-ui-feedback))
- **우리 적용:** 웹 사례는 scale 0.95~0.98 눌림을 많이 쓰지만 사용자가 금지했으므로 같은 시간대(0.06~0.25초)에 **위치·알파만** 바꾼다.

### 1-2. 카드 게임·로그라이트
- Balatro는 애니메이션·소리가 규칙의 의미를 전달하는 층이고, 득점 하나에 여러 피드백 채널(카드가 미끄러져 들어감·뒤집힘·소리)을 겹친다. ([Balatro 피드백 분석](https://blakecrosley.com/ko/guides/design/balatro), [Balatro 카드 움직임 재현](https://80.lv/articles/balatro-s-card-movements-shaders-recreated-in-unity), ["Juice It or Lose It" 요약](https://www.psu.com/news/why-winning-feels-so-good-reward-design-from-arcades-to-balatro/))
- TFT 상점: 공식 사운드 해설은 없지만, 팬이 만든 리롤 연습기 제작자는 리롤·경험치·판매 소리를 넣은 것을 "가장 중요한 추가"로 꼽았다. 라이엇은 경험치 구매·리롤 버튼 위치가 헷갈린다는 피드백으로 배치를 바꿨다. ([TFT 인터페이스 갱신](https://teamfighttactics.leagueoflegends.com/en-gb/news/game-updates/tft-interface-update/), [TFT 리롤 시뮬레이터 글](https://red.127.pp.ua/r/CompetitiveTFT/comments/1l8y5k0/i_created_tft_rolldown_simulator), [TFT UI 디자인 사례](https://www.behance.net/gallery/133371555/Teamfight-Tactics-UI-Design))
- 하스스톤 전장: 새로고침은 진열 하수인을 모두 치우고 새로 채우며, 산 칸은 다른 하수인으로 채워진다(= 사라짐 → 새로 등장 2단계). ([전장 새로고침](https://hearthstone.wiki.gg/wiki/Battlegrounds/Refresh), [Icy Veins 전장 기본](https://www.icy-veins.com/hearthstone/hearthstone-battlegrounds-mechanics-guide))
- **우리 적용:** 구매 = 위로 올라가며 사라짐(이미 있음) + 동전 소리. 리롤 = 기존 카드가 위로 빠르게 사라짐 → 새 카드가 아래에서 차례로 올라옴 + 섞는 소리. 메소 부족 = 부드러운 실패음 + 비용 글자 좌우 살짝 흔들림.

### 1-3. 가챠 연출 단계
- 등급은 공개 연출의 **색·움직임·소리**가 함께 알려 주고, 플레이어는 색을 본능적으로 읽는다. 최고 등급 직전에 금빛·무지개 빛 같은 "전조"를 보여 주는 방식이 많다(젠레스 존 제로 금빛, 인피니티 니키 무지개 후광). ([가챠 공개 색 문화](https://hostedgg.com/blog/gacha-pull-reveal-color-culture), [시각문화 6장](https://pressbooks.library.torontomu.ca/visualculture-howtosee/chapter/chapter-6/), [젠레스 존 제로 가챠 연출](https://gamewith.net/zenless-zone-zero/46255), [인피니티 니키 가챠 연출](https://gamewith.net/infinitynikki/51373), [붕괴: 스타레일 가챠 연출](https://pcgamer.com/honkai-star-rails-gacha-animations-have-no-right-to-go-this-hard))
- 카드팩 개봉은 대기 → 개봉 → 등급 공개 → 결과 목록의 순서를 안무처럼 짠다. 바로 결과로 건너뛰면 극적인 순간을 놓친다. ([N3TWORK 카드 공개 UX](https://medium.com/n3twork/choreographed-emotion-6-steps-to-a-great-card-reveal-ux-a6e6bb8487dd))
- 스킵 버튼에 대한 자료는 찾지 못했다. 반복 뽑기에서 남은 연출을 건너뛰는 기능은 본가 로얄 스타일에도 있다(원본 `UIGachapon.img/DirectionSkip`).
- 메이플 본가: 로얄 스타일·원더베리는 공개 연출이 `common`(일반)과 `special`(특별) 두 갈래 + 끝 연출(`_end`)로 나뉜다(원본 `UIGachapon.img/royalStyle/openvideo/{intro,common,common_end,special,special_end}`, 소리 `UI.img/royalStyle_*`, `wonderBerry_*`). 공식 페이지에는 연출 설명이 없다. ([로얄 스타일 쿠폰 공지](https://maplestory.nexon.net/news/71246/cash-shop-update-for-january-12), [원더베리 공지](https://maplestory.nexon.net/news/66035/))

### 1-4. 효과음 설계
- 자주 듣는 탐색 소리는 "100번째에도 듣기 좋아야" 하고, 애매하면 짧고 작게. 구매·레벨업·완료는 일반 탐색보다 풍성한 소리. 실패음은 처벌이 아니라 알림(부드럽게). 업적·레벨업 소리가 감정적으로 가장 중요하다. ([인디 게임 UI 사운드](https://bugnet.io/blog/ui-sound-design-for-indie-games), [Material 사운드 적용](https://m2.material.io/design/sound/applying-sound-to-ui.html), [Audiokinetic UI 오디오 2부](https://www.audiokinetic.com/en/approaching-ui-audio-ui-design-perspective-2), [게임 UI 사운드 실무](https://sfxengine.com/blog/best-practices-for-game-ui-sounds))
- **우리 적용:** 클릭·호버·탭은 0.15~0.3초 짧은 소리, 볼륨 0.4~0.8. 구매·보상·등급 공개는 0.8~2.3초. 실패음 볼륨 0.5. 10연 공개처럼 소리가 겹치는 곳은 **한 시점에 가장 높은 등급 소리 하나만** 낸다.

---

## 2. 현재 상태 조사

### 2-1. MSW 연출 API 확인
- `_TweenLogic`이 있다(`Environment/NativeScripts/Logic/TweenLogic.d.mlua`): `Ease(start, end, duration, EaseType, t)`, `MakeTween/PlayTween(float|Vector2|Vector3, …, func)`, `MoveTo`, `ScaleTo` 등. `Tweener`는 `Delay`, `LoopCount`, `AutoDestroy`, `Destroy()`.
- UI 엔티티는 `UITransformComponent.anchoredPosition`, `UIScale`, `CanvasGroupComponent.GroupAlpha/Interactable/BlocksRaycasts`로 움직인다.
- **권장 방식:** `MainPanelLogic`처럼 타이머 없이 `OnUpdate(delta)`에서 진행도 p(0~1)를 올리고 감속 `k = 1-(1-p)^2`(등장) / 가속 `k = p^2`(퇴장)를 적용한다(= `EaseType.QuadEaseOut/QuadEaseIn`, 필요하면 `_TweenLogic:Ease(0,1,1,EaseType.QuadEaseOut,p)`). 정리할 타이머가 없어 화면이 꺼져도 누수가 없다. `PlayTween`은 엔티티가 꺼지거나 지워질 때 직접 `Destroy()`해야 해서 쓰지 않는다.

### 2-2. 이미 있는 공용 연출 (`RootDesk/MyDesk/Tower/MainPanelLogic.mlua`, 표는 UI-Kit-Guide §4)

| 함수 | 하는 일 | 이번 작업에서 |
|---|---|---|
| `PopupOpen(box)` | 0.2초 아래 24px → 제자리 + 알파 0→1(2026-12-06부터 크기 변화 없음) | 그대로 사용 |
| `UiRiseIn(e, delay, dist, dur)` / `UiRiseActive(e)` / `ApplyRise` | 아래 dist px에서 올라오며 알파 0→1 | 카드·결과 칸 등장에 사용 |
| `UiFx(fx, key)` / `UiStopFx(fx)` | `fx_execute·fx_success·fx_fail·fx_get·fx_levelup·fx_reveal_epic/unique/legendary·fx_notify·fx_burst·fx_select_loop` 프레임 재생 | `fx_burst` 제외하고 사용 |
| `UiNotify(fx, on)` | 알림 펄스 | 그대로 |
| `UiFlash(fx, sec)` | 선택 빛 알파 1→0 | 그대로 |
| `UiPulse(fx, on)` | 선택 빛 알파 1.0↔0.4 맥동(720ms) | 강조에 사용 |
| `RunShopUILogic.UpdateBuyAnim` | 산 카드가 위로 BuyRise px 올라가며 빠르게 사라짐 | 공용 `UiRiseOut`로 일반화(작업 B) |
| `UIPopup.mlua`·`UIToast.mlua` | 옛 패키지 팝업(0.5→1 스케일)·토스트 | **쓰지 않는다**(스케일 연출). 새 토스트는 `UiToast` |

**빠진 것:** 팝업 닫힘(사라짐) 연출, 일반 사라짐(`UiRiseOut`), 토스트(올라와서 잠시 머물다 위로 사라짐), 그림 없는 버튼의 눌림 반응, 실패 흔들림, 숫자 굴림.

### 2-3. 지금 쓰는 UI 사운드 RUID (전투 타격음은 데이터셋 `UseSound/HitSound`로 관리 — 이번 범위 밖)

| RUID | MSW 분류·길이 | MSW 설명 | 쓰는 곳 (파일:속성) | 문제 |
|---|---|---|---|---|
| `972843e759204d3e9ad84e7d3fa94f83` | etc 0.261 | 밝은 UI 알림음 | `Game/UISoundLogic.mlua` `ClickSoundRUID`(모든 화면 Bind 클릭, 38개 파일이 `_UISoundLogic:PlayClick()`) | 원본 BtMouseClick(0.26)과 길이 같음 — **유지** |
| `159bf70a74634bfc8e91a29e527a4be5` | etc 0.261 | 짧고 깔끔한 클릭음 | `Tarot/TarotLogic` `SfxHover`, `Tower/MagicBookUILogic` `SfxHover` | 원본 BtMouseOver(0.26) — **유지** |
| `b657509581d94fb7bb8d94bbf92e1485` | **mob** 0.993 | 버프 적용 마법음 | `SfxOpen`: `AccGachaUILogic`, `Equip/EquipGachaUILogic`, `Equip/PetRelicGachaUILogic`, `Lobby/SkillGachaUILogic`, `Tower/MagicBookUILogic` | 몬스터 분류, 뽑기 시작으로 어색 → 교체 |
| `79237981a231482f870075aa1df3edbb` | **mob** 0.444 | 빠르게 스치는 소리 | `SfxCard`: 위 5개 + `Tower/WorkshopUILogic` | 몬스터 분류 → 교체 |
| `3a93222977ee48308860974aaf4f4e01` | **mob** 1.097 | 반짝이는 성공 알림 | `SfxPick`: 위 4개 뽑기 + `MagicBookUILogic`, `WorkshopUILogic`, `Equip/EquipFusionUILogic` `SfxFuse` | 몬스터 분류, 모든 등급이 같은 소리 → 등급별로 교체 |
| `110f1ed7081c40669be64a4e6bc52319` | item 0.470 | 동전 획득 짤랑 | `Tower/RunShopUILogic` `BuySoundRUID` | 원본 BuyShopItem(1.17)보다 짧고 가벼움 → 교체 후보, 예비로 유지 |
| `96b51917b88744599fde8ab50aaf37a3` | etc 0.601 | 열쇠로 자물쇠 여는 금속 클릭 | `RunShopUILogic` `LockSoundRUID`(잠금 모드·카드 잠금) | 원본 Lock(0.209)보다 길다 → 교체 후보 |
| `c6813615a6fc4850b907302a698ffae5` | **mob** 1.584 | 레벨업 축하음 | `Tower/TowerRunManager` `LevelUpSoundRUID`(판 안 레벨업, 서버에서 UserId 지정 재생) | 몬스터 분류 → 교체 |
| `45b40b9c2f08483eb54896e958ebd975` / `a67355e4eb7a42f9a7578489dfc32a5f` / `d1dff9bc09ac4f4d8ac3d00ca946b539` | etc | 종이 펼침 / 바스락 / 반짝 확인 | `TarotLogic` `SfxOpen/SfxCard/SfxPick`(12-05 교체 완료) | 유지 |
| (없음) | — | — | `Lobby/RelicUILogic`(유물 뽑기·강화), `Slot/CubeResultUILogic`, 상점 리롤·레벨업, 메소 부족, 토스트, 팝업 열림 | **소리 없음** → 추가 |

### 2-4. 뽑기 화면과 로직

| 화면 | 로직 | 진입 | 비고 |
|---|---|---|---|
| `ui/CharGachaUI.ui` (하단 메뉴 '뽑기', 탭 장신구·펫·유물·스킬 + 장비 패널) | `Character/CharGachaUILogic.mlua`(창·확률·교환), `Equip/EquipGachaUILogic.mlua`(탭 전환·장비), `AccGachaUILogic.mlua`(장신구), `Lobby/SkillGachaUILogic.mlua`(스킬), `Equip/PetRelicGachaUILogic.mlua`(펫·유물) | `MainNavUILogic` → `_CharGachaUILogic:Open()` | 실제 사용 중인 뽑기 화면 |
| `ui/RelicUI.ui` (성장창 3번 탭 유물) | `Lobby/RelicUILogic.mlua` | `GrowthUILogic` 탭 3 | 열쇠로 유물 뽑기·강화 |
| `ui/CubeResultUI.ui` | `Slot/CubeResultUILogic.mlua` | `SlotUILogic` 큐브 | 이전/이후 옵션 비교 |
| `ui/GachaUI.ui` (옛 스킬 뽑기) | `Skill/GachaUILogic.mlua` | **진입 경로 없음**(어디서도 `_GachaUILogic`을 부르지 않음) | 범위 밖. 지울지는 사용자 확인 후 |

### 2-5. 임시처럼 보이는 리소스 목록

RUID 의미는 `output/ui/kit/manifest.json`, `output/ui/growth_neutral/manifest.json`, MSW 검색 이름으로 확인했다. `2860136c06ab075439721c027de365af` = 흰 사각형(1px 단색).

| 화면·노드 | 지금 | 왜 임시로 보이나 |
|---|---|---|
| CharGachaUI `Root/Acc/Result/Cell_N/Q` | 글자 "?" (170×170) | 카드 뒷면을 글자로 때움 |
| CharGachaUI `…/Acc/Info/PityText`, `Equip/Guar`("10회 1개 이상 9단계+"), `Equip/Hold`, `Equip/Exp` | 문장·숫자 글자 | 설명 문장이 화면에 노출(글자 최소 원칙 위반) |
| CharGachaUI `…/Acc/Result/Cell_N/Tag` | "NEW" / "▲" / "+N" 색 글자 | 상태를 글자로 구분 |
| CharGachaUI `Root/Pet/…/Ring` | **흰 사각형 Sliced** (170×170) | 등급 테두리를 단색 사각형으로 때움 |
| CharGachaUI `Root/Pet/TicketIcon` | `a2b8b33a…` "입장 티켓" | 펫 뽑기 재화와 무관한 그림 |
| CharGachaUI `Root/Pet/Egg`, `Cell/Egg` | `78aac378…` "프리미엄 부화기"(32px를 192px로 확대) | 원본 펫 뽑기(원더베리)와 다름, 확대로 흐림 |
| CharGachaUI `Root/Relic/KeyIcon`, RelicUI `DrawIcon`·`KeyBg/Icon` | `50c3b884…` "낡은 열쇠" | 재화 이름이 '탑의 열쇠'인데 그림이 다름 |
| CharGachaUI `Root/Relic/Chest`, RelicUI `Result/Chest` | `35d6753b…` 등(직접 그린 `output/animations/chest_open_glow` 10프레임) | 원본이 아닌 자작 그림 |
| CharGachaUI `Root/Pet/Buy1`·`Buy10` | 둘 다 초록 short, 글자 "1장 · 50" / "10장 · 450" | 10회가 특수 기능(파랑) 규칙과 다르고 글자가 김 |
| CharGachaUI `Root/Equip/BtnOne`·`BtnTen`, `Root/Result/BtnOne`·`BtnTen` | "1회  100", "1회 뽑기 · 다이아 100" 글자 | 비용을 글자로 씀(다이아 아이콘 + 숫자로 줄일 것) |
| CharGachaUI `Root/Msg`, `Acc/Result/Msg` | 빨간 문장("다이아가 부족합니다") 상시 자리 | 토스트로 잠깐 띄웠다 사라져야 할 내용 |
| CharGachaUI `Root/Banner/*`, `Root/Result/*`(옛 캐릭터 뽑기, 모두 OFF) | 긴 문장·흰 사각형 아이콘 | 꺼져 있어 보이지 않음 — 이번엔 손대지 않음 |
| RelicUI `DrawHint`, `Sub`, `ResultHint`, `CostName`·`FailName`·`RateName`·`EffNowName`·`EffNextName`·`Owned2Name`·`InfoHead` | 문장·항목명 글자 | 설명 문장 과다(툴팁으로) |
| RelicUI `Result/R1~R10`, `FlightLayer/FlyIcon`, `Grid/Cell_N/Icon` | 흰 사각형(런타임에 아이콘으로 채움) | 아이콘을 `ImageRUID` 직접 대입하면 피벗 어긋남 → `_IconLogic:Set` 확인 필요 |
| RelicUI 전체 | 소리 없음 | 뽑기·착지·강화에 소리 없음 |
| CubeResultUI | 소리 없음, 열림만 있고 닫힘 연출 없음 | — |
| 공통 | 등급 공개가 테두리 색(`f6850016…` 자작 외곽선 틴트) + 프레임 이펙트뿐, 등급 배경 없음 | 원본 로얄 스타일은 등급별 카드 배경이 따로 있음 |

---

## 3. (a) 공통 반응 연출 규격

진행도 p = 경과/시간. 등장 k = 1−(1−p)² (QuadEaseOut), 퇴장 k = p² (QuadEaseIn). 거리 단위는 UI px(1920×1080 기준).

| 연출 | 시간 | 움직임 | 알파 | 입력 | 소리 키(§5) | 함수 |
|---|---|---|---|---|---|---|
| 팝업 열림 | 0.20초 | 아래 24px → 제자리 | 0→1 | 열림 중에도 받음 | `popup_open` | `PopupOpen`(있음) |
| 팝업 닫힘 | 0.15초 | 제자리 → 위 16px | 1→0 | 시작 즉시 `CanvasGroup.Interactable=false`, 끝나면 `SetEnable(false)` 후 원위치·알파 복구 | 없음(닫기 클릭음만) | `PopupClose`(신규) |
| 토스트 | 등장 0.20초 / 머묾 1.4초(기본) / 퇴장 0.25초 | 아래 24px → 제자리 → 위 16px | 0→1→1→0 | 받지 않음 | `toast`(실패면 `fail`) | `UiToast`(신규) |
| 카드·결과 칸 등장 | 0.25초, 간격 0.06~0.12초 | 아래 24px → 제자리 | 0→1 | 등장 끝까지 해당 칸 버튼 막음(선택) | `card_appear`(10장 동시면 첫 장만) | `UiRiseIn`(있음) |
| 카드 사라짐(구매·리롤 퇴장) | 구매 0.22초 / 리롤 0.10초 | 제자리 → 위 28px(구매) / 12px(리롤) | 1→0 (구매는 (1−p)²로 빠르게) | 시작 즉시 막음 | `buy` / `reroll` | `UiRiseOut`(신규) |
| 그림 없는 버튼 눌림(카드·칸·아이콘) | 내려감 0.06초 + 복귀 0.08초 | 아래 2px → 제자리 | 변화 없음 | — | `click`(Bind가 이미 냄) | `UiPress`(신규) |
| 공용 글자 버튼 눌림 | 즉시 | Pressed 그림 + 글자 Y−2(이미 있음) | — | 비활성은 알파 0.35 + 입력 차단(이미 있음) | `click` | 손대지 않음 |
| 실패(메소·다이아 부족, 잠긴 기능) | 0.24초 | 좌우 +6 → −4 → +2 → 0 px | 변화 없음 | — | `fail` | `UiNudge`(신규) + 비용 글자 빨강 0.5초 |
| 숫자 변화(메소·다이아·보유 수) | 0.30초 | 숫자만 굴림(정수 반올림) | — | — | 없음 | `UiCountTo`(신규) |
| 강조 반복(선택·수령 가능) | 720ms 주기 | 없음 | 1.0↔0.4 사인 | — | 없음 | `UiPulse`(있음) |
| 보상 획득 | 1회 이펙트 660ms | 없음 | — | — | `reward_get` / `meso_get` | `UiFx(fx,"fx_get")`(있음) |

금지: 스케일 변화, 원형 번짐(`fx_burst`), UI 화면 흔들림. 연출 중 같은 엔티티에 새 연출이 오면 **새 연출이 이긴다**(이전 기록을 지우고 현재 위치가 아니라 저장된 제자리 base에서 다시 시작 — `PopupOpen`이 쓰는 `base` 재사용 방식).

---

## 4. (b) 공용 연출 함수 제안 (`MainPanelLogic.mlua`에 추가)

모두 `@ExecSpace("ClientOnly")`, 타이머 없이 기존 `UiFxUpdate(delta)` 루프에 진행 표를 하나씩 더한다. 기존 `self._T.pops`/`self._T.rises`와 **같은 엔티티에 동시에 걸리지 않도록** 신규 함수는 시작할 때 `self._T.pops[e.Id]`, `self._T.rises[e.Id]`, `self._T.outs[e.Id]`를 지우고 그 기록의 `base`를 이어받는다.

```lua
-- 신규 함수 시그니처 (구현 에이전트가 작성)
method void PopupClose(Entity box, any onDone)          -- 0.15초 위 16px + 알파 1→0, 끝나면 box:SetEnable(false), 위치·알파 복구, onDone() 호출
method void UiRiseOut(Entity e, number delay, number dist, number dur, boolean disableAtEnd, any onDone)
                                                         -- 위로 dist px 올라가며 알파 1→0 (k=p²). disableAtEnd면 끝에 끄고 위치·알파 복구
method void UiToast(Entity e, string text, number hold, boolean bad)
                                                         -- e 안의 Text 자식에 text, 등장 0.2초(아래 24px) → hold초 → 퇴장 0.25초(위 16px) 후 끔.
                                                         -- 이미 떠 있으면 글자만 바꾸고 머묾 시간을 다시 센다. bad면 _UISoundLogic:Play("fail"), 아니면 "toast"
method void UiPress(Entity e)                            -- 아래 2px 0.06초 → 제자리 0.08초 (스케일 없음)
method void UiNudge(Entity e)                            -- 좌우 +6, −4, +2, 0 px (0.24초)
method void UiCountTo(TextGUIRendererComponent t, number from, number to, number dur, string prefix)
                                                         -- 숫자 굴림. 끝값은 반드시 to 로 맞춘다
```

- 각 함수는 처음 호출 때 `log("[VRF] fx <함수명> <엔티티 이름>")`를 남긴다(같은 엔티티 반복은 생략 가능).
- `PopupClose`를 부르는 화면은 기존 `rootEntity:SetEnable(false)`를 이 함수로 바꾸고, 닫힘이 끝나기 전에 다시 열리면 `PopupOpen`이 닫힘 기록을 지우고 이긴다.
- 토스트 노드: 화면마다 따로 만들지 않고 이미 있는 메시지 글자(`Msg`)를 감싼 `Toast` 노드(차콜 `panel_dark` 띠 + 흰 글자 + CanvasGroup)로 바꾼다. 위치는 결과 영역 아래 가운데, 오른쪽 위 금지 영역(x≥740, y≥410) 밖.
- 소리 도우미는 `RootDesk/MyDesk/Game/UISoundLogic.mlua`에 둔다(§5).

---

## 5. (c) 사운드 대응표와 적용 위치

### 5-1. 소리 도우미 (`Game/UISoundLogic.mlua` 확장)

```lua
-- 추가: 키 → RUID·볼륨 표 (property string 으로 두지 말고 한 곳의 표로; 인스펙터 조정이 필요하면 property string SoundTable = "key=ruid@vol;..." 형태)
method void Play(string key)            -- 표에 없거나 RUID 가 빈 키는 무시. log("[VRF] ui sfx key=" .. key)
method void PlayBest(table keys)        -- 같은 순간 여러 소리 중 우선순위가 가장 높은 하나만 (reveal_legend > reveal_unique > reveal_rare > card_appear)
```

기존 `PlayClick()`과 `ClickSoundRUID`는 그대로 둔다(38개 파일이 사용). 서버에서 특정 유저에게 내는 소리(`TowerRunManager` 레벨업)는 `_SoundService:PlaySound(ruid, vol, userId)`를 유지하고 RUID만 바꾼다.

### 5-2. 상황별 추천 소리

MSW 검색 색인에는 원본 파일 이름이 없다. 원본 mp3 길이(`afinfo`로 측정)와 MSW 설명이 가까운 `etc`·`item` 분류 소리를 골랐다. 길이가 거의 같은 것(차이 0.01초 안팎)은 원본을 그대로 옮긴 소리일 가능성이 높다. **사용자가 귀로 확인해야 하므로 예비 후보를 함께 적는다.**

| 키 | 상황 | 원본 이름 (길이) | 추천 RUID (분류·길이) | 볼륨 | 예비 |
|---|---|---|---|---|---|
| `click` | 버튼 클릭 | `UI.img/BtMouseClick` (0.26) | `972843e759204d3e9ad84e7d3fa94f83` (etc 0.261, 현재값) | 0.8 | — |
| `hover` | 마우스 올림(카드·칸) | `UI.img/BtMouseOver` (0.26) | `159bf70a74634bfc8e91a29e527a4be5` (etc 0.261, 현재값) | 0.4 | `4b8b139af562495d9c816fabe80c9a48` (etc 0.287) |
| `tab` | 탭 전환 | `UI.img/Tab` (0.156) | 같은 길이 etc 없음 → `click` RUID를 볼륨 0.6으로 | 0.6 | — |
| `popup_open` | 일반 팝업 열림 | `UI.img/MenuUp` (0.39) | `5099cf9ad7914c01948f47b333fa0fdd` (etc 0.758, 깔끔한 팝업음) | 0.45 | `06e985dbc42c4511a38f8b8862623439` (etc 0.627) |
| `toast` | 토스트·알림 | `UI.img/DlgNotice` (0.962) | `1f7f9d1e81fd44f284f045e8f38817f7` (etc 0.967) | 0.4 | `3075b90f03484d118743857c7d7a6db4` (etc 0.993) |
| `fail` | 메소·다이아 부족, 불가 | `UI.img/SkillUseFail` (0.836) | `174d501eccd04eadbd6c6411d4ade7e7` (etc 0.888, UI 오류 전자음) | 0.5 | `750075f4f0684f9ca3f6b7ecb1386c82` (etc 0.862) |
| `buy` | 상점 카드 구매 | `UI.img/BuyShopItem` (1.17) | `a7f7e4415e96435cb28cbd25097ea6fa` (etc 1.202, 동전 짤랑) | 0.7 | 현재값 `110f1ed7081c40669be64a4e6bc52319` (item 0.470) |
| `reroll` | 상점 리롤 | `UI.img/RollUp` (0.702) | 같은 길이 etc 없음 → `4c42bdcb693140dd8b6bf786a4cf795c` (etc 0.888, 빠르게 스치는 바스락) | 0.6 | `5ffcdd8177a943638529749d26627f67` (etc 0.888) |
| `lock` / `unlock` | 카드 잠금 / 해제, 잠금 모드 | `UI.img/Lock` (0.209) / `Unlock` (0.235) | `103c75883a844cc4abb0663413a9c336` (etc 0.235, 금속 잠금 장치) — 두 키 공용 | 0.7 | 현재값 `96b51917b88744599fde8ab50aaf37a3` (etc 0.601) |
| `shop_levelup` | 상점 레벨업 | `UI.img/CashShopComplete` (0.809) 느낌 | `93ed79be2cc64778bd2ce0bc993c612c` (etc 0.836, 긍정 알림) | 0.6 | `a0f10d19dd36446e935ff0f784a83d2b` (etc 0.862) |
| `card_appear` | 카드·결과 칸 등장 | `UI.img/DragStart` (0.338) 대체 | `a67355e4eb7a42f9a7578489dfc32a5f` (etc 0.601, 타로와 공용) | 0.35 | — |
| `gacha_start` | 뽑기 버튼 누름(장신구·장비·펫·유물·큐브) | `UI.img/mysticSealWait` (1.304) | `7856ea5ded3745569c2837827941018c` (etc 1.358, 반짝이며 솟아오르는 마법음) | 0.55 | — |
| `gacha_start_scroll` | 스킬 뽑기 시작 | `UI.img/ScrollOpen` (1.378) | `a057d99306ad4f36a6bd5502409e89c8` (etc 1.384 — 길이 거의 같음) | 0.55 | — |
| `reveal_rare` | 레어·에픽 공개 | `UI.img/royalStyle_common_end` (1.41) 느낌 | `da5a0d3c05a342b786b082c2a8d901d5` (etc 0.967, 맑은 벨) | 0.45 | `1f7f9d1e…`(toast와 같음) |
| `reveal_unique` | 유니크 공개, 큐브 등급 상승 | `UI.img/wonderBerry_special_end` (1.20) | `03c8662f952b47cb9773532744abf92e` (item 1.202 — 길이 거의 같음) | 0.55 | `b39a65fe47ac4fdf8a4c8a53c3994788` (etc 1.149) |
| `reveal_legend` | 레전더리(+초월) 공개 | `UI.img/ArtifactGradeUp` (2.29) | `74c2d2c6d3044386a142b168adb3082a` (etc 2.299 — 길이 거의 같음) | 0.6 | `9a5a09ba7ecc494eacd4f6fcc91e3a01` (etc 2.194) |
| `reward_get` | 보상·아이템 획득 | `Game.img/PickUpItem` (1.118) | `b39a65fe47ac4fdf8a4c8a53c3994788` (etc 1.149, 반짝 획득) | 0.5 | — |
| `meso_get` | 메소·다이아 획득 | `Game.img/PickUpItem` (동전) | `b60b80b3ae404ab4b41bfdc44f45407f` (etc 1.149, 동전) | 0.5 | `cbfed61f6291460e831b7dbfd32b2bc3` (etc 1.149) |
| `success` | 합성·강화 성공 | `UI.img/EnchantSuccess` (2.136) | `9a5a09ba7ecc494eacd4f6fcc91e3a01` (etc 2.194) | 0.55 | `2bc2c08dab17475c85cb36e02f2c7c6b` (etc 2.194) |
| `levelup` | 판 안 레벨업(서버) | `Game.img/LevelUp` (5.02) | `20b32ab54bab4fada882247b81cb7225` (etc 4.885, 오케스트라 팡파르) | 0.6 | `655fec4efe3643d88eac1c686e5af922` (etc 3.892) |
| `popup_close` | 팝업 닫힘 | `UI.img/MenuDown` (0.182) | 별도 소리 없음(닫기 클릭음이 이미 남, 같은 etc 길이 없음) | — | — |

참고(분류 때문에 고르지 않았지만 길이가 원본과 같은 소리, 사용자가 허락하면 비교용): BtMouseClick ↔ `572ae0212a2c41cab8effa49d198c59e`(skill 0.261), Tab ↔ `98ee0fca0e024ab8be710fe1add1f070`(mob 0.157), BuyShopItem ↔ `726a534feb6e45189db75daa0a7f586e`(mob 1.176), MenuUp ↔ `a1a35ef2cbbb418dbb65947bf29fe2ac`(mob 0.392).

### 5-3. 적용 위치

| 파일 | 함수·속성 | 바꿀 내용 |
|---|---|---|
| `Game/UISoundLogic.mlua` | 신규 `Play`, `PlayBest`, 소리 표 | §5-1 |
| `Tower/RunShopUILogic.mlua` | `BuySoundRUID`→`buy`, `LockSoundRUID`→`lock/unlock`, `Bind(btnReroll)`→`reroll`, `Bind(btnLevel)`→`shop_levelup`, 키보드 단축키(F·D)로 막힌 버튼을 누르면 `fail` | 작업 B |
| `Tower/TowerRunManager.mlua` | `LevelUpSoundRUID` 값만 `20b32ab5…`로 | 작업 C |
| `Tower/MagicBookUILogic.mlua`, `Tower/WorkshopUILogic.mlua`, `Equip/EquipFusionUILogic.mlua` | `SfxOpen`→`popup_open`, `SfxCard`→`card_appear`, `SfxPick`/`SfxFuse`→`success` 또는 `reward_get` | 작업 C |
| `AccGachaUILogic.mlua`, `Equip/EquipGachaUILogic.mlua`, `Lobby/SkillGachaUILogic.mlua` | `Draw`의 `SfxOpen`→`gacha_start`(스킬은 `gacha_start_scroll`), `Reveal`의 `SfxCard`/`SfxPick`→§6-0 공개 규칙 | 작업 D |
| `Equip/PetRelicGachaUILogic.mlua`, `Lobby/RelicUILogic.mlua` | 같은 규칙 + 유물 강화 성공·실패에 `success`/`fail` | 작업 E |
| `Slot/CubeResultUILogic.mlua` | `Render` 등급 상승 → `reveal_unique`, [다시] → `gacha_start` | 작업 F |
| 팝업을 여닫는 화면들 | `PopupOpen` 직후 `popup_open`(선택: 큰 창만) | 작업 C |

---

## 6. (d) 뽑기 화면별 개선안

### 6-0. 모든 뽑기 탭 공통 연출 단계

| 단계 | 시간(10회 기준) | 화면 | 소리 |
|---|---|---|---|
| 0 대기 | — | 결과 칸 10개는 **뒷면 그림**(글자 "?" 삭제). 뒷면 = 원본 로얄 스타일 `canvas_common`을 칸 크기로 올린 그림, 알파 0.55 | — |
| 1 시작 | 0~0.35초 | 누른 버튼 자식 `FxExec`에 `fx_execute`. 뒷면 칸이 0.04초 간격으로 `UiRiseIn(칸, d, 16, 0.2)` | `gacha_start`(스킬은 `gacha_start_scroll`) |
| 2 전조 | 서버 결과 도착 후 0.2초 | 이번 묶음 최고 등급이 유니크 이상이면 버튼 `FxExec` 자리의 선택 빛(`fx_select_loop`)을 등급색으로 바꿔 `UiPulse` 0.4초(1주기 반). 레전더리면 마지막 공개 전 0.25초 쉼 | — |
| 3 공개 | 칸마다 0.12초 간격(약 1.3초) | 뒷면 → 아이콘(`_IconLogic:Set`) + 등급 배경(아래 표) + `UiRiseIn(칸, 0, 12, 0.18)`. 에픽 이상은 `FxReveal`에 `fx_reveal_*`, 그 아래는 `FxGet`에 `fx_get`. 레전더리 칸은 공개 뒤 `Sel`(fx_select_loop) `UiPulse` 계속 | 칸마다 `PlayBest`: 노말 `card_appear`, 레어·에픽 `reveal_rare`, 유니크 `reveal_unique`, 레전더리 `reveal_legend`. 같은 프레임에 둘 이상이면 가장 높은 것 하나 |
| 4 결과 | 공개 끝 | 버튼 재활성. 중복 환급·천장 진행 같은 요약은 `UiToast`(글자 한 줄) | 환급이 있으면 `meso_get` |
| 스킵 | 공개 중 언제든 | 결과 영역(패널 전체 투명 `Hit`) 클릭 또는 ESC → 남은 칸 즉시 공개(이펙트 생략, 레전더리 칸만 `UiPulse`). **버튼·글자를 추가하지 않는다** | 남은 칸 최고 등급 소리 1번 |
| 실패 | 서버 실패 코드 | 버튼 `UiNudge` + 비용 아이콘·숫자 빨강 0.5초 + `UiToast("다이아 부족", bad=true)` | `fail` |

등급 배경(새 노드 `GBg` — 장비 패널에는 이미 같은 이름 노드가 있음):

| 등급 | 배경 그림 | 테두리 |
|---|---|---|
| 노말 | 키트 `slot_normal`(지금 그대로) | 없음 |
| 레어·에픽 | 원본 `UIGachapon.img/royalStyle/canvas_common` (98×98, 은색) | 키트 `grade_rare`/등급색 틴트(지금 그대로) |
| 유니크 | 원본 `royalStyle/canvas_advanced` (98×98, 보라) | 등급색 |
| 레전더리(+초월) | 원본 `royalStyle/canvas_special` (107×143, 무지개 + 반짝 별 — 위아래 여백을 잘라 정사각 사용) | 등급색 + `UiPulse` |

### 6-1. 장신구 탭 (`CharGachaUI Root/Acc`, `AccGachaUILogic.mlua`)

| 항목 | 지금 | 바꿀 것 |
|---|---|---|
| 결과 칸 `Cell_N/Q` | 글자 "?" | 글자 컴포넌트 끄고 뒷면 그림(§6-0) |
| `Cell_N/Tag` | "NEW"/"▲"/"+N" 색 글자 | NEW = 키트 `new` 배지(58×32로 축소), ▲ = 키트 초록 위 화살표(없으면 원본 `UIWindow2.img` 강화 화살표 검색), 환급 = 작은 다이아 아이콘(`81462aeb825b4660991cef05651271cf`) + 숫자 |
| `Info/PityText` "0 / 10" | 글자 | 숨기고 게이지 `Pity` 툴팁으로 |
| `Result/Msg` | 빨간 문장 | `UiToast` |
| `Result/BtnOne`(초록)·`BtnTen`(파랑) | "1회 뽑기"/"10회 뽑기" | 글자 "1회"/"10회" + 버튼 안 다이아 아이콘 + 비용 숫자(공용 버튼 글자 규칙 유지) |
| 소리 | mob 분류 3종 | §5 `gacha_start` + §6-0 공개 규칙 |
| 연출 | 시작·공개 있음, 스킵·전조·실패 반응 없음 | §6-0 전체 |

### 6-2. 스킬 탭 (`CharGachaUI Root/Skill`, `Lobby/SkillGachaUILogic.mlua`)

- 시작 소리 `gacha_start_scroll`(원본 ScrollOpen과 길이 일치). 공개 규칙은 §6-0(3차·4차·하이퍼·5차 → 레어·에픽·유니크·레전더리, 지금 `GradeOf` 그대로).
- `BookIcon` `61cd7f59…`(마스터리 북 20)은 원본 아이템이라 유지. 직업 칸·천장 게이지는 지금 그대로(이미 글자 최소).
- 결과 칸 `Q`·`Tag`·`Msg`는 §6-1과 같은 방식.

### 6-3. 장비 패널 (`CharGachaUI Root/Equip`, `Equip/EquipGachaUILogic.mlua`)

- `Guar`("10회 1개 이상 9단계+"), `Hold`, `Exp` 글자 → `Guar` 숨기고 확률 버튼 툴팁으로, `Hold`·`Exp`는 숫자만 남기고 앞에 아이콘(보유 = 가방 아이콘 원본 검색, 경험 = 게이지만).
- `BtnOne`/`BtnTen` "1회  100"/"10회  900" → §6-1 버튼과 같은 형식.
- 부위 칸 아이콘(`95d66650…` 등)은 디자인 문서에서 승인한 단색 아이콘이라 유지.
- `RevealFx`는 §6-0 등급 배경 표를 따른다(`GBg` 그림만 원본 royal canvas로 교체, `Grade` 테두리 유지).
- 소리: `SfxOpen/Card/Pick` → §5 키.

### 6-4. 펫 탭 (`CharGachaUI Root/Pet`, `Equip/PetRelicGachaUILogic.mlua`)

| 항목 | 지금 | 바꿀 것 (원본 후보) |
|---|---|---|
| `TicketIcon` | `a2b8b33a…` 입장 티켓 | `ba3ec0068bf34bba879ef0f01f3775a0` "위습의 원더베리"(원본 펫 뽑기 아이템, 40×40) |
| `Egg`(192×192), `Cell/Egg` | `78aac378…` 프리미엄 부화기 32px 확대 | 원더베리 아이콘 2배(80×80)로 줄이고, 큰 그림은 원본 `UI/_Canvas/UIWindow6.img/wonderBerry` 안의 그림 중 상자·열매 그림을 골라 업로드(작업 G에서 확인) |
| `Cell/Ring` | 흰 사각형 Sliced | 키트 `grade_rare` 계열 등급 테두리(장신구 `Grade`와 같은 방식) + §6-0 등급 배경 |
| `Buy1`·`Buy10` | 둘 다 초록, "1장 · 50"/"10장 · 450" | `Buy10`을 파랑(`758dbb9a…` medium)으로, 글자 "1장"/"10장" + 메소 아이콘 + 숫자 |
| 공개 | 있음 | §6-0(펫 레어·에픽·유니크·레전더리(+초월)) |
| `FxLevel`(fx_levelup) | 펫 레벨업 | 유지 |

### 6-5. 유물 탭 (`CharGachaUI Root/Relic`, `PetRelicGachaUILogic.mlua`) + 유물 화면 (`ui/RelicUI.ui`, `Lobby/RelicUILogic.mlua`)

| 항목 | 지금 | 바꿀 것 |
|---|---|---|
| 열쇠 아이콘(`Relic/KeyIcon`, RelicUI `DrawIcon`, `KeyBg/Icon`) | `50c3b884…` 낡은 열쇠 | `b2a7cfc3e2a649d39a75dc31019a99d4` "첫번째 탑의 열쇠"(이름이 재화 '탑의 열쇠'와 맞음). 예비 `497733adf29949e890b9927e89a4cd6b` "세번째 탑의 열쇠" |
| 상자(`Relic/Chest`, RelicUI `Result/Chest`) | 직접 그린 상자 10프레임 | **이번엔 유지**(원본 상자 열림 후보를 찾지 못함). 작업 G에서 MSW animationclip 후보 `2239b9df79384a8f98dc5b686f218593`, `64e222edb7d248199c61dcd3fbc0f174`(etc, "보물상자 열림" 검색 상위)의 썸네일을 미리보기에 넣어 사용자 판단을 받는다 |
| 유물 카드(`Card_N`) | `card_normal` + 이름 글자 | 이름 글자 끄고(툴팁), 공개 시 §6-0 등급 배경 |
| RelicUI 문장 글자 | `DrawHint`·`Sub`·`ResultHint` 문장, 항목명 7개 | 문장 3개 숨기고 `?` 없이 제목 `Title` 툴팁으로. 항목명은 아이콘(확률 = 키트 퍼센트 아이콘이 없으면 글자 유지 — 숫자만 있으면 의미를 못 읽음) |
| RelicUI 아이콘 대입 | 런타임 `ImageRUID` 직접 대입 여부 확인 | `SetIcon`·`LandRelic`·`EnsureResultSlots`에서 `_IconLogic:Set`만 쓰는지 확인, 아니면 교체 |
| RelicUI 소리 | 없음 | `OnDraw` → `gacha_start`, `LandRelic`(착지마다) → `card_appear`, 새 유물 → `reveal_rare`, `OnEnhance` 결과 → `success`/`fail` + `fx_success`/`fx_fail`(이미 이펙트가 있으면 소리만) |
| RelicUI 강화 실패 | 글자 `Msg` | `UiToast(bad)` |

### 6-6. 큐브 결과 (`ui/CubeResultUI.ui`, `Slot/CubeResultUILogic.mlua`)

- 열림: 지금 `PopupOpen` 유지. 닫힘: `Close()`의 `SetEnable(false)` → `PopupClose(rootEntity)`.
- `Render`: `After/Line_N`을 0.06초 간격 `UiRiseIn(줄, d, 12, 0.18)`. 등급이 오르면 지금 `PlayUp`(`FxUp`) + `reveal_unique`. 옵션이 그대로면 `card_appear`만.
- [다시](파랑) 누름 → `gacha_start`, 결과 줄을 `UiRiseOut(줄, 0, 8, 0.1)` 뒤 새 줄 등장.
- 글자: 줄 앞 `Dot`(등급 점)은 유지. 제목 "큐브" 유지(창 제목은 허용).

### 6-7. 판 안 상점 (`Tower/RunShopUILogic.mlua`, 뽑기는 아니지만 (2)(3) 요청의 핵심 화면)

| 동작 | 지금 | 바꿀 것 |
|---|---|---|
| 카드 구매 | 위로 사라짐(`UpdateBuyAnim`) + 동전 0.47초 | 연출 유지(공용 `UiRiseOut`로 옮겨도 됨), 소리 `buy` |
| 리롤 | 카드가 즉시 바뀜, 소리 없음 | 기존 5장 `UiRiseOut(카드, 0, 12, 0.1)` 동시 → 새 값 그리기 → 0.03초 간격 `UiRiseIn(카드, d, 20, 0.18)` + `reroll`. 서버 응답 전 연출 시작 금지(값 바뀜 감지 시 시작) |
| 레벨업 | 소리 없음 | `shop_levelup` + 레벨 숫자 `UiCountTo` + 확률표 `DrawOdds` 칸 `UiRiseIn(칸, d, 8, 0.15)` |
| 잠금 | 열쇠 0.6초 | `lock`/`unlock` |
| 메소 부족 | 버튼 비활성만(입력 차단) | 키보드 단축키로 막힌 버튼을 누른 경우와 살 수 없는 카드를 누른 경우: 비용 글자 `UiNudge` + 빨강 0.5초 + `fail`. 비활성 버튼의 마우스 입력은 계속 차단 |
| 메소 숫자 | 즉시 바뀜 | `UiCountTo(0.3초)` |

---

## 7. (e) 구현 작업 목록

순서: **A·G 먼저(서로 독립)** → **B·C·D·F 동시** → **E는 D 끝난 뒤**(같은 `.ui` 노드를 D가 만든다). 각 묶음은 다른 묶음의 파일을 고치지 않는다. 모든 묶음 공통 완료 기준: 빌드 오류 0, 한 번의 플레이로 `[VRF]` 로그 확인, 바뀐 화면 전·후 스크린샷, 고른 RUID 표를 보고. `.ui`는 반드시 UIBuilder로, 자식 있는 엔티티를 지웠다 같은 이름으로 다시 만들지 않는다(새 이름 사용). Maker refresh 뒤 10초 기다렸다 play.

### 작업 A — 공용 기반 (선행)
- 파일: `RootDesk/MyDesk/Tower/MainPanelLogic.mlua`, `RootDesk/MyDesk/Game/UISoundLogic.mlua`, `Docs/UI/UI-Kit-Guide.md`(§4 함수 표에 신규 6개 추가, 새 절 "UI 소리 기준" = 본 문서 §5-2 표와 §0 규칙 6)
- 할 일: §4 함수 6개(`PopupClose`, `UiRiseOut`, `UiToast`, `UiPress`, `UiNudge`, `UiCountTo`), §5-1 `Play`/`PlayBest`와 소리 표.
- 완료 기준: 테스트 스크립트(`maker_execute_script`)로 임의 UI 엔티티에 6개 함수를 한 번씩 불러 `[VRF] fx …` 로그 6줄, `_UISoundLogic:Play("buy")` 등 표의 키 전부 `[VRF] ui sfx key=…` 로그. 연출 내내 UIScale이 (1,1,1)로 유지됨(로그로 UIScale 출력). 기존 `PopupOpen`·`UiRiseIn` 동작 변화 없음.

### 작업 G — 원본 리소스 준비 (선행, 코드 파일 없음)
- 파일: `output/ui/gacha_orig/manifest.json`(신규), `output/preview/gacha_orig_vs_msw.png`(신규), SSD `/Volumes/P7/MapleStoryWorld/수정한리소스/`(고친 경우만) + `README.txt`
- 할 일:
  1. 원본 `/Volumes/P7/MapleStoryWorld/최신메이플데이터/_Resources/UI/_Canvas/UIGachapon.img/royalStyle/canvas_common.png`·`canvas_advanced.png`·`canvas_special.png`를 MSW에 업로드(그림 업로드는 됨, `msw-painter` 업로드 절차). 칸 크기(170·128·96)에 맞게 미리 LANCZOS 확대본을 만들면 그 파일은 `수정한리소스/_Resources/UI/_Canvas/UIGachapon.img/royalStyle/`에 저장하고 README 기록. `canvas_special`은 위아래 투명 여백 잘라 정사각.
  2. 뒷면 그림: `canvas_common`을 그대로 쓰되 로직에서 알파 0.55(별도 업로드 없음).
  3. 원더베리 큰 그림: `UI/_Canvas/UIWindow6.img/wonderBerry` 폴더에서 열매·상자 그림 1장을 골라 업로드(없으면 아이콘 `ba3ec006…` 2배로 대체하고 보고).
  4. 상자 후보 animationclip 2개(§6-5) 썸네일, 탑의 열쇠·원더베리 아이콘, royal canvas 3종을 원본과 나란히 한 장의 미리보기로.
  5. `UIGachapon.img/royalStyle/animation_backeffect`(12프레임, 1366×768, 흰색 반투명)는 실루엣을 확인해 **원형으로 퍼지는 빛이면 쓰지 않는다**고 manifest에 적는다(쓰더라도 레전더리 배경 한정, 사용자 확인 후).
- 완료 기준: manifest에 키 `card_bg_common/advanced/special`, `wonderberry_big`, `key_tower`(=`b2a7cfc3…`), `ticket_pet`(=`ba3ec006…`)와 RUID·원본 경로·크기. 미리보기 png 존재.

### 작업 B — 판 안 상점 반응·소리
- 파일: `RootDesk/MyDesk/Tower/RunShopUILogic.mlua` (+ 필요할 때만 `ui/RunShopUI.ui`: 리롤 연출 대상 카드에 CanvasGroup이 없으면 추가)
- 할 일: §6-7 표 전부. 소리는 `_UISoundLogic:Play(key)`로.
- 완료 기준: `[VRF] shop reroll anim n=5`, `[VRF] shop levelup sfx`, `[VRF] shop fail nudge`, `[VRF] ui sfx key=buy|reroll|lock|unlock|shop_levelup|fail` 로그. 리롤 연타(0.1초 간격 3회)에도 카드 위치가 제자리로 돌아옴(로그로 anchoredPosition 확인). 잠긴 칸은 리롤 연출에서 제외.

### 작업 C — 팝업 닫힘·토스트·기타 화면 소리
- 파일: `Account/AccountUILogic.mlua`, `Attendance/AttendanceUILogic.mlua`, `Character/PetUILogic.mlua`, `EnergyShop/EnergyShopUILogic.mlua`, `Equip/EquipFusionUILogic.mlua`, `Offline/OfflineUILogic.mlua`, `Quest/MissionUILogic.mlua`, `Quest/QuestUILogic.mlua`, `Tower/DealUILogic.mlua`, `Tower/MagicBookUILogic.mlua`, `Tower/MysteryUILogic.mlua`, `Tower/WorkshopUILogic.mlua`, `Tower/TowerRunManager.mlua`(속성 값 1개만)
- 제외: `BattleHUDLogic`(다른 작업자가 편집 중), `CharGachaUILogic`(D), `CubeResultUILogic`(F), 옛 `Skill/GachaUILogic`.
- 할 일: 각 파일에서 `PopupOpen`으로 연 창을 닫는 곳의 `SetEnable(false)` → `PopupClose`. 화면별 `Notice`/`ShowMsg`처럼 잠깐 띄우는 문구가 있으면 `UiToast`로(노드가 이미 CanvasGroup 있는 경우만, 없으면 UIBuilder로 추가 — 그러면 해당 `.ui`도 이 묶음 소유). MagicBook·Workshop·EquipFusion 소리 교체(§5-3). `TowerRunManager.LevelUpSoundRUID` = `20b32ab54bab4fada882247b81cb7225`.
- 완료 기준: 각 화면 열고 닫기 1회씩 `[VRF] fx PopupClose <창>` 로그, 닫힌 뒤 다시 열면 위치·알파 정상. mob 분류 RUID(`b6575095…`, `79237981…`, `3a932229…`, `c6813615…`)가 이 묶음 파일에서 0개(grep).

### 작업 D — 통합 뽑기 화면 (장신구·스킬·장비 + 공통 노드)
- 파일: `ui/CharGachaUI.ui`, `Character/CharGachaUILogic.mlua`, `Equip/EquipGachaUILogic.mlua`, `AccGachaUILogic.mlua`, `Lobby/SkillGachaUILogic.mlua`
- `.ui` 할 일(펫·유물 패널 노드도 이 묶음이 만든다):
  - 모든 결과 칸(Acc·Skill·Equip·Pet·Relic)에 `GBg`(등급 배경, 꺼짐) 노드가 없으면 추가, `Q` 글자 끄기, 뒷면용 `Back` 노드(royal `card_bg_common`, 알파 0.55) 추가.
  - 결과 영역마다 투명 `SkipHit` 버튼(공개 중에만 켜짐) 추가. 오른쪽 위 금지 영역과 겹치지 않게.
  - `Toast` 노드(패널마다 1개 또는 루트 1개 공유) 추가, 기존 `Msg`는 숨김.
  - `Pet/Cell/Ring` 흰 사각형 → 키트 등급 테두리 RUID, `Pet/TicketIcon` → `ba3ec006…`, `Pet/Buy10` → 파랑 medium, `Relic/KeyIcon` → `b2a7cfc3…`, `Relic/Card_N/Name` 끄기.
  - 버튼 비용 표시: 버튼 안 작은 재화 아이콘 + 숫자 글자(공용 버튼 글자 규칙).
- 로직 할 일: §6-0 단계(대기·시작·전조·공개·결과·스킵·실패)를 Acc·Skill·Equip에 적용, 소리 키 교체, `Tag`를 배지·아이콘으로, Pity·Guar 문장 툴팁화. `CharGachaUILogic`: 창 닫기 `PopupClose`, 확률·교환 모달 닫기 `PopupClose`.
- 완료 기준: 장신구·스킬·장비 각각 1회·10회 뽑기 후 `[VRF] gacha reveal tab=<acc|skill|equip> n=10 best=<등급>`, 스킵 클릭 시 `[VRF] gacha skip rest=<남은 수>`, 다이아 부족 시 `[VRF] gacha fail nudge`. 화면 글자 엔티티 수 전·후 비교 보고(줄어야 함). 결과 칸에 "?" 글자 없음.

### 작업 E — 펫·유물 뽑기 로직 + 유물 화면 (D 다음)
- 파일: `Equip/PetRelicGachaUILogic.mlua`, `ui/RelicUI.ui`, `Lobby/RelicUILogic.mlua`
- 할 일: 펫·유물 탭에 §6-0 단계와 D가 만든 노드(`GBg`·`Back`·`SkipHit`·`Toast`) 사용. §6-5 RelicUI 표 전부(열쇠 아이콘, 문장 툴팁화, 소리, 아이콘 `_IconLogic:Set` 확인, 강화 성공·실패 반응).
- 완료 기준: 펫 1·10장, 유물 1·10개(탭), RelicUI 1·10개 사용·강화 1회에서 각각 `[VRF] gacha reveal tab=<pet|relic|relicui> …`, `[VRF] ui sfx key=…` 로그. RelicUI에서 문장 글자 엔티티 3개 이상 숨김.

### 작업 F — 큐브 결과
- 파일: `ui/CubeResultUI.ui`, `Slot/CubeResultUILogic.mlua`
- 할 일: §6-6 전부. `After` 줄에 CanvasGroup이 없으면 추가.
- 완료 기준: 큐브 1회·[다시]·[이전 유지]·닫기에서 `[VRF] cube render up=<true|false>`, `[VRF] fx PopupClose CubeResult`, `[VRF] ui sfx key=gacha_start|reveal_unique|card_appear`.

### 범위 밖 / 사용자 확인 필요
- 옛 `ui/GachaUI.ui` + `Skill/GachaUILogic.mlua`: 진입 경로 없음. 지울지 확인.
- 유물 상자 그림(자작) → 원본 교체 여부: 작업 G 미리보기 보고 결정.
- 원본 `UIGachapon.img/DirectionSkip`(133×45 "건너뛰기" 그림 버튼): 이번엔 글자·버튼 없이 결과 영역 클릭으로 스킵. 버튼을 원하면 이 그림을 쓴다.
- 소리 RUID는 길이·설명 기준이므로 사용자가 들어 보고 예비 후보로 바꿀 수 있게 `UISoundLogic` 표 한 곳에서만 바꾸면 되도록 한다.
- `BattleHUDLogic`의 팝업·배너 닫힘 연출은 다른 작업자 작업이 끝난 뒤 별도 묶음으로.

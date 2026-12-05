# 05. UI 2차 정적 점검 (2026-12-06)

> 범위: `RootDesk/MyDesk/**/*.mlua`, `ui/*.ui` 39개. 파일은 고치지 않았다(이 문서만 새로 씀). Maker 실행 없음.
> 기준: `Docs/UI-Design-System.md` §14 반복 지적 체크리스트, `CLAUDE.md`, `Docs/UI/UI-Kit-Guide.md` "UI 소리 기준".
> 1차 결과(`03-UI-Audit.md`)와 실측 목록(`00-Live-Findings.md`)에서 **이미 고친 항목은 뺐다.**
> 도구: `.ui`는 `UIBuilder.read`로만 읽었다. 점검 스크립트는 `/private/tmp/claude-501/s/829951910236/scratchpad/r2/a.cjs`(텍스트·금지 영역·닫기 X), `/private/tmp/claude-501/s/829951910236/scratchpad/r2/t.cjs`(런타임 문장), 버튼 글자는 `.builder-work/button_labels/fix_labels.cjs`(쓰기 옵션 없이 실행).
> 좌표: 1920×1080, 화면 가운데 원점.

## 0. 요약

| 항목 | 결과 |
|---|---|
| 1. 크기 펄스·원형 번짐 | **남음.** 결과 팝업 별·보상 칸 "튀어나옴"(0→1.35→1, 0→1.15→1), 지역 선택 입장 버튼 0.6→1 튐, `fx_burst` 2곳(결과 팝업·거래 창). 타로 집어 들기 1→1.12 확대는 12-05 확정과 12-06 금지가 충돌. 옛 층 선택 창(쓰이지 않음)에 펄스·숨쉬기 코드가 남아 있다 |
| 2. 아이콘 직접 대입 | 126곳 → **67곳**으로 줄었다. 아이콘인데 공용 함수를 안 거치는 곳은 **5곳**(결과 보상 아이콘, 계정 초상 4곳 경로, 타로 상자, 지역 상자, 옛 뽑기 화면). 나머지 62곳은 배경·상태·프레임 교체라 예외 |
| 3. mob·skill 분류 소리 | **0건.** 옛 mob 소리 4개(`b6575095…`, `79237981…`, `3a932229…`, `c6813615…`)는 코드·맵·`Global`에서 모두 사라졌다. 키를 안 쓰고 RUID를 직접 쓰는 곳 3곳(타로 4개 속성, 판 레벨업, 오프라인 착지음)만 남았다 |
| 4. 텍스트 과다 | `.ui` 25자 넘는 Text 16개 중 **실제로 보이는 것 5개**(메인 패널 설명 4줄 + 확인창 본문). 나머지는 스스로 꺼져 있거나 쓰이지 않는 배너다. 런타임 안내 문장은 스킬 화면 3종이 남았다 |
| 5. 버튼 글자 넘침 | 늘림 앵커 **0건**. 정적 글자 넘침 경고 4건(전부 BestFit 켜짐이라 실제로는 줄어듦, 여유만 빠듯) |
| 6. 닫기 X·금지 영역 | 금지 영역(x≥740, y≥410)에 걸치는 **켜진 버튼 0건**(1차의 지역 선택 X·각인 `Catch` 해소 확인). 대신 머리띠 X 7개가 §14-2 "위·오른쪽 여백 차이 2px 이하"에 어긋난다(위 8 / 오른쪽 24) |

심각도: **높음** = 금지 연출이 일반 플레이 화면에 바로 보임 / **중간** = 규칙 위반이지만 일부 화면·상태에서만 / **낮음** = 정리·통일, 또는 쓰이지 않는 코드.

---

## 1. 크기 펄스·원형 번짐 연출 잔존

| 파일:줄 | 문제 | 권장 수정 | 심각도 |
|---|---|---|---|
| `Tower/ResultPopupLogic.mlua:593-606` | 결과 화면 큰 별 3개가 0 → 1.12(새 별 1.35) → 1로 **커졌다 작아짐**(스케일 펄스) | 별마다 `_MainPanelLogic:UiRiseIn(e, delay, 24, 0.25)`로 바꾼다. 새 별 강조는 `UiFlash`·`UiPulse`(알파) | 높음 |
| `Tower/ResultPopupLogic.mlua:610-618, 623-628` | 보상 칸이 0 → 1.15 → 1로 **튀어나옴** | 칸마다 `UiRiseIn(le, LootFxDelay + k*LootFxStep, 24, 0.25)`. 끝 처리(UIScale 1 되돌리기)는 지운다 | 높음 |
| `Tower/ResultPopupLogic.mlua:528-531` (+ 속성 `:20-22`) | 결과 팝업이 열릴 때 `fx_burst`(원형 번짐) 1회 | `PlayFx(FxBurst…)` 줄을 지우고 `PopupOpen`만 쓴다. `FxBurstFrames` 속성도 정리 | 높음 |
| `Tower/DealUILogic.mlua:77-79` | 거래(보스 보상 제안) 창 열림에 `UiFx(Deal/FxBurst, "fx_burst")` | `UiFx` 줄 삭제. `PopupOpen`만 남긴다 | 높음 |
| `Lobby/RegionSelectLogic.mlua:792-797` (`ApplyOpen`) | 입장 버튼이 0.6 → 1로 `back()` 이징(넘쳤다 돌아옴)하며 **튀어나옴** | 크기는 1로 고정하고 `bottom` 목록처럼 아래 60px에서 올라오게 한다(위치+알파) | 높음 |
| `Tarot/TarotLogic.mlua:1165-1190` (속성 `PickScale = 1.12`, `:45`) | 카드 고를 때 1 → 1.12로 커지며 올라가 사라짐. 주석상 12-05 사용자 확정 '집어 들기'지만 12-06 규칙(사라짐도 위로+페이드, 크기 변화 금지)과 충돌 | 사용자에게 어느 쪽이 우선인지 확인. 12-06 규칙이 우선이면 `PickScale = 1`(위치·알파만) | 중간(확인 필요) |
| `Lobby/RelicUILogic.mlua:533-535` | 상자에서 나온 유물 아이콘이 36px → 칸 크기로 **한 방향 확대**(펄스는 아님) | 규칙 문구상 크기 변화 금지. 처음부터 칸 크기로 두고 위치+알파로만 나오게 한다 | 중간 |
| `Lobby/LobbyUILogic.mlua:322-330, 332-345, 350-361` (`ApplyOpenAnim`·`ApplyCloseAnim`) | 옛 층 선택 창: 버튼 0.6→1 튐, 행 0.85→1 튐, 닫힘 0.92 축소 | `OpenStageSelect`(:237)가 지역 선택으로 바로 넘어가 **실행되지 않는 코드**. 지우거나 위치+알파로 바꾼다 | 낮음 |
| `Lobby/LobbyUILogic.mlua:676-684` | 옛 층 선택: 고른 행 1→1.04→1 펄스 | 위와 같음(쓰이지 않음) | 낮음 |
| `Lobby/LobbyUILogic.mlua:686-692` | 입장 버튼 숨쉬기(1±0.025) — 창이 꺼져 있어도 매 프레임 계산 | 삭제(보이지 않는 엔티티에 매 프레임 쓰기) | 낮음 |
| `Tarot/TarotLogic.mlua:728` | `PlayPickFx`의 `fx_burst` 기본값. `mode ~= "learn"`이면 바로 돌아가므로(:719) 실행되지 않음 | 기본값을 지우고 `fx_levelup`만 남긴다 | 낮음 |
| `Tower/WorkshopUILogic.mlua:498-510, 592-617` | backeffect(원형 번짐) 프레임 표와 갱신 코드. `StartBurst`가 켜지 않도록 이미 막혀 있음(:614) | 쓰이지 않는 `BurstFrames`·갱신 코드 정리 | 낮음 |

**허용(가로만 접는 카드 뒤집기 등, 따로 표시)**

| 파일:줄 | 내용 |
|---|---|
| `Tower/WorkshopUILogic.mlua:564, 568, 577` | 뒷면 `UIScale (1-p, 1)` → 앞면 `(k, 1)`. 가로만 접는 뒤집기 |
| `Tower/BattleHUDLogic.mlua:1370, 1548` | 머리 위 체력 막대 고정 배율(설정값). 시간 변화 아님 |
| `Tower/MainPanelLogic.mlua:419, 692`, `Slot/SlotUILogic.mlua:668`, `Equip/PetRelicGachaUILogic.mlua:401-402`, `Offline/OfflineUILogic.mlua:473, 595`, `Account/LevelUpUILogic.mlua:232`, `Tarot/TarotLogic.mlua:1190` | 크기를 1로 되돌리는 코드(오프라인 `PoseCell`은 항상 scale 1로 부름) |

---

## 2. 아이콘 직접 대입 (`_IconLogic:Set` / `SetThumb` 미사용)

| 파일:줄 | 문제 | 권장 수정 | 심각도 |
|---|---|---|---|
| `Tower/ResultPopupLogic.mlua:270` → `SetImage` `:155-165` | 결과 보상 아이콘(`it.icon`)을 범용 `SetImage`로 직접 대입. 이어서 `:274-276`이 `PreserveSprite`를 **AspectOnly**로 되돌린다(아이콘 규칙은 None) | 아이콘 줄만 `_IconLogic:Set(iconEnt, it.icon)`. AspectOnly 분기를 지우고, 비율이 필요한 그림은 칸 크기를 그림 비율로 맞춘다 | 중간 |
| `Account/AccountUILogic.mlua:55-59` (`Image`), 호출 `:375, :381, :410, :439` | 계정 칩·좌측·외형 목록·미리보기의 **초상 아이콘**을 `Image()`로 직접 대입(`:126`의 버튼 상태 그림은 예외) | 초상 4곳은 `_IconLogic:Set(e, self:Portrait(...))` 뒤 `Color(1,1,1,1)`. `Image()`는 버튼 상태 그림 전용으로 남긴다 | 중간 |
| `Tarot/TarotLogic.mlua:939` (+ 프레임 교체 `:1009`) | 보물 카드 상자 아이콘 첫 프레임 직접 대입 | 첫 대입만 `_IconLogic:Set`(피벗 보정), 이후 프레임 교체는 예외로 둔다 | 낮음 |
| `Lobby/RegionSelectLogic.mlua:409` | 단계 보상 상자 그림(크기 개별 지정) 직접 대입 | 상자는 아이콘 성격. `_IconLogic:Set` 후 `RectSize` 지정 | 낮음 |
| `Skill/GachaUILogic.mlua:154, 172` | 옛 스킬 뽑기 화면(진입 경로 없음) | 화면 삭제 결정 때 함께 정리 | 낮음 |

예외로 본 나머지 62곳: 공용 버튼 상태(`UIButtonLogic` 3), 프레임 애니메이션(`MainPanelLogic` 3, `ResultPopupLogic:95,109`, `LevelUpUILogic` 2, `QuestUILogic:681`, `OfflineUILogic` 3, `BattleHUDLogic:605`), 등급 배경·테두리·점(`WorkshopUILogic`, `EquipUILogic`, `SlotUILogic:909,926`, `CubeResultUILogic:142`, `CharacterUILogic:1145,1196`), 행·탭·칸 상태(`RegionSelectLogic:371,381,607`, `BossSelectLogic:106`, `MainNavUILogic`, `SymbolUILogic:272`, `GoddessStatusUILogic`), 일러스트·파노라마(`MysteryUILogic:139`, `RegionSelectLogic:562`, `BossSelectLogic:558`, `QuestUILogic:271`), 카드 틀·별(`TarotLogic` 나머지, `MagicBookUILogic:180`), 등급 꼬리표(`GraceUILogic` 3). 1차의 아이콘 52곳은 모두 공용 함수로 옮겨졌다(공용 함수 호출 80곳).

---

## 3. mob·skill 분류 소리 / `_UISoundLogic` 키 미사용

mob·skill 분류 RUID를 UI에 쓰는 곳은 **없다**. 아래는 키 대신 RUID를 직접 쓰는 곳이다(모두 etc 분류라 귀로는 문제없음, 일관성 문제).

| 파일:줄 | 문제 | 권장 수정 | 심각도 |
|---|---|---|---|
| `Tarot/TarotLogic.mlua:50-53, 645-649` | `SfxOpen/SfxCard/SfxHover/SfxPick`에 RUID 직접. `SfxOpen`(`45b40b9c…`)·`SfxPick`(`d1dff9bc…`)은 `UISoundLogic` 표에 없는 소리 | `UISoundLogic.SoundDefs`에 `tarot_open`·`tarot_pick` 키를 추가하고, 속성을 키 문자열로 바꿔 `_UISoundLogic:Play(key)`(MagicBook·Workshop 방식) | 낮음 |
| `Tower/TowerRunManager.mlua:68, 5994-5995` | 판 레벨업 소리를 RUID 속성 + `_SoundService:PlaySound` 직접. RUID는 `levelup` 키와 같지만 볼륨 0.8(표는 0.6) | `_UISoundLogic:PlayToUser("levelup", player.PlayerComponent.UserId)` | 낮음 |
| `Offline/OfflineUILogic.mlua:511` | 보상 착지음에 `_UISoundLogic.ClickSoundRUID`를 꺼내 직접 재생 | `_UISoundLogic:PlayScaled("click", self.LandVolume / 0.8)` 또는 `reward_get` 키 | 낮음 |

전투 쪽 직접 재생(`JobCombat`·`BishopCombat`·`HeroCombat`·`TowerPlayer`·`TowerMonster`·`SkillTestManager:396`)은 스킬·타격음이라 범위 밖이다.

---

## 4. UI 텍스트 과다 (25자 초과)

### 4-1. `.ui` 정적 Text (켜진 것만 문제)

| 파일:경로 | 글자 수 | 문제 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| `MainPanel` `Panel/Content/Skill/List/Row_Execute/Desc` | 33 | 행마다 설명 문장 | 행에는 이름·수치만. 설명은 행 툴팁(`_TooltipLogic:Register`) | 중간 |
| `MainPanel` `…/Row_MesoHunter/Desc` | 32 | 같음 | 같음 | 중간 |
| `MainPanel` `…/Row_Vampire/Desc` | 26 | 같음 | 같음 | 중간 |
| `MainPanel` `Panel/Content/Trait/Effect` | 28 | "같은 특성 100포인트마다 자동 전직 (최대 3차)" | 지우고 특성 제목 툴팁으로 | 낮음 |
| `ConfirmUI` `Root/Box/Body` | 36 | 확인창 본문 | 확인창이라 허용 | — |

꺼져 있어 보이지 않는 것(조치 불필요, 정리만): `AccountUI` 효과 목록 4줄(26~29자, 탭 4에서만 켜짐 — 효과 목록이라 허용), `CharGachaUI` `Banner/Desc`(70자)·`Banner/Period`(36자, `EquipGachaUILogic:157`이 배너를 항상 끔), `RelicUI` `ResultHint`·`Sub`, `SymbolUI` `Sub`·`PermHint`, `MainPanel` `Trait/Bonus` — 1차 지적 후 스스로 꺼짐.

### 4-2. 런타임에 화면 글자로 넣는 문장 (툴팁 제외)

| 파일:줄 | 문제 | 권장 수정 | 심각도 |
|---|---|---|---|
| `Skill/HeroSkillUILogic.mlua:582` | 기본 안내 "위쪽 장착 칸을 누른 뒤 아래에서 바꿔 낄 스킬을 고르세요"(32자)가 `Msg`에 항상 표시 | 기본값을 ""로. 장착 칸 선택 상태는 테두리 색으로 | 중간 |
| `Skill/HeroSkillUILogic.mlua:575-578` | `Info/SynthInfo`에 합성 확률 문장(약 45자)·"가장 높은 등급이라 합성할 수 없습니다" | 합성 버튼 툴팁으로 옮기고, 불가는 버튼 비활성만(고유 패시브 쪽 `:619`처럼) | 중간 |
| `Skill/HeroSkillUILogic.mlua:600-605` | 고유 패시브 `Info/Category` "패시브 · 콤보 자원 (장착 칸 사용 안 함)"(27~30자) | "패시브 · 콤보"로 줄이고 괄호 설명은 툴팁 | 낮음 |
| `Tarot/TarotLogic.mlua:556` | 메인 패널 효과 칸 "아직 배운 스킬이 없습니다 (레벨업마다 스킬 카드 1장 선택)"(34자) | "배운 스킬 없음"으로 | 낮음 |
| `Engrave/EngraveUILogic.mlua:736` | 각인 안내 "남은 포인트가 없습니다 (계정 레벨업으로 획득)"(26자) | 괄호 부분 삭제 | 낮음 |

툴팁·확률 모달 안의 긴 문장(`BattleHUDLogic:151,422,443,451`, `SymbolUILogic:102`, `RelicUILogic:54`, `EnergyShopUILogic:217`, `EngraveUILogic:348`, `SkillGachaUILogic:594`, `CharGachaUILogic:893-896`, 직업 패시브 설명표)은 규칙상 허용이다.

---

## 5. 버튼 글자 넘침 (`fix_labels.cjs` 보고 모드)

- 글자 레이어 늘림 앵커: **0건**.
- 글자 폭 경고(필요 폭 > 글자 칸 − 12): 4건. 모두 BestFit이 켜져 있어 실제로는 줄어든다. 여유가 빠듯하다는 뜻이다.

| 파일:경로 | 글자 | 필요 / 칸 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| `GrowthUI` `Root/Slot/Pot/BuyGold/Labels/Front` | "메소 3,000" (22, BestFit) | 115 / 100 | 칸이 버튼(110)보다 좁다. 메소 아이콘 + 숫자만 두거나 버튼 폭을 늘린다 | 중간 |
| `GrowthUI` `Root/Slot/Pot/Buy/Labels/Front` | "다이아 30" | 98 / 100 | 다이아 아이콘 + "30" | 낮음 |
| `CharGachaUI` `Root/Pet/Info/Buy10/Labels/Front` | "10장 · 450" (24) | 122 / 133 | 재화 아이콘 + 숫자 | 낮음 |
| `TarotUI` `Choice/Reroll/Labels/Front` | "다시 뽑기 (1)" (24) | 153 / 160 | 문구를 "다시 뽑기"로, 횟수는 작은 배지 | 낮음 |

1차의 `CharGachaUI Root/Equip/Result/BtnTen`(BestFit 꺼짐)은 장비 뽑기 폐지로 패널이 항상 꺼져 있어 해당 없음.

---

## 6. 닫기 X 위치 · 시스템 버튼 영역

- 금지 영역(x≥740, y≥410)과 겹치는 **켜진 ButtonComponent 0건**(전체 화면 크기 버튼 포함). `LobbyUI Root/RegionSelect/closeX`는 위 끝 408(2px 여유), `EngraveUI Panel/Catch` 해소 확인.
- 닫기 X 21개의 창 여백(창 = 가장 가까운 300×200 이상 그림 부모)을 쟀다.

| 파일:경로 | 현재 | 문제 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| `AttendanceUI`·`CubeResultUI`·`EnergyShopUI`·`EquipFusionUI`·`MissionUI` `Root/Frame/Header/Close`, `QuestUI` `Root/Card/Frame/Header/Close`·`Root/Talk/Frame/Header/Close` (7개) | 48×48, 위 여백 8 / 오른쪽 여백 24 | §14-2 "위·오른쪽 여백 같게(차이 2px 이하)" 위반(차이 16). 12-02 "머리띠 X 48·pos [0,0]" 규칙을 따른 결과라 **두 규칙이 충돌** | 사용자 확인 후 하나로. §14가 우선이면 Close를 x −16 이동(오른쪽 여백 = 위 여백) 또는 Header를 위·오른쪽 16 안쪽으로 | 중간(확인 필요) |
| `MainPanel` `Panel/Close` | 64×64, 위 16 / 오른쪽 20, **Hit 없음** | 여백 차이 4, 누르는 영역 88 없음 | x +4, 투명 `Hit` 88×88 자식 | 낮음 |
| `BattleHUD` `RewardBox/Close` | 66×66 + Hit, 여백 14/14 | 크기만 규격(48/64) 밖 | 64×64 | 낮음 |
| `CharGachaUI`·`CharacterUI`·`GrowthUI` `Root/Close`, `GraceUI`·`SymbolUI` `Panel/Close`, `GachaUI` `Panel/Close` | 66/64, Hit 없음, 모두 스스로 꺼져 있고 켜는 코드 없음 | 전체 페이지라 X 없음이 기준. 지금은 영향 없음 | 쓰지 않으면 꺼 둔 채 유지(같은 이름 재생성 금지 규칙 때문에 삭제보다 유지 권장) | 낮음 |

---

## 7. 고칠 묶음 제안 (파일이 겹치지 않게)

### 묶음 A — 결과·전투 팝업 연출과 소리 (높음 4건)
- 파일: `Tower/ResultPopupLogic.mlua`, `Tower/DealUILogic.mlua`, `Tarot/TarotLogic.mlua`, `ui/TarotUI`, `Game/UISoundLogic.mlua`, `Tower/TowerRunManager.mlua`(:68, :5994-5995만)
- 할 일: 결과 별·보상 칸을 `UiRiseIn`으로, `fx_burst` 2곳 삭제, 결과 보상 아이콘 `_IconLogic:Set` + AspectOnly 분기 삭제, 타로 `PickScale`(사용자 확인 후), 타로 죽은 `fx_burst` 기본값 정리, 타로 상자 첫 프레임 `Set`, 타로 효과 칸 문장 줄이기(:556), `Reroll` 문구, 타로 소리를 키로(`UISoundLogic`에 `tarot_open`·`tarot_pick` 추가), 판 레벨업 `PlayToUser("levelup")`.

### 묶음 B — 로비·유물 연출
- 파일: `Lobby/RegionSelectLogic.mlua`, `Lobby/LobbyUILogic.mlua`, `Lobby/RelicUILogic.mlua`
- 할 일: 입장 버튼 튐(:792-797)을 위치+알파로, 옛 층 선택 창 스케일 연출·숨쉬기 삭제(또는 위치+알파로), 유물 아이콘 36→칸 확대 제거, 단계 상자 `_IconLogic:Set`.

### 묶음 C — 글자 줄이기·아이콘·닫기 X 보조
- 파일: `Skill/HeroSkillUILogic.mlua`, `Account/AccountUILogic.mlua`, `Offline/OfflineUILogic.mlua`, `Engrave/EngraveUILogic.mlua`, `Tower/MainPanelLogic.mlua`, `ui/MainPanel`, `ui/GrowthUI`, `ui/CharGachaUI`, `ui/BattleHUD`
- 할 일: 스킬 화면 안내·합성 문장·분류 문장 줄이기, 계정 초상 4곳 `_IconLogic:Set`, 오프라인 착지음 키로, 각인 안내 괄호 삭제, 메인 패널 `Row_*/Desc`·`Trait/Effect`를 툴팁으로, 메인 패널 X 여백·Hit 88, 성장 `BuyGold`·`Buy`와 펫 `Buy10`을 아이콘+숫자로, 전투 보상 상자 X 64×64.

### 묶음 D — 머리띠 닫기 X 여백 (사용자 확인 후)
- 파일: `ui/AttendanceUI`, `ui/CubeResultUI`, `ui/EnergyShopUI`, `ui/EquipFusionUI`, `ui/MissionUI`, `ui/QuestUI`
- 할 일: §14-2(여백 같게)와 12-02(머리띠 X pos [0,0]) 중 하나로 정한 뒤 7개를 같은 값으로 맞추고 `kit.checkSafe` 확인. 결정 전에는 손대지 않는다.

> 공통: `.ui`는 빌더 스크립트 파일로만 고친다(셸 문자열에 `.ui` 경로 직접 금지). 자식 있는 엔티티는 지웠다가 같은 이름으로 만들지 않는다. 끝나면 Maker refresh → 10초 → play 한 번으로 묶음 전체 확인, 전·후 스크린샷 첨부.
> 확인하지 못한 것: `@Logic` 속성값을 Maker 인스펙터(맵·Global 쪽)에서 덮어쓴 경우는 정적 점검으로 알 수 없다(`.model`은 빌더 전용이라 셸로 검색하지 않았다).

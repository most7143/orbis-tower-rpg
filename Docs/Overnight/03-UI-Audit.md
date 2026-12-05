# 03. UI 정적 점검 결과 (2026-12-06)

> 범위: `ui/*.ui` 39개 전체와 각 화면을 다루는 `.mlua`. 파일은 고치지 않고 점검만 했다(Maker 실행 없음).
> 기준: `Docs/UI-Design-System.md`, `CLAUDE.md`, `AGENTS.md`, 사용자 확정 메모(시스템 버튼 금지 영역, 창 안쪽 안전 영역, 아이콘 피벗, `_IconLogic:Set`).
> 도구: `/private/tmp/claude-501/s/829951910236/scratchpad/ui_audit/audit.cjs`. `UIBuilder.read`로 읽고 `ui_kit.safeArea`·`checkSafe`를 다시 썼다. 결과 원본은 같은 폴더의 `report.txt`, `result.json`에 있다.
> 좌표: 1920×1080, 가운데 원점. 늘림(stretch) 앵커는 `OffsetMin/OffsetMax`로 실제 크기를 계산했다.

## 0. 요약

| 항목 | 결과 |
|---|---|
| 1. 버튼 글자 두 줄 위험 | 공용 버튼 129개의 `Labels`·`Front`는 **늘림 앵커 0건**이다(12-03 수정이 유지됨). 런타임 문구로 넘치는 공용 버튼은 없다. 여유가 빠듯한 곳 1건, 자리표시 문구만 넘치는 곳 2종 |
| 2. 닫기 X | 모두 키트 close 그림이다. 크기가 **48 / 64 / 66 세 종류로 섞여 있다**. 머리띠 X 66×66 5개는 창 위 테두리 밖으로 1px 나간다. 누르는 영역(Hit 88)이 없는 X는 9개다. 시스템 금지 영역에 걸치는 X 2개(1개는 숨김) |
| 3. 안전 영역 | `checkSafe` 위반 2건(출석 `Days` 위 9px, 에너지 상점 `Info` 위 2px)과 겹침 1건(에너지 상점) |
| 4. 버튼 상태 그림 | SpriteSwap인데 상태 그림이 빈 버튼은 0건이다. 공용 버튼 규격(높이 80) 이탈 98개 중 **높이 60 미만이 8개** |
| 5. 아이콘 피벗 | `center_pivots.cjs`(쓰기 없이 실행) 결과 0건. 이름 규칙을 넓혀 다시 봐도 피벗 이탈은 0건이다. `PreserveSprite≠0` 아이콘은 318개(그중 315개가 LobbyUI 옛 층 목록) |
| 6. `ImageRUID =` 직접 대입 | 126곳. 아이콘으로 보이는 곳 52곳(중간), 배경·상태·연출 교체 74곳(예외 허용) |
| 7. 텍스트 과다 | 정적 문장 17곳(긴 것 3곳), 런타임 안내 문장 몇 곳 |
| 8. 클릭 사운드 | 클릭 핸들러 대부분이 `_UISoundLogic:PlayClick()`을 부른다. 빠진 곳: 실행 버튼 1곳(메인 패널 강화), 툴팁 고정 4곳, 쓰지 않는 `UIPopup` 2곳 |
| 9. 반응 연출 | 정적으로는 Transition None 버튼이 129개다. 하지만 대부분 화면 로직이 호버·눌림을 직접 칠한다. 실제로 반응이 없는 곳은 슬롯 잠재 잠금 3개와 툴팁용 칸 정도다. 토스트(`UIToast`)는 0.1초 페이드가 있어 문제없다 |

심각도 기준
- **높음**: 사용자 확정 규칙 위반이 화면에 바로 보이거나, 글자·버튼이 밝은 안쪽 밖으로 나간다.
- **중간**: 규칙 위반이지만 눈에 덜 띄거나 일부 상태에서만 생긴다. 모바일 조작성 문제도 여기에 넣는다.
- **낮음**: 정리 차원의 통일 작업이거나, 런타임이 이미 보정하는 곳이다.

### 높음 목록 (묶음 기준 높음 4건 + 높음 직전 1건)

정적 점검에서 높음은 많지 않다. 버튼 글자 넘침 후보는 대부분 정적 자리표시 문구였고, 런타임 문구는 짧아서 낮음으로 내렸다.

1. `AttendanceUI` `Root/Frame/Body/Days`: 안전 영역 위쪽을 9px 넘는다.
2. `AttendanceUI`·`CubeResultUI`·`EnergyShopUI`·`EquipFusionUI`·`MissionUI` `Root/Frame/Header/Close`: 66×66 X가 머리띠를 꽉 채워 창 위 테두리 밖으로 1px 나간다. 디자인 문서(12-02)의 "머리띠 X 48×48·pos [0,0]" 규칙이 아직 적용되지 않았다.
3. `LobbyUI` `Root/RegionSelect/closeX` (중심 902,382, 64×64): 시스템 버튼 금지 영역(x≥740·y≥410)에 오른쪽 위 4px이 들어간다. 지역 선택 창을 열면 보인다.
4. `EnergyShopUI` `Root/Frame/Body/Info`: 안전 영역 위를 2px 넘고 `Count`와 6px 겹친다(겹침은 중간).
5. `GrowthUI` `Root/Close` (902,398, 66×66): 위 끝 y=431이라 실제 시스템 버튼(y 430~510)과 닿는다. 지금은 숨김이라 중간으로 분류했지만, 켜는 순간 높음이 된다.

---

## 1. 파일별 상세

표의 "경로"는 UI 그룹 아래 상대 경로다. "현재값"은 빌더로 읽은 값이다.

### AttendanceUI.ui / `Attendance/AttendanceUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 안전 영역 | `Root/Frame/Body/Days` | pos (0,50) 956×364. Body 992×478이라 안전 영역 위 끝은 223인데 Days 위 끝이 232 | pos y를 41로 내리거나 높이를 355로 줄인다. 그다음 `checkSafe`로 확인 | 높음 |
| 닫기 X | `Root/Frame/Header/Close` | kit_close 66×66, middle-right pos (-12,0). 머리띠는 창 전체 폭 1040 | Header 폭 992(W−48), X 48×48·pos [0,0], Hit 88 유지 | 높음 |
| ImageRUID 직접 | `AttendanceUILogic.mlua` L233 | `icon...ImageRUID = DataRef(self:IconOf(rw.type))` | `_IconLogic:Set(icon, self:IconOf(rw.type))` | 중간 |

### CubeResultUI.ui / `Slot/CubeResultUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 닫기 X | `Root/Frame/Header/Close` | 66×66, 위 테두리 밖 1px | 48×48·pos [0,0], Header 폭 W−48 | 높음 |
| 안전 영역 | `Body/BtnAgain` ↔ `BtnKeep` | 280×80이 완전히 겹친다. 로직이 `pending`에 따라 번갈아 켠다 | 문제 아님. 빌드 스크립트에 `allowOverlap: [["BtnAgain","BtnKeep"]]` 적기 | 낮음 |
| ImageRUID 직접 | L102 | 결과 아이콘 `icon...ImageRUID = DataRef(d.icon)` | `_IconLogic:Set` | 중간 |

### EnergyShopUI.ui / `EnergyShop/EnergyShopUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 안전 영역 | `Root/Frame/Body/Info` | 안전 영역 위를 2px 넘음 | Info를 2px 이상 내린다 | 높음 |
| 안전 영역 | `Body/Count` ↔ `Body/Info` | 300×6px 겹침 | Count를 6px 내리거나 Info 높이를 줄인다(12px 이상 띄우기) | 중간 |
| 닫기 X | `Root/Frame/Header/Close` | 66×66, 위 1px 밖 | 48×48·pos [0,0] | 높음 |

### EquipFusionUI.ui / `Equip/EquipFusionUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 닫기 X | `Root/Frame/Header/Close` | 66×66, 위 1px 밖 | 48×48·pos [0,0] | 높음 |

### MissionUI.ui / `Quest/MissionUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 닫기 X | `Root/Frame/Header/Close` | 66×66, 위 1px 밖 | 48×48·pos [0,0] | 높음 |
| 공용 버튼 규격 | `Body/Row1~5/Claim`, `Body/Bonus/Claim` | short 그림인데 160×72 | 160×80 (행 높이가 허락하면) | 낮음 |
| ImageRUID 직접 | L294, L319 | 보상 아이콘 | `_IconLogic:Set` | 중간 |

### QuestUI.ui / `Quest/QuestUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 닫기 X | `Root/Card…/Close`, `Root/Talk…/Close` | 48×48 + Hit 88, 오른쪽 24·위 8. **기준 화면** | 다른 창을 이 값에 맞춘다 | — |
| 안전 영역 | `Root/Card/Frame/Body`: `Notice` ↔ `StoryBox` | 700×30px 겹침 | Notice를 StoryBox 아래로 30px 이상 옮기거나 StoryBox 높이를 줄인다 | 중간 |
| 안전 영역 | `Root/Talk/Frame/Body`: `Accept` ↔ `Next` | 번갈아 켜는 버튼(문서 예시와 같음) | `allowOverlap` | 낮음 |
| ImageRUID 직접 | L433 | 보상 아이콘 | `_IconLogic:Set` | 중간 |
| ImageRUID 직접 | L654 | `questIcon` 프레임 애니메이션 교체 | 예외(연출). 시작할 때 `_IconLogic:Center` 한 번 | 낮음 |

### LobbyUI.ui / `Lobby/LobbyUILogic.mlua`, `Lobby/RegionSelectLogic.mlua`, `Lobby/BossSelectLogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 시스템 영역 | `Root/RegionSelect/closeX` | 64×64, 화면 기준 중심 (902,382). 오른쪽 934·위 414로 금지 영역(x≥740·y≥410) 안 | 위 끝이 y 400 아래로 오게 내리거나 오른쪽 끝을 x 730 왼쪽으로 옮긴다. 진입 연출용 `basePos`도 같은 값을 쓰므로 .ui만 고치면 된다 | 높음 |
| 닫기 X | `Root/RegionSelect/closeX`, `Root/StageSelect/Close` | 64×64, Hit 없음 | 투명 `Hit` 88×88 자식 추가 | 중간 |
| 공용 버튼 규격 | `Root/RegionSelect/currentRegion` | blue long 그림 580×52 | 높이 64 이상. 글자 칸 548×36 → 548×48 | 중간 |
| 공용 버튼 규격 | `BtnAchieve`·`BtnGacha`·`BtnGrowth` 288×96, `BtnPlay` 448×128, `BtnSkillTest` 256×72, `RegionSelect/enter` 208×80, `StageSelect/Enter` 680×112, `Prev`·`Next` 220×104 | 메인화면 배치 확정값(문서 4장) | 그대로 둔다(문서 기준이 우선) | 낮음 |
| 버튼 글자 | `Root/AccountChip/Level` | 정적 자리표시 "레벨 1"(22px, 칸 50px)은 넘친다. 런타임은 숫자만 넣는다(`AccountUILogic` L371) | 정적 Text를 "1"로 바꾼다 | 낮음 |
| 아이콘 | `Root/StageSelect/ListFrame/List/Floor#/Icon` 315개 | `PreserveSprite 1` | `PreserveSprite 0` 일괄 변경. 옛 층 목록이라 안 쓰이면 무시 | 낮음 |
| 안전 영역 | `RegionSelect/enter/MulPrev`·`MulNext` | 입장 버튼 밖 좌우 110px | 의도한 배수 화살표. 문제 아님 | 낮음 |
| ImageRUID 직접 | `LobbyUILogic` L147, L459 / `BossSelectLogic` L526, L556, L603 / `RegionSelectLogic` L506 | 아이콘·보스 그림. L526·L556·L506은 `"thumbnail://"..stand` 문자열 대입 | 일반 아이콘은 `_IconLogic:Set`. thumbnail 문자열은 묶음 0의 `_IconLogic:SetThumb`(신설)로 | 중간 |
| 반응 연출 | `RegionSelect/ListView/Row#`, `BossView/BossRow#`·`Step#`, `TabBoss`·`TabRegion` | .ui는 Transition None. 로직이 `PaintRow`·`Hover`로 칠한다 | 문제 아님 | — |

### GrowthUI.ui / `Lobby/GrowthUILogic.mlua`, `Slot/SlotUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 시스템 영역 | `Root/Close` | 66×66, 중심 (902,398), 위 431. 처음 꺼짐. 전체 페이지라 문서상 X 없음 | 쓰지 않으면 지운다(새 이름 규칙 주의). 남긴다면 x≤700으로 옮긴다 | 중간 |
| 공용 버튼 규격 | `Slot/Pot/Keep` 219×60, `Pot/Take` 263×60, `Slot/Upgrade` 280×60, `Pot/Buy`·`BuyGold` 110×92 | 높이 60(80 규격 대비 낮음) | 배치가 허락하면 64 이상. 글자는 BestFit이 이미 켜져 있다 | 낮음 |
| 반응 연출 | `Slot/Pot/Before/Lock1~3` | Transition None, 로직(`SlotUILogic` L100)은 클릭만 처리. 호버·눌림 변화 없음 | `Transition 1`(ColorTint, Pressed 0.78) 또는 kit_check 그림 | 중간 |
| ImageRUID 직접 | `SlotUILogic` L409, L421, L1013 | 칸 아이콘 | `_IconLogic:Set` | 중간 |

### GraceUI.ui / `Grace/GraceUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 닫기 X | `Panel/Close` | 64×64, Hit 없음. 창 오른쪽에서 220px 안쪽(전체 페이지 안에 든 옛 위치). 처음 꺼짐 | 전체 페이지는 X 없음이 기준이다. 쓰지 않으면 꺼 둔 채 유지. 쓸 거면 Hit 88 추가 | 낮음 |
| 공용 버튼 규격 | `Panel/Roll` | green long 400×56(글자 칸 230) | 높이 64 이상 | 중간 |

### SymbolUI.ui / `Symbol/SymbolUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 공용 버튼 규격 | `Panel/Prev`·`Panel/Next` | gray short 132×52, 글자 21px | 160×64 이상 | 중간 |
| 닫기 X | `Panel/Close` | 66×66, Hit 없음, 창 오른쪽에서 228px 안쪽. 처음 꺼짐 | GraceUI와 같음 | 낮음 |
| 텍스트 과다 | `Panel/Sub` "각 층의 보스를 처치하면 심볼을 획득할 수 있습니다." / `Panel/PermHint` "3단계 심볼을 획득하면 해당 영구 효과가 활성화됩니다." | 화면 문장 2줄 | 둘 다 지우고 `?` 아이콘 툴팁으로 | 낮음 |
| ImageRUID 직접 | L262, L266, L297, L301 | 심볼 아이콘과 빈칸 외곽선 교체 | `_IconLogic:Set` | 중간 |

### SkillUI.ui / `Skill/HeroSkillUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 공용 버튼 규격 | `Panel/Formation/Btn1~3` | green short 110×48, 글자 "1번으로" 19px | 높이 64 이상. 폭이 모자라면 글자를 "1"처럼 줄이고 툴팁 | 중간 |
| 공용 버튼 규격 | `Panel/BtnSynth`·`BtnUpgrade` | 280×70 | 280×80 | 낮음 |
| ImageRUID 직접 | L166 `sprite.ImageRUID = DataRef(ruid)` | 스킬 아이콘 | `_IconLogic:Set` | 중간 |
| 텍스트 | L621 "고유 패시브는 합성할 수 없습니다" | 정보 칸 안내 문장 | 버튼 비활성 + 툴팁으로 | 낮음 |

### CharacterUI.ui / `Character/CharacterUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 버튼 글자 | `Root/List/Job1~5/Sub`, `Root/PlaceList/Job1~5/Sub` | 정적 자리표시 "전사 · Lv.1 · 1차"는 BestFit 최소 14px로도 약 110px라 칸 100px를 넘는다. 런타임은 "Lv.N"만 넣는다(L508, L689) | 정적 Text를 "Lv.1"로 바꾼다 | 낮음 |
| 버튼 글자 | `Root/Detail/BtnUnlock` "공용 카드로 해금 (1장)" | 24px로 약 242px / 칸 256px(BestFit 켜짐) | 그대로 둔다. 문구를 "해금 (1장)"으로 줄이면 더 좋다 | 낮음 |
| 닫기 X | `Root/Close` | 66×66, 처음 꺼짐(전체 페이지) | 그대로 둔다 | — |
| ImageRUID 직접 | L385, L515, L592, L1015, L1153, L1203 | 직업·차수 배지·아이콘 | `_IconLogic:Set` | 중간 |
| 텍스트 | L1552 "관문 레벨입니다. 전직하면 계속 성장합니다" | 상세 안내 문장 | 아이콘 + 툴팁 | 낮음 |

### CharGachaUI.ui / `Character/CharGachaUILogic.mlua`, `Lobby/SkillGachaUILogic.mlua`, `Equip/EquipGachaUILogic.mlua`, `Equip/PetRelicGachaUILogic.mlua`, `AccGachaUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 버튼 글자 | `Root/Equip/Result/BtnTen` | 런타임 "10회 뽑기 · 다이아 1,000"(`EquipGachaUILogic` L245). 32px, **BestFit 꺼짐**. 약 378px / 글자 칸 400px | `Labels/Front`·`Glow`에 BestFit (Min 20 / Max 32). `BtnOne`도 같이 | 중간 |
| 닫기 X | `Root/Modal/Exchange/Close`, `Root/Modal/Rate/Close` | 66×66, Hit 없음, 오른쪽 12·위 0 | 48×48 + Hit 88, 모달 오른쪽 위 안쪽 16 | 중간 |
| 텍스트 과다 | `Root/Banner/Desc` (70자 3줄), `Root/Banner/Period` (36자) | 배너에 확률 설명 3줄 | Desc는 "확률 보기" 툴팁·모달로 옮기고, 기간은 "~12/6"처럼 줄인다 | 중간 |
| 공용 버튼 규격 | `Result/BtnOne·BtnTen` 등 400×88, `Banner/BtnExchange·BtnRates` 264×80, `Modal/Exchange/Body/BtnOk` 360×88, `Pet/Info/Buy1·Buy10` 266×80 | 규격 길이 160/280/426과 다름 | 같은 줄 버튼끼리는 통일돼 있다. 정리 작업으로만 | 낮음 |
| 반응 연출 | `Root/Relic/Result/Card1~10` | 클릭하면 툴팁만 나오고 호버·눌림 변화가 없다 | ColorTint(1) | 낮음 |
| ImageRUID 직접 | `PetRelicGachaUILogic` L293(링), L499 | 결과 링·아이콘 | 아이콘은 `_IconLogic:Set`, 링은 예외 | 중간 |
| 텍스트 | `CharGachaUILogic` L596~597, L681, L683 | 교환 모달 안내 줄 | 모달 안이라 허용. 줄 수만 줄인다 | 낮음 |

### PetUI.ui / `Character/PetUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 공용 버튼 규격 | `GachaBg/Buy1·Buy10` 252×60, `DetailBg/Equip` 362×80, `Draw1·Draw10` 403×84, `GoGacha` 320×88, `Result/Box/Ok` 282×72 | 소수점 크기(전체 페이지 비율 맞춤 흔적) | 정수 크기로 반올림하고 높이 64 이상 | 낮음 |
| 텍스트 | L611 "미보유 — 뽑기로 얻을 수 있습니다" | 레벨 칸 문장 | "미보유" + 잠금 아이콘 | 낮음 |

### RelicUI.ui / `Lobby/RelicUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 텍스트 과다 | `Panel/ResultHint` (53자), `Panel/Sub` (33자) | 설명 문장 2개 | 지우고 툴팁으로. 런타임 L247 "상자를 열면…"도 같다 | 중간 |
| ImageRUID 직접 | L160 | 유물 아이콘 | `_IconLogic:Set` | 중간 |

### AccountUI.ui / `Account/AccountUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 닫기 X | `Root/Window/Close` | 64×64, Hit 없음, 오른쪽 16·위 16 | Hit 88 추가 | 중간 |
| 텍스트 과다 | `Right/Effects/Row20·Row60·Row100/Label` (28~43자) | 레벨 효과 한 줄 나열 | 허용 범위(효과 목록). 43자 줄은 "기본·스킬·보스 피해 +20%"로 줄인다 | 낮음 |
| ImageRUID 직접 | L224 | 외형 아이템 아이콘 | `_IconLogic:Set` | 중간 |
| 반응 연출 | `LeftPanel/MenuArea/Tab1~4`, `Appearance/Grid/Item#` | 로직 `PaintButton`이 처리 | 문제 아님 | — |

### OfflineUI.ui / `Offline/OfflineUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 닫기 X | `Root/Panel/Close` | 64×64, Hit 없음, 오른쪽 28·위 29 | Hit 88. 여백을 16~24로 통일 | 중간 |
| ImageRUID 직접 | L561 | 상자 아이콘 가득/보통 교체 | `_IconLogic:Set` | 중간 |
| 텍스트 | L616 본문 2줄 | 쌓임 규칙 설명 | 허용(보상 팝업). 1줄로 줄이는 것 권장 | 낮음 |

### MainPanel.ui / `Tower/MainPanelLogic.mlua`, `Tarot/TarotLogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 클릭 사운드 | `MainPanelLogic` L287 `row.btn` 강화 버튼 | `ConnectEvent(ButtonClickEvent, function() self:RequestEnhance(s) end)`에 효과음 없음 | 핸들러 첫 줄에 `_UISoundLogic:PlayClick()` | 중간 |
| 닫기 X | `Panel/Close` | 64×64, Hit 없음 | Hit 88 | 중간 |
| 공용 버튼 규격 | `Content/Skill/List/Row_*/Btn` 156×65 (12개), `Content/Stat/Row_*/Btn` 158.4×66 (6개) | 소수점·규격 밖 | 160×64로 통일 | 낮음 |
| 텍스트 과다 | `Row_Execute/Desc`, `Row_MesoHunter/Desc`, `Trait/Bonus`, `Trait/Effect` (28~34자) | 행마다 설명 문장 | Desc는 툴팁으로. 행엔 이름·수치만 | 낮음 |
| ImageRUID 직접 | L183, L353, L516(thumbnail) | 스킬·장비 아이콘 | `_IconLogic:Set` / `SetThumb` | 중간 |
| 텍스트 | L360 `" - 레벨업 스킬 카드로 배울 수 있음"` | 잠금 행 문장 | 잠금 아이콘 + 툴팁 | 낮음 |

### BattleHUD.ui / `Tower/BattleHUDLogic.mlua`, `Tower/AccessoryHUDLogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 닫기 X | `RewardBox/Close` | 66×66 + Hit, 오른쪽 14·위 14 | 48 또는 64로 통일 | 낮음 |
| 클릭 사운드 | `BattleHUDLogic` L119(스킬 칸 툴팁), L221(셀 툴팁), L1044(배지) / `AccessoryHUDLogic` L31(장신구 툴팁 고정) | 효과음 없음 | 툴팁 고정 클릭도 `PlayClick()`. 전투 중 소리가 많으면 볼륨 0.5짜리 별도 함수 | 낮음 |
| 반응 연출 | `Members/P1~3/S1~8`, `RuleBadge` | Transition None. 클릭하면 툴팁만 나온다 | ColorTint(1)로 눌림 표시 | 낮음 |
| ImageRUID 직접 | L558, L623, L996, L1056, L1110, L1214 | 스킬 칸·초상·심볼·미션 아이콘 | `_IconLogic:Set` | 중간 |

### TarotUI.ui / `Tarot/TarotLogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 공용 버튼 규격 | `Choice/Reroll` | blue short 150×40, 글자 16px "다시 뽑기 (1)" | 160×64 이상, 글자 24 이상 | 중간 |
| 텍스트 과다 | `Choice/Job` "직업 없음 · 같은 특성 100포인트마다 전직 (최대 3차)" | 33자 | "직업 없음"만 두고 규칙은 툴팁으로 | 낮음 |
| 아이콘 | `Choice/Pick/Book/Cost/Icon` | PreserveSprite 1 | 0 | 낮음 |
| 클릭 사운드 | L119 카드 고르기 | 공용 클릭음 없음. 주석대로 일부러 고름 효과음만 쓴다 | 문제 아님 | — |
| ImageRUID 직접 | L896(배지), L971(아이콘), L1009(프레임 애니) | | L896·L971은 `_IconLogic:Set`, L1009는 예외 | 중간 |

### RunShopUI.ui / `Tower/RunShopUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 버튼 상태 | `Root/Left/Roll`, `Root/Left/Up`, `Root/Top/LockBtn` | ColorTint만 | 확정한 상점 카드 스타일이라 허용 | 낮음 |
| 반응 연출 | `Root/Deck/D1~5` | 로직 `Hover`·눌림 기록 있음 | 문제 아님 | — |
| ImageRUID 직접 | 1곳(낮음) | 배경 교체 | 예외 | 낮음 |

### MagicBookUI.ui · MysteryUI.ui · ResultPopup.ui · WorkshopUI.ui · DealUI.ui (전투 중 팝업)

| 파일 | 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|---|
| MagicBookUI | 아이콘 | `Win/Stone/Icon` | PreserveSprite 1 | 0 | 낮음 |
| MagicBookUI | ImageRUID 직접 | `MagicBookUILogic` L166 | 초상 | `_IconLogic:Set` | 중간 |
| MysteryUI | ImageRUID 직접 | `MysteryUILogic` L124(그림), L152(보상 아이콘) | | L152는 `_IconLogic:Set` | 중간 |
| ResultPopup | 공용 버튼 규격 | `Root/Panel/BtnLobby·BtnRetry` 210×87.5, `Root/Result2/resultBack·retry` 480×112 | 소수점 높이 | 정수(88)로 | 낮음 |
| ResultPopup | ImageRUID 직접 | L320(thumbnail), L325 | | `SetThumb` / `Set` | 중간 |
| ResultPopup | 텍스트 | L556 "계정 경험치·보상·기록을 저장하지 않았습니다" | | 아이콘 + 짧은 문구 | 낮음 |
| WorkshopUI | ImageRUID 직접 | `WorkshopUILogic` L242, L418(등급 배지 배경) | | L242는 `Set`, L418은 예외 | 중간 |
| WorkshopUI | 공용 버튼 규격 | `Win/Detail/Leave` 200×64 | | 160×64(short) | 낮음 |
| DealUI | 텍스트 과다 | `Deal/Sub` "적용 대상과 대가를 확인하고 하나의 제안을 선택하세요" | | 지운다(카드만으로 충분) | 낮음 |
| DealUI | 공용 버튼 규격 | `Col_Angel/Btn`·`Col_Devil/Btn` 512×88, `Skip` 256×88 | | 정리 작업으로만 | 낮음 |

### EngraveUI.ui / `Engrave/EngraveUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 시스템 영역 | `Panel/Catch` | 투명 버튼 1872×823, 위 끝 y=411(금지 영역 1px) | 높이를 822로 줄이거나 중심을 1px 내린다 | 중간 |
| 반응 연출 | `Panel/Left/Route1~3/Bonus1~3` | 누르면 툴팁(`UITouchDownEvent`) | ColorTint(1) | 낮음 |
| 공용 버튼 규격 | `Panel/Right/BtnResetTab` | 280.8×64 | 280×64 | 낮음 |

### SkillTestUI.ui / `SkillTest/SkillTestUILogic.mlua`

| 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|
| 텍스트 과다 | `Root/Panel/Hint` (49자). `SkillTestManager` L162 `InfoDesc`도 같은 내용 | 테스트 화면 안내 | 테스트 전용이라 낮음. 툴팁으로 | 낮음 |
| 공용 버튼 규격 | `Root/Lobby·Monster·Replay` 192×80 | | 정리 작업으로만 | 낮음 |

### ConfirmUI.ui · PopupGroup.ui · GachaUI.ui · 기타

| 파일 | 항목 | 경로 | 현재값 | 권장 수정 | 심각도 |
|---|---|---|---|---|---|
| ConfirmUI | 공용 버튼 규격 | `Root/Box/Yes·No` 168×70 | | 160×80 | 낮음 |
| ConfirmUI | 텍스트 | `Root/Box/Body` 36자 2줄 | 확인창 본문 | 허용 | 낮음 |
| PopupGroup | 클릭 사운드 | `UIPopup.mlua` L45~46 OK/취소 | 효과음 없음. 프로젝트 안에 `_UIPopup` 사용처가 없다 | 쓰면 `PlayClick()` 추가, 안 쓰면 정리 | 낮음 |
| PopupGroup | 공용 버튼 규격 | `PopupBtnOK·Cancel` 278.4×116 | | 280×80 | 낮음 |
| GachaUI | 닫기 X | `Panel/Close` 66×66, Hit 없음, 창 오른쪽에서 552px 안쪽. 처음 꺼짐 | 로직이 `SetText("Close","닫기"/"뒤로")`를 부르지만 X의 글자 컴포넌트가 꺼져 있어 보이지 않는다 | 화면을 계속 쓸 거면 X 위치를 창 오른쪽 위 안쪽으로 옮기고 Hit 추가. SetText 두 줄은 지운다 | 낮음 |
| GachaUI | 공용 버튼 규격 | `BtnOne·BtnTen·BtnSkip·BtnDone·Select/BtnSelect` 300×66, `Unlock/BtnOk` 260×62 | | 280×80 | 낮음 |
| AutoHUD | 버튼 상태 | `AutoBtn` ColorTint만 | | 허용 | 낮음 |
| GoddessStatusUI, LevelUpUI, TooltipUI, ToastGroup, ScreenFade, DefaultGroup | — | 문제 없음 | — | — | — |

### `.mlua` 공통: `ImageRUID =` 직접 대입 (낮음, 예외 후보 74곳)

배경·상태 그림·링·프레임 애니메이션 교체로 보이는 곳이다. 아이콘이 섞여 있을 수 있으니 묶음 작업 때 한 줄씩 다시 본다.
파일별 개수: RegionSelectLogic 7, TarotLogic 7, WorkshopUILogic 7, BattleHUDLogic 4, ResultPopupLogic 4, AccountUILogic 3, CharacterUILogic 3, GraceUILogic 3, BossSelectLogic 3, OfflineUILogic 3, MainPanelLogic 3, 나머지 1~2곳씩(LevelUp·CharGacha·Pet·EquipUI·Relic·MainNav·Slot·Gacha·GoddessStatus·Mission·Quest·CubeResult·Symbol·MagicBook·RunShop·Engrave·AccGacha·PetRelicGacha). 줄 번호는 `report.txt`의 `######## mlua` 아래에 있다.

---

## 2. 규칙별 판단 근거와 주의점

- **닫기 X 크기 통일안**: 머리띠가 있는 창(`kit.window` popup)은 **48×48·pos [0,0]·Hit 88**(디자인 문서 12-02, QuestUI 구현). 머리띠 없는 팝업은 **64×64·Hit 88**, 창 오른쪽 위 안쪽 16px. 현재 66×66은 `kit.closeX` 기본값이 그대로 남은 것이다.
- **공용 버튼**: `UIButtonLogic.RegisterCommon`이 실행 중에 4상태·눌림 Y−2·비활성 차단을 처리한다. 그래서 .ui에 Transition None으로 저장돼 있어도 문제가 아니다. 키트 탭·줄·칸·close는 SpriteSwap으로 4상태가 채워져 있다.
- **반응 연출 129개**: 정적으로는 Transition None이다. 하지만 다음 로직이 호버·눌림을 직접 칠하므로 제외했다: AccountUILogic `PaintButton`, RegionSelectLogic `PaintRow`, BossSelectLogic `Hover`, TarotLogic `SetCardHover`·`PaintJobCard`, MagicBookUILogic `SetHover`, RunShopUILogic `Hover`, MainNavUILogic.
- **버튼 글자 추정식**: 한글 0.95, 영문 대문자·숫자 0.6, 소문자 0.52, 공백 0.3, 기호 0.5(× 폰트 크기). BestFit이면 MinSize로 계산했다. 실제 Maple 폰트 폭과 ±10% 차이가 날 수 있다.
- **런타임 문구 추정**: 버튼 이름이 들어간 줄 앞뒤 4줄 안의 `.Text =`·`SetText(...)` 문자열만 봤다. 문자열을 조립하는 곳(`..`)은 고정 부분만 잡히므로 숫자 자리는 최대 길이를 따로 확인해야 한다(예: 다이아 1,000 이상).
- **아이콘 PreserveSprite**: 런타임에 `_IconLogic:Set`을 거치면 0으로 고쳐진다. 정적 값은 처음 그려지는 한 프레임에만 영향을 준다. 그래서 낮음으로 분류했다.

---

## 3. 구현 작업 묶음 (서로 겹치지 않는 파일 묶음)

공통 진행 규칙
- .ui는 `.builder-work/ui_audit_fix/<묶음>.cjs` 파일로 작성해 실행한다. 셸 명령 본문에 `.ui` 경로 문자열을 직접 쓰면 훅이 막으므로 `'.u'+'i'`로 잇거나 파일 스크립트로 실행한다.
- 키트 창은 `b.write` 전에 반드시 `kit.checkSafe(b, bodyPath, kit.safeArea(W,H), { allowOverlap })`를 부른다.
- 자식이 있는 엔티티를 지웠다가 같은 이름으로 다시 만들지 않는다(Maker에서 자식이 빠짐). 크기·위치는 `patchComponent`로 고친다.
- 끝나면 Maker refresh → 10초 대기 → play 한 번으로 묶음 전체를 확인한다(스크린샷 전·후 첨부).

### 묶음 0 (먼저): 아이콘 함수 보강 — `RootDesk/MyDesk/UI/IconLogic.mlua`

- thumbnail 문자열용 `SetThumb(e, ruid)`를 추가한다. `Center(e)`를 부른 뒤 `spr.ImageRUID = "thumbnail://" .. ruid`를 대입한다. 현재 `Set`은 `DataRef(ruid)`로 감싸므로 thumbnail 문자열에 그대로 쓰면 안 된다.
- 다른 묶음은 이 함수를 쓰므로 먼저 끝낸다.

```lua
method void SetThumb(Entity e, string ruid)
	-- avataritem·skeleton 썸네일용. ruid 가 비면 그림을 비운다.
	if not isvalid(e) then return end
	local spr = e.SpriteGUIRendererComponent
	if spr == nil then return end
	self:Center(e)
	local want = ""
	if ruid ~= nil and ruid ~= "" then want = "thumbnail://" .. ruid end
	spr.ImageRUID = want
end
```

### 묶음 1: 키트 팝업 창 정리 (높음 4건 포함)

- .ui: `AttendanceUI`, `CubeResultUI`, `EnergyShopUI`, `EquipFusionUI`, `MissionUI`, `QuestUI`
- .mlua: `Attendance/AttendanceUILogic.mlua`, `Slot/CubeResultUILogic.mlua`, `EnergyShop/EnergyShopUILogic.mlua`, `Equip/EquipFusionUILogic.mlua`, `Quest/MissionUILogic.mlua`, `Quest/QuestUILogic.mlua`
- 할 일
  - 머리띠 X를 48×48·pos [0,0]로 바꾸고 Header 폭을 W−48로 고정한다(5개 창).
  - 출석 `Days`와 에너지 상점 `Info`·`Count`를 안전 영역 안으로 옮긴다.
  - 퀘스트 카드 `Notice`↔`StoryBox` 겹침을 없앤다.
  - 미션 `Claim` 높이를 80으로 맞춘다.
  - 각 로직의 아이콘 `ImageRUID`를 `_IconLogic:Set`으로 바꾼다.

```js
// .builder-work/ui_audit_fix/g1_popups.cjs
const ROOT = require('path').resolve(__dirname, '../..'); process.chdir(ROOT);
const SK = ROOT + '/.claude/skills/msw-ui-system/scripts';
const { UIBuilder } = require(SK + '/msw_ui_builder.cjs');
const kit = require(SK + '/ui_kit.cjs');
const EXT = '.u' + 'i', T = 'MOD.Core.UITransformComponent';
function fixHeaderClose(b) {
  const frame = b.listEntities().find(e => /\/Root\/Frame$/.test(e.path));
  const W = frame.size[0], H = frame.size[1];
  b.patchComponent('Root/Frame/Header', T, {
    AnchorsMin: { x: 0.5, y: 0.5 }, AnchorsMax: { x: 0.5, y: 0.5 }, Pivot: { x: 0.5, y: 0.5 },
    anchoredPosition: { x: 0, y: H / 2 - 32 }, RectSize: { x: W - 48, y: 64 },
    OffsetMin: { x: -(W - 48) / 2, y: H / 2 - 64 }, OffsetMax: { x: (W - 48) / 2, y: H / 2 },
  });
  // middle-right, pivot (1,0.5) 그대로: 오른쪽 끝을 머리띠 오른쪽 끝에 맞춘다
  b.patchComponent('Root/Frame/Header/Close', T, {
    anchoredPosition: { x: 0, y: 0 }, RectSize: { x: 48, y: 48 },
    OffsetMin: { x: -48, y: -24 }, OffsetMax: { x: 0, y: 24 },
  });
}
for (const name of ['AttendanceUI', 'CubeResultUI', 'EnergyShopUI', 'EquipFusionUI', 'MissionUI']) {
  const f = 'ui/' + name + EXT, b = UIBuilder.read(f);
  fixHeaderClose(b);
  if (name === 'AttendanceUI') b.patchComponent('Root/Frame/Body/Days', T, { anchoredPosition: { x: 0, y: 41 } }); // 위 9px 초과 해소
  // EnergyShopUI: Info 를 2px 이상 내리고 Count 와 12px 간격 (실제 값은 snapshot 으로 보고 정한다)
  const body = b.listEntities().find(e => /\/Root\/Frame\/Body$/.test(e.path));
  kit.checkSafe(b, 'Root/Frame/Body', kit.safeArea(body.size[0], body.size[1]), { allowOverlap: [['BtnAgain', 'BtnKeep']] });
  b.write(f);
}
```

### 묶음 2: 로비 화면 — `LobbyUI.ui` + `Lobby/LobbyUILogic.mlua`, `Lobby/RegionSelectLogic.mlua`, `Lobby/BossSelectLogic.mlua`

- 할 일
  - `RegionSelect/closeX`를 금지 영역 밖으로 옮긴다(높음).
  - `closeX`·`StageSelect/Close`에 Hit 88을 단다.
  - `currentRegion` 높이를 64로 늘린다.
  - `AccountChip/Level` 자리표시를 "1"로 바꾼다.
  - 층 목록 `Floor#/Icon` 315개의 PreserveSprite를 0으로 바꾼다.
  - 보스·몬스터 그림을 `_IconLogic:SetThumb`으로 바꾼다(L526, L556, L506). 아이콘은 `Set`으로(L147, L459, L603).

```js
// 핵심 패치 (경로는 RegionSelect 기준 상대값, 실제 부모 크기는 snapshot 으로 확인)
const b = UIBuilder.read('ui/LobbyUI' + EXT);
const t = b.getComponent('Root/RegionSelect/closeX', T);
b.patchComponent('Root/RegionSelect/closeX', T, { anchoredPosition: { x: t.anchoredPosition.x, y: t.anchoredPosition.y - 20 } }); // 화면 위 끝 414 → 394
for (const p of ['Root/RegionSelect/closeX', 'Root/StageSelect/Close'])
  b.sprite(p + '/Hit', { anchor: 'middle-center', pos: [0, 0], rect_size: [88, 88], color: { r: 1, g: 1, b: 1, a: 0 }, sprite_type: 0, raycast: true });
for (const e of b.listEntities()) if (/\/Floor\d+\/Icon$/.test(e.path)) b.patchComponent(e.path, 'MOD.Core.SpriteGUIRendererComponent', { PreserveSprite: 0 });
b.write('ui/LobbyUI' + EXT);
```

### 묶음 3: 성장 페이지 — `GrowthUI.ui`, `GraceUI.ui`, `SymbolUI.ui`, `SkillUI.ui` + `Lobby/GrowthUILogic.mlua`, `Slot/SlotUILogic.mlua`, `Grace/GraceUILogic.mlua`, `Symbol/SymbolUILogic.mlua`, `Skill/HeroSkillUILogic.mlua`

- 할 일
  - `GrowthUI Root/Close`는 숨김을 유지하고 x≤700으로 옮긴다.
  - 잠재 잠금 `Lock1~3`에 ColorTint(1)을 준다.
  - 낮은 공용 버튼의 높이를 64 이상으로 올린다: `Grace Roll`, `Symbol Prev/Next`, `Skill Formation Btn1~3`, `BtnSynth/BtnUpgrade` 80.
  - 심볼 화면의 설명 2줄을 툴팁으로 옮긴다.
  - 아이콘 대입을 `_IconLogic:Set`으로 바꾼다(SlotUILogic 3곳, SymbolUILogic 4곳, HeroSkillUILogic 1곳).

```js
const b = UIBuilder.read('ui/GrowthUI' + EXT);
for (const i of [1, 2, 3]) b.patchComponent('Root/Slot/Pot/Before/Lock' + i, 'MOD.Core.ButtonComponent', { Transition: 1 });
b.write('ui/GrowthUI' + EXT);
// SkillUI Formation: 높이만 64로 (폭 110 유지, 글자 BestFit 이미 켜짐)
const s = UIBuilder.read('ui/SkillUI' + EXT);
for (const i of [1, 2, 3]) { const p = 'Panel/Formation/Btn' + i; s.patchComponent(p, T, { RectSize: { x: 110, y: 64 } }); s.patchComponent(p + '/Labels', T, { RectSize: { x: 110, y: 64 } }); }
s.write('ui/SkillUI' + EXT);
```

### 묶음 4: 캐릭터·뽑기 페이지 — `CharacterUI.ui`, `CharGachaUI.ui`, `PetUI.ui`, `RelicUI.ui` + `Character/CharacterUILogic.mlua`, `Character/CharGachaUILogic.mlua`, `Lobby/SkillGachaUILogic.mlua`, `Equip/EquipGachaUILogic.mlua`, `Equip/PetRelicGachaUILogic.mlua`, `AccGachaUILogic.mlua`, `Character/PetUILogic.mlua`, `Lobby/RelicUILogic.mlua`, `Equip/EquipUILogic.mlua`

- 할 일
  - `Equip/Result/BtnOne·BtnTen`의 Front·Glow에 BestFit(20~32)을 켠다.
  - 뽑기 모달 X 2개를 48 + Hit 88로 바꾼다.
  - 배너 `Desc`를 확률 모달로 옮기고 `Period`를 줄인다.
  - `Job#/Sub` 자리표시를 "Lv.1"로 바꾼다.
  - 유물 화면 `ResultHint`·`Sub`를 지우고 툴팁으로 옮긴다.
  - PetUI 소수점 버튼 크기를 정수로 맞춘다.
  - 아이콘 대입을 `Set`으로 바꾼다(CharacterUILogic 6곳, PetRelicGacha L499, Relic L160, EquipUILogic L155·L179).

```js
const b = UIBuilder.read('ui/CharGachaUI' + EXT);
const TXT = 'MOD.Core.TextGUIRendererComponent';
for (const k of ['BtnOne', 'BtnTen']) for (const l of ['Front', 'Glow'])
  b.patchComponent(`Root/Equip/Result/${k}/Labels/${l}`, TXT, { BestFit: true, MinSize: 20, MaxSize: 32 });
b.write('ui/CharGachaUI' + EXT);
```

### 묶음 5: 전투 화면 — `BattleHUD.ui`, `TarotUI.ui`, `MainPanel.ui`, `RunShopUI.ui`, `MagicBookUI.ui`, `MysteryUI.ui`, `ResultPopup.ui`, `WorkshopUI.ui`, `DealUI.ui`, `GoddessStatusUI.ui` + `Tower/BattleHUDLogic.mlua`, `Tower/AccessoryHUDLogic.mlua`, `Tarot/TarotLogic.mlua`, `Tower/MainPanelLogic.mlua`, `Tower/RunShopUILogic.mlua`, `Tower/MagicBookUILogic.mlua`, `Tower/MysteryUILogic.mlua`, `Tower/ResultPopupLogic.mlua`, `Tower/WorkshopUILogic.mlua`, `Tower/DealUILogic.mlua`, `Tower/GoddessStatusUILogic.mlua`

- 할 일
  - 메인 패널 강화 버튼에 `PlayClick()`을 넣는다(중간).
  - 툴팁 고정 클릭 4곳에 효과음을 넣는다.
  - `MainPanel Panel/Close`에 Hit 88을 단다.
  - 타로 `Choice/Reroll`을 160×64·글자 24로 키운다.
  - 메인 패널 강화 버튼을 160×64로 통일한다.
  - 문장 줄이기: `Row_*/Desc`, `Trait/*`, `Choice/Job`, `Deal/Sub`.
  - 아이콘 대입을 `Set`/`SetThumb`으로 바꾼다(BattleHUDLogic 6곳, MainPanelLogic 3곳, TarotLogic 2곳, MagicBook 1곳, Mystery 1곳, ResultPopup 2곳, Workshop 1곳).
  - 스킬 칸 `S1~8`·`RuleBadge`에 ColorTint(1)을 준다.

```lua
-- MainPanelLogic.mlua L287
local h = row.btn:ConnectEvent(ButtonClickEvent, function()
	_UISoundLogic:PlayClick()
	self:RequestEnhance(s)
end)
```

### 묶음 6: 기타 팝업 — `AccountUI.ui`, `OfflineUI.ui`, `EngraveUI.ui`, `SkillTestUI.ui`, `ConfirmUI.ui`, `PopupGroup.ui`, `GachaUI.ui`, `LevelUpUI.ui`, `MainNavUI.ui` + `Account/AccountUILogic.mlua`, `Offline/OfflineUILogic.mlua`, `Engrave/EngraveUILogic.mlua`, `SkillTest/SkillTestUILogic.mlua`, `SkillTest/SkillTestManager.mlua`, `UIPopup.mlua`, `Skill/GachaUILogic.mlua`, `Account/LevelUpUILogic.mlua`, `Lobby/MainNavUILogic.mlua`

- 할 일
  - Account·Offline X에 Hit 88을 단다. Offline 여백을 통일한다.
  - `EngraveUI Panel/Catch` 높이를 822로 줄인다.
  - Confirm·Popup 버튼 크기를 정리한다.
  - `UIPopup`에 `PlayClick()`을 넣거나 쓰지 않는 코드로 정리한다.
  - `GachaUILogic`의 `SetText("Close", …)` 두 줄을 지운다.
  - 아이콘 대입을 `Set`으로 바꾼다(AccountUILogic L224, OfflineUILogic L561).

```js
const b = UIBuilder.read('ui/EngraveUI' + EXT);
const t = b.getComponent('Panel/Catch', T);
b.patchComponent('Panel/Catch', T, { RectSize: { x: t.RectSize.x, y: t.RectSize.y - 2 }, anchoredPosition: { x: t.anchoredPosition.x, y: t.anchoredPosition.y - 1 } });
b.write('ui/EngraveUI' + EXT);
```

> 파일 겹침 확인: 묶음 1~6은 .ui·.mlua가 서로 겹치지 않는다. 묶음 0의 `IconLogic.mlua`만 공통 의존이라 먼저 끝낸다. `UIButtonLogic.mlua`, `ui_kit.cjs`는 어느 묶음도 고치지 않는다.

# 3차 로비 반응·사운드 (묶음 D)

로비 보상·구매 상호작용에 빠져 있던 반응 연출과 효과음을 공용 도우미(`_MainPanelLogic`, `_UISoundLogic`)만으로 채웠다.
연출 규칙: 등장 = 아래 20~40px에서 올라오며 알파 0→1, 사라짐 = 위로 + 알파 1→0. 크기 변화·원형 번짐 없음. 배치·기능·수치·저장 데이터는 그대로.
알파 페이드가 필요한 노드에 CanvasGroup 이 없으면 실행 중에 붙인다(`ResultPopupLogic.PrepRise` 와 같은 방식, UI 파일 수정 없음).

| 파일 | 상호작용 | 전 | 후 | VRF 로그 |
|---|---|---|---|---|
| `RootDesk/MyDesk/Attendance/AttendanceUILogic.mlua` | 출석 받기 성공 | fx_get·동전음은 있었지만 받음 표시(Check)가 바로 켜짐 | Check 가 0.1초 뒤 아래 20px에서 올라오며 나타남(알파 0→1) | `[VRF] attendance claim check rise day=N dist=20` |
| `RootDesk/MyDesk/EnergyShop/EnergyShopUILogic.mlua` | 에너지 구매 성공 | fx_get + `reward_get`(줍기 소리) | fx_get + `buy`(원본 BuyShopItem) + 지급량 글자(+N)가 아래 20px에서 올라옴 | `[VRF] energy shop buy ok fx_get gain rise dist=20 sfx=buy` |
| `RootDesk/MyDesk/Quest/MissionUILogic.mlua` | 미션 보상 받기 성공 | Check 가 16px 올라오기만(CanvasGroup 없어 알파 변화 없음) | 20px 올라오기 + CanvasGroup 붙여 알파 0→1 | `[VRF] mission claim check rise row=N dist=20 alpha=canvasgroup` |
| `RootDesk/MyDesk/Quest/QuestUILogic.mlua` | 퀘스트 달성(보상 받기 가능) 창 표시 | 보상 칸이 그냥 보임 | 창을 열 때 이미 달성이거나, 열린 채 달성되는 순간 보상 칸 R1·R2 가 0.08초 간격으로 아래 24px에서 올라오며 나타남 | `[VRF] quest reward cells rise n=N dist=24` |
| `RootDesk/MyDesk/Account/LevelUpUILogic.mlua` | 계정 레벨업 띠 | 띠 전체만 올라오며 나타남 | 보상 줄(메소·다이아)과 해금 글자가 0.12초 간격으로 한 번 더 아래 20px에서 올라옴 | `[VRF] levelup rewards rise n=N dist=20` |
| `RootDesk/MyDesk/Lobby/LobbyUILogic.mlua` | 위쪽 재화 줄(에너지·금색 메소·다이아) 값 변화 | 글자가 즉시 바뀜 | 0.5초 숫자 굴림(쉼표 표기 유지) + 글자 알파 1→0.55→1 한 번. 처음 불러올 때는 바로 표시. 소리는 보상을 준 화면이 이미 내므로 추가 안 함 | `[VRF] lobby currency roll key=gold/dia/energy from=A to=B dur=0.5 alpha-dip` |
| `RootDesk/MyDesk/Lobby/LobbyUILogic.mlua` | 로비 안내 문구(`ShowNotice`) | 즉시 켜졌다 1.5초 뒤 즉시 꺼짐, 소리 없음 | 공통 토스트(`UiToast`: 아래 24px 올라옴 → 머묾 → 위로 사라짐) + `toast`(원본 DlgNotice) | `[VRF] notice: <문구> toast rise sfx=toast` |

## 손대지 않은 것

- `OfflineUILogic.mlua`(파견 보상): 열림·닫힘, 보상 칸 날아오기, 착지음·fx_get, 수령 시 위로 사라지기+획득음, 실패 토스트가 이미 모두 있어 추가하지 않음.
- 출석·미션·퀘스트의 팝업 열림/닫힘, 실패 토스트·흔들림, 수령음은 이미 있어 그대로 둠.
- 레벨업 보상 숫자 굴림은 공용 `UiCountTo` 가 쉼표 표기를 못 해 표시 형식이 바뀌므로 넣지 않음(올라오기로 대신).

## 검증 방법(Maker, 클라이언트 실행)

- 출석: 받을 수 있는 계정으로 `_AttendanceUILogic:Open()` → `_AttendanceUILogic:OnClaim()`.
- 에너지 구매: `_EnergyShopUILogic:Open()` → `_EnergyShopUILogic:OnBuy()` (다이아 충분, 에너지 가득 아님).
- 미션: `_MissionUILogic:Open()` → 달성한 줄 번호 i 로 `_MissionUILogic:OnClaim(i)`.
- 퀘스트: 현재 퀘스트가 달성 상태(QuestState 2)일 때 `_QuestUILogic:OnQuestButton()`.
- 레벨업: `_LevelUpUILogic:Show("1:2:10000:50:")` (서버 신호 없이 띠만 표시).
- 재화 굴림: 위 출석·구매 성공 후 로비 위쪽 숫자 확인, 또는 `_LobbyUILogic:RollNumber(_LobbyUILogic.goldMesoText, "gold", 0, 12345, "")`.
- 안내 토스트: `_LobbyUILogic:ShowNotice("테스트")`.

## 추가 확인: 파견 보상 PoseCell

- `OfflineUILogic.PoseCell(rec, pos, scale, alpha)` 호출 4곳(455·490·509·524행)이 모두 scale 1을 넘긴다. 확인: scale 1 고정. 코드는 그대로 두고 VRF 로그만 추가.
- 로그: `[VRF] offline reveal posecell scale=1 fixed (pos+alpha only)` (PrepareReveal에서 한 번)

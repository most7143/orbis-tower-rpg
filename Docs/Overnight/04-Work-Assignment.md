# 구현 배정표 (2026-12-06 밤샘)

근거 문서: 00-Live-Findings / 01-Repeated-Fixes / 02-Feedback-Sound-Gacha-Plan / 03-UI-Audit.
파일은 한 묶음만 고친다(동시 작업 충돌 방지). Maker 실측은 총괄(메인 세션)이 순서대로 한다.
경로는 `RootDesk/MyDesk/` 기준(ui는 `ui/`).

## 1단계 (동시)
| 묶음 | 담당 파일 | 내용 |
|---|---|---|
| P1-A 공용 기반 | `Tower/MainPanelLogic.mlua`, `Game/UISoundLogic.mlua`(신규), `Docs/UI/UI-Kit-Guide.md` | 02 묶음 A |
| P1-G 원본 리소스 | `output/ui/gacha_orig/`, `output/preview/`, SSD `수정한리소스/` | 02 묶음 G (코드 없음) |
| P1-L 로비 | LobbyUI(ui), `Lobby/LobbyUILogic`, `Lobby/RegionSelectLogic`, `Lobby/BossSelectLogic` | 03 묶음 2 |
| P1-S 성장 | GrowthUI·GraceUI·SymbolUI·SkillUI(ui), `Lobby/GrowthUILogic`, `Slot/SlotUILogic`, `Grace/GraceUILogic`, `Symbol/SymbolUILogic`, `Skill/HeroSkillUILogic` | 03 묶음 3 |

## 2단계 (P1-A 끝난 뒤 동시)
| 묶음 | 담당 파일 | 내용 |
|---|---|---|
| P2-K 키트 팝업 | Attendance·CubeResult·EnergyShop·EquipFusion·Mission·Quest의 ui와 로직 | 03 묶음 1 + 02 묶음 C 일부 + 02 묶음 F |
| P2-B 전투·상점 | RunShop·BattleHUD·Tarot·MagicBook·Mystery·ResultPopup·Workshop·Deal·GoddessStatus의 ui와 로직, AccessoryHUDLogic, TowerRunManager(소리 속성만) | 03 묶음 5 + 02 묶음 B + C 일부 |
| P2-G 뽑기 | CharGachaUI·RelicUI·CharacterUI·PetUI(ui), CharGacha·EquipGacha·AccGacha·SkillGacha·PetRelicGacha·RelicUI·Character·Pet·Equip 로직 | 02 묶음 D·E + 03 묶음 4 |
| P2-O 기타 팝업 | Account·Offline·Engrave·SkillTest·Confirm·PopupGroup·LevelUp·MainNav의 ui와 로직 | 03 묶음 6 + 02 묶음 C 나머지 |

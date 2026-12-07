# 07. 내부 영어 키 화면 노출 점검 (정적 점검, 2026-12-06)

범위: `RootDesk/MyDesk/**/*.mlua`(`.codeblock` 제외)에서 `_TooltipLogic:ShowText/ShowItems`, `.Text =`, `SetText(`로 들어가는 문자열.
찾은 대상: 능력치·효과 키(`AtkPct`·`EliteDmg` 등), 슬롯 키(`Ring`·`Weapon` 등), 직업 키, 등급 키, 속성 키가 한국어 변환 없이 붙는 곳.
`or key` 대체값은 실제 표·코드 안 이름표에 그 키 문구가 빠져 있는지까지 확인했다.

## 실제 노출 (고침)

| 파일:줄 | 노출 내용 | 조치 | 실측 방법 |
|---|---|---|---|
| `RootDesk/MyDesk/AccGachaUILogic.mlua:151` `EffectLines` | 장신구 뽑기 툴팁 부가 옵션이 `s[1]`(예: `EliteDmg +8`) 그대로 | (이전 작업에서 고침) `AccessorySubTable.csv` Label + 초록 `#9BF07A` | 장신구 뽑기 결과 칸·보유 칸 툴팁: `_AccGachaUILogic` 결과 칸 `/Result/CellN` 터치 → 부가 옵션 줄이 한국어인지 |
| `RootDesk/MyDesk/Character/CharacterUILogic.mlua:1233` `RefreshSkillInfo` | 캐릭터 화면 스킬 상세의 종류 줄에 속성 Id가 그대로 (`마법 · Holy`, `Fire`, `Dark`, `Lightning`). `JobSkillTable.Element`의 영어 Id 31개(Holy 22·Fire 4·Dark 4·Lightning 1)와 `CharJobTable.Element`(Bishop=Holy)가 대상 | `_BattleHUDLogic:ElemName(elem)`으로 `ElementTable.Name`(성·불·어둠·번개) 표시. 표에 없는 한글 값(`불`·`신성` 등)은 그대로 | 로비 → 캐릭터 화면에서 비숍 선택 → 스킬 칸(에너지 볼트 등) 선택. `_CharacterUILogic:SelectSkill(i)` 후 `/ui/.../Detail/SkillInfo/Kind` 글자가 `마법 · 성`처럼 나오는지 |

## 노출 없음 (확인만)

| 파일:줄 | 확인 내용 | 결과 |
|---|---|---|
| `Tower/WorkshopUILogic.mlua:195` `ItemLines` | 장신구 부가 옵션 `subLabels[s[1]] or s[1]` | 부가 옵션 키는 `AccessorySubTable`에서만 뽑히고 11개 모두 Label 있음 |
| `Tower/AccessoryHUDLogic.mlua:84` | 빈 칸 부위 이름 | `slotNames` 3부위 모두 한글 |
| `Tower/TowerRunManager.mlua:10222` 상점 능력치 카드 | `label[st.effect] or st.effect` | 기본 `ShopStatDefs`(AtkPct·Crit·HpPct) 모두 이름표에 있음 |
| `Tower/TowerRunManager.mlua:9305` `GoddessEffectText` | 거래 효과 `names[effect] or effect` | `DealTable` Eff1/Eff2 값 11종 모두 이름표 또는 개별 문구로 처리 |
| `Tower/TowerRunManager.mlua:4465` `MissionRewardText` | 돌발 미션 보상 키 | `SurpriseMissionTable` 보상 4종 모두 문구 있음 |
| `Tower/TowerRunManager.mlua:3842` `SlotKoName` | 부위 이름 | `EquipSlotTable` 5부위 모두 이름표에 있음 |
| `Character/PlayerGear.mlua:341` `PartName` | 부위 이름 | `EquipSlotTable.SlotName`에서 읽음(표가 없을 때만 키) |
| `Character/PlayerGear.mlua:504/1651` `LineLabelT/LineLabelMul` | 잠재 옵션 `id .. " {v}"` 대체 | `GearPotTable` 34행 모두 Label 있음 |
| `Equip/EquipGachaUILogic.mlua:183`, `Tower/WorkshopUILogic.mlua:266` `JobName` | 직업 이름 | `CharJobTable` 5직업 + `Any` 모두 이름표에 있음 |
| `Character/CharacterUILogic.mlua:877` `PassiveLine` | 패시브 추가 효과 | `CharPassiveTable.Extra` 6종 모두 이름표에 있음 |
| `Character/CharacterUILogic.mlua:1231` 공격 타입 | `names[atk] or atk` | 값이 P/M뿐 |
| `Attendance`·`Quest` `NameOf`, `Quest/MissionUILogic.mlua:172` | 보상·미션 종류 | 표 값(meso·dia·energy, 미션 종류) 모두 문구 있음. `bonus`는 `NameOf`를 거치지 않음 |
| `Character/PetUILogic.mlua` `EffText`, `Symbol`, `Relic`, `Engrave` | 효과 문구 | 각 표의 Desc/Label/Name 사용, 빈칸 없음 |
| `Tower/BattleHUDLogic.mlua:430` 약점 | 속성 Id | `ElemName`으로 변환 중 |
| `Tooltip/TooltipLogic.mlua` `ShowSkill` | 공격 타입·속성 | `CombatTag`로 한글 변환 중 |

## 남겨 둔 것

- `SkillTest/SkillTestManager.mlua:282` 스킬 이펙트 시험장 설명 줄에 `sk.type`(ProcType 영어 값, 예: `Heal`·`Dice`)이 붙는다. 개발용 시험 맵이라 고치지 않았다.
- 서버 `Reply`/`MissionReply` 등이 모르는 응답 코드일 때 코드 문자열을 그대로 돌려주는 대체(`return code`)는 능력치 키가 아니라 이번 범위에서 뺐다.

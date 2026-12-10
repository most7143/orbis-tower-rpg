> 최신 기준: 2026-12-08 · 상태: 현재 유효 (캐릭터 스킬의 기준 문서)

# 캐릭터 스킬 — 고정 7개 · 메소 확률 강화 · 돌파 해금

이전 문서(보관): 스킬 뽑기·장착 `Archive/Docs-20261208/Character-Skill-Deck-Redesign.md` → 스킬 포인트 `Archive/Docs-20261208/Skill-Point-System.md` → **이 문서**.
코드: `RootDesk/MyDesk/Character/PlayerSkillDeck.mlua`(서버, 저장) · `CharacterUILogic.mlua`(캐릭터 → 스킬 탭).

## 1. 폐지된 것 (2026-12-07~08)
- 스킬 뽑기·스킬 조각·스킬 장착, 캐릭터 뽑기·차수 구분.
- 스킬 포인트(SP)·각성서·각성석·스킬북·공용 카드·교환 포인트. 스킬 초기화 기능.
- 뽑기는 **장신구·펫·유물**만 남았다(재화 탭, `Currency-Shop-Design.md`).

## 2. 스킬 칸 (직업마다 고정, 장착 없음)
| 칸 | 표 Slot 키 | 열리는 캐릭터 레벨 |
|---|---|---|
| 고유 패시브 S | (`CharPassiveTable`, 3단계) | Lv.1 (2단계 Lv.9 · 3단계 Lv.21) |
| 액티브 1 / 2 / 3 | Main / Sub / Tech | 1 / 6 / 18 |
| 패시브 1 / 2 / 3 | P2 / P3 / P4 | 1 / 12 / 24 |
| 궁극기 U | Ult | 30 |

- 스킬 7개 = 액티브 3 + 패시브 3 + 궁극기 1. 표 `Data/CharSkillPoolTable.csv`(직업당 7줄). 칸 해금 레벨은 `PlayerSkillDeck.SlotLevels`.
- 캐릭터 레벨 효과(공·방·체 +10% 등)는 `Data/CharLevelEffectTable.csv`. 캐릭터 레벨은 성장의 비약 + 메소로 올린다(`PlayerRoster`, `CharLevelTable` Lv30 누적 3,499,980). 정보 탭에서 최대 레벨(Lv.30)이면 비약 게이지는 꽉 찬 채 "MAX", 레벨업 버튼은 비활성 "MAX"로 남긴다(숨기지 않음, 2026-12-10).

## 3. 스킬 강화 (최대 Lv.7, 메소만)
| 시도 | 1→2 | 2→3 | 3→4 | 4→5 | 5→6 | 6→7 |
|---|---|---|---|---|---|---|
| 메소(1회) | 1,000 | 2,500 | 6,000 | 15,000 | 35,000 | 70,000 |
| 기본 성공 확률 | 100% | 90% | 75% | 60% | 45% | 30% |

- 실패: 레벨 유지, 메소는 소모, 그 스킬 보정 **+10%p**(`PityStepPct`). 성공하면 보정 0. 실제 확률 = min(100, 기본 + 보정).
- 레벨당 위력 +15%(`LvDmgPct`). 설정: `UpMesoList`·`UpRateList`·`MaxSkillLv`.
- 서버 결과 `SkillUpMsg` = `ok:Id:레벨` / `fail:Id:보정%` / 오류 코드(meso·max·locked…).

## 4. 돌파 (`Data/SkillBreakTable.csv` `UnlockLv`)
- 기본 돌파 3개(UnlockLv 1): 스킬을 얻을 때부터 판에서 고를 수 있다.
- 특수 돌파 3개(UnlockLv 3·5·7): 스킬 Lv.3·5·7에서 하나씩 열린다. Lv.7 돌파도 독특한 효과로, 압도적으로 강하지 않게 맞춘다(사용자 확정).
- 덱이 판에 `breakLv[스킬] = 스킬 레벨`을 넘기고, 판은 `UnlockLv <= 스킬 레벨`인 돌파만 낸다. 판 안 돌파는 하단 상점에서 같은 스킬 3장마다 열리는 돌파 상점(`Run-Shop-Redesign.md`).
- **빌드(2026-12-09)**: 직업마다 빌드 5개, 돌파마다 빌드 번호(`Build` 열). 상점은 이미 고른 빌드 돌파를 더 자주 낸다 → `Skills/Builds/README.md`.
- 전투 구현: 나이트로드·보우마스터·바이퍼 = `Tower/JobCombat.Breaks()` 표, 히어로·비숍 = `HeroCombat`/`BishopCombat` 스킬별 코드.

## 5. 저장 (`OrbisSkillDeck`, `DeckVersion = 4`)
- `{"직업":{"o":보유,"l":{Id:레벨},"e":{칸:Id},"p":{Id:보정%}}, "_":{v=4, cm=보상 메소}}`.
- 옛 저장의 `"_".sp`(스킬 포인트)는 읽지 않고 버린다. v1→v2 조각 보상(1장당 2,000 메소)은 유지.

## 6. 화면 (캐릭터 → 스킬 탭)
- 왼쪽: S / A×3 / P×3 / U 칸, Lv 배지, 잠긴 칸은 흐린 아이콘 + 자물쇠.
- 오른쪽: 스킬 상세 + 초록 [강화](메소 + 현재 확률, 모자라면 비활성). 실패 보정은 확률 옆에 표시.
- 아래: 돌파 6줄(기본·열린 특수·잠긴 특수 Lv.3/5/7).
- 스킬 효과 원본 근거: `Skills/V2/Jobs-*.md`, `Skills/V2/Orig/Field-Meaning.md`.

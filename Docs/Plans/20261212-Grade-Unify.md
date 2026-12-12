> 최신 기준: 2026-12-12 · 상태: 현재 유효 — 공통 등급 사다리 통일 기록(바뀐 표·코드·화면, 펫·특성 대응표, 확인 결과). 기준 절은 `Docs/UI-Design-System.md` 3-1.

# 공통 등급 사다리 통일 (2026-12-12)

## 사용자 확정
"스킬을 제외하곤 초월은 하지 말고 일반, 레어, 에픽, 유니크, 레전더리로 통일. 펫도 한 단계씩 내려."

## 사다리 (기준: `Docs/Equip-Gacha-Fusion-Design.md` 1-1 장비 단계 구간색)

| 순서 | 이름 | 색 | RGB(0~1) |
|---|---|---|---|
| 1 | 일반 | 회색 `#9E9E9E` | 0.62, 0.62, 0.62 |
| 2 | 레어 | 파랑 `#3A9CDD` | 0.227, 0.612, 0.867 |
| 3 | 에픽 | 보라 `#9A5CD0` | 0.604, 0.361, 0.816 |
| 4 | 유니크 | 금 `#E0AA1E` | 0.878, 0.667, 0.118 |
| 5 | 레전더리 | 초록 `#6CC04A` | 0.424, 0.753, 0.290 |

## 대응표

### 펫 (등급 숫자·저장 그대로, 이름·색만 한 단계 내림)
| 등급 숫자 | 옛 이름 | 새 이름 | 펫 | 결과 테두리 | 공개 연출 |
|---|---|---|---|---|---|
| 1 | 레어 | **일반** | 갈색고양이·분홍색토끼·디노 걸·허스키·검은색돼지 | 없음(옛: 레어 테두리) | 일반 획득 |
| 2 | 에픽 | **레어** | 유니콘 티엘·주니어 산초·고슴도치·다람쥐 핑크·핑크 루티 | 레어 | 일반 획득(옛: 에픽 공개) |
| 3 | 유니크 | **에픽** | 블러디퀸·반반·피에르·다크소울·말랑 핑크빈 | 에픽 | 에픽 공개 |
| 4 | 레전더리 | **유니크** | 초용·마족 메투스·세레나·은하·눈냥냥 | 유니크 | 유니크 공개 |
| 5 | 초월 | **레전더리** | 쁘띠 초롱·쁘띠 데스·쁘띠 포니 | 레전더리 | 레전더리 공개 |

- 재화 탭 펫 뽑기(공통 연출 `GxReveal`)의 단계 = 펫 등급 숫자 그대로(옛: 숫자+1). 그래서 옛 레어(지금 일반)는 테두리·카드 배경 없이 나오고, 공개 연출 단계가 등급 이름과 맞는다.
- 저장(`OrbisPetV1`)은 펫 id·레벨만 저장하므로 변환이 필요 없다.

### 특성 (`TraitGradeTable`)
| 등급 숫자 | 옛 이름·색 | 새 이름·색 |
|---|---|---|
| 1 | 일반 `#9A9AA2` | 일반 `#9A9AA2`(그대로) |
| 2 | 희귀 `#3D8BFF` | 레어 `#3A9CDD` |
| 3 | 에픽 `#A74DFF` | 에픽 `#9A5CD0` |
| 4 | 레전더리 빨강 `#FF3B3B` | **유니크** 금 `#E0AA1E` |
| 5 | 미스틱 흰색(무지개) | **레전더리** 초록 `#6CC04A` |

- 특성 등급 표는 `TarotLogic`이 읽어 두기만 하고(로그 `grades=` 개수) 화면에 이름·색을 그리는 곳은 현재 없다. 확률(Weight)·점수(Points)는 그대로.

## 바뀐 표
| 표 | 바뀐 것 |
|---|---|
| `Data/GradeTable.csv` (장신구) | 6 초월 줄 삭제. 색 레어 `5BC0EB→3A9CDD`, 에픽 `9B59D0→9A5CD0`, 유니크 `F5A623→E0AA1E`, 레전더리 `7ED321→6CC04A` (일반 `9E9E9E` 유지). 확률·배율 그대로 |
| `Data/GraceGradeTable.csv` (은총) | 2 희귀 → 레어. 색(TextHex·BgHex)은 어두운 칸 위 가독성용 연한/진한 변형으로 이미 같은 색 계열이라 유지 |
| `Data/TraitGradeTable.csv` (특성) | 위 대응표대로 이름·색 |
| `Data/GearGradeTable.csv` (장비 잠재, 1 레어~4 레전더리) | 4 레전드리 → 레전더리. 색 4개를 사다리 값으로 |
| `Data/PetTable.csv` | `GradeName` 열 한 단계 내림(위 대응표) |
| `Data/PetGachaTable.csv` | 열 이름 `Rare,Epic,Unique,Legend,Trans` → `Common,Rare,Epic,Unique,Legend`(값·순서 그대로) |

## 바뀐 코드·화면
| 파일 | 바뀐 것 |
|---|---|
| `Character/PlayerPet.mlua` | 뽑기 확률 열 읽기를 새 열 이름으로 |
| `Character/PetUILogic.mlua` | `GradeColor` 사다리 색(1 일반 회색), `SetRing` 1 일반은 테두리 끔·2~5 = 레어~레전더리 테두리, 결과 공개 연출 기준(5 레전더리·4 유니크·3 에픽·그 아래 일반 획득), `RateLine` 이름, `Setup`에서 등급 줄 이름(일반~레전더리)도 실행 중 지정 + `[VRF] pet ui setup ... rows=... first=... last=...` |
| `Equip/PetRelicGachaUILogic.mlua` | `PetTier` = 펫 등급 그대로(1~5) |
| `Character/CharGachaUILogic.mlua` | 뽑기 공통 연출 등급색 `GxColor`를 사다리 값으로(장신구·스킬·펫·유물 탭 공통 — 스킬 탭도 이 연출 색을 같이 쓴다), 주석의 "초월" 제거 |
| `ui/PetUI.ui` | 정적 글자(등급 줄 5개·상세 등급·확률 줄)를 새 이름으로. 빌드 스크립트 `.builder-work/grade_unify/patch_petui.cjs --write`(멱등) |
| `Tower/RunShopUILogic.mlua`·`Character/PlayerGear.mlua`·`Slot/SlotUILogic.mlua` | 주석의 "레전드리" → "레전더리" |
| 점검 스크립트 | `.builder-work/grade_unify/scan_ui.cjs` — 모든 `.ui` 글자에서 등급 이름 검색(읽기 전용) |

## 남긴 예외 (그대로 둔 것과 이유)
- **스킬 등급**: `SkillGradeTable`(1차~5차·하이퍼), `Lobby/SkillGachaUILogic`의 희귀·영웅·전설(폐지된 스킬 뽑기, 스킬 쪽이라 제외).
- **아이템 이름**: 장신구 "미스틱 펜던트·미스틱 이어링"(`AccessoryTable`, `HeroCombat` 주석). `CharGachaTable` 설명의 "가장 희귀"(일반 낱말).
- **가독성용 파생 색**: 장비 등급 글자 `EquipUILogic.GradeHex`(밝은 칸 위 진한 변형), 은총 TextHex·BgHex, 하단 상점 카드 `RunShopUILogic.FrameColors/GradColors/BandColors`(회색 카드 그림에 곱하는 틴트 — 이미 같은 색 계열, 6번 = 럭키 금테이며 초월 아님), 잠재 글자 `SlotUILogic.GradeTextDarken`.
- 상점 카드 등급 6(럭키)은 `GradeTable`을 읽지 않고 `RunShopUILogic` 자체 색표만 쓴다 → 초월 줄 삭제 영향 없음. `GradeTable`을 읽는 곳(`TowerRunManager.EnsureAcc`·`PlayerGear.EnsureAcc`·`WorkshopUILogic`)은 `UseAccessory=1`이거나 등급 번호로 찾으므로 6이 없어져도 안전.
- 옛 기록 문서(`Docs/OrbisTower-M2-Phase1.md`의 "미스틱 확정 해제" 등)는 이력이라 그대로 둠.

## 문서 정리
- `Docs/UI-Design-System.md` 3-1절 "공통 등급 사다리" 추가, `Docs/Agents/Team-Handbook.md` §5 위치 한 줄.
- `Docs/Pet/Pet-Spec.md` 등급 이름 전부 새 이름, 등급 색 결정 갱신. `Docs/UI/UI-Kit-Guide.md` 펫 연출 대응·`reveal_legend` 설명.
- `Docs/Stage-Route-Portal-Design.md` 장신구 등급표(5단계·현재 값), `Docs/Potential-Maple-Like-Design.md`·`Docs/Economy-Balance-Year.md` "레전드리" → "레전더리", `Docs/OrbisTower-M2-GDD.md` 미스틱 언급.

## 디버그 방법
- 펫 화면: 로비에서 `_PetUILogic`의 창을 열면 `[VRF] pet ui setup cells=23 rows=일반,레어,에픽,유니크,레전더리 first=일반 last=레전더리`.
- 뽑기 실행 없이 연출 확인: 재화 탭 펫 뽑기 결과 칸에 `_CharGachaUILogic:GxReveal(cell, tier, true)`를 클라이언트 스크립트로 직접 호출(저장 없음).

## 구현 기록 · 확인 결과 (2026-12-12)
| # | 항목 | 결과 | 근거 |
|---|---|---|---|
| 1 | refresh 뒤 빌드 오류 | 통과(새 오류 0) | `maker_build_logs` Error 1건 = 기존 `AccGachaUILogic` LEA-1102(`void Say(string s)`, SayIntro 9줄) — 이번 작업과 무관, 기록만 |
| 2 | `.ui` 정적 글자 | 통과 | `patch_petui.cjs` 재실행 changed=0, `scan_ui.cjs`에 초월·희귀·미스틱·레전드리 0건 |
| 3 | 코드·표 옛 이름 | 통과 | `.mlua` 검색 결과 남은 것은 예외(스킬 뽑기·아이템 이름)뿐 |
| 4 | 화면 스크린샷 4장 | 통과(잠재는 대체) | `output/verification/grade_unify/` — `1_pet_gacha_rates.png`(펫 뽑기 확률표: 일반·레어·에픽·유니크·레전더리), `1b_pet_window.png`(펫 창), `2_grace.png`(은총 등급 칩·옵션 도감 5단계), `3_char_accessory_grades.png`(캐릭터 장신구 탭 등급 테두리), `4_equip_grid_grades.png`(장비 보유 칸 등급색). 장비 잠재 화면은 테스트 계정의 큐브가 잠겨(`IsOpenLocal("Cube")=false`) 열리지 않아 장비 칸 등급색으로 대신함 |
| 5 | 펫 등급 줄 로그 | 통과 | `[VRF] pet ui setup cells=23 rows=일반,레어,에픽,유니크,레전더리 first=일반 last=레전더리` (2026-12-12 15:29) |

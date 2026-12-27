> **2026-12-26: 이 문서의 장비 목록·합치기·등급 배율 규칙은 [20261226-Run-Gear-V2.md](20261226-Run-Gear-V2.md)로 대체됐다(무기·방패·부적 29종 → 어깨 장식·벨트·신발 18종, 합치기 → 강화). 아래는 이력이다.**
>
> 최신 기준: 2026-12-15 · 상태: 구현 완료 (2026-12-15, 맨 아래 "구현 기록") · 다듬기 반영(S01·A05·A07 수치, L07 진열 제외, 특성 '장비 감정' 연결 — [20261215-Polish.md](20261215-Polish.md) P3·P7) · 작성: 기획자 에이전트(자동 진행 기간, 권장안으로 확정)

# 층 장비 — 판 안에서 이번 층에만 쓰는 장비

## 기반으로 삼은 게임과 시스템 (사용자 지시: 출처 명시)

| 구분 | 게임 | 가져온 시스템 | 어떻게 바꿔 가져왔나 |
|---|---|---|---|
| **주 기반** | **Brotato** (Blobfish, 2023) | **무기 칸 + 무기 등급(Tier 1~4) + 같은 무기 합치기(Combine) + 상점 진열 판매** | 브로테이토는 한 판 동안 무기 6칸을 상점에서 사서 채우고, **같은 무기·같은 등급 2개가 모이면 한 단계 높은 등급 1개로 합쳐진다**(칸이 꽉 차 있어도 같은 무기를 사면 자동 합치기). 등급 확률은 웨이브와 행운으로 오른다. 우리는 이를 **파티 공용 3칸(무기·방패·부적)**, 등급 4단계 → **5단계(일반~레전더리)**, "같은 등급 2개" → **"같은 장비를 또 사면 둘 중 높은 등급 +1"**로 줄여 가져온다. 상점 레벨이 등급 확률을 올리는 것은 이미 있는 하단 상점 확률표를 그대로 쓴다. |
| **보조** | **Diablo III** (Blizzard, 2012) | **전설(Legendary) 아이템의 고유 전설 능력** | 디아블로 3의 전설 아이템은 숫자만 큰 것이 아니라 스킬 동작·규칙을 바꾸는 고유 능력을 가진다. 우리는 **레전더리 등급만 "규칙을 바꾸는 장비" 7종으로 따로** 두고, 일반~유니크는 같은 효과의 수치만 커지게 한다(이 수치 사다리는 Hades 축복 희귀도에서 참고). |

규칙 한 줄: **"상점에서 장비를 사서 3칸에 끼운다. 같은 장비를 또 사면 등급이 오르고, 층이 끝나면 전부 사라진다."**

---

## 1. 목표와 설계 렌즈

사용자 목표: 하단 상점 카드 종류를 늘리고(다양화), 운 요소를 더하고, 매 판 다른 빌드 재미를 준다. 장비마다 빌드를 돕는 특수 효과와 등급이 있다.

| 렌즈 | 답 |
|---|---|
| 도파민 | 레전더리 장비가 진열에 뜨는 순간(금빛 외곽 회전 + `gold_star5`), 같은 장비를 겹쳐 유니크가 되는 순간(배너), 정예 클리어 진열의 장비 보장 칸. 레전더리는 상점 7레벨에서 진열 1번에 약 8%로 드물다. |
| 전략적 선택 | 칸이 3개뿐이라 "지금 있는 장비를 합쳐 올릴까 / 빌드에 맞는 새 장비로 바꿀까 / 그 메소로 스킬 카드를 살까"를 계속 고른다. 파티 직업·고른 돌파 빌드에 따라 좋은 장비가 매번 달라진다. |
| 꾸준한 성장 | 판 밖으로 남는 것은 없다(층 전용). 대신 판 밖 성장의 상점 키(`ShopEpic`·`ShopDiscount`·`GoldLuck`)가 장비 등급·리롤에 그대로 이어지고, 새 효과 키 `FloorGearUp`·`FloorGearEpic`을 열어 두어 각인·유물이 나중에 붙을 수 있다(이번 작업에서는 값 0). |
| 깊지만 단순 | 새 화면 없음. 하단 상점 카드 종류 1개 + 파티 HUD 아래 칸 3개 + 툴팁. 새 재화 없음. 효과는 거의 모두 이미 있는 효과 키를 재사용(새 코드 고리는 레전더리 2개뿐). |

## 2. 사례 조사

| 게임 | 규칙 한 줄 | 재미 포인트 | 우리 게임에 옮기면 | 출처 |
|---|---|---|---|---|
| **Brotato** | 무기 6칸, 등급 1~4, 같은 무기·같은 등급 2개 → 다음 등급 1개. 상점 4칸·잠금·리롤, 등급 확률 = 웨이브 × 행운 | 겹쳐 사면 강해지는 "합치기" 기대감, 칸 제한이 만드는 교체 고민 | **주 기반.** 3칸·합치기·상점 판매 | [Weapons](https://brotato.wiki.spellsandguns.com/Weapons) · [Shop](https://brotato.wiki.spellsandguns.com/Shop) |
| **Diablo III** | 품질 색(일반·매직·레어·전설·세트). 전설은 고유 능력으로 스킬 규칙을 바꿈 | "이 전설 하나로 빌드가 바뀐다" | **보조.** 레전더리 = 규칙 변경 7종 | [Diablo Wiki Legendary](https://di.diablowiki.net/Legendary) · [Item](https://di.diablowiki.net/Item) |
| Teamfight Tactics | 기본 아이템 2개 조합 → 완성 아이템, 챔피언당 3칸, 빛나는(Radiant) 아이템은 조합 불가한 상위판 | 조합 경로 고민, 아이템이 시너지를 만든다 | 조합 표는 규칙이 길어져 제외. "3칸"과 "상위판은 따로"만 참고 | [PC Gamer 아이템 표](https://www.pcgamer.com/teamfight-tactics-items-guide/) · [Radiant 개요](https://teamfighttactics.leagueoflegends.com/en-au/news/game-updates/mid-set-update-radiant-items-overview) |
| Hades | 축복 등급 일반·레어·에픽·영웅 = 같은 효과의 수치 차이, 전설·듀오는 따로 | 같은 효과도 등급이 높으면 확 세짐 | 일반~유니크는 같은 장비의 수치 배율만 다름 | [Hades Boons](https://hades.wiki.fextralife.com/Boons) |
| Risk of Rain 2 | 흰·초록·빨강·보스·달 등급, 같은 아이템이 겹쳐 쌓임, 달 아이템은 장단점 | 겹칠수록 강해짐, 대가 있는 강력함 | 레전더리 중 "아다만티움 타워 실드"는 공속을 깎는 대가형 | [Risk of Rain 2 Items](https://riskofrain.wiki.gg/wiki/Item) |
| Hearthstone 전장 | 6턴에 하급, 9턴에 상급 장신구(Trinket) 4개 중 1개를 산다 | 정해진 시점의 큰 선택 | 정예 클리어 진열에 장비 카드 1장 보장 | [Trinket](https://hearthstone.wiki.gg/wiki/Battlegrounds/Trinket) |
| Backpack Battles | 일반~신화(Godly)+고유 등급, 라운드별 등급 확률, 인접 조합 | 회차가 지날수록 높은 등급이 보임 | 층이 높을수록 높은 등급 쪽으로 확률 이동(조절 손잡이) | [Game Mechanics](https://backpackbattles.wiki.gg/wiki/Game_Mechanics) |
| Dead Cells | 장비에 등급(+·++·S·L)과 무작위 접사, 전설은 고정 전설 접사 | 같은 무기도 매번 다름 | 무작위 접사는 글자가 늘어 제외(나중 후보) | [Affixes](https://deadcells.wiki.gg/wiki/Affixes) |
| Slay the Spire | 유물 일반·비일반·희귀·보스·상점 전용 | 상점 전용 유물이 상점 방문 이유가 됨 | 장비는 상점과 정예 보장으로만 얻는다 | [Relic](https://slaythespire.wiki.gg/wiki/Relic) |

## 3. 후보 비교 → 권장안

| 안 | 내용 | 장점 | 단점 |
|---|---|---|---|
| A. TFT 조합 | 재료 아이템 2개 → 완성 장비 | 깊이 | 조합 표를 외워야 함(규칙 한 줄 불가), 재료 카드가 진열을 차지 |
| **B. Brotato 칸 + 합치기 (권장)** | 3칸, 같은 장비 또 사면 등급 +1, 레전더리는 규칙형 | 규칙 한 줄, 기존 카드 등급(=가격) 구조와 같음, 겹쳐 사기 고민이 롤토체스 상점과 잘 맞음 | 판 밖으로 남는 것이 없음(층 전용이라 의도) |
| C. 구성원별 칸(3명 × 1~2칸) | TFT처럼 누구에게 줄지 고름 | 대상 선택 | 구매가 "누름 = 즉시 구매"인 지금 상점과 안 맞음(대상 고르기 창 필요), HUD 칸 6~9개 |
| D. 디아블로식 무작위 접사 | 카드마다 효과 2~3줄 무작위 | 운 요소 큼 | 카드·툴팁 글자 급증, 사용자 "글자 최소" 위반 |

**권장 B.** 이유: ① 지금 상점의 "등급 = 가격 1~5"와 그대로 맞고 ② 대상 선택 창 없이 누르면 끼워지며 ③ 합치기가 이미 있는 스킬 ★ 겹치기와 같은 감각이라 설명이 필요 없다.

## 4. 권장안 상세

### 4-1. 이름·구분 (계정 장비와 헷갈리지 않게)
- 시스템 이름 **"층 장비"**(코드 `FloorGear`). 계정 장비(무기·모자·상의·장갑·망토, 단계 숫자 배지)와 장신구(반지·펜던트·귀고리)와 겹치지 않게:
  - 칸 종류 = **무기 · 방패 · 부적**. 방패·부적(포켓·벨트·뱃지)은 계정 쪽에 없는 부위다. 무기 아이콘은 계정 장비 사다리(`output/preview/equip_pick/equip_ladder_final.json`)에 **없는** 원본 무기만 골랐다(29개 전부 겹침 0 확인).
  - **단계 숫자 배지를 쓰지 않는다**(계정 장비만 숫자 배지). 층 장비는 등급 테두리(`gradethick_*`)와 연한 등급 바탕만.
  - 칸 왼쪽 아래 작은 **모래시계 표식**(원본 메이플 기간제 표시 그림 후보를 `msw-search`로 찾음. 없으면 표식 없이 진행하고 빠진 리소스로 보고) — "이번 층만"을 글자 없이 보여 준다.
  - 툴팁 마지막 줄만 회색 "이번 층 전용".

### 4-2. 칸과 끼우기
- 파티 공용 **3칸**: 1 무기(공격형) · 2 방패(방어·생존형) · 3 부적(특수·경제형). 장비 하나는 정해진 칸에만 들어간다. 효과는 **파티 전체**(`Bonus` 경로).
- 장비 카드를 사면:
  1. 그 칸이 비었으면 → 끼운다.
  2. 같은 장비가 끼워져 있으면 → **합치기**: 등급 = `min(4, max(지금, 산 카드) + 1)`. 일반~유니크만 합쳐진다.
  3. 다른 장비가 끼워져 있으면 → **교체**: 옛 장비는 사라지고 메소를 `max(1, floor(옛 등급 × FloorGearSellRate))` 돌려받는다(처음 값 0.5 → 일반·레어 1, 에픽·유니크 2, 레전더리 2).
- 레전더리는 합치기 대상이 아니다. 끼운 레전더리와 같은 카드는 진열에 안 나온다. 유니크가 된 장비와 같은 카드도 안 나온다.
- 칸을 직접 비우는 버튼은 없다(교체로만 바뀜). 오토(지금 숨김)는 빈 칸·합치기만 사고 교체는 하지 않는다.

### 4-3. 얻는 경로
| 경로 | 규칙 | 키 |
|---|---|---|
| 상점 카드 | 종류 가중치에 `gear:12` 추가(스킬 50·능력치 35·소모품 15·탐욕 4·저금통 3 옆). 한 진열에 장비 카드 최대 `FloorGearMaxPerRoll` 1장. 스테이지 `FloorGearFirstStage` 2부터 | `ShopKindWeights` · `FloorGearMaxPerRoll` 1 · `FloorGearFirstStage` 2 |
| 정예 클리어 보장 | 정예(5·10·15·20·25)를 깬 뒤의 클리어 진열에서 잠기지 않은 맨 오른쪽 칸 하나를 장비 카드로 바꾼다. 등급 최소 레어 | `FloorGearEliteSlot` 1 · `FloorGearEliteMinTier` 2 |
| 황금 진열 | 다른 카드와 같이 등급 +1, 가격 1(금테). 등급 5가 되면 레전더리 풀에서 | 기존 `GoldTierUp` |
| 보물 방·미스터리 | 이번에는 넣지 않음(7절) | — |

### 4-4. 등급과 확률
- 장비 카드 등급 = 기존 `ShopRollTier()`(상점 레벨 확률표 `ShopOdds` + `Bonus("ShopEpic")`) 그대로 + 장비 전용 보정 `FloorGearEpic`(%p, 1등급 확률을 위로 옮김 — `ShopEpic`과 같은 방식):
  - `FloorGearEpic = Bonus("FloorGearEpic") + floor((층 − 1) / 10) × FloorGearEpicPerTen`(처음 값 2 → 11층 +2%p, 21층 +4%p). "층이 높을수록 좋은 장비".
- 가격 = 등급(1~5), 다른 카드와 같다.
- 등급 5가 나오면 그 칸 종류의 레전더리 중 아직 안 가진 것에서, 하나도 없으면 같은 칸 종류 유니크(등급 4) 카드로.
- 기대값(참고, 가중치 합 119 중 장비 12 ≈ 10%): 카드 1장이 장비일 확률 약 10%, 진열 5칸에 장비 1장 이상 약 41%. 상점 7레벨(5등급 15%)에서 진열 한 번에 레전더리 장비가 보일 확률 ≈ 1 − (1 − 0.10 × 0.15)^5 ≈ **7.3%**, 5레벨(2%) ≈ 1%.
- 빌드 맞춤: 장비마다 `Jobs` 열(돕는 직업). 파티에 그 직업이 있으면 후보 가중치 ×`FloorGearJobW`(3), 공용(`Any`)은 ×1. 파티에 없는 직업 전용 장비는 나오지 않는다.

### 4-5. 수치 배율 (Hades식: 같은 장비, 등급이 높으면 수치가 큼)
| 등급 | 일반 | 레어 | 에픽 | 유니크 | 레전더리 |
|---|---|---|---|---|---|
| 배율 (`FloorGearGradeMul`) | ×1 | ×1.5 | ×2 | ×2.6 | 고정값(표) |

값 = `Base × 배율`(소수 첫째 자리 반올림). 카드·툴팁에는 계산된 값만 보인다.

### 4-6. 장비 목록 1차 (29개 = 보통 22 + 레전더리 7)
아이콘 = 원본 `_Resources/Character/<부위>/_Canvas/0<Id>.img/info/iconRaw.png`. 미리보기 `output/preview/floor_gear/floor_gear_icons_orig.png`(원본만, MSW RUID는 구현 때 업로드).

**무기 칸 (공격)**
| Id | 이름 (원본 Id) | 효과 키 | 일반 → 유니크 | 돕는 빌드 (Jobs) |
|---|---|---|---|---|
| W01 | 메이플 소드 (1302020) | `AtkPct` 공격력 +% | 6 → 15.6 | 공용 (Any) |
| W02 | 레드 카타나 (1302012) | `CritDmg` 치명타 피해 +% | 12 → 31.2 | 나이트로드 약점 사냥, 보우마스터 만궁 (NightLord,Bowmaster) |
| W03 | 블러드 대거 (1332052) | `StatusDmg` 상태 이상 적 피해 +% | 8 → 20.8 | 히어로 흉터 폭발, 보우마스터 흉터 화살비, 나이트로드 표식 수확 (Hero,Bowmaster,NightLord) |
| W04 | 이블윙즈 (1382007) | `SkillDmg` 스킬 피해 +% | 8 → 20.8 | 공용 (Any) |
| W05 | 메이플 보우 (1452016) | `AoeDmg` 광역 피해 +% | 8 → 20.8 | 보우마스터 화살 진지, 나이트로드 부적 탄막 (Bowmaster,NightLord) |
| W06 | 레드 크리븐 (1472053) | `DotDmg` 지속 피해 +% | 12 → 31.2 | 나이트로드 맹독 누적, 히어로 흉터 (NightLord,Hero) |
| W07 | 백혈귀 (1482011) | `StunDmg` 기절한 적 피해 +% | 12 → 31.2 | 바이퍼 기절 사슬·에너지 방출 (Viper) |
| W08 | 피닉스 완드 (1372016) | `UltGainPct` 궁극기 충전 +% | 10 → 26 | 히어로 투지 해방, 바이퍼 번개 변신 (Hero,Viper,Bishop) |
| W09 | 쿠크리 (1302006) | `ProcChance` 재발동 확률 +%p | 4 → 10.4 | 히어로 연속 재발동, 바이퍼 럭키 다이스 (Hero,Viper) |

**방패 칸 (방어·생존)**
| Id | 이름 (원본 Id) | 효과 키 | 일반 → 유니크 | 돕는 빌드 |
|---|---|---|---|---|
| A01 | 강철 방패 (1092000) | `HpPct` 최대 체력 +% | 8 → 20.8 | 공용 |
| A02 | 미스릴 버클러 (1092006) | `DmgReduce` 받는 피해 −% | 3 → 7.8 | 공용 |
| A03 | 크로스 실드 (1092002) | `HealRecv` 받는 회복 +% | 12 → 31.2 | 비숍 성배의 수호·수호천사 (Bishop) |
| A04 | 해골 방패 (1092004) | `Thorns` 받은 피해 반사 % | 15 → 39 | 바이퍼 만충전 철벽, 히어로 투지 유지 (Viper,Hero) |
| A05 | 냄비 뚜껑 (1092008) | `ClearHeal` 클리어 회복 +%p | 7 → 18.2 (다듬기 4 → 7) | 공용 |
| A06 | 미스틱 실드 (1092021) | `HitShield` 피격 시 보호막 % | 3 → 7.8 | 비숍 성배의 수호·기적 (Bishop) |
| A07 | 배틀 실드 (1092007) | `LifestealPct` 피해 흡혈 % | 2 → 5.2 (다듬기 1.5 → 2) | 공용 |

**부적 칸 (특수·경제)**
| Id | 이름 (원본 Id) | 효과 키 | 일반 → 유니크 | 돕는 빌드 |
|---|---|---|---|---|
| S01 | 검은 지갑 (1162000) | `MesoPct` 클리어 메소 +% | 20 → 52 (다듬기 10 → 20) | 공용(모으기) |
| S02 | 회중시계 (1162001) | `CdReduce` 재사용 대기 −% | 3 → 7.8 | 공용(스킬 회전) |
| S03 | 시집 (1162004) | `RelicMana` 마나 획득 +% | 10 → 26 | 비숍 벤전스, 마나 쓰는 직업 (Bishop,Hero,NightLord,Bowmaster) |
| S04 | 전설의 용사 뱃지 (1182006) | `Speed` 공격 속도 +% | 5 → 13 | 공용 |
| S05 | 용 부적 (1162043) | `GoldLuck` 리롤 황금 확률 +%p | 2 → 5.2 | 공용(도박) |
| S06 | 닭 부적 (1162039) | `ShopDiscount` 무료 리롤 확률 +% | 6 → 15.6 | 공용(리롤) |

**레전더리 (등급 5 고정, 규칙을 바꾸는 효과)**
| Id | 칸 | 이름 (원본 Id) | 효과 (키 = 값) | 한 줄 | 새 코드 |
|---|---|---|---|---|---|
| L01 | 무기 | 쥬얼 쿠아다라 (1302010) | `CritExtra`=25, `CritCd`=0.3 | 치명타마다 25% 추가타, 재사용 대기 0.3초 감소 | 없음 |
| L02 | 무기 | 케이그 (1382008) | `FinalDouble`=12 | 공격이 12% 확률로 최종 피해 2배 | 없음 |
| L03 | 방패 | 아다만티움 타워 실드 (1092014) | `DmgReduce`=10, `Thorns`=60, `Speed`=−10 | 단단해지고 크게 반사, 대신 공격 속도 −10% | 없음 |
| L04 | 방패 | 골드 에인션트 실드 (1092017) | `Undying`=1, `HpPct`=10 | 이번 층 한 번 쓰러짐을 버팀 | 없음 (스킬 불사와 같은 `Bonus("Undying")` 경로, 층마다 1번) |
| L05 | 부적 | 황금돼지 허리띠 (1132010) | 규칙 `InterestHalf`=1, `InterestMax`=5 | 이자가 보유 메소 **5당 1**, 상한 +5 | **있음** (이자 단위) |
| L06 | 부적 | 흑룡의 뱃지 (1182010) | 규칙 `FreeRerolls`=5, `StageMeso`=−3 | 스테이지마다 리롤 5번 무료, 대신 클리어 메소 −3 | **있음** (리롤 가격) |
| L07 | 부적 | 투신의 전술교본 <이론편> (1162006) | `UltReset`=1, `UltGainPct`=20 | 궁극기를 쓰면 그 캐릭터 재사용 대기 초기화. **`UltReset`이 다른 출처(특성 가속 5단 '해방' 등)로 이미 1 이상이면 진열 후보에서 뺀다**(`FloorGearLegendDup`, 로그 `[VRF] gear legend skip L07 reason=UltReset`) — 빠지면 같은 자리는 다른 레전더리, 레전더리가 없으면 유니크 보통 장비 | 없음 |

- 같은 키가 다른 출처(각인·유물·축복)와 겹치면 그냥 더한다(`Bonus` 합). 상한은 기존 규칙 그대로(`ShopFreeRerollCap` 50, 쿨타임 하한 0.2배 등).
- `Undying` 주의: 스킬 '불사'·돌파 '불굴'과 같은 키라 **둘 다 있어도 층마다 1번**이다(겹쳐 두 번 버티지 않음). 의도된 것으로 둔다.
- L06과 황금 진열: 무료 리롤도 황금 판정 k에 센다(기존 무료 리롤 규칙과 같음). 5번까지라 무한 리롤로 황금을 억지로 뽑지 못한다.

### 4-7. 화면
**하단 상점 카드 (기존 카드 그대로, 새 종류 `gear`)**
- 테두리·바탕 = 등급 색(기존 `FrameColors`). 큰 그림 칸 = 장비 아이콘을 2배(nearest)로 가운데(소비 카드처럼 그림키 = 아이콘). 모서리 종류 아이콘 = 그 칸 종류 대표 아이콘(무기 W01·방패 A01·부적 S01 그림 재사용, 새 그림 없음).
- 내용 글자 = 효과 1줄(예: "치명타 피해 <초록>+18%</초록>"). 레전더리는 효과 두 줄까지(`WrapTag`).
- 아래 띠 = 카드 종류 색 **청록 `0.150,0.470,0.470`**(`KindBandColors`에 `gear=`), 띠 글자 = 상황 키워드 하나만: 빈 칸이면 칸 이름(**무기/방패/부적**), 합치기면 **"등급↑"**(초록 글자), 교체면 **"교체"**(주황 글자). 사기 전에 결과가 보여 실수 교체를 막는다.
- 레전더리 카드가 진열에 처음 보일 때: 카드 외곽 빛 회전 + `gold_star5` 소리(크기 변화·원형 번짐 금지).
- 길게 누름 = 툴팁(기존 `ItemTip`): 이름(등급 색) / 효과 / 돕는 빌드(직업 아이콘 작게) / 회색 "이번 층 전용".

**판 HUD — 층 장비 칸 3개**
- 위치: 왼쪽 세로 파티 카드 3장 **아래**, 하단 상점 띠 위(1920×1080 기준 대략 x 24~300, y 690~780, 파티 카드 왼쪽 끝에 맞춤). 칸 80×80, 간격 10, 순서 무기·방패·부적. 시스템 버튼 금지 영역(x≥740·y≥410)과 무관, 돌파석 칩·상점 띠와 겹치지 않게 빌드 스크립트에서 검사.
- 빈 칸: 옛 장비창 영어 표기 칸 2배 규칙을 따른다 — 무기 = `WEAPON` 칸, 방패·부적은 원본 장비창 표기 칸 중 `SHIELD`·`POCKET`(없으면 `BELT`) 후보를 `msw-search`로 찾는다(UI-Design-System §14 #17).
- 찬 칸: 아이콘(`_IconLogic:Set`, 피벗 0.5) + 등급 테두리(`gradethick_*`, 일반은 없음) + 연한 등급 바탕(`gradebg_*`) + 모래시계 표식. 글자 없음.
- 누르면 툴팁(카드와 같은 내용). 소리 `click`.
- 연출: 끼움 = 아이콘이 아래 20px에서 올라오며 페이드 0.25초 + 새 소리 키 `equip`(원본 `Sound/UI.img/DragEnd`), 카드 구매 때 흰 빛 구슬(`CardFlyLogic`)이 카드 → 그 칸으로 날아간다(대상 = 칸). 합치기 = 테두리 새 등급 색으로 알파 교차 + 새 소리 키 `gear_up`(원본 `Sound/UI.img/ArtifactGradeUp`), 유니크가 되면 낮은 배너 "유니크". 레전더리 끼움 = `ShowRuleBanner(아이콘, 이름, 한 줄)` + `reveal_legend`. 교체 = 옛 아이콘 위로 + 페이드 0.2초 뒤 새 아이콘 등장. 층이 끝나 사라짐은 결과 화면으로 넘어가며 HUD가 꺼지므로 따로 없음.
- RESULT·DEFEAT·로비에서는 칸 3개가 모두 꺼진다(§14 #13).

### 4-8. 층 종료 제거
- 지금 판 = 층 하나(`RunConfig.FloorsPerStage` 1, 심연 판도 10스테이지 한 판). 그래서 **판 시작(`ShopReset`)에서 칸을 비우는 것**이 실제 제거 시점이다.
- 앞으로 한 판에 층이 여러 개가 될 때를 위해 보스 처치로 층이 오르는 자리(스테이지 클리어 처리 안 `if isBoss then` 분기의 `self.Floor = self.Floor + 1` 직후, 현재 9716줄 근처)에서도 `FloorGearClear("floor")`를 부른다. 지금은 바로 결과 화면이라 눈에 보이는 차이는 없다.
- 저장 없음(판 안 값만). 디버그 판도 같다.

## 5. 구현 범위

### 5-1. 데이터 — 새 표 `RootDesk/MyDesk/Data/FloorGearTable.csv` (+ `.userdataset`, 다른 표와 같은 방식으로 등록)
```
Id,Slot,Grade,Name,OrigId,Part,IconRUID,Jobs,Effects,Desc
W01,1,0,메이플 소드,1302020,Weapon,<업로드 RUID>,Any,AtkPct:6,공격력 +{v}%
W02,1,0,레드 카타나,1302012,Weapon,<RUID>,NightLord|Bowmaster,CritDmg:12,치명타 피해 +{v}%
...
L05,3,5,황금돼지 허리띠,1132010,Accessory,<RUID>,Any,InterestHalf:1|InterestMax:5,이자 메소 5당 1 · 상한 +5
L06,3,5,흑룡의 뱃지,1182010,Accessory,<RUID>,Any,FreeRerolls:5|StageMeso:-3,스테이지마다 리롤 5번 무료 · 클리어 메소 −3
```
- `Slot` 1 무기·2 방패·3 부적. `Grade` 0 = 보통(1~4 등급으로 나옴, 값 × 배율), 5 = 레전더리(값 고정). `Effects` = `키:값|키:값`(레전더리만 여러 개). `Desc`의 `{v}`는 첫 효과 값.
- 29줄 전부는 4-6절 표 그대로. 이 표는 서버(`TowerRunManager`)와 클라이언트(`RunShopUILogic`·HUD 칸)가 `_DataService:GetTable("FloorGearTable")`로 같이 읽는다.

### 5-2. `RunConfig.csv` 새 키 (속성 기본값과 같게)
| 키 | 값 | 뜻 |
|---|---|---|
| `ShopKindWeights` | 기존 줄에 `gear:12` 추가 | 장비 카드 가중치 |
| `FloorGearOn` | 1 | 0이면 장비 카드·칸 전체 끔 |
| `FloorGearFirstStage` | 2 | 이 스테이지부터 진열에 나옴 |
| `FloorGearMaxPerRoll` | 1 | 한 진열 장비 카드 최대 |
| `FloorGearEliteSlot` | 1 | 정예 클리어 진열 장비 보장 칸 수 |
| `FloorGearEliteMinTier` | 2 | 보장 카드 최소 등급 |
| `FloorGearGradeMul` | `1|1.5|2|2.6` | 일반~유니크 배율 |
| `FloorGearSellRate` | 0.5 | 교체 때 돌려받는 메소 = 옛 등급 × 이 값(내림, 최소 1) |
| `FloorGearJobW` | 3 | 파티 직업 전용 장비 가중치 배율 |
| `FloorGearEpicPerTen` | 2 | 10층마다 장비 높은 등급 %p |

### 5-3. 서버 `RootDesk/MyDesk/Tower/TowerRunManager.mlua`
| 무엇 | 어디·어떻게 |
|---|---|
| 설정 읽기 | `ShopLoadConfig`: 위 키 + `FloorGearTable` 읽어 `_T.floorGearDefs`(Id → {slot, grade, effects{}, jobs{}, icon, name, desc}) |
| 상태 | `_T.floorGear = { [1]={id,grade}, [2]=…, [3]=… }`, 합산표 `_T.floorGearFx`(키 → 값), 규칙 `_T.floorGearRule`(InterestHalf·FreeRerolls), 이번 스테이지 무료 리롤 사용 수 `_T.gearFreeUsed`. 클라이언트용 `@Sync property string FloorGear = ""`(형식 `"W02:3,,L05:5"` 칸 순서), `@Sync property integer FloorGearSeq`(연출 순번), `@Sync property string FloorGearFx = ""`(`"순번|칸|종류(equip/up/swap/legend)"`, 한 값으로 묶음 — 인계서 4절 규칙) |
| `Bonus(effType)` | 유물 줄 아래에 `self._T.floorGearFx[effType]` 더함(한 줄). `InterestHalf`·`FreeRerolls`는 규칙이라 `Bonus`에 넣지 않음 |
| 새 함수 | `FloorGearRecalc()`(칸 → Fx·규칙 다시 계산, `RecalcStats()`·`ShopUpdateInterestCap()` 호출), `FloorGearClear(why)`, `FloorGearCard(tier, minTier)`(카드 문자열), `FloorGearBuy(c)`(4-2절 1~3), `FloorGearPool(slot?, tier)`(파티 직업·보유 제외 필터 + 가중치), `FloorGearValue(def, grade)`, `ShopInterestPerNow()`(L05면 `ShopInterestPer/2` 내림, 최소 1) |
| `ShopRollCard` | `kind == "gear"`: `FloorGearOn`·`Stage >= FloorGearFirstStage`·`rollUsed["gear"] < MaxPerRoll`일 때 `FloorGearCard(tier)`, 아니면 `stat`으로 |
| `ShopRollTier` | 장비 카드용으로 추가 %p를 받는 인자(또는 `ShopRollTierGear()`): `Bonus("ShopEpic") + Bonus("FloorGearEpic") + floor((Floor−1)/10) × FloorGearEpicPerTen` |
| `ShopKindWeights` 가중치 | `Bonus("FloorGearUp")`만큼 `gear` 가중치 + (넓은 시야 `SkillKindUp`과 같은 방식, 지금 출처 없음) |
| `ShopBuy` | `elseif c.kind == "gear" then self:FloorGearBuy(c)` |
| `ShopStageClear` | 이자 계산의 `ShopInterestPer` → `ShopInterestPerNow()`. `_T.gearFreeUsed = 0`. 정예(`StageKind == "elite"`)였으면 `ShopRoll` 뒤 잠기지 않은 맨 오른쪽 칸을 `FloorGearCard(tier, EliteMinTier)`로 교체(돌파 상점 중·저금통 칸 제외) |
| `ShopReroll` | 비용 계산 앞: `FreeRerolls > _T.gearFreeUsed`면 비용 0·`gearFreeUsed+1`, 기존 무료 리롤 표시(`ShopFreeRerollSeq`) 재사용 |
| `ShopReset` | `FloorGearClear("run")` |
| 층 오름 | 보스 처치 분기 `self.Floor = self.Floor + 1` 직후 `FloorGearClear("floor")` |
| 오토 | `ShopAutoBuyRun` 구매 순서에 장비: 빈 칸·합치기만, 능력치와 같은 순위 |
| 디버그 | `DebugFloorGear(id, grade)` — 카드 없이 바로 끼움(교체·합치기 규칙 그대로). 기존 `ShopDebugPut(slot, "gear", tier)`도 `gear` 종류를 받게 |
| 로그 | `[VRF] gear buy slot= id= grade= mode=equip/up/swap refund=` · `[VRF] gear fx AtkPct=…` · `[VRF] gear clear why=` · `[VRF] gear elite card tier=` · `[VRF] gear interest per=` · `[VRF] gear free reroll used=` |

### 5-4. 클라이언트
- `RootDesk/MyDesk/Tower/RunShopUILogic.mlua`: 카드 문자열 종류 `gear`(형식 기존과 같음: `"gear|Id|등급|가격|아이콘|값|칸|이름|설명|Id|키워드|상황"`, 끝 칸 `상황` = `new/up/swap`). 띠 글자·색, 레전더리 등장 연출, `KindBandColors`에 `gear=0.150,0.470,0.470`.
- HUD 칸 3개: `ui/BattleHUD` 왼쪽 파티 패널 아래에 `GearSlots/G1~G3`(각 `Frame`·`Bg`·`Icon`·`Hour`) — **빌더로만**, 새 스크립트 `.builder-work/floor_gear/build.cjs --write`(멱등, `checkSafe`·겹침 검사 포함). 그리기는 `Tower/BattleHUDLogic.mlua`에 `RefreshFloorGear()`(서버 `FloorGear`·`FloorGearFx` 감시) 또는 새 `Tower/FloorGearHUDLogic.mlua`(권장: 파일 분리, BattleHUD는 다른 작업이 자주 만지는 파일).
- `Game/UISoundLogic.mlua` 소리 키 2개 추가: `equip`(원본 `UI.img/DragEnd`), `gear_up`(원본 `UI.img/ArtifactGradeUp`). mp3 업로드가 안 되면 ogg로 바꿔 올린다(인계서 2절).
- 아이콘 29장 업로드: 원본 `iconRaw.png`를 계정 장비 때처럼 Maker `upload_sprites`로 올리고 RUID를 표 `IconRUID`에 넣는다. 원본·MSW 그림 나란히 `output/preview/floor_gear/orig_vs_msw.png`.

### 5-5. 문서 갱신 (구현 끝날 때)
`Docs/Run-Shop-Redesign.md` 2절 카드 종류에 "층 장비" 줄과 2-1절 표에 `gear` 가중치·L05·L06 규칙, `Docs/Agents/Team-Handbook.md` 5절 위치 표에 `FloorGearTable`, `Archive/As-built.md`.

### 5-6. 다른 작업과의 관계
- 같은 밤의 특성 개편(`Docs/Plans/20261215-Talent-Build.md`)에 **의존하지 않는다.** 이 문서가 여는 효과 키 중 `FloorGearEpic`(장비 높은 등급 %p)은 다듬기에서 특성 탐험 3단 **장비 감정**(`Explore32R`, 레벨당 5, 최대 3)이 쓴다. `FloorGearUp`(장비 카드 가중치)은 아직 출처가 없어 0.
- 효과 키는 `Docs/Plans/20261212-Effect-Key-Unify.md`의 "남긴 키"만 썼다. 새 키는 `FloorGearUp`·`FloorGearEpic`(Bonus) 2개와 표 안 규칙 이름 `InterestHalf`·`FreeRerolls` 2개뿐.

## 6. 완료 조건 (테스터가 Maker에서 확인)
디버그: 서버 `m = _EntityService:GetEntityByPath("/maps/OrbisTower"):GetComponent("script.TowerRunManager")`, `m:DebugStartFloor(1)`, 신 진행 뒤 아래를 한 스크립트씩.

1. 빌드 로그 오류 0, `[VRF] shop config` 줄에 장비 표 29줄을 읽었다는 값(`gear=29`)이 찍힌다.
2. `m:ShopDebugPut(1, "gear", 2)` → 1번 칸에 청록 띠 장비 카드가 레어 테두리·가격 2로 보인다(스크린샷). 길게 누르면 툴팁에 이름·효과·"이번 층 전용"이 보인다.
3. 메소 10에서 그 카드를 사면 메소 −2, 해당 칸 HUD에 아이콘·레어 테두리가 등장 연출과 `equip` 소리로 나타나고 `[VRF] gear buy … mode=equip`.
4. `m:DebugFloorGear("W01", 1)` 뒤 `m:Bonus("AtkPct")`가 6 늘어난다. 같은 W01을 등급 1로 한 번 더 → 등급 2(레어), `Bonus("AtkPct")` 증가분 9, `mode=up`, `gear_up` 소리.
5. W01 유니크(4)에서 W01 카드가 진열에 안 나온다(`ShopRoll` 50번 굴려 `gear|W01` 0회 — 로그로 확인).
6. 무기 칸에 W01(에픽 3)이 있을 때 W02 카드를 사면 W01이 사라지고 메소 +1(=floor(3×0.5)), `mode=swap refund=1`. 카드 띠 글자가 사기 전 "교체"(주황)였다.
7. `m:DebugFloorGear("L05", 5)` → 보유 메소 30으로 스테이지 클리어 시 이자 6(=30/5, 상한 15 이내) `[VRF] gear interest per=5`. 이자 칩 `+n`도 같은 값.
8. `m:DebugFloorGear("L06", 5)` → 한 스테이지에서 리롤 5번은 메소가 줄지 않고(가격 칸 초록 0), 6번째는 2 줄어든다. 다음 스테이지에서 다시 5번 무료. 클리어 메소가 3 적다.
9. `m:DebugFloorGear("L04", 5)` → 파티원 쓰러질 피해를 한 번 버틴다(`Undying` 로그), 같은 층에서 두 번째는 버티지 않는다.
10. 레전더리 끼움 때 배너(이름·한 줄)와 `reveal_legend` 소리(스크린샷).
11. 정예 스테이지(5) 클리어 직후 진열 맨 오른쪽(잠기지 않은) 칸이 레어 이상 장비 카드다 `[VRF] gear elite card tier=`.
12. 파티에 바이퍼가 없을 때 W07(백혈귀)이 진열에 나오지 않는다(굴림 50번 로그).
13. **층이 끝나면 사라짐**: 장비를 끼운 채 `m:DebugFinishFloor()`(또는 보스 처치) → 결과 화면에서 HUD 칸 꺼짐, 로비로 나가 다시 `DebugStartFloor(1)` → 칸 3개 비어 있음, `Bonus("AtkPct")`가 장비 전 값과 같다, `[VRF] gear clear why=run`.
14. 로비·RESULT·DEFEAT 화면에 층 장비 칸이 남지 않는다(스크린샷, §14 #13).
15. UI 체크리스트 §14: 칸 3개 `checkSafe` 통과, 아이콘 피벗 (0.5,0.5), 아이콘 64px 이상, 칸이 돌파석 칩·상점 띠·파티 카드와 겹치지 않음(스크린샷 두 해상도).
16. `FloorGearOn` 0이면 장비 카드가 진열에 나오지 않고 칸도 꺼진다.

스크린샷은 `output/preview/floor_gear/` (구현 때 코디네이터 지시로 이 폴더에 둠).

## 7. 나중으로 미룬 것
- 보물 방·미스터리 사건 보상으로 장비 1개(지금은 상점·정예 보장만).
- 같은 칸 종류 장비 세트 효과(Brotato 무기 계열 보너스, TFT 특성) — 칸이 3개라 지금은 효과가 약함.
- 디아블로식 무작위 접사(에픽 이상 둘째 줄 무작위) — 글자 늘어남.
- 판 밖 연결(도감·첫 획득 보상, 특성 `FloorGearUp` 출처). `FloorGearEpic`은 특성 '장비 감정'으로 연결됨(다듬기).
- 한 판 여러 층 구조가 생기면 "층 끝 제거" 연출(칸이 위로 흩어지며 페이드).
- 밸런스: 배율·가중치는 처음 값이다. 사용자가 플레이로 조정(`FloorGearGradeMul`·`ShopKindWeights gear`·레전더리 값).

## 8. 빠진 리소스·확인 필요
| 무엇 | 상태 |
|---|---|
| 장비 아이콘 29장 MSW RUID | **완료.** 원본 `iconRaw.png` nearest 2배 업로드, 표 `IconRUID`에 넣음(`output/ui/floor_gear_icons/manifest.json`) |
| 모래시계(기간제) 표식 | 원본 모래시계가 없어 **퀘스트 알람시계**(`UIWindow.img/Quest/TimeQuest/AlarmClock/default/0`, 27×25, 수정 없음)로 대체 |
| 빈 칸 영어 표기 칸 | `SHIELD`·`BELT`를 옛 장비창(2010_KMS_v2.114 backgrnd3) 글자에서 CAP 바탕으로 옮겨 2배로 만들어 업로드(원본에 `POCKET` 표기가 없어 `BELT`). SSD `수정한리소스/UI/_Canvas/UIWindow2.img/Equip/character/slot_label/`에 저장, README 기록 |
| 소리 `DragEnd`·`ArtifactGradeUp` | **완료.** `equip`(DragEnd ogg 업로드)·`gear_up` 등록 |
| L01·L02 레전더리 아이콘 | 원본 그대로 둠 |

## 구현 기록 (2026-12-15, 개발자 에이전트)

### 넣은 것
- 데이터: `RootDesk/MyDesk/Data/FloorGearTable.csv`(29줄) + `.userdataset`, `RunConfig.csv` 새 키 9개(`FloorGear*`), `ShopKindWeights`에 `gear:12`.
- 서버 `Tower/TowerRunManager.mlua`: 새 로직은 모두 `FloorGear*` 함수(`Load·Card·RollCard·Pick·Buy·Recalc·UpdateFree·Clear·StageClear·AutoScore`, `ShopInterestPerNow`, `DebugFloorGear`)로 묶고, 기존 함수에는 호출 한 줄씩만 끼움(`Bonus`·`UltGainMul`·`ShopLoadConfig`·`ShopRollTier`·`ShopRollCard`·`ShopDebugPut`·`ShopReset`·`ShopBuy`·`ShopStageClear`·`ShopAutoBuyRun`·보스 처치 층 오름). 동기화 값 `FloorGear`·`FloorGearFx`(`순번|칸|equip/up/swap/clear|등급`)·`FloorGearInterestPer`·`FloorGearFreeLeft`.
- 클라이언트: 새 `Tower/FloorGearHUDLogic.mlua`(HUD 3칸·연출·툴팁), `Tower/RunShopUILogic.mlua`(청록 띠, 띠 글자 = 칸 이름 / 초록 "등급↑" / 주황 "교체", 레전더리 카드 빛+`gold_star5`, L05 이자 단위, 장비 툴팁, 장비 카드는 아틀라스 대신 아이콘 확대), `Game/UISoundLogic.mlua` 소리 키 `equip`·`gear_up`.
- 화면: BattleHUD에 `GearSlots/G1~G3`(빌더 `.builder-work/floor_gear/build.cjs`, 멱등·빠진 것만 더함, 겹침 검사 통과). 칸 80×80, 빈 칸 = WEAPON·SHIELD·BELT 표기 칸, 찬 칸 = 아이콘(`_IconLogic:Set`, 피벗 0.5)+등급 테두리·바탕(일반은 없음)+알람시계 표식.
- 연출: 끼움 = 아래 20px에서 위로+페이드 0.25초+`equip` / 합치기 = 제자리 페이드+`gear_up`(유니크면 배너) / 교체 = 옛 아이콘 위로+페이드 0.2초 뒤 새 아이콘 / 레전더리 = `ShowRuleBanner`+`reveal_legend`. 크기 변화·원형 번짐 없음.

### 설계와 다르게 한 것
- **L04 `Undying` 값 1 → 30.** 기존 `Bonus("Undying")`는 "부활 때 체력 %"로 쓰이고(층당 1번은 기존 `undyingUsed`가 처리), 1이면 체력 1%로 부활한다. 장신구 불굴과 같은 30%로 맞췄다.
- **L06 무료 리롤은 `ShopReroll`을 고치지 않고** 특성 '덤'의 `ShopFreeLeft` 위에 얹었다. 스테이지 클리어마다 남은 장비 몫을 빼고 5를 다시 채우며, 무료 리롤은 장비 몫부터 쓴 것으로 센다. 가격 칸 초록 0은 특성과 같은 `ShopFreeRerollSeq`.
- 카드 구매 구슬(`CardFlyLogic`)은 기존 공통 연출 그대로(장비 칸을 겨냥하는 전용 대상은 없음).
- 툴팁의 "돕는 빌드"는 직업 아이콘 대신 직업 이름 한 줄.

### Maker 확인 (2026-12-15 02:15~02:23, 빌드 오류 0, 실행 중 `attempt to`·`LEA` 0건)
| # | 조건 | 결과 | 근거 |
|---|---|---|---|
| 1 | 빌드 오류 0, `gear=29` | 통과 | `[VRF] shop config gear=29 on=1 mul=1|1.5|2|2.6 first=2` |
| 2 | 장비 카드 표시 | 통과 | 스크린샷 01·03·08 (청록 띠, 등급 색, 가격) |
| 3 | 구매 메소 −2, HUD 등장, `mode=equip` | 통과 | `gear buy slot=1 id=W01 grade=2 mode=equip refund=0 meso=8`(10→8), 스크린샷 02 |
| 4 | 효과 +6, 합치기 등급↑ | 통과 | AtkPct 10→16(일반) / 등급 2 = 19(+9) / 등급 3 = 22(+12) `mode=up` |
| 5 | 유니크 W01 진열 제외 | 통과 | 장비 카드 60번 굴림 W01 0회 |
| 6 | 교체 환급, 띠 "교체" | 통과 | `mode=swap refund=1 meso=9`, 스크린샷 03(주황 "교체", 초록 "등급↑") |
| 7 | L05 이자 5당 1 | 통과 | `gear interest per=5 meso=30 interest=6 cap=15` |
| 8 | L06 무료 5번·6번째 −2·클리어 메소 −3 | 통과 | 리롤 뒤 메소 10,10,10,10,10,8 / 클리어 `refill=5`, 기본 메소 L06 2 vs L05 5 |
| 9 | L04 버팀 | 미확인 | 기존 `Undying` 경로를 그대로 써서 따로 돌리지 않음 |
| 10 | 레전더리 배너 | 통과 | 스크린샷 04 (흑룡의 뱃지) |
| 11 | 정예 클리어 장비 카드 | 통과 | `gear elite card slot=5 tier=2 W09` |
| 12 | 직업 전용 필터 | 통과(대체 확인) | 파티 히어로·바이퍼·비숍: W07(바이퍼) 허용, W02(나로·보마) 제외 |
| 13 | 판 재시작 때 비움 | 통과 | 재시작 뒤 `gear=,, atk=10.0`, `gear clear why=run` |
| 14 | 결과 화면 칸 꺼짐 | 통과 | `gear hud show=false`, 스크린샷 07 |
| 15 | 칸 위치·겹침·툴팁 | 통과 | 빌드 겹침 검사 OK, 스크린샷 05·06 |
| 16 | `FloorGearOn` 0 | 통과 | 굴림 40번 장비 0회(켜면 2회) |

- 고친 문제: 방패 A01 카드가 같은 이름의 다른 아틀라스 키와 겹쳐 엉뚱한 그림이 나오던 것 → 장비 카드는 아틀라스를 쓰지 않게(스크린샷 08).
- 테스트 요령: `maker_execute_script`에서 바로 부르면 `RecalcStats`가 16초씩 걸려 스크립트가 끊긴다. `_TimerService:SetTimerOnce(function() ... end, 0)` 안에서 부르면 10ms.

### 리소스 RUID
- 아이콘 29장: `output/ui/floor_gear_icons/manifest.json` (예: W01 `229e1cef37bc4a7e917092dfbcf50e48`)
- 빈 칸 SHIELD `4ed3629046d8431c80c4f0a63b345778`, BELT `da88e3c20a37406d9ac69883afaed853` (WEAPON 기존 `d5c74f1c6b00440aba4890bbb0912966`)
- 알람시계 `abcbd9b6a27d46cc85100599c8d78eb0`, 소리 `equip` `2d6ff071836948a5ad7c0f12b4838cec`, `gear_up` `e5af6c31d3684a1bab393d850da64b38`
- 스크린샷 `output/preview/floor_gear/01~08_*.png`, 원본·MSW 나란히 `orig_vs_msw.png`

### 통합 테스트 수정 (2026-12-15 03시)
- 정예 클리어 진열에 장비 카드 2장: 이제 이번 진열에 자연 등장한 장비 카드가 있으면 그 칸을 정예 보장 카드로 바꾼다(한 진열 장비 1장 유지, 잠금·황금 칸 제외). 확인 `gear elite card slot=2`, 진열 장비 1장.

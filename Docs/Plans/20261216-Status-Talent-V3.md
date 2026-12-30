# 상태이상 시스템 + 특성 3차 개편 (계정 레벨 포인트·12길·맞수 길) 설계

> 최신 기준: 2026-12-16 · 상태: **B절(특성)은 [V4](20261216-Talent-V4-Branch.md)로 대체됨(기록용), A절(상태이상) 유효** (사용자 지시 "질문하지 말고 권장안으로 진행") · 작성: 기획자 에이전트, 구현 기록: 개발자 에이전트
> 대체: [20261215-Talent-12Route.md](20261215-Talent-12Route.md)(12길 초안) · [20261215-Talent-V2.md](20261215-Talent-V2.md)(폐기 초안). 이름·아이콘 원칙은 12Route 문서를 나중에 다시 쓴다(이번엔 **임시 이름·기존 아이콘 재사용**).
> 지금 구현 기준 문서: [../Engrave/Engrave-Redesign-Spec.md](../Engrave/Engrave-Redesign-Spec.md) (이 문서가 구현되면 그 문서를 고쳐 쓴다)

## 0. 사용자 지시 (2026-12-16 원문 요약)
- 이름·아이콘은 나중에 바꾼다. **내용(시스템)이 중요.**
- **계정 몇 레벨마다 포인트 1점**(예: 3레벨).
- 하위 카테고리(길) 안에서 단마다 **둘 중 하나** 선택(4단 포함).
- 상태이상 길은 상태이상을 **부여하지 않고 강화**한다.
- **상태이상 시스템 추가**: 지속 피해(화상·독·출혈) / 디버프 두 갈래. 상태이상은 **레벨**이 있고, "2레벨 화상 부여" 스킬에 "화상 레벨 +1"·"지속 피해 레벨 +1"이 더해져 3레벨로 걸린다.
- 특성 빌드의 핵심 갈림: **지속 피해 특화 vs 디버프 특화**.
- 추가: **실제 다른 게임에서 쓰는 시스템을 레퍼런스로**, 항목마다 출처 게임과 실제 동작을 적는다.

## 1. 설계 렌즈 4줄
1. **도파민** — 레벨이 오른 상태이상 숫자가 머리 위에 쌓이고, 4단 핵심(화상 번짐·독 전이·약점 간파)이 터질 때 주변 몬스터로 불·독이 번지는 순간.
2. **전략적 선택** — 파티 구성(누가 무엇을 거는가)에 따라 지속 피해 길과 디버프 길 중 하나를 깊게(맞수 규칙), 그 안에서도 화상·독·출혈 / 둔화·약화·취약·기절 중 어디에 레벨을 줄지 단마다 고른다. 편성이 바뀌면 답이 바뀐다.
3. **꾸준한 성장** — 계정 2레벨마다 1점. 판을 돌면 계정 경험치 → 특성 점수가 꾸준히 쌓인다(층 수와 무관하게 매 판 남음).
4. **깊지만 단순** — 규칙 한 줄: "스킬이 상태이상을 레벨로 걸고, 특성·장비가 그 레벨을 올린다." 새 화면 없음(특성 창 4길 배치만 바뀜), 새 재화 없음, 머리 위 아이콘+숫자로만 표시.

## 2. 레퍼런스 조사 (실제 게임 동작, 웹 확인)
`확인 못 함`으로 남은 것은 근거로 쓰지 않았다.

| 게임 | 실제 규칙 (요약) | 재미 포인트 | 우리 게임에 옮긴 것 | 출처 |
|---|---|---|---|---|
| Path of Exile — 점화(Ignite) | 여러 점화가 걸려도 **초당 피해가 가장 큰 하나만** 피해를 준다 | 한 방이 센 공격이 화상을 담당 | **화상 = 가장 센 것 하나만**(높은 레벨이 덮어씀) | poewiki.net/wiki/Ignite, poe2wiki.net/wiki/Ignite |
| Path of Exile — 중독(Poison) | 중첩 제한 없음, **중첩마다 지속시간이 따로** 돈다 | 손이 빠를수록 쌓임 | **독 = 중첩마다 따로 도는 시간**(우리는 상한 5) | pathofexile.fandom.com/wiki/Ailment |
| Path of Exile — 출혈(Bleed) | 대상이 **움직이면 피해 3배**, 기본은 가장 센 하나만. Crimson Dance 찍으면 8중첩 | 적 행동에 반응하는 지속 피해 | **출혈 = 가장 센 것 하나 + 몬스터가 움직이면 2배, 공격하면 1틱 추가** | poewiki.net/wiki/Crimson_Dance |
| Path of Exile — 지속 피해 배율 | 지속 피해 배율은 일반 % 증가와 **별도 칸** | 특화하면 확 세짐 | `DotDmg`(지속 피해 %)를 지속 피해에만 붙는 칸으로 유지 | poewiki.net/wiki/Damage_over_time_multiplier |
| Last Epoch — 피해형 상태이상 | 점화 2.5초·독 3초·출혈 3초, **중첩마다 독립**. 독은 중첩당 저항 감소 | 종류마다 시간·세기 다름 | 종류마다 기본 시간·세기 다르게(화상 짧고 셈, 독 길고 약함) | maxroll.gg/last-epoch/resources/ailments-explained |
| Last Epoch — 디버프 중첩 | 냉기 3중첩(속도 −12%씩), 둔화 3, 허약 3(주는 피해 −6%씩), 감전 10. 저항 파쇄는 **보스에게 효과 60% 감소** | 디버프에 상한이 있어 과하지 않음 | **둔화·약화는 보스·정예에게 절반**, 레벨 상한 10 | maxroll.gg/last-epoch/resources/ailments-explained, lastepoch.fandom.com/wiki/Statuses |
| Last Epoch — 마스터리 | 기본 트리 20점 후 마스터리 하나를 고르면 그 트리만 끝까지, **나머지는 앞 절반까지만** | 정체성이 확 갈림 | **맞수 길 규칙**: 같은 탭 맞수 두 길 중 한쪽만 3단 이상 | maxroll.gg/last-epoch/resources/passives-and-skills |
| Grim Dawn | 다른 출처의 지속 피해는 모두 중첩, 같은 스킬을 다시 걸면 센 것 하나·시간 갱신(커뮤니티 정리) | 출처 다양화 보상 | 같은 종류는 레벨 높은 것이 덮어씀, 종류가 다르면 모두 동시에 | grimdawn.com/guide/gameplay/combat/, forums.crateentertainment.com/t/37738 |
| Slay the Spire | 독: 턴마다 중첩만큼 피해 후 1 감소. **취약 = 받는 피해 +50%**, **약화 = 주는 피해 −25%** | 이름만 봐도 효과를 안다 | 디버프 이름 **취약·약화**를 그대로(수치는 오토배틀에 맞게 낮춤) | slaythespire.wiki.gg/wiki/Debuffs |
| Hades — 저주·거울 | 저주 Weak(주는 피해 −30%)·Chill(중첩 둔화)·Hangover(5중첩 지속 피해). 거울 9줄 **Privileged Status: 저주 2개 이상 걸린 적에게 피해 +20%/랭크** | 두 디버프를 같이 걸 동기 | **디버프 4단 '약점 간파': 디버프 2종 이상 걸린 적에게 피해 +25%** | hades.wiki.fextralife.com/Mirror+of+the+Night, hades.wiki.fextralife.com/Status+Effects |
| Hades — 거울(Mirror of Night) | 12줄, **줄마다 기본·대체 특성 중 하나만** 켠다. 열쇠로 쓴 재화를 전부 돌려받고 다시 배분 | 줄마다 양자택일, 부담 없는 재배분 | **단마다 둘 중 하나**, **초기화 무료** 유지 | hades.wiki.fextralife.com/Mirror+of+the+Night |
| WoW Dragonflight 특성 | 레벨마다 1점(직업·전문화 번갈아), **선택 노드는 둘 중 하나만**, 아래쪽 줄은 앞에 쓴 점수(예: 20점)로 열림 | 포인트 문턱으로 깊이 조절 | 칸 = 선택 노드, **단 해금 = 그 길 아래 단 점수 3·6·9** | worldofwarcraft.blizzard.com/en-us/news/23797209, icy-veins.com/wow/dragonflight-talent-system-guide |
| Torchlight Infinite 특성 | 대부분 트리에서 **3점마다 다음 노드**, 12·24점에서 **핵심 특성** 3개 중 1개 | 핵심 칸이 빌드를 정함 | 단 해금 간격 3점, **4단 = 핵심(규칙) 칸 둘 중 하나** | maxroll.gg/torchlight-infinite/getting-started/talent-trees |
| Torchlight Infinite 상태이상 | 외상(물리 지속 피해)은 중첩 안 됨·센 것이 덮어씀, 위축은 무한 중첩 | 종류마다 중첩 규칙이 다름 | 화상·출혈(덮어씀) vs 독(중첩) 구분 | maxroll.gg/torchlight-infinite/resources/ailments |
| Diablo 4 | **취약 = 받는 피해 +20%(곱연산 칸)**, 레벨 2~69마다 스킬 포인트 1점, 포인트 되돌리기 무료 | 취약은 모두가 노리는 곱 배율 | **취약은 별도 곱 칸**(지금 `VulnMul` 곱 칸에 한 종류로), 보스에게도 그대로 | maxroll.gg/d4/getting-started/damage-for-beginners, maxroll.gg/d4/getting-started/skill-trees |
| Genshin Impact 원소 게이지 | 원소 공격이 **1U·2U·4U처럼 세기 단위**로 붙고, 다시 걸면 큰 쪽으로 갱신 | 스킬마다 거는 "세기"가 다름 | **스킬마다 상태이상 레벨이 다름(1~3)**, 같은 종류는 큰 레벨로 갱신 | library.keqingmains.com/combat-mechanics/elemental-effects/elemental-gauge-theory |
| Monster Hunter 상태이상 | 누적치가 기준을 넘으면 발동, 발동할 때마다 기준이 올라감 | 같은 적에 반복 기절은 어려워짐 | (참고만) 기절은 보스에게 절반 시간 | monsterhunterwiki.org/wiki/Status |

- "계정 레벨 몇 레벨마다 1점"과 똑같은 사례는 찾지 못했다(확인 못 함). 가장 가까운 것은 레벨마다 1점(WoW·Diablo 4·Last Epoch)이고, 우리는 계정 레벨이 100까지 3년 곡선이라 2레벨마다 1점으로 늘렸다(4-1절).

## 3. 후보 비교 → 권장안

| 후보 | 내용 | 장점 | 단점 |
|---|---|---|---|
| **A. 맞수 길 (권장)** | 공격 탭에 "지속 피해 길"·"디버프 길"을 따로 두고, 같은 탭 **맞수 두 길은 한쪽만 3단 이상**(Last Epoch 마스터리) | 핵심 빌드가 길 단위로 갈림, 길 안에서는 종류별 세부 특화(화상 vs 독) | 규칙 한 줄 추가(맞수) |
| B. 한 길 안 좌우 | "상태이상" 한 길에서 왼쪽 칸 = 지속 피해, 오른쪽 칸 = 디버프 | 길 수가 적음 | 단마다 섞어 찍을 수 있어 특화가 흐려짐, 세부 특화(화상 vs 독) 자리가 없음 |
| C. 전체 핵심 하나 | 모든 4단 핵심 중 판 전체에서 하나만 | 가장 강한 갈림 | 다른 길 4단이 죽은 칸이 됨, 12길 구조와 충돌 |

**권장 A.** 맞수 규칙을 모든 탭에 똑같이 적용해 규칙을 하나로 만든다(공격: 지속 피해↔디버프, 가속↔암살 / 방어: 강인↔회피, 회복↔협공 / 특수: 재물↔도박, 운명↔탐험).

---

# A. 상태이상 시스템

## A-1. 한 줄 규칙
"스킬이 **상태이상을 레벨로** 건다. 최종 레벨 = 스킬 레벨 + 종류 보너스 + 갈래 보너스(지속 피해/디버프), 상한 10. 레벨이 오르면 세진다."

## A-2. 종류와 레벨별 수치 (처음 값, 모두 `Data/StatusTable.csv`의 손잡이)

공통: 틱 간격 1초. 지속 피해 틱 피해 = **건 캐릭터의 공격력(걸 때 고정) × 기본% × (1 + 0.25 × (레벨 − 1)) × 위력 배율**. 위력 배율은 기존 스킬 레벨·별 위력(`LvMul`·`StarPower`)을 이어받는 값(없으면 1). 피해는 지금 화상과 같은 관문(`FinalDouble`)을 지나므로 직업 격차 보정(`CharJobTable.DmgMul`)·속성·`DotDmg`가 그대로 붙는다.

### 지속 피해 (갈래 `Dot`)
| Id | 이름 | 1레벨 틱 | 레벨당 | 기본 시간 | 중첩 규칙 | 특징 (레퍼런스) | 10레벨 틱 |
|---|---|---|---|---|---|---|---|
| `DotBurn` | 화상 | 공격력 25% | +25%(1레벨 기준) | 4초 | **하나만**. 같거나 높은 레벨이면 덮어쓰고 시간 처음부터, 낮으면 무시 | 큰 틱 짧게 (PoE 점화) | 81.25% |
| `DotPoison` | 독 | 중첩당 공격력 8% | +25% | 6초 | **중첩마다 따로 도는 시간**, 상한 5(+`PoisonMax`·스킬 상한 추가). 넘치면 가장 오래된 중첩이 빠짐 | 쌓을수록 셈 (PoE·Last Epoch 독) | 중첩당 26% |
| `DotBleed` | 출혈 | 공격력 15% | +25% | 4초 | **하나만**(화상과 같은 덮어쓰기) | 몬스터가 **움직이는 동안(대기열 전진·넉백 복귀) 틱 2배**, 몬스터가 **공격할 때마다 1틱 즉시 추가** (PoE 출혈 이동 피해를 오토배틀에 맞게) | 48.75% |

- 보스·정예: 지속 피해는 **줄지 않는다**(지속 피해의 장점). 출혈은 공격을 자주 하는 보스에게 특히 좋다.
- 같은 몬스터에 세 종류가 **동시에** 걸릴 수 있다(Grim Dawn: 다른 출처끼리는 모두 피해).
- 지속 피해는 치명타·연계(`LinkDmg`)·두 번 공격이 터지지 않는다(지금 화상과 같음, D4 지속 피해도 치명 없음).

### 디버프 (갈래 `Hex`)
| Id | 이름 | 1레벨 | 레벨당 | 기본 시간 | 보스·정예 | 연결할 기존 코드 | 10레벨 |
|---|---|---|---|---|---|---|---|
| `DebSlow` | 둔화 | 몬스터 공격 간격 +20% | +5%p | 4초 | 효과 절반 | `TowerMonster:SetSlow(pct, sec)` | +65% |
| `DebWeak` | 약화 | 몬스터 공격력 −10% | +2.5%p | 4초 | 효과 절반 | `TowerMonster:SetAtkDown(pct, sec)` | −32.5% |
| `DebVuln` | 취약 | 받는 피해 +8% | +2%p | 4초 | **그대로** | `TowerRunManager:AddVuln(e, "hex", pct, sec)` (곱 칸, 상한 `V2VulnCap`) | +26% |
| `DebStun` | 기절 | 0.6초 | +0.2초 | (기절 시간 자체) | 시간 절반 | 맨 앞 `HeroSetStun`+머리 위 별 / 줄 선 몬스터 `StunQueued` | 2.4초 |

- 디버프도 **레벨이 있다**(사용자 질문 "디버프도 같은 방식?" → 같은 방식으로 권장). 같은 종류는 같거나 높은 레벨이 덮어쓰고 시간 처음부터, 낮은 레벨은 무시.
- 보스 절반 규칙은 Last Epoch(보스에게 파쇄 효과 감소)를 따랐다. 디버프 4단 핵심 '거인 족쇄'가 이 감소를 없앤다(전략 선택).

### 레벨 계산
```
최종 레벨 = min(StatusLvCap(10), 스킬 레벨 + Bonus(종류 키) + Bonus(갈래 키))
  화상 BurnLv · 독 PoisonLv · 출혈 BleedLv           + 지속 피해 전체 DotLv
  둔화 SlowLv · 약화 WeakLv · 취약 VulnLv · 기절 StunLv + 디버프 전체 HexLv
  (디버프 4단 거인 족쇄: 보스·정예에게 걸 때 +1)
시간 = 기본 시간 × (1 + DotTimePct/100)  (디버프는 HexTimePct, 기절은 시간 증가 없음 — 레벨로만)
```
예) 소드 오브 버닝 소울(화상 2레벨) + 특성 '불씨 키우기' 1레벨(BurnLv +1) + 지속 피해 길 7점 보너스(DotLv +1) → **화상 4레벨**: 틱 = 공격력 25% × 1.75 = 43.75%.

### "상태이상에 걸린 적" 판정
- `HasDot(e)` = 지속 피해 1종 이상, `HasHex(e)` = 디버프 1종 이상 **또는** 기존 스킬 고유 표식(히어로 자상·흉터, 나이트로드 표식·쇼다운, 비숍 낙인 `HeroSetVuln`, 암흑 `Darkness`)이 걸려 있음. 고유 표식은 각 직업 정체성이라 **이번에 흡수하지 않고 디버프로 세기만** 한다.
- 유물 `StatusDmg`(상태 이상 적 피해, `RelicDamageBonus`)는 `HasDot or HasHex`로 바꾼다.
- 히어로 **자상**(`Bleed` 디버프 Id, 중첩당 받는 피해 +5%)은 이름이 다르므로 그대로 둔다(새 출혈 Id는 `DotBleed`라 겹치지 않음).

## A-3. 표시
- **머리 위**: 지금 히어로 표시 줄(기절 별·디버프·자상 숫자, `HeroCombat.LayoutIcons`) **한 줄 위**(+0.35)에 새 줄. 순서 화상·독·출혈·둔화·약화·취약(기절은 기존 별 그대로). 아이콘 폭 0.5, 최대 4개(넘으면 지속 피해 우선). 각 아이콘 오른쪽 아래에 숫자 = **레벨**(독은 **중첩 수**). 숫자 그림은 히어로 자상 숫자(`HeroCombat.BleedMarkRUIDs`, 1~20) 재사용, 크기 0.5배.
- **2026-12-16 통합 테스트 뒤 고침**: 아이콘 폭은 지금 `StatusIconW 0.23`(2026-12-31, 0.34에서 줄임)(보스·보스급 ×`StatusIconBossMul 1.4`), 숫자는 아이콘 폭에 비례해 커진다. 히어로는 첫 타에 맞은 몬스터가 모두 쓰러지면(한 방 처치) 같은 시전의 상태이상을 다음 맨 앞 몬스터에게 넘겨 건다(`HeroCombat.ApplyStrikes` 끝, 로그 `[VRF] hero status carry`) — 다른 직업은 맞는 순간 걸리므로 처치와 상관없이 부여되는 것과 맞춘 것. 범위로 같이 맞은 몬스터도 살아 있는 것만 센다. 나이트로드 블리딩 톡신(N11) 지속 중 맹독은 기본 공격(표창, `TowerPlayer.ResolveHit`)과 스킬 첫 타(`JobCombat.ApplyHit`, 분신·추가타 제외)에 맞은 적마다 1중첩(로그 `[VRF] brk N11 toxin venom`).
- **피해 숫자 색**: 종류별 데미지 스킨(화상 주황·독 보라·출혈 빨강). 원본 메이플 데미지 스킨을 `msw-search`로 찾는다. 찾기 전에는 지금 `TowerPlayer.HitSkinRUID`를 임시로 쓴다(빠진 리소스 표).
- **아이콘 그림** (사용자 확정 2026-12-31, A안): 스킬 아이콘을 쓰지 않고 원본 메이플의 머리 위 상태 표시를 바탕 칸 없이 쓴다. 화상 = 메이플 원카드 불꽃, 독 = MobSkill 132 해골, 출혈 = MobSkill 125 핏방울(말풍선 지움), 둔화 = MobSkill 126 달팽이, 약화 = MobSkill 219 무기·방패, 취약 = 2012판 1111007 `mob` 깨진 표시. 64×64로 맞춰 직접 올림(`output/ui/status_icon/`, `StatusTable.IconRUID`). 기절은 기절 별 그대로.
- 4단 핵심이 터질 때(화상 번짐·독 전이) 낮은 배너 없이 **번지는 대상마다 그 상태이상 아이콘이 새로 뜨는 것**으로 충분(글자 없음).

## A-4. 누가 거나 — 직업 스킬 매핑
`Data/JobSkillTable.csv`에 **새 열 `Status`** 추가. 형식 `Id:레벨:확률%`, 여러 개는 `|`. 판에 쓰는 스킬(`CharSkillPoolTable` 35개) 중 공격 스킬만 채운다. **적중한 대상마다 시전 1회에 1번** 굴린다(다단히트라도 한 번).

| 직업 | 성향 | 스킬 | `Status` 값 | 지금 코드에 있던 것 (흡수) |
|---|---|---|---|---|
| 히어로 | 화상·출혈 | H08 레이징 블로우 (메인) | `DotBleed:1:40` | 새로 |
| | | H06 인사이징 | `DotBurn:1:100` | 인사이징 화상(`IncisingBurn`, 20%×5초) → 화상 1레벨(25%×4초, 위력 배율 = 지금 `LvMul("H06")×(1+StarPower)`) |
| | | H09 레이지 업라이징 | `DotBleed:2:100` | 새로 |
| | | H12 소드 오브 버닝 소울 (궁극기) | `DotBurn:2:100` | 새로 (불 속성) |
| | | H22 스카링 소드 | (없음) | 흉터는 고유 표식으로 그대로 |
| 비숍 | 약화·취약·둔화 | B06 엔젤레이 (메인) | `DebWeak:2:100` | 새로 |
| | | B15 디바인 퍼니시먼트 | `DebVuln:2:100` | 새로 (낙인은 그대로) |
| | | B10 헤븐즈 도어 | `DebSlow:2:100` | 새로 |
| 나이트로드 | 독·출혈 | N06 쿼드러플 스로우 (메인) | `DotBleed:1:30` | 새로 |
| | | N07 써든레이드 | `DotPoison:1:100` | 새로 (표식은 그대로) |
| | | N10 포 시즌 | `DotBleed:2:100` | 새로 |
| | | N11 블리딩 톡신 (패시브) | `DotPoison:1:100` | 맹독(`AddVenom`, 중첩당 8%·6초·상한 5, N11 켜지면 +5) → 독 1레벨. 직접 공격 적중마다 1중첩(지금과 같음) |
| | | N15 다크로드의 비전서 (궁극기) | `DotPoison:2:100` | 새로 |
| 보우마스터 | 화상·둔화 | A06 폭풍의 시 (메인) | `DotBleed:1:20` | 새로 |
| | | A12 퀴버 풀버스트 | `DotBurn:2:100` | 새로 (불 속성) |
| | | A24 윈드 오브 프레이 | `DebSlow:3:100` | 둔화 30%·4초(`p.slow`) → 둔화 3레벨(30%) |
| | | A15 잔영의 시 (궁극기) | `DebVuln:1:100` | 새로 |
| 바이퍼 | 기절·약화 | V24 피스트 인레이지 (메인) | `DebWeak:1:30` | 새로 |
| | | V03 스크류 펀치 | `DebSlow:2:50` | 새로 |
| | | V26 훅 봄버 | `DebStun:3:25` | 기절 25%·1초(`stun = {25, 1}`) → 기절 3레벨(1.0초) |
| | | V15 리버레이트 넵투누스 (궁극기) | `DebStun:4:100` | 새로 |

- 파티 편성으로 길 선택이 갈린다: 히어로·나이트로드·보우마스터(화상·독·출혈) → 지속 피해 길, 비숍·바이퍼(디버프) → 디버프 길.
- 기본 공격은 상태이상을 걸지 않는다(특성은 부여하지 않으므로 부여 경로는 스킬·돌파뿐).

### 돌파·기존 코드의 상태이상 → 레벨 환산 (같은 자리에서 엔진 호출로 바꿈)
| 지금 코드 (위치) | 지금 값 | 새 호출 |
|---|---|---|
| 공용 화상 `TowerRunManager:ApplyBurn(b, target)` / `TickBurn` / `TickQueuedBurns`(`_T.burn`, `_T.mstat[e].burn`, 직업 발동 `p.type == "Burn"`) | pct×time | `ApplyBurn`을 얇은 감싸기로: 레벨 = max(1, 반올림((pct×time/100 − 1)/0.25 + 1)), `b.burst`·`b.vuln`·`b.heal`은 그 화상에 붙은 옵션으로 보관(끝날 때 폭발·받는 피해·회복 그대로). `TickBurn`·`TickQueuedBurns` 삭제 |
| 각인 화상 `TryTalentBurn` (3784, 호출 7463) | 특성 점화 | **삭제**(특성은 부여하지 않음) |
| `JobCombat` `o:ApplyDebuff("Burn", e)` (1453·2144·2424, 돌파 `p.burn`) | 40%×5초 | `DotBurn` 5레벨 (확률은 그대로) |
| 인사이징 화상 돌파 4(`IncisingBurnUpPct`·`IncisingBurnUpTime`) | +100%·시간 연장 | 화상 레벨 +2 |
| 맹독 돌파 `venomStrong`(12%) / `fatalVenom`(×1.5) / `N07_B4` 상한 추가 / N11 상한 +5 | | 독 레벨 +2 / +2 / 상한 추가(그 적용의 `capAdd`) / `capAdd` +5 |
| 블리딩 톡신 돌파 5 "끝날 때 남은 피해 즉시"(3036) | | `_StatusLogic:Detonate(e, "DotPoison")` (남은 틱 합을 즉시) |
| `ApplyEffects` `p.slow`(30%·4초) / `p.atkDown {pct, sec}` / `p.stun {확률, 초}` | | 둔화 3레벨 / 약화 레벨 = 반올림((pct−10)/2.5)+1 (10→1, 15→3, 20→5) / 기절 레벨 = 반올림((초−0.6)/0.2)+1 (1→3, 1.5→6, 2→8) |
| 쇼다운 `SetAtkDown(15, 8)`, 3612 `SetAtkDown(20, 8)` | | 약화 3·5레벨, 시간은 그 호출 값(8초)을 덮어쓰기 인자로 |
| `FreezeAll`의 `SetSlow(1000, sec)` | 얼림 | **그대로**(디버프 아님) |
| 히어로 자상·흉터·표식·쇼다운 `AddVuln`·비숍 낙인·암흑 | | **그대로**, `HasHex` 판정에만 포함 |

## A-5. 다른 시스템 연결 지점 (이번 범위 = 특성만, 아래는 후속 목록)
모두 `TowerRunManager:Bonus(키)` 합으로 읽으므로 **표에 행만 추가하면 동작**한다.
| 시스템 | 표 | 넣을 효과 예 |
|---|---|---|
| 축복 | `BlessTable.csv` | "화상 레벨 +1"(`BurnLv`), "디버프 지속 +30%"(`HexTimePct`) |
| 층 장비 | `FloorGearTable.csv` | 레전더리 "독 최대 중첩 +3"(`PoisonMax`), 부적 "지속 피해 레벨 +1"(`DotLv`) |
| 유물 | `RelicTable.csv` | "출혈 레벨 +1"(`BleedLv`), 기존 `StatusDmg` 유지 |
| 장신구 세트·펫 | `AccSetTable.csv`·`PetTable.csv` | "취약 레벨 +1"(`VulnLv`) |
| 돌파 | `SkillBreakTable.csv` + 직업 코드 | "이 스킬의 상태이상 레벨 +1"(스킬별 → 엔진 `ApplySkill`의 `lvAdd`) |
| 계정 레벨 보상 | `AccountRules.Rewards` | 큰 레벨(50·100)에 "지속 피해 레벨 +1" 검토 |

---

# B. 특성 재설계

> **V4로 대체 (2026-12-16 오전)**: 이 B절(12길·맞수 길)은 [20261216-Talent-V4-Branch.md](20261216-Talent-V4-Branch.md)(탭마다 3길 = 9길, 길 안 상반되는 두 갈래, 4단 핵심은 아래에서 더 많이 고른 갈래만, 맞수 규칙 없음, 저장 `OrbisTalentV3`)로 **대체됐다(2026-12-16 구현·Maker 확인 완료)**. 지금 코드·표는 V4 기준이고 이 B절은 기록용이다. A절(상태이상)은 계속 유효.

## B-1. 구조
| 항목 | 지금 | 새 값 |
|---|---|---|
| 길 | 9 (탭당 3) | **12 (탭당 4)**, 탭마다 **맞수 짝 2개** |
| 단 | 5 | **4**, 모든 단 두 칸 중 하나 |
| 칸 | 81 | **96** |
| 최대 레벨 | 1~4단 3, 5단 1 | **1~3단 3, 4단 1** |
| 단 해금(그 길 아래 단 점수) | 0·3·6·9·12 | **0·3·6·9** |
| 길 보너스 | 5·10·13점 | **4·7·10점** |
| 길 하나 다 찍기 / 전부 | 13 / 117 | **10 / 120** |
| **맞수 규칙** | 없음 | 같은 탭 맞수 두 길 중 **한쪽만 3단 이상**에 점수를 둘 수 있다(다른 쪽은 1~2단, 최대 6점) |
| **포인트** | 클리어 최고 층 수 | **계정 레벨 2마다 1점** = floor(계정 레벨 ÷ 2), 최대 50 |
| 저장 | `OrbisTalentV1` | **`OrbisTalentV2`** (새 키, V1은 읽지도 지우지도 않음 → 모두 0점부터 = 전부 환급) |
| 초기화 | 무료 | 무료(그대로) |
| 해금 | 5층 클리어(`UnlockTable`) | 그대로 |

## B-2. 포인트 N = 2 (근거)
계정 레벨 예상(`Docs/Account-System-UI-Implementation-Handoff.md` 6절): 1주 9 · 1개월 17 · 3개월 28 · 반년 41 · 1년 58 · 3년 100.

| N | 1주 | 1개월 | 3개월 | 반년 | 1년 | 최대 | 최대 / 120 |
|---|---|---|---|---|---|---|---|
| 3 (사용자 예시) | 3 | 5 | 9 | 13 | 19 | 33 | 27% |
| **2 (권장)** | 4 | 8 | 14 | 20 | 29 | **50** | **42%** |
| 1 | 9 | 17 | 28 | 41 | 58 | 100 | 83% |

- N=3이면 첫 한 달에 5점(1단 두 칸도 못 채움)이라 "빌드"가 안 생기고, 최대 33점이면 4단 핵심 3개뿐이다. N=2는 지금(최대 48점, 117점 중 41%)과 같은 비율을 유지하면서 첫 주부터 4점(1단 하나 완성 + 1)을 준다.
- N=1은 1년이면 반 이상 다 찍혀 선택이 흐려진다.
- 손잡이: `PlayerTalent.LvPerPoint = 2`(3으로 바꾸면 사용자 예시 그대로). 
- 50점이면 길 5개를 끝까지(핵심 5개)까지 가능, 맞수 규칙으로 **탭마다 최대 2길**만 끝까지.

## B-3. 12길과 맞수 짝
| 탭 | 짝 | 길 A | 길 B | 갈림의 뜻 |
|---|---|---|---|---|
| 공격 | 1 | **지속 피해** `Dot` | **디버프** `Hex` | 핵심 빌드: 화상·독·출혈을 키울지, 둔화·약화·취약·기절을 키울지 |
| 공격 | 2 | 가속 `Haste` | 암살 `Assassin`(치명·처형) | 손 빠르기 vs 한 방 |
| 방어 | 1 | 강인 `Tough` | 회피 `Evasion` | 맞고 버티기 vs 안 맞기 |
| 방어 | 2 | 회복 `Recover` | 협공 `Counter` | 혼자 회복 vs 파티 구성 |
| 특수 | 1 | 재물 `Wealth` | 도박 `Gamble`(옛 광기 규칙 + 황금 진열) | 모으기 vs 걸기 |
| 특수 | 2 | 운명 `Break` | 탐험 `Explore` | 축복·다시 뽑기 vs 보물·상점 |

- 옛 **광기** 길은 없어지고 칸이 흩어진다: 전투 숫자(처형·거인 사냥)는 암살로, 판 규칙(피의 거래·붉은 길·붉은 전리품·아슬아슬)은 특수 탭 **도박**으로, 체력 50%↓ 공격력은 도박 길 보너스로.
- 옛 **상태이상** 길(부여형: 점화·불씨·긴 불길·연소 폭발·역병)은 지속 피해·디버프 두 길(강화형)로 바뀐다.
- 직전 초안의 **대박** 길은 도박으로 합쳐졌다.
- 직전 초안 규칙 칸 중 살린 것: 덤(무료 리롤)·한 장 바꾸기·깨달음·축복 증폭·한 번 더 축복·금빛 축복·넓은 축복·**축복의 손**·**복리**·개업 대박·**아슬아슬**(벼랑 끝 광기)·피의 거래·붉은 길·붉은 전리품·**삼위일체**·연계·합동 수련·최후의 일타·앞줄/뒷줄·치유사/결사·**욕심쟁이**·보물 지도·보물 포탈·장비 감정·**해방**(폭풍 해방)·쿨타임 감각·응징의 갑옷(가시)·최후의 저항·어둠의 치유·축복의 방벽·그림자 반격·허상·도박사의 패. 빠진 규칙 칸: 출발 선물(`StartLevel`)만(4단 자리 부족, 후속 후보).

## B-4. 96칸 표
열: Id · 단-칸 · 임시 이름 · `EffectKey` · PerLv×MaxLv · 설명(`{v}` = 레벨 합 값) · 규칙(금테 `Rule`=1) · 새 코드(○ = 새 효과 키 처리 필요) · 아이콘(임시: 지금 `TalentTable`의 그 Id `IconRUID`를 복사)

### 공격 탭 (`Atk`)

**지속 피해 `Dot`** (Order 1, 맞수 `Hex`) — 길 설명 "화상·독·출혈을 강하게" · 보너스 4점 `DotDmg` 5 "지속 피해 +{v}%" / 7점 `DotLv` 1 "지속 피해 레벨 +{v}" / 10점 `DotDmg` 10 "지속 피해 +{v}%"
| Id | 단-칸 | 이름 | 키 | 수치 | 설명 | 규칙 | 새 코드 | 아이콘 |
|---|---|---|---|---|---|---|---|---|
| Dot_1_1 | 1-1 | 불씨 키우기 | `BurnLv` | 1×3 | 화상 레벨 +{v} | | ○ | Affliction21 |
| Dot_1_2 | 1-2 | 독샘 | `PoisonLv` | 1×3 | 독 레벨 +{v} | | ○ | Affliction12 |
| Dot_2_1 | 2-1 | 깊은 상처 | `BleedLv` | 1×3 | 출혈 레벨 +{v} | | ○ | Destroy32 |
| Dot_2_2 | 2-2 | 끈질긴 독 | `PoisonMax` | 2×3 | 독 최대 중첩 +{v} | | ○ | Affliction41 |
| Dot_3_1 | 3-1 | 진한 고통 | `DotDmg` | 8×3 | 지속 피해 +{v}% | | (있음) | Affliction32 |
| Dot_3_2 | 3-2 | 긴 고통 | `DotTimePct` | 15×3 | 지속 피해 시간 +{v}% | | ○ | Affliction22 |
| Dot_4_1 | 4-1 | 업화 번짐 | `BurnNova` | 3×1 | 화상이 끝나면 가까운 적 {v}명에게 같은 레벨 화상이 번진다(번진 화상은 다시 번지지 않음) | 1 | ○ | Affliction31 |
| Dot_4_2 | 4-2 | 역병 전이 | `PoisonSpread` | 1×1 | 독 걸린 적이 쓰러지면 남은 독 중첩이 모두 가장 가까운 적에게 옮겨 간다(시간 새로) | 1 | ○ | Affliction5 |

**디버프 `Hex`** (Order 2, 맞수 `Dot`) — 길 설명 "둔화·약화·취약·기절을 강하게" · 보너스 4점 `HexTimePct` 10 "디버프 시간 +{v}%" / 7점 `HexLv` 1 "디버프 레벨 +{v}" / 10점 `HexDmg` 8 "디버프 걸린 적에게 주는 피해 +{v}%"
| Id | 단-칸 | 이름 | 키 | 수치 | 설명 | 규칙 | 새 코드 | 아이콘 |
|---|---|---|---|---|---|---|---|---|
| Hex_1_1 | 1-1 | 무거운 족쇄 | `SlowLv` | 1×3 | 둔화 레벨 +{v} | | ○ | Haste12 |
| Hex_1_2 | 1-2 | 기운 빼기 | `WeakLv` | 1×3 | 약화 레벨 +{v} | | ○ | Tough32 |
| Hex_2_1 | 2-1 | 약점 노출 | `VulnLv` | 1×3 | 취약 레벨 +{v} | | ○ | Affliction42 |
| Hex_2_2 | 2-2 | 뇌진탕 | `StunLv` | 1×3 | 기절 레벨 +{v} | | ○ | Tough5 |
| Hex_3_1 | 3-1 | 약자 사냥 | `HexDmg` | 4×3 | 디버프 걸린 적에게 주는 피해 +{v}% | | ○ | Destroy41 |
| Hex_3_2 | 3-2 | 긴 저주 | `HexTimePct` | 15×3 | 디버프 시간 +{v}% (기절 제외) | | ○ | Haste22 |
| Hex_4_1 | 4-1 | 약점 간파 | `HexMulti` | 25×1 | 디버프가 2종 이상 걸린 적에게 주는 피해 +{v}% | 1 | ○ | Destroy5R |
| Hex_4_2 | 4-2 | 거인 족쇄 | `HexBoss` | 1×1 | 보스·정예에게 디버프 효과가 줄지 않고, 디버프 레벨 +1 | 1 | ○ | Tough42R |

**가속 `Haste`** (Order 3, 맞수 `Assassin`) — 보너스 4점 `Speed` 3 / 7점 `CdReduce` 3 / 10점 `UltGainPct` 10 (지금과 같음)
| Id | 단-칸 | 이름 | 키 | 수치 | 설명 | 규칙 | 새 코드 | 아이콘 |
|---|---|---|---|---|---|---|---|---|
| Haste_1_1 | 1-1 | 가벼운 몸놀림 | `CdReduce` | 2×3 | 스킬 재사용 대기시간 -{v}% | | | Haste11 |
| Haste_1_2 | 1-2 | 속도의 알약 | `Speed` | 3×3 | 공격 속도 +{v}% | | | Haste12 |
| Haste_2_1 | 2-1 | 기 모으기 | `UltGainPct` | 5×3 | 궁극기 충전량 +{v}% | | | Haste21 |
| Haste_2_2 | 2-2 | 연타 베기 | `DoubleHit` | 5×3 | 기본 공격 시 {v}% 확률로 한 번 더 공격 | | | Haste22 |
| Haste_3_1 | 3-1 | 기세 타기 | `ProcChance` | 2×3 | 공격 시 발동 스킬 확률 +{v}%p | | | Haste42 |
| Haste_3_2 | 3-2 | 넘치는 기운 | `SkillDmg` | 4×3 | 스킬 피해 +{v}% | | | Haste41 |
| Haste_4_1 | 4-1 | 질풍 가속 | `CritCd` | 0.15×1 | 치명타마다 재사용 대기 {v}초 감소 | 1 | | Haste31R |
| Haste_4_2 | 4-2 | 폭풍 해방 | `UltReset` | 1×1 | 궁극기를 쓰면 그 캐릭터의 스킬 재사용 대기시간 초기화 | 1 | | Haste5 |

**암살 `Assassin`** (Order 4, 맞수 `Haste`) — 보너스 4점 `Crit` 2 "치명타 확률 +{v}%p" / 7점 `CritDmg` 10 "치명타 피해 +{v}%p" / 10점 `DefIgnore` 5 "방어율 무시 +{v}%"
| Id | 단-칸 | 이름 | 키 | 수치 | 설명 | 규칙 | 새 코드 | 아이콘 |
|---|---|---|---|---|---|---|---|---|
| Assassin_1_1 | 1-1 | 날카로운 눈 | `Crit` | 2×3 | 치명타 확률 +{v}%p | | | Destroy11 |
| Assassin_1_2 | 1-2 | 갑옷 틈새 | `DefIgnore` | 3×3 | 방어율 무시 +{v}% | | | Tough12 |
| Assassin_2_1 | 2-1 | 급소 난도질 | `CritDmg` | 8×3 | 치명타 피해 +{v}%p | | | Destroy22 |
| Assassin_2_2 | 2-2 | 기습 | `FirstHitDmg` | 10×3 | 첫 타격 피해 +{v}% | | | Destroy12R |
| Assassin_3_1 | 3-1 | 숨통 끊기 | `LowHpDmg` | 5×3 | 체력 30% 이하 적에게 주는 피해 +{v}% | | | Destroy32 |
| Assassin_3_2 | 3-2 | 거인 사냥 | `EliteDmg` | 8×3 | 정예·보스에게 주는 피해 +{v}% | | | Destroy41 |
| Assassin_4_1 | 4-1 | 그림자 암살 | `FirstCrit` | 1×1 | 몬스터 첫 타격 크리티컬 확정 | 1 | | Destroy42R |
| Assassin_4_2 | 4-2 | 연쇄 급소 | `CritExtra` | 15×1 | 크리티컬 시 {v}% 확률로 추가 타격 | 1 | | Counter41R |

### 방어 탭 (`Def`)

**강인 `Tough`** (Order 1, 맞수 `Evasion`) — 보너스 4 `HpPct` 5 / 7 `DefPct` 10 / 10 `DmgReduce` 3
| Id | 단-칸 | 이름 | 키 | 수치 | 설명 | 규칙 | 새 코드 | 아이콘 |
|---|---|---|---|---|---|---|---|---|
| Tough_1_1 | 1-1 | 단단한 체력 | `HpPct` | 3×3 | 최대 체력 +{v}% | | | Tough11 |
| Tough_1_2 | 1-2 | 튼튼한 갑옷 | `DefPct` | 5×3 | 방어력 +{v}% | | | Tough12 |
| Tough_2_1 | 2-1 | 막아내기 | `DmgReduce` | 1×3 | 받는 피해 -{v}% | | | Tough21 |
| Tough_2_2 | 2-2 | 기세 꺾기 | `EliteReduce` | 3×3 | 정예·보스에게 받는 피해 -{v}% | | | Tough32 |
| Tough_3_1 | 3-1 | 철벽 방패 | `DefPct` | 7×3 | 방어력 +{v}% | | | Tough31 |
| Tough_3_2 | 3-2 | 강철 피부 | `DmgReduce` | 2×3 | 받는 피해 -{v}% | | | Tough41 |
| Tough_4_1 | 4-1 | 응징의 갑옷 | `Thorns` | 30×1 | 받은 피해의 {v}%를 반사 | 1 | | Tough42R |
| Tough_4_2 | 4-2 | 꺾이지 않는 의지 | `LastStand` | 30×1 | 판마다 1회 쓰러질 때 체력 {v}%로 버팀 | 1 | | Tough5 |

**회피 `Evasion`** (Order 2, 맞수 `Tough`) — 보너스 4 `Evade` 3 "회피율 +{v}%" / 7 `HighHpReduce` 3 "체력 50% 이상일 때 받는 피해 -{v}%" / 10 `HitNullify` 3 "피격 {v}% 확률로 피해 무효"
| Id | 단-칸 | 이름 | 키 | 수치 | 설명 | 규칙 | 새 코드 | 아이콘 |
|---|---|---|---|---|---|---|---|---|
| Evasion_1_1 | 1-1 | 옆걸음 | `Evade` | 2×3 | 회피율 +{v}% (상한 50%) | | | Haste12 |
| Evasion_1_2 | 1-2 | 흐트러뜨리기 | `HighHpReduce` | 2×3 | 체력 50% 이상일 때 받는 피해 -{v}% | | | Tough21 |
| Evasion_2_1 | 2-1 | 느려지는 시간 | `MonSlow` | 4×3 | 몬스터 공격 간격 +{v}% | | | Haste11 |
| Evasion_2_2 | 2-2 | 연막 뿌리기 | `LowHpReduce` | 4×3 | 체력 30% 이하일 때 받는 피해 -{v}% | | | Tough41 |
| Evasion_3_1 | 3-1 | 그림자 방벽 | `Bulwark` | 10×3 | 체력 50% 이하일 때 방어력 +{v}% | | | Tough31 |
| Evasion_3_2 | 3-2 | 한숨 돌리기 | `EvadeHeal` | 1×3 | 회피할 때 최대 체력 {v}% 회복 | | ○ | Recover11 |
| Evasion_4_1 | 4-1 | 그림자 반격 | `EvadeCounter` | 100×1 | 회피할 때 공격력 {v}% 반격 | 1 | | Counter41R |
| Evasion_4_2 | 4-2 | 허상 | `HitNullify` | 15×1 | 피격 {v}% 확률로 피해 무효 | 1 | | Recover5 |

**회복 `Recover`** (Order 3, 맞수 `Counter`) — 보너스 4 `KillHeal` 1 / 7 `HealRecv` 10 / 10 `LifestealPct` 1 (지금과 같음)
| Id | 단-칸 | 이름 | 키 | 수치 | 설명 | 규칙 | 새 코드 | 아이콘 |
|---|---|---|---|---|---|---|---|---|
| Recover_1_1 | 1-1 | 처치 회복 | `KillHeal` | 1×3 | 몬스터 처치 시 최대 체력의 {v}% 회복 | | | Recover11 |
| Recover_1_2 | 1-2 | 생명 흡수 | `LifestealPct` | 1×3 | 준 피해의 {v}%만큼 체력 회복 | | | Recover12 |
| Recover_2_1 | 2-1 | 정비 시간 | `ClearHeal` | 5×3 | 스테이지 클리어 시 최대 체력의 {v}% 회복 | | | Recover21 |
| Recover_2_2 | 2-2 | 생명력 증폭 | `HealRecv` | 5×3 | 받는 회복량 +{v}% | | | Recover22 |
| Recover_3_1 | 3-1 | 승리의 숨결 | `BossHeal` | 5×3 | 정예·보스 처치 시 최대 체력의 {v}% 회복 | | | Recover31 |
| Recover_3_2 | 3-2 | 응급 약제 | `HitHeal` | 4×3 | 피격 시 10% 확률로 최대 체력의 {v}% 회복 | | | Recover32 |
| Recover_4_1 | 4-1 | 어둠의 치유 | `CritHeal` | 1.5×1 | 치명타마다 최대 체력 {v}% 회복 | 1 | | Recover41R |
| Recover_4_2 | 4-2 | 축복의 방벽 | `HitShield` | 8×1 | 피격 시 최대 체력 {v}% 보호막 (캐릭터마다 5초에 1회) | 1 | | Recover5 |

**협공 `Counter`** (Order 4, 맞수 `Recover`) — 보너스 4 `UltGainPct` 5 / 7 `AtkPct` 3 / 10 `FinalDouble` 3 (지금과 같음)
| Id | 단-칸 | 이름 | 키 | 수치 | 설명 | 규칙 | 새 코드 | 아이콘 |
|---|---|---|---|---|---|---|---|---|
| Counter_1_1 | 1-1 | 앞줄 지키기 | `FrontLine` | 2×3 | 근거리 구성원(히어로·바이퍼)이 2명이면 받는 피해 -{v}% | 1 | | Counter11R |
| Counter_1_2 | 1-2 | 뒷줄 저격 | `BackLine` | 3×3 | 원거리 구성원(비숍·나이트로드·보우마스터)이 2명 이상이면 치명타 확률 +{v}%p | 1 | | Counter12R |
| Counter_2_1 | 2-1 | 치유의 오라 | `HealerAlly` | 5×3 | 파티에 비숍이 있으면 스테이지 클리어 시 최대 체력의 {v}% 회복 | 1 | | Counter21R |
| Counter_2_2 | 2-2 | 결사의 눈 | `NoHealer` | 4×3 | 파티에 비숍이 없으면 공격력 +{v}% | 1 | | Counter22R |
| Counter_3_1 | 3-1 | 연계 공격 | `LinkDmg` | 5×3 | 다른 구성원의 스킬이 적중한 뒤 {c:TalentLinkSec=2}초 안에 적중한 스킬 피해 +{v}% | 1 | | Counter31R |
| Counter_3_2 | 3-2 | 합동 수련 | `EvenGrowth` | 2×3 | 돌파를 1번 이상 한 구성원 1명당 공격력 +{v}% | 1 | | Counter42R |
| Counter_4_1 | 4-1 | 최후의 일타 | `FinalDouble` | 9×1 | 공격이 {v}% 확률로 최종 피해 2배 | 1 | | Counter41R |
| Counter_4_2 | 4-2 | 세 영웅의 맹세 | `Trinity` | 25×1 | 세 구성원이 모두 돌파를 1번 이상 하면 공격력·궁극기 충전량 +{v}% | 1 | | Counter5R |

### 특수 탭 (`Util`)

**재물 `Wealth`** (Order 1, 맞수 `Gamble`) — 보너스 4 `StartMeso` 2 / 7 `GoldMesoPct` 10 / 10 `StageMeso` 1 (지금과 같음)
| Id | 단-칸 | 이름 | 키 | 수치 | 설명 | 규칙 | 새 코드 | 아이콘 |
|---|---|---|---|---|---|---|---|---|
| Wealth_1_1 | 1-1 | 알뜰 저축 | `InterestMax` | 1×3 | 이자 상한 +{v} | | | Wealth11 |
| Wealth_1_2 | 1-2 | 출발 자금 | `StartMeso` | 2×3 | 판 시작 메소 +{v} | | | Wealth12 |
| Wealth_2_1 | 2-1 | 잔돈 줍기 | `StageMeso` | 1×3 | 스테이지 클리어 메소 +{v} | | | Wealth31 |
| Wealth_2_2 | 2-2 | 금빛 손길 | `GoldMesoPct` | 5×3 | 스테이지 클리어 금색 메소 +{v}% | | | Wealth32 |
| Wealth_3_1 | 3-1 | 황금 돼지 | `PiggyBigUp` | 2×3 | 저금통 대박(×4) 확률 +{v}%p | | | Wealth41 |
| Wealth_3_2 | 3-2 | 장사 수완 | `ShopXpUp` | 1×3 | 상점 레벨업 경험치 +{v} | | | Wealth42 |
| Wealth_4_1 | 4-1 | 개업 대박 | `OpenSale` | 6×1 | 판에서 처음 사는 카드 {v}장 가격 -1 | 1 | | Wealth22R |
| Wealth_4_2 | 4-2 | 복리 금고 | `Compound` | 1×1 | 이자 상한 {c:CompoundCapMul=2}배, 대신 스테이지 클리어 메소 -{c:CompoundMesoCut=2} | 1 | | Wealth5R |

**도박 `Gamble`** (Order 2, 맞수 `Wealth`) — 길 설명 "위험을 걸고 황금 진열" · 보너스 4 `LowHpAtk` 10 "체력 50% 이하일 때 공격력 +{v}%" / 7 `GoldLuck` 2 "리롤 황금 진열 확률 +{v}%p" / 10 `GoldStageUp` 2 "클리어 진열 황금 확률 +{v}%p"
| Id | 단-칸 | 이름 | 키 | 수치 | 설명 | 규칙 | 새 코드 | 아이콘 |
|---|---|---|---|---|---|---|---|---|
| Gamble_1_1 | 1-1 | 피의 거래 | `BloodPrice` | 1×3 | 스테이지 클리어 메소 +{v}, 클리어 회복 -{v}×{c:BloodHealPer=5}%p | 1 | | Destroy21R |
| Gamble_1_2 | 1-2 | 행운의 알약 | `GoldStageUp` | 1×3 | 클리어 진열 황금 확률 +{v}%p | | | Wealth21 |
| Gamble_2_1 | 2-1 | 도발의 포효 | `TrialMore` | 1×3 | 붉은 길 갈림길 +{v}곳 | 1 | | Destroy31R |
| Gamble_2_2 | 2-2 | 운명의 카드 | `GoldLuck` | 1×3 | 리롤 황금 진열 확률 +{v}%p | | | Break11 |
| Gamble_3_1 | 3-1 | 핏빛 전리품 | `TrialMesoUp` | 50×3 | 붉은 길 클리어 메소 배율 +{v}%p | 1 | | Destroy42R |
| Gamble_3_2 | 3-2 | 세 장의 행운 | `GoldTripleUp` | 5×3 | 황금 진열 같은 스킬 3장 확률 +{v}%p | | | Explore21 |
| Gamble_4_1 | 4-1 | 벼랑 끝 광기 | `EdgeGold` | 1×1 | 메인 캐릭터 체력 {c:EdgeHpPct=30}% 이하로 스테이지를 깨면 그 클리어 진열이 황금 | 1 | | Destroy5R |
| Gamble_4_2 | 4-2 | 도박사의 패 | `MysteryLuck` | 1×1 | 도박꾼 성공 확률 +{c:GambleLuckPct=10}%p | 1 | | Explore12 |

**운명 `Break`** (Order 3, 맞수 `Explore`) — 보너스 4 `Reroll` 1 / 7 `ExtraPick` 5 / 10 `BreakMeso` 1 (지금과 같음)
| Id | 단-칸 | 이름 | 키 | 수치 | 설명 | 규칙 | 새 코드 | 아이콘 |
|---|---|---|---|---|---|---|---|---|
| Break_1_1 | 1-1 | 덤 한 번 | `FreeReroll` | 2×3 | 판 시작 무료 리롤 {v}회 | 1 | | Break12R |
| Break_1_2 | 1-2 | 카드 바꿔치기 | `RerollOne` | 1×3 | 다시 뽑기 +{v}회 · 축복 카드 한 장만 다시 뽑기 | 1 | | Break41R |
| Break_2_1 | 2-1 | 깨달음의 행운 | `BreakBoth` | 5×3 | 돌파 상점에서 {v}% 확률로 두 장 모두 얻기 | 1 | | Break21R |
| Break_2_2 | 2-2 | 축복 증폭 | `BlessPower` | 20×3 | 축복 효과 +{v}% | 1 | | Break42R |
| Break_3_1 | 3-1 | 한 번 더 축복 | `BlessExtraStage` | 34×3 | 21스테이지에도 {v}% 확률로 축복 3택 | 1 | | Break22R |
| Break_3_2 | 3-2 | 금빛 축복 | `BlessGold` | 34×3 | 축복을 고르면 {v}% 확률로 다음 클리어 진열이 황금 | 1 | | Break31R |
| Break_4_1 | 4-1 | 넓은 축복 | `BlessFour` | 100×1 | 축복 카드 {v}% 확률로 4장 | 1 | | Break32R |
| Break_4_2 | 4-2 | 축복의 손 | `BlessDouble` | 1×1 | 축복 3택에서 2장을 고른다 | 1 | | Break5R |

**탐험 `Explore`** (Order 4, 맞수 `Break`) — 보너스 4 `ShopDiscount` 5 / 7 `MysteryUp` 5 / 10 `GoddessUp` 10 (지금과 같음)
| Id | 단-칸 | 이름 | 키 | 수치 | 설명 | 규칙 | 새 코드 | 아이콘 |
|---|---|---|---|---|---|---|---|---|
| Explore_1_1 | 1-1 | 단골손님 | `ShopDiscount` | 4×3 | 무료 리롤 확률 +{v}% | | | Explore11 |
| Explore_1_2 | 1-2 | 호기심 | `MysteryUp` | 5×3 | 돌발 미션 확률 +{v}%p | | | Explore12 |
| Explore_2_1 | 2-1 | 감정안 | `ShopEpic` | 3×3 | 상점 높은 등급 확률 +{v}%p | | | Explore21 |
| Explore_2_2 | 2-2 | 수상한 발견 | `MysteryGain` | 20×3 | 보물 상자 메소 +{v}% | | | Explore22 |
| Explore_3_1 | 3-1 | 보물 지도 | `TreasureExtra` | 34×3 | {v}% 확률로 그 층 보물 방 한 번 더 | 1 | | Explore31R |
| Explore_3_2 | 3-2 | 장비 감정 | `FloorGearEpic` | 5×3 | 층 장비 높은 등급 확률 +{v}%p | 1 | | Explore32R |
| Explore_4_1 | 4-1 | 보물 포탈 | `TreasurePortal` | 45×1 | 정예 뒤 갈림길에 {v}% 확률로 보물 포탈 | 1 | | Explore41R |
| Explore_4_2 | 4-2 | 욕심쟁이 | `TreasureTwo` | 1×1 | 보물 상자를 2개 연다 | 1 | | Explore5R |

**새 코드가 필요한 효과 키 (18개)**: 상태이상 15개(`BurnLv` `PoisonLv` `BleedLv` `PoisonMax` `DotTimePct` `BurnNova` `PoisonSpread` `SlowLv` `WeakLv` `VulnLv` `StunLv` `HexDmg` `HexTimePct` `HexMulti` `HexBoss`) + 길 보너스 2개(`DotLv` `HexLv`) + 회피 `EvadeHeal` 1개. 나머지 키는 지금 `TowerRunManager:Bonus`로 이미 쓰이는 키다(직전 12길 초안 8절 검사: 95칸 키 존재 확인, `SkillDmg`·`LowHpAtk`·`GoldLuck`·`GoldStageUp` 포함).

**특성에서 없어지는 키**: `StatusChance` `BurnPct` `StatusTime` `BurnBurst` `BurnVuln` `StatusDmg`(특성 쪽만 — 유물 `StatusDmg`는 남김). 옛 광기 키(`BloodPrice`·`TrialMore`·`TrialMesoUp`·`EdgeGold`·`LowHpAtk`·`LowHpDmg`·`EliteDmg`)는 없어지지 않고 도박·암살로 옮겨 갔다. 코드의 `TryTalentBurn`과 `TalentBurnPct`·`TalentBurnTime`·`TalentBurnFxRUID` 속성 삭제. `Bonus("BurnBurst")`·`BurnVuln`은 스킬 별 개조(`m.BurnBurst`)에서 계속 쓰므로 함수는 남긴다.

## B-5. 규칙 상세
1. **짝 규칙**: 같은 길·같은 단 두 칸 중 한 칸에만 점수(모든 단, 4단 포함).
2. **단 해금**: 그 길에서 그 단보다 아래 단에 쓴 점수 ≥ 0·3·6·9.
3. **맞수 규칙**: 탭 안 맞수 짝(표 `TalentRouteTable.Rival`)에서 한 길이 3단 이상 칸에 점수를 가지고 있으면, 다른 길의 3단 이상 칸은 잠김(`err_rival`, 문구 "맞수 길 〈이름〉이 3단 이상에 찍혀 있어요"). 다른 길의 1~2단은 자유. 초기화로 풀린다.
4. **포인트**: `TotalPoints() = floor(AccountLevel / LvPerPoint)` (`PlayerEngrave.AccountLevel`, `AccountLoaded` 전이면 0). 쓴 점수가 총점보다 많아도 판에는 그대로 반영하고 레벨업만 막는다(지금 규칙 유지).
5. **불러오기 보정**: 해금이 깨진 칸(`FixLocked`)에 맞수 규칙 위반도 포함 → 위반한 쪽(나중 Order 길)의 3단 이상을 0으로 돌려 환급, 로그 `[VRF] talent refund rival <Id>`.
6. **판 시작 핵심 알림**: 찍은 4단 칸 앞 4개(`TalentCoreBannerSend`의 3 → 4).

## B-6. UI (EngraveUI, 1920×1080, 직전 12길 초안 10절 계산 재사용)
- 왼쪽 판 너비 그대로(1160.64), 길 4열: 간격 **290.16**, 길 너비 **272**, 길 중심 x = −781.6 · −491.4 · −201.2 · 88.9.
- 칸 104×104, 짝 좌우 **±70**. 단 간격 **150**(1단 y 79.9 → 4단 −370.1). 연결선 `Link1~3`, `Link4`·`Node_5_1` 쓰지 않음(지우지 말고 숨김 — 같은 이름 재생성 금지 규칙).
- 길 이름·포인트 글자 폭 260, 길 보너스 3개 80 폭·±86 간격.
- **맞수 표시**: 길 1·2 사이, 3·4 사이 위쪽(이름 줄 높이)에 작은 사슬 아이콘(임시: 지금 잠금 그림 축소 0.5) 하나. 툴팁 "맞수: 3단부터 한쪽만". 잠긴 칸은 지금 잠금 표시 + 상세 칸 잠김 사유.
- **포인트 칸**: `Right/PointsBox/Total` "/ 총 N" 그대로, 위에 투명 버튼 툴팁 "계정 Lv 2마다 1점 · 다음 점수 Lv.{다음 짝수}".
- 계정 레벨업 창(`LevelUpUILogic`): 짝수 레벨이면 보상 줄 끝에 "특성 +1"(아이콘 + 숫자, 지금 특성 아이콘 하나 재사용).
- 빌드: 새 스크립트 `.builder-work/talent_v3/build.cjs --write`(멱등). `Route4`와 그 칸은 새 이름이라 새로 만든다. 공통 UI 기준(`Docs/UI-Design-System.md` §14) 확인.

---

# C. 구현 계획

## C-1. 순서
1. **상태이상 엔진** (새 `@Logic` `RootDesk/MyDesk/Tower/StatusLogic.mlua` = `_StatusLogic`, 서버 전용, 상태는 몬스터의 `TowerMonster._T.st`에 둠 — 맵을 나가면 몬스터와 같이 사라져 새는 상태 없음) + `Data/StatusTable.csv`(+`.userdataset`, 지금 `DebuffTable.userdataset`을 본떠 만듦).
2. **기존 상태이상 연결 바꾸기**(A-4 환산 표), 머리 위 표시, 피해 숫자 스킨.
3. **스킬 부여 매핑**: `JobSkillTable.Status` 열 + 세 전투 코드의 "대상마다 시전 1회" 자리에서 `ApplySkill` 호출.
4. **특성 데이터**: `TalentTable.csv` 96행 새로(옛 81행 삭제), `TalentRouteTable.csv` 12행(새 열 `Rival`).
5. **특성 코드**: `PlayerTalent`(포인트·4단·맞수·저장 키), `TowerRunManager`(새 키 처리, 옛 각인 화상 삭제, 핵심 알림 4개).
6. **특성 UI**: `EngraveUILogic` + 새 빌드 스크립트, 레벨업 창 "특성 +1".
7. 문서: `Docs/Engrave/Engrave-Redesign-Spec.md` 다시 쓰기, 새 `Docs/Combat/Status-System.md`(A절 옮김), `Docs/README.md`·`Archive/As-built.md` 갱신, 이 문서 "구현 기록" 절.

## C-2. 파일·함수
### `Data/StatusTable.csv` (새)
열: `Id,Group,Name,BasePct,PerLvPct,Duration,MaxStack,Stack,BossMul,IconRUID,SkinRUID,Color,Desc`
| Id | Group | Name | BasePct | PerLvPct | Duration | MaxStack | Stack | BossMul |
|---|---|---|---|---|---|---|---|---|
| DotBurn | Dot | 화상 | 25 | 25 | 4 | 1 | Strongest | 1 |
| DotPoison | Dot | 독 | 8 | 25 | 6 | 5 | Independent | 1 |
| DotBleed | Dot | 출혈 | 15 | 25 | 4 | 1 | Strongest | 1 |
| DebSlow | Hex | 둔화 | 20 | 5 | 4 | 1 | Strongest | 0.5 |
| DebWeak | Hex | 약화 | 10 | 2.5 | 4 | 1 | Strongest | 0.5 |
| DebVuln | Hex | 취약 | 8 | 2 | 4 | 1 | Strongest | 1 |
| DebStun | Hex | 기절 | 0.6 | 0.2 | 0 | 1 | Strongest | 0.5 |
(Dot의 PerLvPct는 "1레벨 값의 %", Hex는 "%p 더하기", 기절은 초. Color: 화상 F26B2A·독 9A5BD0·출혈 C8323C·디버프 4FB6E8)

`RunConfig.csv` 새 키: `StatusLvCap=10`, `StatusBleedMoveMul=2`, `StatusIconY=0.35`, `StatusIconW=0.5`, `StatusIconMax=4`.

### `Tower/StatusLogic.mlua` (새, `@Logic`, 모든 메서드 `@ExecSpace("ServerOnly")`)
| 함수 | 하는 일 |
|---|---|
| `LoadTable()` | `StatusTable`·`RunConfig` 값 캐시 |
| `FinalLv(id, baseLv, target, lvAdd)` | A-2 레벨 계산(`mgr:Bonus`), 거인 족쇄 보스 +1, 상한 |
| `Apply(actor, id, baseLv, target, opt)` | opt = `{ mul, sec, capAdd, lvAdd, burst, vuln, heal, noSpread }`. 덮어쓰기/독 중첩 규칙, 걸 때 공격력 고정(`mgr:ActorAtk(actor)`), 디버프는 기존 함수 호출(SetSlow·SetAtkDown·AddVuln "hex"·기절), 보스 배율, 아이콘 갱신. 로그 `[VRF] status apply <id> lv=<n> target=<이름> stacks=<n>` |
| `ApplySkill(actor, skillId, target, lvAdd)` | `JobSkillTable.Status` 열을 읽어 확률 굴리고 `Apply` |
| `Tick(delta)` | 모든 살아 있는 몬스터의 지속 피해 1초 틱. 피해는 `mgr:SetHitSrc(actor, id, true)` + `_T.dmgCtx = { dot = true, elem = true(화상만), elemId = "Fire"(화상) }` → `FinalDouble` → 맨 앞 몬스터면 `ApplyRolledDamage`, 아니면 `ApplySplashDamage(e, dmg, false, 0)` (지금 `TickBurn`/`TickQueuedBurns`와 같은 길). 출혈: `TowerMonster.Moving`·넉백 중이면 ×`StatusBleedMoveMul`. 끝난 화상 → `BurnNova`, 로그 `[VRF] status tick <id> lv=<n> dmg=<n>` |
| `OnMonsterAttack(e)` | 출혈이 있으면 1틱 즉시. `TowerRunManager:DoMonsterAttack(m, front)` 맨 앞에서 호출 |
| `OnMonsterDeath(e)` | `PoisonSpread`면 가장 가까운 살아 있는 몬스터에 중첩 옮김(`opt.noSpread`) |
| `Detonate(e, id)` | 남은 틱 합 즉시(블리딩 톡신 돌파 5) |
| `HasDot(e)` / `HasHex(e)` / `HexCount(e)` | A-2 판정(기존 고유 표식 포함) |
| `DmgBonusPct(e)` | `HexDmg`(HasHex) + `HexMulti`(HexCount ≥ 2) 합 → `RelicDamageBonus`에 더함 |
| `RefreshIcons(e)` | A-3 머리 위 줄(`_EffectService:PlayEffectAttached`, 히어로 `HeadX/HeadY` 계산 같게) |
| `Clear(e)` / `ClearAll()` | 몬스터 죽음·판 끝 정리(이펙트 제거) |
| `DebugApply(id, lv)` | 테스트: 맨 앞 몬스터에 건다 |

### 바꿀 기존 파일
| 파일 | 바꿀 곳 |
|---|---|
| `Tower/TowerRunManager.mlua` | `TickSkills`(4206~4207) `TickBurn`/`TickQueuedBurns` → `_StatusLogic:Tick(delta)` · `ApplyBurn`(4317) 감싸기 · `TryTalentBurn`(3784)과 호출(7463) 삭제, `TalentBurn*` 속성 삭제 · `RelicDamageBonus`(6862~) status 판정 → `HasDot or HasHex`, `+ _StatusLogic:DmgBonusPct(m)` · `IsStunned`·`_T.burn` 참조처(정리: `grep "_T.burn"`)를 엔진 질의로 · `DoMonsterAttack`(6737) → `OnMonsterAttack` · 몬스터 처치 지점 → `OnMonsterDeath`·`Clear` · `TalentCoreBannerSend`(3700) 3 → 4 · 회피 성공 분기(6765 근처, `EvadeCounter` 옆) `EvadeHeal` 회복 · `LoadMonStat`의 `rec.burn` 제거 |
| `Tower/HeroCombat.mlua` | `ApplyStatusTo`(3137)에서 `r.debuff == "IncisingBurn"` 경로를 `_StatusLogic:ApplySkill(actor, r.id, e)`로, 3892 직접 호출도 같게 · `DotDamage`/`DotValue`의 인사이징 분기 제거(위력 배율은 `opt.mul`로 넘김) · 자상·흉터·암흑·기절 별은 그대로 |
| `Tower/JobCombat.mlua` | `ApplyEffects`(1445~) `p.slow`·`p.atkDown`·`p.stun`·`p.burn` → `_StatusLogic:Apply` 환산(A-4 표), 같은 함수 끝에 `ApplySkill`(대상마다 시전 1회 — `last` 인자 또는 시전 키로 1회 보장) · `AddVenom`/`TickVenom`(1384~1440) → `Apply(actor, "DotPoison", 1, e, { capAdd = ..., lvAdd = 돌파 })`, `TickVenom` 삭제 · 쇼다운(2638)·3612 `SetAtkDown` → 약화 · 3036 → `Detonate` · `BleedCount`(3403)는 자상 그대로 |
| `Tower/BishopCombat.mlua` | 공격 스킬 적중 대상마다 `ApplySkill`(B06·B15·B10). 낙인 `HeroSetVuln` 그대로 |
| `Tower/TowerMonster.mlua` | `_T.st` 상태 보관(새 속성 불필요). `SetSlow`·`SetAtkDown`은 그대로 쓰되 보스 배율은 엔진에서 미리 곱함 |
| `Data/JobSkillTable.csv` (+`.userdataset`) | 새 열 `Status`(A-4 값 20행). `DotPct`·`DotTime`·`Bleed` 열은 이번엔 비운 채 두고 읽는 코드를 없앤 뒤 다음 정리 때 삭제 |
| `Data/DebuffTable.csv` | `Burn`·`IncisingBurn` 행은 엔진으로 옮긴 뒤 삭제(그 전에 `grep '"Burn"\|IncisingBurn'` 0건 확인). `Darkness`·`Bleed`(자상) 남김 |
| `Character/PlayerTalent.mlua` | `TalentKey = "OrbisTalentV2"` · 새 속성 `LvPerPoint = 2` · `TierNeed "0,3,6,9"` · `BonusNeed "4,7,10"` · `n.core = n.tier >= 4` · `TotalPoints()` = `floor(eng.AccountLevel / LvPerPoint)` (`AccountLoaded` 확인) · `LockReason`에 맞수 검사(`err_rival`) · `FixLocked`에 맞수 위반 환급 · `DoTalentUp` 짝 검사 모든 단 · `TalentMsgText`에 `err_rival` · 주석 갱신 · 루트 표에서 `Rival` 읽기 |
| `Engrave/EngraveUILogic.mlua` | 직전 초안 9절 목록 그대로(`TierReqs "0,3,6,9"`, `BonusNeed "4,7,10"`, 루프 `r = 1, 4` × `t = 1, 4`, 5단 예외 제거, `TierOpen` `t >= 4`, 상세 "(핵심)" `>= 4`) + 맞수 잠김 사유·사슬 표시·포인트 툴팁 |
| `Account/LevelUpUILogic.mlua` | 짝수 레벨 "특성 +1" 줄 |
| `Data/TalentTable.csv`·`TalentRouteTable.csv` | B-4 표 그대로(Tab `Atk/Def/Util`, Rule 열, IconRUID는 "아이콘" 열 Id의 지금 값 복사). 루트 표 새 열 `Rival` |

### 저장 키
- 특성: **`OrbisTalentV2`** = `v=2;n=Dot_1_1:3,Hex_4_1:1,...`. `OrbisTalentV1`은 손대지 않는다(되돌릴 때 쓸 수 있게).
- 상태이상: 저장 없음(판 안 전투 상태).

## C-3. 디버그 방법
- `_StatusLogic:DebugApply("DotBurn", 3)` → 맨 앞 몬스터에 화상 3레벨.
- `PlayerTalent:DebugTalentSet("Dot_1_1:3,Dot_2_1:3")` (기존 함수, 새 Id 형식).
- 계정 레벨: `PlayerEngrave`의 계정 경험치 디버그(없으면 `maker_execute_script`로 `AccountLevel` 값 주입 후 `PlayerTalent:SyncPoints()`).
- 디버그 판 `DebugStartFloor(1)`, 무적 `DebugGod(true)`.

## C-4. 완료 조건 (Maker에서 짧게 확인)
### 상태이상
1. 빌드 로그 오류 0건(`maker_build_logs` error 검색).
2. 디버그 판에서 `DebugApply("DotBurn", 1)` → 1초마다 `[VRF] status tick DotBurn lv=1` 4번, 피해 = 공격력 25%(±직업 배율), 머리 위 화상 아이콘 + 숫자 1(스크린샷).
3. 화상 3레벨이 걸린 상태에서 1레벨을 다시 걸면 무시(로그 lv=3 유지), 4레벨을 걸면 덮어쓰고 시간 처음부터.
4. 독 1레벨을 7번 걸면 중첩 5에서 멈추고(가장 오래된 것 빠짐), 머리 위 숫자 5. 각 중첩이 6초 뒤 따로 사라진다.
5. 출혈이 걸린 몬스터가 공격하면 그 순간 틱 1번 더(`[VRF] status tick DotBleed ... attack`).
6. `DebugSetBonus`로 `BurnLv` 1·`DotLv` 1 → 소드 오브 버닝 소울(화상 2레벨) 적중 시 `lv=4`.
7. 보스 판(`DebugStartBoss`)에서 둔화 3레벨 → 보스 공격 간격 +15%(절반), 취약 3레벨 → 받는 피해 +12%(그대로).
8. 나이트로드 판: 블리딩 톡신 적중마다 독 1중첩(옛 맹독 대신), `TickVenom` 로그 없음.
9. 보우마스터 윈드 오브 프레이 → `DebSlow lv=3`.
10. 특성 '업화 번짐' → 화상이 끝날 때 주변 몬스터 머리 위에 화상 아이콘이 새로 뜸(스크린샷). '역병 전이' → 독 걸린 몬스터 처치 시 옆 몬스터 독 숫자 생김.
11. 유물 `StatusDmg`가 디버프만 걸린 적에게도 붙는다(로그 또는 피해 숫자 비교).
### 특성
12. 계정 Lv 10 → 총점 5, Lv 11 → 5, Lv 12 → 6(`TalentTotal`).
13. 새 키 `OrbisTalentV2`로 저장·재접속 후 레벨 유지. 옛 V1 원문은 그대로 남아 있음(`DebugTalentRaw`는 V2 기준).
14. 4길 × 4단 × 2칸 = 탭마다 32칸이 화면에 겹침 없이 보이고(스크린샷 3탭), 4단도 짝(한쪽 찍으면 다른 쪽 막힘).
15. 지속 피해 길 3단에 점수가 있으면 디버프 길 3단 칸이 잠기고 상세에 맞수 사유, 1·2단은 찍힘.
16. 4단 핵심 4개 이상 찍고 판 시작 → 낮은 배너 4개.
17. 회피 3단 '한숨 돌리기' → 회피 성공 시 회복 로그.
18. 각인 화상(`TryTalentBurn`) 로그가 더 이상 나오지 않는다.

## C-5. 수치가 지금 밸런스를 해치지 않는 이유
- 옛 화상·맹독·둔화·기절은 **같은 총 피해·같은 효과가 되도록 레벨로 환산**했다(인사이징 100% → 1레벨 100%, 맹독 8%/중첩 → 독 1레벨 8%, 둔화 30% → 3레벨, 기절 1초 → 3레벨). 직업 피해 배율(`DmgMul`)은 `FinalDouble`을 지나 그대로 곱해진다.
- 새로 생기는 부여는 메인 스킬 확률 20~40%·1레벨로 작게, 궁극기·쿨 긴 스킬만 2~4레벨.
- 특성에서 없어지는 옛 '점화'(공격 적중 4~12% 화상)만큼의 피해는 지속 피해 길 레벨 보너스로 대신한다(부여 → 강화).
- 손잡이: `StatusTable` BasePct·PerLvPct·Duration, `JobSkillTable.Status` 확률·레벨, `RunConfig.StatusLvCap`, `PlayerTalent.LvPerPoint`.

## C-6. 빠진 리소스 (임시로 진행)
| 무엇 | 임시 | 찾을 곳 |
|---|---|---|
| 상태이상 머리 위 아이콘 7종 | 화상 = `DebuffTable.Burn` 그림, 나머지 = 특성 칸 아이콘 | 원본 메이플 몬스터 상태 그림(`msw-search`), 미리보기 `output/preview/status_icons/` |
| 지속 피해 숫자 스킨 3종(주황·보라·빨강) | `TowerPlayer.HitSkinRUID` | 원본 메이플 데미지 스킨(`msw-search`) |
| 맞수 사슬 아이콘 | 잠금 그림 0.5배 | 원본 UI 사슬·잠금 그림 |
| 특성 96칸 아이콘·이름 | B-4 "아이콘" 열 재사용·임시 이름 | 나중(사용자 지시) |

## C-7. 판단 필요 점 (권장안으로 진행, 사용자 확인 권장)
1. 포인트 **N=2**(사용자 예시 3). 3이면 1년 19점·최대 33점(27%)으로 빌드가 늦게 생긴다. 바꾸려면 `LvPerPoint` 한 값.
2. **맞수 규칙**을 모든 탭에 적용(사용자는 상태이상 갈림만 말함). 너무 막힌다고 느끼면 `TalentRouteTable.Rival`을 비우면 꺼진다.
3. **광기 길 해체**: 전투 칸은 암살, 규칙 칸은 특수 탭 도박으로. 공격 탭 4길을 지속 피해·디버프·가속·암살로 정했다.
4. 히어로 **자상**(받는 피해 증가 중첩)은 이번에 새 출혈로 바꾸지 않고 그대로(고유 표식, 디버프로 셈). 이름이 '출혈'과 비슷해 헷갈리면 나중에 자상 → 출혈 레벨로 합치는 안을 따로 설계.
5. 특성 저장을 새 키로 바꾸면 **모든 플레이어 특성이 0점에서 다시 시작**(전부 환급과 같음). 계정 레벨이 낮은 테스트 계정은 지금(층 수 기준)보다 점수가 적다.
6. 새로 생기는 부여(메인 스킬 출혈·약화 등)로 전체 피해가 조금 늘어난다. 처음 값은 낮게 잡았고 사용자 플레이로 조정.
7. 출발 선물(`StartLevel`) 규칙 칸은 자리가 없어 뺐다(후속 후보).

## 구현 기록

### B절 특성 (2026-12-16, 개발자 에이전트) — 상태: 코드·표·화면 완료, **Maker 확인 대기**
Maker는 쓰지 않았다(다른 개발자가 펫 스킬 테스트 중). 확인은 mlua LSP 진단(오류 0)·UI 빌더 lint(오류 0)·배치 사각형 미리보기(`output/preview/talent_v3/engrave_layout.png`)까지. `TowerRunManager.mlua`는 건드리지 않았다.

**바꾼 파일**
| 파일 | 내용 |
|---|---|
| `Data/TalentTable.csv` | B-4 표 96행. Id `길_단_칸`(예 `Dot_1_1`), 열 구성은 그대로(`Id,Tab,Route,Tier,Col,Name,EffectKey,PerLv,MaxLv,IconRUID,Desc,Rule`). 아이콘은 "아이콘" 열 옛 Id의 그림(HEAD 표에서 복사). `.userdataset`은 열 정의가 없어 그대로 |
| `Data/TalentRouteTable.csv` | 12행 + 새 열 `Rival`(맨 끝). 보너스 열 이름 `Key5/Key10/Key15`는 그대로(실제 4·7·10점). 새 길 설명: 암살 "치명타·처형·정예 사냥", 회피 "회피·피해 무효·반격", 도박 "위험을 걸고 황금 진열" |
| `.builder-work/talent_v3/gen_tables.cjs` | 위 두 표 생성(멱등, `--write`). 칸을 바꾸려면 이 스크립트의 표를 고치고 다시 돌린다 |
| `Character/PlayerTalent.mlua` | `TalentKey = "OrbisTalentV2"`, 저장 `v=2`. 새 속성 `LvPerPoint = 2`·`RivalTier = 3`·`CoreTier = 4`·`StatusKeys`. `TierNeed "0,3,6,9"`, `BonusNeed "4,7,10"`. `TotalPoints()` = `PointsAt(PlayerEngrave.AccountLevel)`(`AccountLoaded` 전 0), 새 `PointsAt(lv)`. `LockReason`에 `err_rival`(옛 `err_core` 삭제), 새 `RivalDeep`·`RivalBlocked`. `DoTalentUp` 짝 검사 모든 단(4단 포함). `FixLocked`: 맞수 위반(나중 Order 길 3단 이상 환급, `[VRF] talent refund rival <Id>`) → 짝 위반(2번 칸, `refund pair`) → 해금 위반 순. `TalentMsgText`에 `err_rival` "맞수 길이 3단 이상에 찍혀 있어요". `TalentRunData()`에 `status` 표 추가 + `[VRF] talent status ...` 로그. 테스트 `DebugPoints()` |
| `Engrave/EngraveUILogic.mlua` | 새 속성 `RouteCount 4`·`TierCount 4`·`RivalTier 3`·`RivalOnColor/OffColor`, `TierReqs "0,3,6,9"`, `BonusNeed "4,7,10"`. 루프 4길×4단, 5단 예외 제거, 짝 모든 단, `TierOpen`에 맞수 검사(`RivalDeep`·`RivalBlocked`), 잠금 덮개 "맞수", 상세 해금 조건 줄에 맞수 사유, "(핵심)" = 4단, 사슬 색·툴팁 `ShowRivalTip`, 점수 툴팁 `ShowPointsTip`, 길 이름 툴팁에 4단 두 칸 + 맞수. 화면 글자 "루트/포인트/각인" → "길/점수/특성" |
| `Account/LevelUpUILogic.mlua` | 새 속성 `talentIcon`·`talentText`(빌더 바인딩)·`RewardX2 "-190,60"`·`RewardX3 "-280,-40,200"`, 새 `LayoutTalent(old, new)`·`SetX`: 계정 레벨업으로 특성 점수가 늘면(`floor(new/LvPerPoint) − floor(old/LvPerPoint)`) 보상 줄 3칸(메소·다이아·특성 "+N"), 아니면 2칸. 로그 `[VRF] levelup talent gain=` |
| `ui/EngraveUI.ui` (빌드 `.builder-work/talent_v3/build.cjs --write`, 멱등) | Route3 전체를 새 이름 `Route4`로 복사(109개, 그리기 순서 Route3과 같게). 길 4열: 너비 268·간격 286, 가운데 x −775.32·−489.32·−203.32·82.68 (설계 B-6의 272·290.16은 Body 안쪽 안전 여백 16px을 못 지켜 줄였다 — 좌우 여백 17.3px). 길 배경 위 245·아래 −469.2(Body 아래 29px). 칸 짝 ±70, 단 y 79.9·−70.1·−220.1·−370.1, 세로 Link1~3 길이 156, `Link4`·`Node_5_1` 끔(삭제 안 함). 이름·투자 폭 256, `NameHit` 256×44, 보너스 칩 80×30 ±86. 새 `Left/Rival1`·`Rival2`(투명 버튼 30×44 + `Icon` 잠금 그림 24×27 임시), `Right/PointsBox/Hit`(투명 버튼). 스크립트가 안전 여백·길 겹침을 검사(bad=0) |
| `ui/LevelUpUI.ui` (빌드 `.builder-work/talent_v3/levelup.cjs --write`) | `Root/Band/Rewards/TalentIcon`(다이아 아이콘 복사, 임시 그림 `ccc5ef2e…` = 폭풍 해방)·`TalentText`("+1", 폭 110), 처음 꺼짐 |
| 문서 | `Docs/Engrave/Engrave-Redesign-Spec.md` 3차 기준으로 다시 씀, `Docs/README.md`·`Docs/Agents/Team-Handbook.md`·`Archive/As-built.md` 갱신 |

**키 매핑·호환**
- 판 진행 연결은 그대로: `TowerRunManager`가 판 시작에 `TalentRunData()`의 `values`·`cores`·`coreIds`를 읽고 `Bonus(키)`로 합산. 표 키 102종 중 코드에 없는 것은 아래 새 키 18개뿐이고, 나머지(가속·암살·강인·회피·회복·협공·재물·도박·운명·탐험 칸과 길 보너스)는 기존 키 이름 그대로라 바로 동작한다.
- 이름이 바뀐 칸도 키는 그대로(예 쿨타임 감각 → '질풍 가속' `CritCd` 0.15×1, 가시 → '응징의 갑옷' `Thorns` 30×1, 수호막 → '축복의 방벽' `HitShield`, 개업 할인 → '개업 대박' `OpenSale` 6×1, 보물 포탈 45×1).
- 없어진 키 `StatusChance`·`BurnPct`·`StatusTime`·`BurnBurst`·`BurnVuln`·`StatusDmg`(특성 쪽)은 0이 되어 `TryTalentBurn`은 확률 0으로 바로 돌아온다(삭제는 TowerRunManager 담당). 스킬 별 개조의 `BurnBurst`·`BurnVuln`은 영향 없음.
- 저장: 새 키라 옛 V1 값은 읽지 않는다 → 모두 0점부터(C-7 5번).

**상태이상 개발자에게 넘기는 인터페이스 (특성 → 판)**
- 읽는 곳: `TowerRunManager:Bonus("<키>")`(판 시작 고정값 `_T.talent` 포함 — 축복·유물·층 장비·펫이 같은 키를 쓰면 자동 합산). 특성만의 값은 `TowerRunManager:TalentValue("<키>")`.
- 판 시작 로그 `[VRF] talent status BurnLv=1,DotLv=1,...`, 같은 값 복사본 `PlayerTalent:TalentRunData().status`(키 목록 `PlayerTalent.StatusKeys`).

| 키 | 출처(칸·보너스) | 단위 | 엔진에서 할 일 (설계 A-2) |
|---|---|---|---|
| `BurnLv` `PoisonLv` `BleedLv` | 지속 피해 1-1·1-2·2-1 | 레벨 +1/점 | `FinalLv` 종류 보너스 |
| `DotLv` | 지속 피해 길 7점 보너스 | 레벨 +1 | 지속 피해 갈래 보너스 |
| `PoisonMax` | 지속 피해 2-2 | 중첩 +2/점 | 독 상한 추가 |
| `DotDmg` | 지속 피해 3-1, 길 4·10점 보너스 | % | (기존 키) 지속 피해 배율 |
| `DotTimePct` | 지속 피해 3-2 | % +15/점 | 지속 피해 시간 × (1+v/100) |
| `BurnNova` | 지속 피해 4-1 (핵심) | 명 3 | 화상 끝 → 가까운 적 v명에게 같은 레벨, 번진 것은 다시 안 번짐 |
| `PoisonSpread` | 지속 피해 4-2 (핵심) | 1 | 독 걸린 적 죽음 → 남은 중첩 가장 가까운 적에게 |
| `SlowLv` `WeakLv` `VulnLv` `StunLv` | 디버프 1-1·1-2·2-1·2-2 | 레벨 +1/점 | 종류 보너스 |
| `HexLv` | 디버프 길 7점 보너스 | 레벨 +1 | 디버프 갈래 보너스 |
| `HexDmg` | 디버프 3-1(4/점), 길 10점 보너스 8 | % | `HasHex` 적에게 주는 피해 (`DmgBonusPct`) |
| `HexTimePct` | 디버프 3-2(15/점), 길 4점 보너스 10 | % | 디버프 시간(기절 제외) |
| `HexMulti` | 디버프 4-1 (핵심) | % 25 | `HexCount ≥ 2` 적에게 주는 피해 |
| `HexBoss` | 디버프 4-2 (핵심) | 1 | 보스·정예 절반 규칙 없앰 + 보스·정예에게 걸 때 레벨 +1 |

**TowerRunManager에 넘길 일 (특성 쪽에서 못 끝낸 것)**
1. `TalentCoreBannerSend`의 핵심 배너 상한 3 → 4(B-5 6번, 완료 조건 16). 지금은 앞 3개만 뜬다.
2. 회피 3-2 '한숨 돌리기' `EvadeHeal`: 회피 성공 분기(`EvadeCounter` 옆)에서 최대 체력 v% 회복 + `[VRF]` 로그(완료 조건 17).
3. `TryTalentBurn`(3784)과 호출(7463), `TalentBurnPct`·`TalentBurnTime`·`TalentBurnFxRUID` 속성 삭제(지금은 확률 키가 0이라 동작 안 함, 완료 조건 18은 이미 충족).
4. 상태이상 키 15개 + `DotLv`·`HexLv` 처리(위 표) — 상태이상 엔진(`_StatusLogic`)과 함께.
5. (참고) `TalentCoreBannerSend`는 `TalentTable`에서 이름·아이콘을 다시 읽으므로 표 변경에 맞춰 그대로 동작한다.

**Maker에서 확인할 항목 (확인 대기)**
- 순서: stop → 4초 → refresh → 10초 → 빌드 로그 오류 0 → play → 15초.
1. 부팅 로그 `[VRF] EngraveUILogic(talent) begin nodes=96 routes=12`, `[VRF] engrave notify nodes=32`, `[VRF] talent loaded data= total=<계정Lv/2>`.
2. 완료 조건 12: 서버 `PlayerTalent:DebugPoints()` → `lv10=5 lv11=5 lv12=6`. 실제 총점 = 계정 레벨/2(`TalentTotal`).
3. 완료 조건 13: 칸 하나 찍고 재접속 → 유지, `DebugTalentRaw()`가 `v=2;n=...`. (V1 원문은 저장소에 그대로)
4. 완료 조건 14: 성장 → 특성 탭, 공격·방어·특수 각 탭에서 길 4열 × 4단 × 2칸이 겹침 없이 보이는지 스크린샷 3장, 4단도 한쪽 찍으면 다른 쪽 비활성. **Route4 칸이 클릭·툴팁·알림 점이 되는지**(복사한 엔티티라 Maker 반영 확인 필요).
5. 완료 조건 15: `DebugTalentSet("Dot_1_1:3,Dot_2_1:3,Dot_3_1:1")` 후 디버프 길 3단 칸이 잠김(덮개 "맞수", 상세 사유), 사슬 `Left/Rival1/Icon` 빨강, 디버프 1·2단은 찍힘. 맞수 위반 저장(`DebugTalentSet("Dot_1_1:3,Dot_2_1:3,Dot_3_1:1,Hex_1_1:3,Hex_2_1:3,Hex_3_1:1")`) 후 재접속하면 `[VRF] talent refund rival Hex_3_1`.
6. 점수 칸·사슬·길 이름 툴팁 문구, 시스템 버튼 영역 겹침 없음.
7. 계정 레벨업(짝수 레벨) 띠에 특성 아이콘 "+1" 3칸 배치, 홀수 레벨은 2칸(`[VRF] levelup talent gain=`).
8. 판 시작 로그 `[VRF] talent run data ...`·`[VRF] talent status ...`, 판이 정상 진행(기존 규칙 칸: 덤·축복의 손 등).

**알려진 한계**
- `Route4` 복사본은 빌더 `empty()`로 만든 뒤 Route3과 같은 컴포넌트를 넣었기 때문에 엔티티 메타(`origin.entry_id`·`modelId`)가 `UIEmpty`다(Route3은 `UIButton`·`UITextGUIRenderer` 등). 컴포넌트·값·그리기 순서는 같다. Maker에서 Route4 칸이 Route3처럼 보이고 눌리는지 확인하고, 문제가 있으면 종류별 생성 함수로 다시 만든다(새 이름 사용).
- 칸 이름·아이콘·사슬 그림은 임시. 레벨업 띠 특성 아이콘(56px)은 옆 메소·다이아 아이콘 크기에 맞췄다.
- 작업 초반 `Write` 도구를 한 번 써서(표 생성 스크립트) 편집 후 훅(`maker_refresh_workspace`)이 한 번 불렸을 수 있다. 그 뒤로는 셸 편집 + 수동 LSP 진단만 썼다.

### A절 상태이상 1·2단계 (2026-12-16, 개발자 에이전트) — 상태: 코드·표·전투 연결 완료, Maker 빌드 오류 0, 디버그 확인 통과

**새 파일**
- `RootDesk/MyDesk/Tower/StatusLogic.mlua` (`@Logic`, 서버 전용). 상태는 몬스터 `TowerMonster._T.st`에 둔다(`dot`·`poison{stacks}`·`hex`·아이콘 이펙트 번호). 살아 있는 대상 목록은 `_StatusLogic._T.live`.
  - 시작·표: `OnBeginPlay`, `OnUpdate`(자동 틱은 꺼짐, `TowerRunManager:TickSkills`가 `Tick` 호출), `LoadTable`, `ParseStatus`, `Def`, `SkillStatus`, `SkillHas`, `SkinOf`, `IconOf`
  - 부여: `Apply(actor, id, baseLv, target, opt)` (opt: `mul sec capAdd lvAdd burst vuln heal noSpread fixedLv skill`), `ApplySkill(actor, skillId, target, lvAdd, mul, castKey)`, `StunOn`
  - 레벨: `FinalLv` = min(10, 스킬 레벨 + 종류 보너스(`BurnLv` 등) + 갈래 보너스(`DotLv`/`HexLv`) + lvAdd, `HexBoss`면 보스·정예 디버프 +1)
  - 틱·이벤트: `Tick`, `TickOne`, `Deal`(피해는 `SetHitSrc` + `SwapDmgCtx{dot,statusId}` + `ApplySplashDamage`), `OnMonsterAttack`(출혈 추가 틱), `OnMonsterDeath`(역병 전이), `BurnNova`(업화 번짐), `Nearest`, `Detonate`(독 터뜨리기)
  - 판정(TowerRunManager가 부름): `HasDot`, `HexCount`, `HasHex`, `HasStatus`, `DmgBonusPct`(`HexDmg`·`HexMulti`), `TakenPct`(취약), `DamageTakenMul`, `LevelOf`, `PoisonStacks`
  - 옛 수치 환산: `LegacyBurnLv`, `LegacyWeakLv`, `LegacyStunLv`, `LegacySlowLv`
  - 표시: `RefreshIcons`(머리 위 아이콘 최대 4개 + 원본 ItemNo 숫자), `Clear`, `ClearAll`, `Log`
  - 디버그: `DebugStatusApply(id, lv)`, `DebugApply`, `DebugStatusSkill(skillId)`, `DebugStatusDump`, `DebugStatusLv(id, baseLv)`
- `Data/StatusTable.csv` + `.userdataset` (7종: DotBurn·DotPoison·DotBleed·DebSlow·DebWeak·DebVuln·DebStun)
- `Data/JobSkillTable.csv`에 `Status` 열(20개 스킬). V03 설명에 따옴표가 빠져 열이 밀려 있던 것을 고쳐 V03 `Mana`가 0→14로 바로잡힘.
- `Data/RunConfig.csv`: `StatusLvCap 10`, `StatusBleedMoveMul 2`, `StatusIconY 0.04`(2026-12-16 3차: 아이콘 줄 위 끝 = 피해 숫자 시작 높이 `StatusLogic.NumStartY` 0.8에서 이만큼 아래, 숫자가 아이콘을 덮지 않게. 통합 테스트 문서 9절), `StatusIconW 0.34`(2026-12-16 통합 테스트 A3: 0.22→0.34, 숫자도 같은 비율로 커짐 `NumBaseW 0.22`), `StatusIconBossMul 1.4`(보스·보스급은 아이콘 1.4배), `StatusIconMax 4`
- `Tower/TowerPlayer.mlua`: `ShowDotDamageAt(target, amount, skinRuid, yOff)` (지속 피해 숫자, 직접 타격보다 작게 0.75배)

**바꾼 기존 파일(2단계, 펫 `PetSkill*` 부분은 손대지 않음)**
- `TowerRunManager.mlua`: `TryTalentBurn`·`TalentBurn*` 속성·`TickBurn`·`TickQueuedBurns` 삭제, `TickSkills`→`_StatusLogic:Tick`, `ApplyBurn`은 `DotBurn` 부여로 감쌈, `DoMonsterAttack` 앞에 `OnMonsterAttack`, 회피 시 `EvadeHeal` 회복, `RelicDamageBonus`의 상태 판정을 `HasStatus` + `DmgBonusPct` + `TakenPct`로, 처치 시 `OnMonsterDeath`, `StartRun`에 `ClearAll`, 핵심 특성 배너 상한 3→4, 새 `ShowSplashNumber`(상태 피해면 작은 숫자).
- `JobCombat.mlua`: 맹독 `AddVenom`→`DotPoison`(N11 상한+5·레벨+2, N07 +2), `TickVenom` 삭제, slow·stun·burn·atkDown을 상태로 환산, 시즌2 화상·스프레드→`DotBurn 5`, 도약 둔화→`DebSlow`, 쇼다운·환영→`DebWeak`, 베놈 버스트→`Detonate`, 새 `ApplySkillStatus`.
- `HeroCombat.mlua`: 인사이징 화상 디버프·`DotValue` 분기 삭제, 첫 타 대상에 `ApplySkillStatus`(H06 돌파4 +2레벨), H22 돌파6은 H06 상태 부여.
- `BishopCombat.mlua`: 구슬·`DealTo` 맞은 대상마다 `ApplySkillStatus`.
- `BattleHUDLogic.mlua`: 변경 없음(배너 개수 제한은 TowerRunManager에만 있었음).
- `DebuffTable.csv`의 `Burn`·`IncisingBurn` 행은 남김(호출은 모두 StatusLogic으로 돌림).

**머리 위 아이콘 조정(스크린샷으로 확인)**
- 스킬 아이콘 그림은 기준점이 왼쪽 아래라 가운데 정렬이 어긋났음 → 반 폭만큼 당겨 가운데 정렬.
- 크기: 배율 1일 때 실측 폭 0.3 → 아이콘 0.22(약 30px), 간격 0.03, HP바 위 0.3.
- 숫자: 히어로 자상 얼룩 그림 대신 원본 `UI/Basic.img/ItemNo` 0~9(흰 숫자), 두 자리 지원, 배율 0.62, 아이콘 오른쪽 아래 모서리.
- 스크린샷: `output/verification/status_1216/01_icons_before_fix.png`(고치기 전), `02_icons_fixed.png`·`02_icons_fixed_zoom.png`(화상3·독3·출혈2·둔화10 한 줄), `03_number_final_zoom.png`(최종 숫자 크기).

**확인 결과(Maker, 디버그 판 `DebugStartFloor(1)`·`DebugGod(true)`·`AtkPct −5000`, 저장 없음)**

| 항목 | 결과 | 근거 |
|---|---|---|
| 빌드 오류 0 | 통과 | 01:10:51·마지막 refresh `LEA&` 0건 |
| StatusLogic 시작 | 통과 | `[VRF] StatusLogic begin defs=7 skills=20 cap=10` |
| 화상 1초 틱 4초 | 통과 | `status apply DotBurn lv=3 ... sec=4.0` + 틱 로그 |
| 독 중첩·상한 5 | 통과 | `stacks=1→2→3 cap=5`, 틱 `dmg=3 stacks=3` |
| 출혈 공격 시 추가 틱 | 통과 | `tick DotBleed ... attack` |
| 디버프 값(둔화 25·약화 12.5·취약 10, 2레벨) | 통과 | apply 로그 |
| 레벨 합산·상한 10 | 통과 | DotLv 2+BurnLv 1: 화상 3→6, 9→10(상한), 독 1→3, HexLv 1: 약화 2→3 |
| 보스·정예 절반 | 통과 | 정예: 둔화 2레벨 25→12.5, 기절 1.4→0.7초 `boss=true` |
| HexBoss(거인 족쇄) | 통과 | 정예 약화 2레벨 → lv3, 값 15 그대로(절반 없음) |
| 스킬 표 부여 | 통과 | `DebugStatusSkill` H06→DotBurn lv4, B10→DebSlow lv3, V15→DebStun lv5. 전투 중 비숍 구슬 `BishopCombat.ApplySkillStatus`→`DebWeak lv=3` |
| 만료 뒤 아이콘 정리 | 통과 | `status icons ... DotPoison:3` 남김 |
| EvadeHeal | 통과 | `Evade 100`·`EvadeHeal 5` → `[VRF] talent evade heal pct=5` |
| 머리 위 아이콘·숫자 모양 | 통과(조정 후) | 02·03 스크린샷 |
| 핵심 배너 4개 | 코드만 확인 | 상한 숫자 변경, 실행 미확인 |
| 지속 피해 숫자 색 구분 | 미완 | 스킨 리소스 없음(아래) |

**남은 문제**
- 지속 피해 숫자 색: 화상(주황)·독(초록)·출혈(빨강) 데미지 스킨을 리소스 검색에서 찾지 못해 세 종류 모두 임시 기본 스킨이다. 크기(0.75배)로만 구분된다. `StatusTable.Skin` 칸에 RUID만 넣으면 바뀐다.
- 몬스터가 좌우 반전(Scale.x 음수)이면 붙인 아이콘 줄 순서도 반전될 수 있다(현재 1층 몬스터는 문제 없음).
- 일반 타격 숫자가 아이콘 줄 위로 지나가며 잠깐 겹친다(기존 숫자 위치 그대로).
- 업화 번짐·역병 전이·나이트로드 블리딩 톡신·보우마스터 윈드 오브 프레이 실제 전투 확인, 보스 판 공격 간격 실측은 하지 않았다(코드·디버그 함수로만 확인).
- 디버그 보너스(`DebugSetBonus`)·정예 표시는 판 안 값이라 저장되지 않았고, 확인 뒤 비웠다. 계정 데이터 변경 없음.

## 테스트 결과
2026-12-16 테스트 담당 통합 테스트 결과는 [20261216-Integrated-Test.md](20261216-Integrated-Test.md)에 있다. 요약: 특성 B절 항목 8개 통과(핵심 배너는 판 재시작마다 다시 쌓이는 문제 F2). 상태이상은 5직업 실전 부여·업화 번짐·역병 전이·보스 판 통과, 블리딩 톡신·윈드 오브 프레이 실전 부여는 미확인. 히어로는 첫 타에 몬스터가 죽으면 상태이상이 안 걸려 판에 따라 0건(메모 A1).

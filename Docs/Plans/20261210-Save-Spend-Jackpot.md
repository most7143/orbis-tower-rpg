> 최신 기준: 2026-12-10 · 상태: **구현 기록(이력)** — 현재 기준은 [../Run-Shop-Redesign.md](../Run-Shop-Redesign.md) 2-1절 "판 안 경제"(본문 수치는 계획 당시 값일 수 있음) · 진행: 1단계 구현·테스트 완료 · 작성: 기획자 에이전트 · 구현: 개발자 에이전트
> 최종값과 다른 점: 오토 황금 진열은 구매를 1.5초 미룸(`GoldAutoBuyDelay`), 행운 막대 위치는 Simplicity-Review F4 값, 판 안 알림은 머리 위 글자·배너.

# 모을까, 쓸까, 대박: 황금 진열(행운 리롤) + 이자 보이기

사용자 요청(2026-12-10 요지): "이번 스테이지에서 돈을 모을지 쓸지 고민할 수 있어야 하고, 운이 좋으면 대박이 날 수 있어야 함."

## 0. 현재 사실 (코드·표로 재확인, 2026-12-10)

| 항목 | 현재 값 | 위치 |
|---|---|---|
| 스테이지 클리어 메소 | 일반 5·정예 8·보스 10 (+축복 `StageMeso`, 붉은 길이면 기본만 2배) | `TowerRunManager.ShopStageClear` (약 10891줄), 속성 `ShopStageMesoNormal/Elite/Boss` |
| 이자 | 보유 10당 1, 최대 10 (+`RuleVal("InterestMax")`: 축복 '행운의 이자' +5, 층의 기운 '탐욕' +5) | 같은 함수 10894~10895줄, `ShopInterestPer/Max` |
| 처치 메소 | 상점 판에서는 0 | `Run-Shop-Redesign.md` 2절 |
| 리롤 / 레벨업 | 2메소 / 4메소(경험치 +4) | `ShopRerollCost`·`ShopLevelUpCost`, `ShopReroll()`·`ShopLevelUp()` |
| 카드 가격 | 카드 등급 = 가격(1~5) | `ShopSkillCard` 등 카드 문자열 4번째 칸 |
| 카드 등급 색 | 1~5 + **6번 '럭키' 색이 이미 정의돼 있지만 쓰이지 않음** | `RunShopUILogic.FrameColors/GradColors/BandColors` 6번째 값, 662줄 주석 "럭키(6번)는 아직 없으므로 숨긴다" |
| 상점 UI의 이자 표시 | **없음**. 보유 메소 숫자만(`mesoText`, `UiCountTo`) | `RunShopUILogic` 595~601줄 |
| 판 끝 남은 메소 | 판 밖으로 넘어가지 않음(금색 메소는 별도 계정 재화) | `GiveGoldMeso`·`RunMeso` |
| 관련 장치 | 축복 '흥정꾼'(리롤 −1)·'행운의 이자', 돌발 미션 '절약'(그 스테이지 카드 구매 안 하기, **리롤은 실패 아님**)·'연속 처치'(다음 리롤 무료), 물음표 '도박꾼'(절반 걸고 50% 두 배)·'수상한 상자', 오토 `ShopAutoBuy`(메소 ≥ 리롤비+10이면 최대 2번 리롤) | `BlessTable.csv`·`SurpriseMissionTable.csv`·`OpenMystery` |

### 왜 지금 이자는 고민을 못 만드나
1. **안 보인다.** 다음 클리어 때 이자가 얼마인지, 몇 메소만 더 있으면 한 칸 오르는지 화면에 없다. TFT는 금화 문턱(10·20·30·40·50)을 보고 판단하는 것이 핵심인데, 우리는 플레이어가 계산해야 한다.
2. **쓰는 쪽에 '한 방'이 없다.** 리롤은 매번 같은 확률(상점 레벨 확률표)이라 조금씩 나눠 쓰나 모았다 몰아 쓰나 결과가 같다. 그래서 "모았다가 터뜨린다"는 계획이 생기지 않고, 그냥 그때그때 산다.
3. **운의 대박이 없다.** 상점 진열은 늘 평범하다. 판 안에 "와!" 하고 소리 지를 진열·결과가 없다(럭키 색이 준비돼 있는데 비어 있음).
4. **판 끝의 메소는 쓸모없다.** 마지막 몇 스테이지에서는 모을 이유가 사라진다(2단계 이후 과제로 둠).

결론: 이자(모으기 쪽 보상)는 이미 있으니, **쓰는 쪽에 "모아서 한 번에 쓰면 대박 확률이 커지는" 장치**를 붙이고, **이자를 눈에 보이게** 하면 "이번 스테이지는 모을까, 터뜨릴까"가 생긴다.

---

## 1. 목표와 설계 렌즈 4줄 답

목표: 스테이지가 끝날 때마다 "이자를 지킬까 / 지금 리롤로 몰아 쓸까"를 고민하게 하고, 몰아 쓸 때 가끔 **황금 진열**이 터져 큰 이득과 연출을 준다.

| 렌즈 | 답 |
|---|---|
| 도파민 | 한 판에 평균 1~3번 **황금 진열**(5장 모두 금테·한 등급 위·각 1메소)이 열린다. 카드가 한 장씩 금빛으로 들어오며 스타포스 소리가 5단으로 오르고 마지막에 원본 '대성공' 소리. |
| 전략적 선택 | 리롤 행운은 **한 스테이지 안에서 연달아 돌릴수록** 커지고 스테이지가 끝나면 0으로 돌아간다. 조금씩 쓰면 손해, 몰아 쓰면 이자를 잃는다. 메소가 얼마 남아야 황금 카드를 다 살 수 있는지도 계산해야 한다. 파티 상태·진열·이자 단계에 따라 답이 바뀐다. |
| 꾸준한 성장 | 판 밖 성장과 직접 잇지 않는다(1단계). 다만 기존 판 밖 성장(각인 '행운아'·탐험 루트 등)에 나중에 '행운 확률 +' 효과를 붙일 자리를 데이터 키로 남긴다(7절). |
| 깊지만 단순 | 규칙 한 줄: **"모으면 이자, 한 스테이지에 몰아 돌리면 황금 진열."** 새 화면·새 재화 없음. 하단 상점에 작은 표시 2개(이자 칸, 리롤 행운 막대)와 카드 금테만 추가. 숫자 설명은 툴팁. |

---

## 2. 사례 조사

| # | 게임 | 규칙 한 줄 | 재미 포인트 | 우리 게임 적용 아이디어 | 출처 |
|---|---|---|---|---|---|
| 1 | TFT 경제 | 보유 10골드당 이자 1, 50골드에서 최대 5. 연승·연패 골드 | 10·20·30·40·50 문턱을 보며 "이걸 사면 이자 하나 잃는다"는 기회비용 판단. 모았다가 한 번에 '롤다운' | 이자 문턱을 **칸(점)으로 보이게**. 몰아 돌리는 롤다운의 보상을 따로 준다 | [TFT 경제 정리(metabot)](https://metabot.gg/en/TFT/guides/tft-economy-gold-interest-streaks-explained), [Mobalytics 경제 3전략](https://mobalytics.gg/tft/guides/how-to-manage-your-economy-in-teamfight-tactics-three-strategies), [LoL 위키 TFT:Gold](https://wiki.leagueoflegends.com/en-us/TFT:Gold) |
| 2 | TFT 증강 '골든 티켓' | 리롤할 때마다 일정 확률(세트별 30~50%)로 무료 리롤 | 리롤 한 번 한 번이 복권. 돌릴수록 기대가 생김 | 리롤에 **확률 보너스**를 붙인다(무료 대신 황금 진열) | [Mobalytics 증강 목록](https://mobalytics.gg/tft/augments?tier=3), [SeeMeta 티켓](https://seemeta.com/en/tft/items/SilverTicket) |
| 3 | TFT 세트13 '화공 남작' | 전투마다 '반짝임'이 쌓이고 100마다 암시장 보상 제안, 거절하면 체력 | 모아 두었다가 한 번에 바꾸는 '현금화' 순간, 거절도 선택지 | 쌓이는 게이지 → 한 번에 터지는 구조를 리롤 행운에 적용 | [Mobalytics 화공 남작](https://mobalytics.gg/blog/tft/set-13-how-to-play-chem-baron/), [Tacter 암시장](https://tacter.com/tft/guides/tft-set-13-chem-baron-black-market-b62d8850) |
| 4 | 하스스톤 전장 | 골드는 이월 안 됨. 대신 선술집 승급 비용이 매 턴 1씩 싸짐 | "지금 비싸게 올릴까, 기다렸다 싸게 올릴까" — 기다림 자체가 저축 | 상점 레벨업 할인 누적은 2단계 후보(레벨업 쪽에도 기다림 가치) | [하스스톤 위키 선술집 등급](https://hearthstone.wiki.gg/wiki/Tier-related), [Icy Veins 전장 규칙](https://www.icy-veins.com/hearthstone/hearthstone-battlegrounds-mechanics-guide) |
| 5 | Super Auto Pets | 매 턴 10골드, 이월 없음(일부 동물만 예외: 굴은 쓴 골드를 다음 턴 돌려줌, 강아지·티렉스는 골드를 남기면 강화) | 모으기를 없애고, 예외 카드만 저축을 만들어 특별하게 느껴짐 | 저축 보상은 '규칙 전체'보다 **특정 카드/조건**으로도 만들 수 있음 → 2단계 '탐욕' 카드 | [SAP 위키 골드](https://superautopets.wiki.gg/wiki/Gold2), [SAP 기본](https://superautopets.wiki.gg/wiki/The_Basics) |
| 6 | Balatro 이자·조커 | $5당 이자 $1, 최대 $5(쿠폰으로 $10·$20). '투 더 문'은 이자 추가, '불'은 보유 $1당 칩 +2 | **돈을 들고 있는 것 자체가 힘**이 되어 모으기와 강해지기가 겹침 | 2단계: 보유 메소에 비례해 강해지는 '탐욕' 능력치 카드 | [Balatro 경제 입문(games.gg)](https://games.gg/balatro/guides/balatro-economy-guide/), [투 더 문(팬 위키)](https://balatrogame.fandom.com/wiki/To_the_Moon), [상점 경제 정리](https://saschb2b.github.io/game-mechanics/games/balatro/shop-economy) |
| 7 | Balatro '럭키 카드' | 쓸 때마다 1/5 확률 배수 +20, 1/15 확률 $20 | 작은 확률의 큰 보상이 자주 '굴려져서' 한 판에 몇 번은 터짐. 기대값이 보이는 운 | 황금 진열 확률을 **1회 2%부터 계단식**으로 — 터질 듯 말 듯한 긴장 | [Balatro 카드 퀴즈(확률 기재)](https://www.funtrivia.com/quiz/videogames/balatro-whats-in-the-cards-426094.html), [Balatro 돈 빌드](https://games.gg/balatro/guides/balatro-money-build/) |
| 8 | Luck be a Landlord | 슬롯을 돌려 동전을 벌고, 주기마다 오르는 월세를 내야 함 | 마감이 있는 저축 목표 + 심볼 조합의 우연한 대박 | 2단계: 물음표 '집세 징수인'(N스테이지 뒤 X메소 보유 시 큰 보상) 같은 저축 목표형 사건 | [위키피디아](https://en.wikipedia.com/wiki/Luck_Be_a_Landlord), [심볼·아이템 가이드](https://gamepretty.com/luck-be-a-landlord-symbol-item-guide/) |
| 9 | Slay the Spire '마우 뱅크' | 층을 오를 때마다 12골드, 상점에서 골드를 쓰는 순간 효과 끝 | "언제 깰까"가 순수한 저축 고민 | 2단계: '돼지 저금통' 카드(안 쓰는 동안 매 스테이지 불어남, 사는 순간 깨짐) | [StS 위키 유물](https://slaythespire.wiki.gg/wiki/Relic), [StS2 마우 뱅크](https://metabot.gg/en/slay-the-spire-2/relic/maw_bank) |
| 10 | Slay the Spire '마상 시합' | 50골드를 걸고 70% 100골드 / 30% 250골드 중 고름 | 안전한 내기와 대박 내기를 직접 고르는 맛, 기대값이 계산됨(70 vs 75) | 물음표 '도박꾼'을 두 갈래 내기로 바꾸는 2단계 후보 | [StS 위키 이벤트 목록](https://slaythespire.wiki.gg/wiki/Events_List), [StS 위키 골드](https://slaythespire.wiki.gg/wiki/Gold) |
| 11 | Backpack Battles | 돼지 저금통·부의 상자 같은 '투자 아이템'은 지금 힘은 없고 나중에 돈·보석을 줌 | 투자 vs 즉시 전력의 고민이 아이템 한 칸으로 표현됨 | 2단계 '돼지 저금통' 카드와 같은 축 | [리롤·저축 가이드](https://casualgameguides.com/walkthroughs/backpack-battles/reroll-economy-backpack-space), [부의 상자 위키](https://backpackbattles.wiki.gg/wiki/Box_of_Riches_(demo)) |
| 12 | Peglin | 상점 새로고침에 코인(25~50), 전투 시작 코인을 늘리는 유물 | 새로고침 비용이 커서 '돌릴까 말까'가 분명 | 리롤 비용과 보상 기대값을 맞추는 참고 | [Peglin 상점 위키](https://peglin.wiki.gg/wiki/Shop), [Peglin 상점 가격](https://www.ludo.guide/guide/peglin/side-quests-activities/haglins-shop/shop-inventory-pricing) |
| 13 | Dicey Dungeons 로봇 | 주사위를 더해 CPU 한계에 정확히 맞추면 '잭팟'(능력 추가), 넘치면 과열로 기술 봉인 | 한 번 더 굴릴까의 '밀어붙이기' 긴장 | 연달아 돌릴수록 확률이 오르는 계단식 행운 = 밀어붙이기 감각(우리는 손해 대신 이자 상실) | [TV Tropes 캐릭터](https://www.tvtropes.org/pmwiki/pmwiki.php/Characters/DiceyDungeons), [Steam](https://store.steampowered.com/app/861540/Dicey_Dungeons/) |
| 14 | 메이플 스타포스 이벤트 | 썬데이 메이플·샤이닝 스타포스: 5·10·15성 강화 100% 성공, 비용 30% 할인 | "이날 몰아서 강화"라는 **기회의 창**이 모으기 동기를 만듦. 별이 하나씩 차는 소리 | 황금 진열 = 판 안의 '기회의 창'. 연출에 원본 스타포스 소리(별 1~5단) 사용 | [메이플 공지 758](https://maplestory.nexon.com/News/Event/758), [메이플 공지 683](https://maplestory.nexon.com/News/Event/683) |
| 15 | 모바일·슬롯 보상 연구 | 가변 비율 보상, '아깝게 놓침'이 계속하게 만든다는 연구(효과는 논쟁 중) | 확률이 오르는 게 보이면 "한 번만 더"가 생김 | 행운 막대가 차오르는 것을 보여 줌. 단 확률을 숨기지 않고 툴팁에 정확히 공개 | [니어미스 효과 리뷰(PubMed)](https://pubmed.ncbi.nlm.nih.gov/31522339/), [PMC 논문](https://pmc.ncbi.nlm.nih.gov/articles/PMC5663799/) |

조사에서 뽑은 원리:
- 저축 고민은 **문턱이 보일 때** 생긴다(TFT).
- 쓰기 쪽에 **몰아 쓰기 보상**이 있어야 "모았다 터뜨리기"가 계획이 된다(TFT 롤다운·Dicey 밀어붙이기).
- 대박은 **작은 확률을 자주 굴리고, 기대값은 손해가 아니어야** 한다(Balatro 럭키 카드·골든 티켓).
- 기회의 창(메이플 이벤트)은 모으기 동기를 키운다.

---

## 3. 후보 비교와 권장안

| 후보 | 규칙 한 줄 | 고민 | 대박 | 새 UI | 1단계 크기 | 판정 |
|---|---|---|---|---|---|---|
| A. 이자 보이기만 | 보유 메소 옆에 다음 이자 +n과 10칸 점 | 약간↑ | 없음 | 아주 작음 | 1시간 | 단독으로는 부족, **모든 안의 바탕** |
| B. **황금 진열(행운 리롤)** | 한 스테이지 안에서 리롤할수록 황금 진열 확률↑, 스테이지 끝나면 0 | 높음(이자 vs 몰아 돌리기, 남길 메소 계산) | 높음(5장 금테) | 작음(리롤 막대·금테. 럭키 색 이미 있음) | 4~5시간(A 포함) | **권장** |
| C. 돼지 저금통 카드 | 상점에 가끔 저금통 카드, 사면 매 스테이지 불어나고 카드 구매 시 깨짐(Maw Bank) | 중간(산 사람만) | 중간(깰 때 배수 운) | 카드 종류 1개 + 진행 표시 | 5~6시간 | 2단계 |
| D. 탐욕 능력치 카드 | 보유 메소 10당 공격력 +1% 같은 카드(Balatro '불') | 중간(모으기 = 힘) | 낮음 | 카드 종류 1개 | 2~3시간 | 2단계 |

**권장안: A + B = "황금 진열"**
- 이유 ① 이미 있는 이자(모으기 보상)의 **맞은편 무게**를 만든다. 조금씩 쓰면 이자만 잃고 행운은 안 쌓이므로, "모아 두기"와 "한 번에 터뜨리기" 두 전략이 모두 맞는 답이 된다.
- 이유 ② 하단 상점·리롤 버튼·카드 등장 연출(`SwapIn`)·럭키 색(6번)·툴팁을 그대로 쓴다. 새 화면·새 재화 없음.
- 이유 ③ 규칙이 한 줄이고, 대박이 눈에 보인다(5장 모두 금테).
- C·D는 같은 축(모으기 = 보상)을 강화하는 확장이라 B가 자리 잡은 뒤 붙인다.

---

## 4. 권장안 상세

### 4-1. 규칙 (한 줄: "모으면 이자, 한 스테이지에 몰아 돌리면 황금 진열")

1. **이자 보이기**: 하단 상점 보유 메소 옆에 `+n`(다음 클리어 때 받을 이자, 초록 글자)과 이자 칸 점 10개(채워진 점 = 이자 단계)를 둔다. 이자 상한이 축복·층의 기운으로 늘면 점 개수는 10 그대로, `+n`만 커진다(점은 기본 상한까지 표시).
2. **리롤 행운**: 한 스테이지 안에서 k번째 리롤의 황금 진열 확률 = `min(GoldRerollStep × k, GoldRerollMax)` %. 처음 값 2%·4%·6%… 최대 30%.
   - 리롤에 메소를 낸 경우만 센다. '연속 처치' 미션의 무료 리롤도 리롤로 센다.
   - **스테이지 클리어 때 k = 0**으로 돌아간다. 황금 진열이 터지면 그 자리에서 k = 0.
3. **스테이지 클리어 무료 진열**에도 작은 확률 `GoldStageChance`(1%)로 황금 진열(순수 운).
4. **황금 진열**: 잠기지 않은 칸 전부를 다시 굴리되 각 카드 등급 +`GoldTierUp`(1, 최대 5), 가격은 등급과 상관없이 `GoldCardCost`(1)메소. 카드 테두리·바탕·띠는 6번 럭키 색. 잠긴 칸은 그대로(금테 아님).
   - 금테 카드를 잠그면 다음 진열에도 금테·가격 1이 유지된다(잠금이 '황금 보관'이 됨 → 추가 고민).
   - 돌파 상점(같은 스킬 3장) 중에는 리롤 불가라 행운도 변하지 않는다(기존 규칙 그대로).
5. 판 끝 남은 메소는 지금처럼 사라진다(7절 2단계 과제).

### 4-2. 플레이 흐름 (화면 순서)

```
스테이지 클리어
 → 메소 +기본 +이자(보유 메소 옆 +n이 숫자로 들어오며 점이 채워짐)
 → 무료 진열(1% 황금)
 → [전투 중 상점] 플레이어 판단
      ├ 모은다: 사지 않거나 싼 카드만 → 다음 클리어 이자 유지/상승
      ├ 산다: 진열 카드만 산다
      └ 터뜨린다: 리롤 연타 → 리롤 버튼 위 금빛 막대가 2%씩 차오름
            → (확률 당첨) 황금 진열 연출 1.4초 → 금테 5장, 각 1메소
            → 남겨 둔 메소로 금테 카드 구매 / 못 사면 잠금으로 보관
 → 다음 스테이지 클리어: 행운 0으로
```

예시 판단(처음 값 기준):
- 보유 48: 지금 리롤 0번이면 다음 이자 +4. 2메소만 더 모으면 +5 → "이번엔 참자".
- 보유 70, 진열 나쁨: 10번 돌리면(20메소) 황금 확률 누적 약 69%, 남은 50으로 이자 +5 유지 + 금테 카드 구매 가능 → "터뜨리자".
- 보유 25: 몰아 돌릴 여유 없음 → 싼 카드만 사거나 모으기.

### 4-3. 수치 표 (처음 값 + 조절 손잡이)

| `RunConfig` 키 | 처음 값 | 뜻 | 조절 방향 |
|---|---|---|---|
| `GoldEnabled` | 1 | 0이면 황금 진열 끔(이자 표시는 유지) | 비상 스위치 |
| `GoldRerollStep` | 2 | 한 스테이지 k번째 리롤 확률 = 값 × k (%) | 대박이 너무 잦으면 1.5, 드물면 3 |
| `GoldRerollMax` | 30 | k번째 리롤 확률 상한(%) | 대박 보장감 조절 |
| `GoldStageChance` | 1 | 스테이지 클리어 무료 진열 황금 확률(%) | 0~3 |
| `GoldTierUp` | 1 | 황금 카드 등급 상승 | 0이면 가격 혜택만 |
| `GoldCardCost` | 1 | 황금 카드 가격(메소) | 1~2 |
| (기존) `ShopInterestPer` / `ShopInterestMax` | 10 / 10 | 이자 단위 / 상한 | 그대로. 고민이 약하면 상한 10 유지·단위 8 시험 |

### 4-4. 운 요소의 확률과 기대값 (처음 값: 2%씩, 최대 30%)

한 스테이지 안에서 리롤을 n번 몰아 했을 때 황금 진열이 한 번 이상 나올 확률:

| 몰아 돌린 횟수 n | 쓴 메소(리롤 2) | 누적 확률 |
|---|---|---|
| 1 | 2 | 2% |
| 3 | 6 | 약 12% |
| 5 | 10 | 약 27% |
| 7 | 14 | 약 45% |
| 10 | 20 | 약 69% |
| 12 | 24 | 약 82% |
| 15 | 30 | 약 94% |

- 몰아 돌리기로 황금을 볼 때까지 **평균 약 8.6번(약 17메소)**. 스테이지마다 1번씩 나눠 돌리면 매번 2%라 평균 50번(100메소) → **몰아 쓰기가 약 6배 효율**. 이것이 "조금씩 쓰지 말고, 모으거나 터뜨려라"를 만든다.
- 황금 진열의 값: 상점 5레벨 평균 등급 약 2.4 → 보통 5장 합계 약 12메소어치가 **한 등급 위 카드 5장을 5메소**에. 메소 이득 약 7~10 + 등급 상승(고등급 스킬·돌파 진행)이 핵심 이득. 평균 비용 17메소 대비 메소만 보면 약간 손해, 힘으로 보면 이득인 **기대값 비슷한 고변동 도박** → 의도한 결과.
- 잃는 것: 20메소를 쓰면 이자 단계 2칸(스테이지당 −2)을 다시 채울 때까지 손해.
- 한 판(30스테이지) 기대 횟수: 몰아 돌리기 2~3번 하는 플레이어 기준 황금 약 1.5~2.5번 + 무료 진열 1% × 약 28번 ≈ 0.25번 → **판당 약 1~3번**(목표 범위). 전혀 안 돌리는 플레이어도 판당 약 25% 확률로 한 번은 본다.
- 축복 '흥정꾼'(리롤 −1)을 고르면 같은 확률을 절반 비용으로 → 자연스러운 '리롤 빌드'. '행운의 이자'·'탐욕의 기운'은 '모으기 빌드'. 기존 축복이 두 갈래 전략의 재료가 된다.
- 확률은 툴팁에 정확히 공개한다(숨긴 확률·조작 없음).

### 4-5. 오토 모드

`ShopAutoBuy` 끝부분 리롤 규칙을 바꾼다: 메소 ≥ `GoldAutoBurstAt`(30)이면 남은 메소가 12 미만이 되거나 황금 진열이 나올 때까지 리롤(최대 15번). 그 밖에는 리롤하지 않는다(이자 보존). 황금 진열이 나오면 금테 카드부터 산다.

| 키 | 처음 값 | 뜻 |
|---|---|---|
| `GoldAutoBurstAt` | 30 | 오토가 몰아 돌리기를 시작하는 보유 메소 |
| `GoldAutoKeep` | 12 | 오토가 몰아 돌릴 때 남겨 둘 메소 |

### 4-6. 연출·소리 (UI 연출 규칙 준수: 등장·사라짐 모두 위치+페이드, **스케일 펄스·원형 번짐 금지**)

| 순간 | 연출 | 원본 소리 후보(외장 SSD에서 확인함) |
|---|---|---|
| 리롤할 때 행운 막대 증가 | 리롤 버튼 위 얇은 금빛 막대가 0.15초 동안 오른쪽으로 차오름(폭만 늘림) | 기존 리롤 소리 유지 |
| 황금 진열 당첨 | ① 기존 카드 아래로 빠짐(`SwapOut`) ② 상점 띠 위 가장자리에 금빛 띠가 0.25초 페이드 인→아웃(알파만) ③ 금테 카드 5장이 아래→위 + 페이드로 0.08초 간격 등장(`SwapIn`, `SwapStagger` 0.03 → 황금일 때만 0.08) ④ 금테 카드는 기존 테두리 빛 순회(`GlowLapSec` 계열)를 금색으로 | ③에서 카드 한 장마다 `Sound/UI.img/EnchantStar1.mp3`~`EnchantStar5.mp3`를 차례로(별이 차오르는 느낌), 마지막에 `Sound/UI.img/ExceptionalSuccess.mp3`. 대안: `Sound/MiniGame.img/Reel.mp3`(당첨 직전 0.2초) + `Sound/MiniGame.img/Win.mp3` |
| 금테 카드 구매 | 기존 구매 상승 연출(`BuyAnimDur`·`BuyRise`) 그대로 | `Sound/UI.img/EnchantStarSuccess.mp3` 또는 기존 구매 소리 |
| 이자 수령 | 보유 메소 숫자 올라감(기존 `UiCountTo`) + 새로 채워진 점만 0.2초 페이드 인 | `Sound/Game.img/PickUpItem.mp3`(메소 줍는 소리) |
| 짧은 알림 | 기존 `SetEnhanceMsg`로 "황금 진열!" 한 줄(다른 설명 글 없음) | — |
| 카드 위 빛(선택) | 원본 `Effect/DropItemEff.img`의 고등급 드롭 빛(세로 빛줄기)을 금테 카드 아래쪽에 짧게 | — |

- 소리·이펙트 RUID는 개발자가 `msw-search`로 찾고, 원본·MSW 썸네일 비교 그림을 `output/preview/gold_shop_fx.png`로 만든다. 못 찾으면 기존 상점 소리로 임시 진행하고 빠진 리소스 표에 적는다.
- 연출 중(약 1.4초) 상점 버튼은 Disabled + 입력 차단(기존 카드 교체 중 처리와 같게). 서버 결과는 이미 확정이므로 연출은 클라이언트만.

---

## 5. 구현 범위 (1단계, 약 5시간)

### 5-1. 서버 `RootDesk/MyDesk/Tower/TowerRunManager.mlua`

| 할 일 | 내용 |
|---|---|
| 새 속성 | `property string ShopGoldMask = "00000"`(동기화, 1 = 금테 칸), `property number ShopLuckPct = 0`(다음 리롤의 황금 확률 %, 표시용), `property integer ShopGoldSeq = 0`(황금 진열이 열릴 때마다 +1, 클라 연출 신호), `GoldEnabled`·`GoldRerollStep`·`GoldRerollMax`·`GoldStageChance`·`GoldTierUp`·`GoldCardCost`·`GoldAutoBurstAt`·`GoldAutoKeep` 숫자 속성(4-3·4-5 처음 값). `_T.rerollsThisStage`(서버 내부) |
| `ShopLoadConfig` | 위 `Gold*` 키를 `RunConfig`에서 읽는 줄 추가(기존 `elseif` 줄과 같은 형태) |
| `ShopRoll(force, gold)` | 인자 `gold` 추가. 잠기지 않은 칸을 굴릴 때 gold면 `_T.goldRoll = true`로 `ShopRollCard`가 등급 +`GoldTierUp`(최대 5)을 쓰게 하고, 카드 문자열 4번째 칸(가격)을 `GoldCardCost`로 바꾼 뒤 `ShopGoldMask`의 그 칸을 1로. gold가 아니면 새로 굴린 칸은 0, 잠긴 칸은 이전 값 유지. 굴림 로그에 `gold=` 추가 |
| `ShopReroll` | 메소 지불 후 `_T.rerollsThisStage += 1`, 확률 = `min(Step × k, Max)`. 판정 성공이면 `ShopRoll(true, true)`, `ShopGoldSeq += 1`, `_T.rerollsThisStage = 0`, `SetEnhanceMsg("황금 진열!")`. 실패면 `ShopRoll(true, false)`. 끝에 `ShopLuckPct` = 다음 리롤 확률. 로그 `[VRF] shop reroll k=.. luck=.. gold=0/1` |
| `ShopStageClear` | 이자 계산 직후 `_T.rerollsThisStage = 0`, `ShopLuckPct = Step`(다음 첫 리롤 확률). 강제 진열을 `ShopRoll(false, 무작위 < GoldStageChance)`로. 로그에 `gold=` 추가 |
| `ShopBuy` | 산 칸의 `ShopGoldMask` 자리를 0으로(카드 빈칸 처리와 같은 곳) |
| `ShopBeginRun`/`ShopReset` | `ShopGoldMask = "00000"`, `ShopLuckPct = GoldRerollStep`, `_T.rerollsThisStage = 0` |
| 돌파 상점 | 진열을 맡겨 두고 복귀하는 곳에서 `ShopGoldMask`도 함께 보관·복구 |
| `ShopAutoBuy` | 4-5 규칙. 금테 카드 점수 최우선(+300) |
| 이자 표시 값 | 클라이언트가 계산할 수 있게 `property integer ShopInterestCap`(= `ShopInterestMax + RuleVal("InterestMax")`, 판 시작·축복·층의 기운 적용 뒤 갱신) 추가. 다음 이자 = `min(cap, floor(min(Meso, Per × cap) / Per))` 를 클라에서 같은 식으로 |
| `GoldEnabled = 0` | 확률 판정을 건너뛰고 `ShopLuckPct = 0` |

### 5-2. 클라이언트 `RootDesk/MyDesk/Tower/RunShopUILogic.mlua`

- 보유 메소 옆 `+n` 글자(초록 `#9BF07A`), 이자 점 10개: 채움 = `min(10, floor(Meso / Per))`. 갱신은 기존 `sig` 문자열에 `ShopInterestCap`을 넣어 메소 변화 때 함께.
- 리롤 버튼 위 금빛 막대: 폭 = `ShopLuckPct / GoldRerollMax` × 막대 폭. 막대·`+n`·점을 길게 누르면 툴팁(`_TooltipLogic`): "이자: 보유 10메소마다 +1 (최대 n)", "황금 진열 확률 n% · 이번 스테이지 안에서 리롤할수록 +2% · 스테이지가 끝나면 처음부터".
- 카드 색: `ShopGoldMask` 해당 칸이면 등급 대신 6번(럭키) `FrameColors/GradColors/BandColors` 사용. 가격 글자는 카드 문자열 가격(1) 그대로.
- `ShopGoldSeq` 변화 감지 → 4-6 연출(`SwapStagger` 황금 전용 값 `GoldStagger = 0.08`, 소리 순서). 처음 접속·판 시작 때는 연출 없이 현재 값만 반영(`_T.lastGoldSeq` 초기화).
- 확률 표시 줄(`odds`, 662줄)은 지금처럼 럭키(6번)를 숨긴다(황금은 등급표가 아니라 리롤 행운으로만 나옴).

### 5-3. UI 파일 `ui/RunShopUI.ui` (빌더로만)

- `.builder-work/run_shop/build_RunShopUI.cjs` 또는 새 패치 스크립트 `.builder-work/run_shop/gold_shop/patch_gold.cjs --write`로 추가:
  - `InterestGain`(텍스트, 크기 20 이상), `InterestPips`(점 10개, 원본 메소·별 계열 작은 그림 또는 기존 `StarFull/StarEmpty` 재사용 후보), `LuckBar`(배경 + 금빛 채움, 리롤 버튼 위, 버튼과 겹치지 않게), `GoldFlash`(상점 띠 위 가장자리 금빛 띠, 알파 0 시작).
  - 모두 기존 상점 띠 안쪽 안전 여백(좌우·위 16, 아래 29) 안. 오른쪽 위 x≥740·y≥410 금지 영역과 무관한 하단 띠.
  - 새 `.mlua` 속성 바인딩은 빌더의 `injectBindings`로.
- 리소스: 금빛 막대·띠는 원본 UI 그림 중 금색 게이지(예: `UI/UIWindow` 계열 게이지)를 `msw-search`로 찾는다. 없으면 기존 상점 경험치 막대(`xpFill`) 그림에 글자색이 아닌 그림 자체가 금색인 것을 찾을 때까지 임시로 경험치 막대 재사용(회색 틴트 금지 — 팀 핸드북 4절).

### 5-4. 데이터 `RootDesk/MyDesk/Data/RunConfig.csv`

추가 줄(Key,Value,#Desc):
```
GoldEnabled,1,황금 진열 켜기(0 = 끔). Docs/Plans/20261210-Save-Spend-Jackpot.md
GoldRerollStep,2,한 스테이지 안 k번째 리롤의 황금 진열 확률 = 값 × k (%)
GoldRerollMax,30,k번째 리롤 황금 확률 상한(%)
GoldStageChance,1,스테이지 클리어 무료 진열이 황금일 확률(%)
GoldTierUp,1,황금 카드 등급 상승(최대 5)
GoldCardCost,1,황금 카드 가격(메소)
GoldAutoBurstAt,30,오토가 몰아 리롤을 시작하는 보유 메소
GoldAutoKeep,12,오토가 몰아 리롤할 때 남길 메소
```
`.userdataset`은 CSV와 짝(기존 RunConfig 방식대로 Maker refresh로 반영).

### 5-5. 저장 데이터 영향

없음. 모두 판 안 임시 값(판이 끝나면 사라짐). 계정 저장·DataStorage 변경 없음.

### 5-6. 문서

구현 뒤 `Docs/Run-Shop-Redesign.md` 2절 "메소와 이자"에 황금 진열 한 단락, `Archive/As-built.md` 상점 줄, `Docs/README.md` 색인에 이 문서 추가.

---

## 6. 완료 조건 체크리스트 (Maker에서 값 주입으로 확인)

값 주입은 `maker_execute_script`로 서버 `TowerRunManager` 속성을 바꾸고, 결과는 `[VRF]` 로그 한 번 조회 + 스크린샷으로 확인한다(디버그 판 `DebugStartFloor` 사용, 저장 없음).

이자 보이기
- [ ] 보유 메소를 40으로 넣으면 상점에 `+4`와 채워진 점 4개가 보인다(스크린샷).
- [ ] 보유 메소 40으로 스테이지를 클리어하면 로그 `[VRF] shop stage clear base=5 interest=4`가 찍히고 화면의 `+n`이 새 보유 메소 기준으로 바뀐다.
- [ ] 보유 메소 150이면 `+10`, 점 10개(상한). 축복 '행운의 이자'를 고른 뒤 150이면 `+15`, 점은 10개 그대로.

리롤 행운
- [ ] 스테이지 시작 직후 `ShopLuckPct`가 2. 리롤 3번(황금 안 나옴) 뒤 로그에 `k=1 luck=4`, `k=2 luck=6`, `k=3 luck=8`이 차례로 찍히고 리롤 버튼 위 막대 폭이 늘어난다.
- [ ] 스테이지를 클리어하면 `ShopLuckPct`가 다시 2, 다음 리롤 로그 `k=1`.
- [ ] `GoldRerollStep`과 `GoldRerollMax`를 둘 다 100으로 넣고 리롤하면 첫 리롤에서 황금 진열: 로그 `gold=1`, `ShopGoldMask = "11111"`, `ShopGoldSeq` +1, 그 직후 `ShopLuckPct` = 100(k 초기화 뒤 첫 리롤 확률). (`GoldRerollMax`가 30이면 100을 넣어도 30%로 막힌다 — 상한 확인용으로 Step 100·Max 30에서 `luck=30` 로그도 본다.)
- [ ] 황금 진열 카드 5장 모두 가격 1, 등급 = 일반 굴림 등급 +1(최대 5)이 굴림 로그에 보인다. 5등급 카드는 5 유지.
- [ ] 2번 칸을 잠근 채 황금 진열이 나오면 2번 칸은 이전 카드·색 그대로, `ShopGoldMask = "10111"`.
- [ ] 금테 카드를 잠그고 스테이지를 클리어하면 그 칸은 금테·가격 1로 남는다.
- [ ] 금테 카드 1장을 사면 메소 −1, 그 칸 마스크 0.
- [ ] `GoldStageChance`를 100으로 넣고 스테이지 클리어하면 무료 진열이 황금(`gold=1`). 0이면 황금이 나오지 않는다.
- [ ] `GoldEnabled`를 0으로 넣으면 리롤 20번에도 `gold=1`이 없고 막대가 비어 있다.
- [ ] 돌파 상점이 열렸다 닫혀도 맡겨 둔 진열의 금테 표시가 그대로 돌아온다.
- [ ] 돌발 미션 '절약' 중 리롤만 하면 미션이 실패하지 않는다(기존 규칙 유지 확인). '연속 처치' 무료 리롤도 `k`를 1 올린다.

연출·UI
- [ ] 황금 진열 때 카드가 한 장씩(약 0.08초 간격) 아래→위 + 페이드로 들어오고 테두리가 럭키(6번) 색. 스케일이 커졌다 작아지거나 원형으로 퍼지는 효과가 없다(스크린샷 2장: 등장 중·완료).
- [ ] 소리가 별 1~5단 → 대성공 순서로 난다(로그 `[VRF] gold fx sfx=` 순서 확인).
- [ ] 연출 중 리롤·레벨업·카드 버튼이 Disabled 그림이고 눌러도 반응하지 않는다.
- [ ] 이자·막대 툴팁이 길게 누르면 뜨고, 화면 위에 설명 문장이 늘어나지 않았다.
- [ ] 새 UI가 상점 띠 안쪽 안전 여백 안에 있다(`checkSafe` 또는 좌표 확인).
- [ ] 원본·MSW 그림 비교 `output/preview/gold_shop_fx.png`.

오토
- [ ] 오토 판에서 보유 메소 40을 넣고 스테이지 클리어하면 리롤을 연달아 하고, 메소 12 미만이 되거나 황금이 나오면 멈춘다(로그 `[VRF] shop auto buy ... rerolls=`). 판정은 **스테이지 클리어 수입(기본+이자)이 들어온 뒤의 메소** 기준이다: 클리어 후 메소가 30 미만이면 리롤하지 않는다(예: 보유 20 + 기본 7 + 이자 2 = 29 → 리롤 0).

회귀
- [ ] 상점 없는 판(`ShopOn()` 거짓)에서는 아무 변화 없음.
- [ ] `maker_build_logs` 오류 0, 콘솔 오류 0.

---

## 7. 나중으로 미룬 것 (2단계 이후)

| 후보 | 한 줄 | 근거 사례 | 메모 |
|---|---|---|---|
| 돼지 저금통 카드 | 럭키 칸에 가끔 등장. 사면 카드를 안 사는 동안 매 스테이지 +3씩 불어나고, 카드를 사는 순간 깨져 모인 메소 지급(10% 확률 ×3 대박) | StS 마우 뱅크, Backpack Battles 투자 아이템 | 카드 종류 하나 추가(`ShopKindWeights`에 `piggy`) |
| 탐욕 능력치 카드 | "보유 메소 10당 공격력 +1%"(이번 판) | Balatro '불', SAP 강아지 | 모으기 = 힘. 판 후반 저축 동기 |
| 판 끝 남은 메소 결산 | 층 클리어 때 남은 판 메소 1당 금색 메소 소량 | — | 판 밖 성장과 연결. 경제 표(`Economy-Balance-Year.md`) 검토 필요 |
| 황금 진열 결과 다양화 | 60% 금테(지금) / 30% 같은 스킬 3장(바로 돌파) / 10% 메소 비 +20 | Balatro 럭키 카드 결과 분기 | 대박의 '종류'로 반복 신선함 |
| 도박꾼 두 갈래 | 안전 내기(70%·2배) / 대박 내기(30%·5배) | StS 마상 시합 | `OpenMystery` gamble 변경 |
| 상점 레벨업 기다림 할인 | 레벨업을 안 한 스테이지마다 레벨업 비용 −1(최소 2) | 하스스톤 전장 | 레벨업에도 '기다림' 가치 |
| 판 밖 행운 성장 | 각인·탐험 루트에 `GoldLuck`(리롤 행운 +%p) 효과 | — | `Bonus("GoldLuck")`를 확률식에 더하는 자리만 1단계에서 남겨도 됨 |
| 연승형 보상 | 무피해 스테이지 연속 시 메소 +1·+2·+3 | TFT 연승 | 돌발 미션과 겹침 검토 |

---

## 구현 기록 (2026-12-10, 개발자 에이전트)

### 바꾼 파일
| 파일 | 내용 |
|---|---|
| `RootDesk/MyDesk/Tower/TowerRunManager.mlua` | 새 속성(아래 표), `ShopLoadConfig` Gold* 읽기, `ShopRoll(force, gold)`(금테 칸 등급 +`GoldTierUp`·가격 `GoldCardCost`·`ShopGoldMask`, 잠긴 칸은 금테 유지), 새 함수 `ShopLuckFor`·`ShopGoldBit`·`ShopSetGoldBit`·`ShopUpdateInterestCap`·`ShopGoldOpened`, `ShopReroll`(k번째 판정), `ShopStageClear`(k=0·무료 진열 황금 판정), `ShopBuy`(산 칸 금테 0), 돌파 상점 금테 보관·복구(`_T.shopSavedGold`), `ShopReset`/`ShopBeginRun` 초기화, `ShopAutoBuy` 몰아 리롤 규칙, 축복 선택·층의 기운 때 이자 상한 갱신 |
| `RootDesk/MyDesk/Tower/RunShopUILogic.mlua` | 메소 칩 `+n`·이자 점, 행운 막대(가로로 0.15초 차오름), 금테 카드(6번 색 + 금색 빛 점 순회), 황금 진열 연출(띠 위 금빛 알파 페이드 → 카드 0.08초 간격 아래→위 등장 → 별 소리 5번 → 대박 소리, 1.4초 입력 차단), 이자·행운 툴팁, 금테 카드 구매 소리 |
| `RootDesk/MyDesk/Game/UISoundLogic.mlua` | 소리 키 `gold_star`·`gold_jackpot`·`gold_buy` (임시 RUID, 아래 "빠진 리소스") |
| `ui/RunShopUI` (화면 파일) | `.builder-work/run_shop/gold_shop/patch_gold.cjs --write`(멱등)로: `Root/Left/Mp/Gain`·`Mp/Pips/P1~P10`, `Root/Left/Luck`(+`Fill`·`Hit`), `Root/GoldFlash`. 레벨업 버튼 y 25→29, 리롤 y −66→−70(행운 막대 자리 16px). 메소 숫자 칸 폭 140→60. 바인딩 7개는 빌더가 `RunShopUILogic`에 주입 |
| `RootDesk/MyDesk/Data/RunConfig.csv` | `Gold*` 8줄 (4-3·4-5 처음 값, 속성 기본값과 같음) |
| `Docs/Run-Shop-Redesign.md`·`Docs/README.md`·`Archive/As-built.md` | 황금 진열 한 단락·색인·구현 위치 |

### 새 속성·키
| 이름 | 기본 | 동기화 | 뜻 |
|---|---|---|---|
| `ShopGoldMask` | "00000" | Sync | 1 = 금테 칸 |
| `ShopLuckPct` | 2 | Sync | 다음 리롤의 황금 확률 %(표시용) |
| `ShopGoldSeq` | 0 | Sync | 황금 진열이 열릴 때마다 +1 (클라 연출 신호) |
| `ShopInterestCap` | 10 | Sync | 이자 상한 = `ShopInterestMax + RuleVal("InterestMax")` |
| `ShopInterestPer` | 10 | **Sync 추가** | 클라가 다음 이자 계산 |
| `GoldEnabled` | 1 | — | 0이면 판정 끔(`ShopLuckPct`=0, 다음 리롤·클리어부터) |
| `GoldRerollStep` / `GoldRerollMax` | 2 / 30 | Sync | 확률 = min(Step×k, Max) |
| `GoldStageChance` | 1 | — | 클리어 무료 진열 황금 % |
| `GoldTierUp` / `GoldCardCost` | 1 / 1 | Sync | 금테 등급 상승 / 가격 (툴팁 표시용으로 동기화) |
| `GoldAutoBurstAt` / `GoldAutoKeep` | 30 / 12 | — | 오토 몰아 리롤 시작 / 남길 메소 |
| `_T.rerollsThisStage` | 0 | 서버 내부 | 이번 스테이지 리롤 수(황금 당첨 때도 0) |

판 밖 성장 자리: `ShopLuckFor`가 `Bonus("GoldLuck")`을 더한다(지금 이 효과를 주는 것은 없음 → 0).

### 권장안대로 정한 것 (사용자 질문 없이 결정)
1. **6번(럭키) 색을 밝은 금색으로 바꿨다**: 기존 6번은 쓰이지 않던 붉은 색(0.808,0.334,0.310)이라 "금테"가 되지 않는다. 테두리 (1.00,0.84,0.30) / 바탕 (1.00,0.93,0.62) / 띠 (0.36,0.26,0.04). 4번 유니크 황토색보다 밝다. 등급 확률 줄은 지금처럼 6번을 숨긴다.
2. **금테 카드 빛**: 기존 돌파 가능 카드의 빛 점 순회(`New`)를 금색으로 켠다. 신규 카드 테두리 맥동은 금테에선 끈다(겹치면 어지러움).
3. **이자 점 위치**: 메소 칩 안 오른쪽에 2줄×5(9px 점). 왼쪽 칸에 세로 여유가 없어 칩 안에 넣었다. 점은 기본 상한 10까지만, `+n`은 축복·기운 상한까지.
4. **행운 막대 위치**: 레벨업·리롤 버튼을 각 4px 벌린 16px 틈(200×8). 누름 칸(210×14, 투명)은 틈 안이라 버튼을 가리지 않는다.
5. **툴팁**: 카드처럼 길게 누르면 뜨고, 버튼이 아니라서 짧게 눌러도 뜬다. 금테 카드 툴팁 끝에 "황금 카드" 한 줄.
6. **이자 점 소리**: 새로 채워진 점이 생길 때 `meso_get`(Game.img/PickUpItem) 한 번.
7. **오토 판정 시점**: `ShopAutoBuy`는 스테이지 클리어 메소·이자가 들어온 **뒤** 보유 메소로 몰아 리롤 여부를 정한다(보유 25 + 클리어 5 + 이자 2 = 32 ≥ 30이면 몰아 리롤한다 — 완료 조건 "보유 25면 리롤하지 않는다"는 클리어 뒤 보유 기준으로 읽어 달라). 몰아 리롤 뒤에는 기존처럼 살 수 있는 카드를 금테 우선(+300)으로 산다. 이전의 "메소 ≥ 리롤비+10이면 최대 2번 리롤"은 없앴다.
8. **`GoldEnabled`를 실행 중 0으로 바꾸면** 막대는 다음 리롤·클리어 때 비워진다(그 즉시가 아님).

### 디버그 방법 (테스트 에이전트용, `maker_execute_script` context=`server_main`)
판 진입: 플레이 → 서버에서 `_TeleportService:TeleportToMapPosition(u, Vector3(0,0,0), "OrbisTower")`(모든 `_UserService.UserEntities.Values`) → 약 14초 뒤 축복 창이면 `m:PickBless(1)`. 그다음 다음 틱 타이머 안에서:
```lua
local m = _EntityService:GetEntityByPath("/maps/OrbisTower"):GetComponent("script.TowerRunManager")
_TimerService:SetTimerOnce(function()
  m.Meso = 40                                  -- 이자 +4, 점 4개
  m.GoldRerollStep = 100 m.GoldRerollMax = 100 -- 다음 리롤 즉시 황금 (Max 30 이면 luck=30 상한 확인)
  m:ShopReroll()
  m.GoldStageChance = 100                      -- 다음 스테이지 클리어 무료 진열이 황금
  -- m:ShopSetSlotLock(2, true)                -- 2번 칸 잠금 후 황금 → mask 10111
  -- m.GoldEnabled = 0                         -- 끔
end, 0)
```
- 확인 로그: `[VRF] gold roll k=.. p=.. hit=..`, `[VRF] shop reroll k=.. luck=.. gold=0/1`, `[VRF] shop roll lv=.. gold=1 mask=11111 skill|V03|2$1 …`(`$1` = 금테 가격), `[VRF] shop gold open by=reroll|stage seq=..`, `[VRF] shop stage clear base=.. interest=.. gold=.. luck=.. cap=..`, `[VRF] shop buy gold slot=..`, `[VRF] shop auto buy meso=.. rerolls=.. burst=.. gold=..`, 클라 `[VRF] gold fx start …`·`[VRF] gold fx sfx=star1..5`·`sfx=jackpot`·`gold fx end`, `[VRF] shop interest view meso=.. next=+n pips=..`, `[VRF] shop luck bar pct=..`, `[VRF] shop info tip interest|luck`.
- 연출은 1.4초라 스크린샷은 리롤 직후 바로 찍어야 한다(도구 지연으로 놓치기 쉬움 → `GoldFxSec`·`SwapInDur`를 클라에서 잠시 늘려 찍는 방법도 있음).
- 개발 확인(2026-12-10 00:29, 한 번): 리롤 2번 `k=1 luck=4`·`k=2 luck=6` → Step·Max 100 넣고 3번째 리롤 `hit=true`, `mask=11111`, 가격 1·능력치 카드 등급 1→2, 클라 별 소리 5번 → 대박 소리 → 연출 끝 로그, 그 뒤 스테이지 클리어 `interest=3 luck=2.0 cap=10`. 스크린샷 `output/verification/gold_shop/00_before.png`(전), `01_dev_gold_mid.png`(황금 진열 직후: 금테 5장·`+3`·점 3개·막대 가득), 비교 `output/preview/gold_shop_fx.png`. 빌드 오류 0, 콘솔 오류 0. 본격 완료 조건 확인은 테스트 에이전트 몫.

### 알려진 한계
- 황금 신호(`ShopGoldSeq`)와 카드 값이 다른 프레임에 도착하면 첫 카드 퇴장은 평소 간격으로 시작될 수 있다(등장은 황금 간격).
- 금테 연출 중 카드가 어떤 그림으로 보이는지는 카드 버튼의 Disabled 그림에 따른다(입력은 확실히 막음).
- 이자 점은 9px로 작다(아이콘 64 기준 대상은 아님). 작다고 하면 칩 높이를 늘려야 한다.
- 카드 위 고등급 드롭 빛(4-6 "선택" 항목)은 하지 않았다.

### 빠진 리소스
| 필요한 것 | 원본 | 지금 임시 | 이유 |
|---|---|---|---|
| 금빛 막대·띠 그림 | 원본 금색 게이지 | 흰 사각(`c743fd…`, 경험치 막대와 같은 그림)에 금색 | 시간상 원본 게이지 탐색 생략 |

**해결(2026-12-10 04:20, 개발자)**: 소리 3종은 원본을 ogg 로 바꿔 직접 올렸다(mp3 는 2단계가 실패, ogg 는 성공).

| 키 | 원본 | RUID |
|---|---|---|
| `gold_star1`·`gold_star2` | `UI.img/EnchantStar1`(= `EnchantStar2`, md5 같음) | `144c6e494ee94178a3e4eaa2ff69bfa0` |
| `gold_star3` | `UI.img/EnchantStar3` | `6811f09449c7425aa48adece57ea9f76` |
| `gold_star4` | `UI.img/EnchantStar4` | `4af01c25c2da4d9d911225fbc98dd12a` |
| `gold_star5` | `UI.img/EnchantStar5` | `f7af66569ff847d8a05bab83f742a93f` |
| `gold_buy`·`gold_triple` | `UI.img/EnchantStarSuccess` | `5d35246406a646eaa9a5ce0ed0a1691f` |
| `gold_jackpot` | `UI.img/ArtifactGradeUp` 유지 (`ExceptionalSuccess` 는 이미 쓰는 `EnchantSuccess` 와 같은 파일) | `e5af6c31d3684a1bab393d850da64b38` |

- `RunShopUILogic.StartGoldFx` 의 별 소리는 한 키 볼륨 올리기 대신 n장째에 `gold_star<n>`(6장째부터 5단)을 낸다. 로그 `[VRF] gold fx sfx=star<n> slot=.. ruid=..`, 삼연 `[VRF] gold fx sfx=triple ruid=..`.
- 확인(디버그 판, 04:21~04:22): 황금 진열 kind=1 → 별 1~5 각각 새 RUID 로그 + 대박, 금테 카드 구매 `ui sfx key=gold_buy`, `GoldTripleChance=100` 으로 kind=2 → `sfx=triple ruid=5d35…`. 빌드 오류 0, 콘솔 오류·LEA 0.


---

## 테스트 결과 (2026-12-10 00:33~00:50, 테스트 에이전트)

환경: Maker refresh → 빌드 오류 0 → 플레이 → 탑 이동 → `DebugStartFloor(1)`(디버그 판, 저장·지급 없음). 값은 `maker_execute_script`(server_main / client)로 넣었고 판 1회 안에서 끝냈다. 스크린샷은 가로 1400. 연출 스크린샷은 찍을 수 있게 클라 `GoldStagger`·`SwapInDur`·`GoldFxSec`을 잠시 늘렸다가 원래 값(0.08·0.18·1.4)으로 되돌렸다. 끝나고 Maker stop.

| # | 완료 조건 | 결과 | 근거 |
|:-:|---|---|---|
| 1 | 보유 40이면 `+4`·점 4개 | 통과 | 클라 `[VRF] shop interest view` 값 변화. 보유 46 → `+4`·점 4개 `output/verification/gold_shop/1x_luck_bar_b.png`, 51 → `+5`·점 5개 `output/verification/gold_shop/1x_interest_51.png`, 20 → `+2`·점 2개 `output/verification/gold_shop/1x_gold_disabled.png` |
| 2 | 보유 40으로 클리어 → `interest=4`, `+n` 갱신 | 통과 | `[VRF] shop stage clear base=7 interest=4 meso=51 … cap=15` (기본이 5가 아니라 7인 것은 이번 판 `StageMeso` 보정. 이자 계산과 무관) |
| 3 | 150 → `+10`·점 10, '행운의 이자' 뒤 150 → `+15`·점 10 | 통과 | `[VRF] shop interest view meso=150 next=+10 pips=10 cap=10` → 축복 `Lucky` 선택 뒤 `cap=15`, 클라 `gain=+15`, 클리어 `interest=15`. `output/verification/gold_shop/1x_fix_pips_15.png` |
| 4 | 시작 `ShopLuckPct`=2, 리롤 3번 → `k=1 luck=4`·`k=2 luck=6`·`k=3 luck=8`, 막대 늘어남 | 통과 | 로그 그대로. 막대 `[VRF] shop luck bar pct=… w=13→52→198`, 4% → 16% 비교 `output/verification/gold_shop/1x_luck_bar_a.png`·`1x_luck_bar_b.png` |
| 5 | 클리어하면 2로, 다음 리롤 `k=1` | 통과 | `shop stage clear … luck=2.0` 뒤 `gold roll k=1 p=2.0`, `shop reroll k=1 luck=4.0` |
| 6 | Step·Max 100 → 첫 리롤 황금, `mask=11111`, `seq`+1, 직후 `luck=100` / Step 100·Max 30 → `luck=30` | 통과 | `gold roll k=4 p=30.0`(상한), `T C end luck=100.0 seq=2 mask=11111`, `shop gold open by=reroll seq=…` |
| 7 | 황금 카드 5장 가격 1, 등급 +1(최대 5) | 부분 통과(미확인 1) | 가격은 늘 `$1`. 능력치·소비 카드는 등급 +1 확인(`stat|HpPct|3$1`, `item|Pill|3$1`). **스킬 카드는 +1이 안 보일 때가 있음**: `skill|V03|1$1` — `ShopRollCard`가 굴린 등급(+1)에 맞는 스킬이 파티 풀에 없으면 아래 등급 스킬로 내려가는 기존 규칙 때문(황금 코드는 +1을 정상 적용). 5등급 카드가 황금으로 나온 경우는 관찰 못 함(코드 `math.min(5, …)` 확인) |
| 8 | 2번 칸 잠금 + 황금 → 2번 칸 그대로, `10111` | 통과 | `shop roll lv=3 gold=1 mask=10111 stat|HpPct|3$1 L …`, `slot2same=true` |
| 9 | 금테 잠그고 클리어 → 금테·가격 1 유지 | 통과 | `shop roll … gold=0 mask=00100 … LG …`, `slot3cost=1`. `output/verification/gold_shop/1x_gold_locked_kept.png`(잠금 아이콘·금테·가격 1. 뒤에 돌파 책 창이 떠 있어 어둡게 보임) |
| 10 | 금테 1장 구매 → 메소 −1, 그 칸 마스크 0 | 통과 | `shop buy gold slot=1 cost=1 meso=111`, `mesoDelta=-1 mask=01111`. `output/verification/gold_shop/1x_gold_buy.png` |
| 11 | `GoldStageChance` 100 → 무료 진열 황금, 0 → 안 나옴 | 통과 | 100: `shop gold open by=stage`, `stage clear … gold=1` / 0: `stage clear … gold=0`(3번) |
| 12 | `GoldEnabled` 0 → 리롤 20번에 황금 없음, 막대 빔 | 통과 | `T D off rerolls=20 seqDelta=0 luck=0.0 mask=00000`, `shop luck bar pct=0.0 w=1`. `output/verification/gold_shop/1x_gold_disabled.png` |
| 13 | 돌파 상점 왕복 뒤 금테 그대로 | 통과 | `T H2 … before=11111 during=00000 break=V03` → (그 사이 자연 클리어가 와도 유지) → `T H3 pick ok=true during=00000 after=01111 costs=-,1,1,1,1`. `output/verification/gold_shop/1x_break_open.png` → `output/verification/gold_shop/1x_break_gold_restored.png` |
| 14 | '절약' 중 리롤만 하면 실패 안 함, '연속 처치' 무료 리롤도 k +1 | 통과 | `T I thrift after2 rerolls id=Thrift done=false result=run k=2`, `T I free reroll cost=0 kBefore=2 kAfter=3` |
| 15 | 카드가 한 장씩 아래→위 + 페이드, 럭키 색 테두리, 스케일·원형 번짐 없음 | 통과 | `output/verification/gold_shop/1x_gold_fx_mid.png`(3장째까지 올라오는 중·뒤 칸 비어 있음·버튼 흐림), `output/verification/gold_shop/1x_gold_fx_end.png`(금테 5장·가격 1·막대 가득). 크기 변화·원형 효과 없음 |
| 16 | 별 1~5 → 대성공 순서 | 통과 | 클라 `gold fx start seq=3 … cards=5` → `sfx=star1 slot=1` … `star5 slot=5` → `sfx=jackpot` → `gold fx end`(3회 모두 같은 순서) |
| 17 | 연출 중 리롤·레벨업·카드 Disabled, 입력 안 됨 | 통과 | 연출 중 클라 확인 `T fx-mid2 goldOn=true reroll=false/false level=false/false lock=false/false cards=false×5`(ButtonComponent.Enable=false → 입력 차단). 연출 끝 뒤 `true`로 복귀. 실제 마우스 클릭은 Maker 입력 도구가 엔진 버튼을 누르지 못해 시험 못 함 |
| 18 | 이자·막대 툴팁, 화면 설명 글 늘지 않음 | 통과(테스트 중 수정 1) | `ShowInfoTip` 직접 호출로 두 툴팁 표시 `output/verification/gold_shop/1x_tip_luck.png`·`1x_tip_interest.png`·`output/verification/gold_shop/1x_fix_pips_tip.png`. 길게 누르기 입력 자체는 Maker 입력 도구가 UI 터치를 못 보내 시험 못 함(연결 코드 `_TooltipLogic:Register` 확인). 화면에 새 설명 문장 없음 |
| 19 | 새 UI가 안전 여백 안 | 통과(테스트 중 수정 1) | 처음엔 이자 점 오른쪽 줄이 메소 칩 금테에 겹침(`output/verification/gold_shop/1x_luck_bar_a.png` 확대). 수정 뒤 `output/verification/gold_shop/1x_fix_pips_15.png`: `150 +15 ●●●●●×2`가 칩 안쪽. 빌드 스크립트 검사 `OK Root/Left/Mp/Pips·Gain·Luck/Hit`, ui_lint 새 경고 0 |
| 20 | 원본·MSW 비교 `output/preview/gold_shop_fx.png` | 통과 | 파일 있음(개발자 작성) |
| 21 | 오토 몰아 리롤(클리어 후 메소 기준) | 통과 | 40 → 클리어 후 54: `rerolls=4 burst=true gold=true`(황금에서 멈추고 금테 5장부터 구매) / 25 → 34, `GoldRerollStep`=0으로 황금 막고: k=1~12, 메소 10에서 멈춤(`rerolls=12`) / 20 → 29: `burst=false rerolls=0` / 10 → 21: `rerolls=0` |
| 22 | 상점 없는 판에서 변화 없음 | 통과(단서) | 판 중간에 `ShopEnabled=false`로 바꿔 서버 확인: `T L shopOff on=false reroll=false mesoDelta=0 seqDelta=0`, 클리어 로그 없음. 처음부터 상점 없는 판은 따로 돌리지 않음(이 경우 클라 상점 띠는 `ShopActive`로 보이므로 판 중간 전환 화면 `output/verification/gold_shop/1x_shop_off.png`은 띠가 남아 있음 — 실제 판에서는 해당 없음) |
| 23 | 빌드 오류 0, 콘솔 오류 0 | 통과 | `maker_build_logs` error 0(경고는 기존 LWA-1111/1112만), 콘솔 `error`·`exception`·`LEA-` 검색 0건(두 번의 플레이 모두) |

UI §14 확인: ① 안전 여백 — 19번 수정 뒤 통과(행운 막대 200×8은 왼쪽 칸 240 안, 금빛 띠는 상점 띠 윗가장자리 장식이라 알파만). ② 시스템 버튼 영역 — 새 UI는 모두 화면 아래 왼쪽, 해당 없음. ③ 버튼 글자 한 줄 — 레벨업·리롤 한 줄 유지. ⑦ 연출 — 카드 등장은 아래→위+페이드, 퇴장은 위로+페이드, 금빛 띠는 알파만, 스케일 펄스·원형 번짐 없음. ⑪ 툴팁 1개·검은 배경·대상 옆.

### 테스트 중 수정
1. **이자 점이 메소 칩 금테에 겹침**(§14-1): `.builder-work/run_shop/gold_shop/patch_gold.cjs`에서 `Mp/Pips` x 72→64, `Mp/Gain` x 24→18, `Mp/Text` 위치·폭 (-26, 60)→(-29, 54)(글자 칸 겹침 경고 L023 없앰). `--write`로 다시 적용(엔티티 ID·바인딩 그대로). 재확인 `output/verification/gold_shop/1x_fix_pips_15.png`.
2. **행운 툴팁 숫자 소수점**(`2.0%`, `최대 30.0%`): `RunShopUILogic.ShowInfoTip`에 정수면 소수점 없이 쓰는 `pct()` 한 줄 추가. 재확인 `다음 리롤 4%`·`+2% (최대 30%)` `output/verification/gold_shop/1x_fix_pips_tip.png`.

### 남은 메모 (실패 아님, 개발·기획 판단 필요)
- **(2단계에서 해결, D1)** 7번: 황금 스킬 카드가 파티 풀에 높은 등급 스킬이 없으면 낮은 등급으로 나온다(`skill|V03|1$1`). 황금 = "한 등급 위"를 스킬에도 보장하려면 `ShopRollCard`의 스킬 풀 내림 규칙을 황금일 때 능력치 카드로 바꾸는 등 결정 필요.
- **(2단계에서 해결, D2)** `GoldEnabled`=0이어도 `_T.rerollsThisStage`는 계속 센다(0 → 1로 다시 켜면 같은 스테이지 안에서 바로 높은 확률). 비상 스위치라 영향 작음.
- **(2단계에서 해결, D3)** 행운 툴팁 둘째 줄이 툴팁 폭 때문에 "(최대 / 30%)"로 꺾인다. 문구를 줄이거나 툴팁 폭 조정 후보.
- 황금 소리 3종은 아직 임시 RUID(구현 기록 "빠진 리소스" 그대로).

---

## 출처 요약
본문 2절 표의 링크가 전부다. 긴 인용 없이 규칙만 요약했고, 일부 수치(세트·패치마다 다름: TFT 골든 티켓 30~50%, Balatro 럭키 카드 $20 확률 1/15 또는 약 7%)는 출처마다 조금 다르다.

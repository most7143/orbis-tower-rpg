> 최신 기준: 2026-12-10 · 상태: **구현 기록(이력)** — 현재 기준은 [../Run-Shop-Redesign.md](../Run-Shop-Redesign.md) 2-1절 "판 안 경제"(본문 수치는 계획 당시 값일 수 있음) · 진행: 테스트 결과 (통합 실흐름 1회)
> 이상 A(오토 황금 연출)·B(레벨업 기다림)·E(붉은 길 포탈)는 [Simplicity-Review](20261210-Simplicity-Review.md) "구현 기록"·"마지막 다듬기"에서 해결.

# 오늘 밤 구현 통합 테스트 (디버그 값 없이 실제 판 1회)

대상: [저금·소비·대박 1단계](20261210-Save-Spend-Jackpot.md) · [2단계](20261210-Save-Spend-Jackpot-P2.md) · [3단계](20261210-Save-Spend-Jackpot-P3.md) · [죽은 효과 정리](20261210-Dead-Effects-Cleanup.md)

## 환경·방법
- 2026-12-10 03:25~03:38, Maker 플레이 1회. stop 상태에서 refresh → 10초 → 빌드 오류 0 → 로그 비움 → play.
- 로비 → 입장: 서버 `LobbyManager:DoPlay(유저, 1층, 1배)`(지역 선택 '입장'이 부르는 서버 함수 그대로). 에너지 45 → 40 소모·저장(정상 흐름), 탑 이동 → 실제 판(`debugRun=false`).
- 판 안 확률·메소·등급표 값은 하나도 바꾸지 않았다. 바꾼 것은 **오토 켜기/끄기**(`ServerSetAuto`, 저장 안 함)와 **플레이어 입력 대신 호출**뿐: 갈림길 고르기(`DoPortal`), 보물 카드 고르기(`RequestPick`), 도박꾼 '안전'(`RequestGamble(1)`), 리롤 버튼(`_RunShopUILogic:DoReroll()` 2번).
- 진행: 스테이지 1~10 오토 → 11~19 오토 끔(메소 모으기·정예 뒤 물음표 직접 선택) → 메소 30에서 오토 다시 켬 → 20~22. 총 22스테이지 클리어(정예 4번, 붉은 길 1번, 보물 방 1번), 약 10분. 판을 끝내지 않고 stop(결과 보상·금색 메소 지급은 일어나지 않음).
- 스크린샷: `output/verification/integrated/` (가로 1400).

## 결과 표

| # | 확인 항목 | 결과 | 근거 |
|:-:|---|---|---|
| 1 | 로비 → 1층 입장 → 판 시작 | 통과 | `[VRF] play stage=1 unlocked=48 mul=1 cost=5` → `teleport to OrbisTower` → `run start stage=1 floor=1`, 축복 자동 선택 `bless pick Showdown`. `01_bless_start.png` |
| 2 | 스테이지 클리어마다 메소 + 이자 | 통과 | 22번 모두 `shop stage clear` 1회씩. 기본 5 / 정예 9(8+메소 획득 1) / 붉은 길 12((5+1)×2). 이자: 보유 11 → `interest=1`, 보유 30 → `interest=3`. 직전 메소 + 기본 + 이자 = 다음 메소가 22번 모두 맞음, 음수 없음(`meso=-` 검색 0건) |
| 3 | 메소 칩 `+n`·이자 점 | 통과 | 클라 `shop interest view meso=11 next=+1 pips=1`, 화면 `21 +2 ●●`(`05_gambler_after_elite.png`), `22 +2`(`06_player_reroll_luck_bar.png`) |
| 4 | 리롤 시 행운 막대 | 통과 | 플레이어 리롤 2번: 서버 `shop reroll k=1 luck=4.0`·`k=2 luck=6.0`, 클라 `shop luck bar pct=4.0 w=26` → `6.0 w=39`, 클리어 뒤 `pct=2.0 w=13`으로 돌아감. 두 번째 리롤은 무료 리롤 당첨(`shop reroll free p=5.5 hit=true`, 메소 그대로) |
| 5 | 오토 몰아 리롤 | 통과(연출 문제 1, 아래 이상 A) | 보유 30에서 정예 클리어 → `base=9 interest=3 meso=42` → `gold roll k=1…k=13 p=26.0 hit=true` → `shop gold open by=reroll kind=1 mask=11111 meso=18` → `shop auto buy meso=14 rerolls=13 burst=true gold=true`. 남긴 메소 ≥ 12 규칙 지킴 |
| 6 | 황금 진열 | 통과(서버) / 연출 부족(이상 A) | 서버 `mask=11111`. 클라는 `gold fx start seq=1 mask=01000 cards=1` → `star1 slot=2` → `jackpot` → `end`. 금테 1장 남은 화면 `07_after_auto_burst_gold_leftover.png` |
| 7 | 저금통·탐욕 카드 등장 | 통과(등장) | 진열 로그 `piggy|Piggy|3`(스테이지 2 등), 화면 '돼지 저금통 / 스테이지마다 +3↑' `04_shop_piggy_card_route_portals.png`. 탐욕 `stat|Greed|1` 진열·오토 구매 `shop buy greed +1 per=1`→`per=2`. 저금통은 오토가 사지 않음(점수 0, 설계대로) → 설치·깨기는 이번 판에서 미발생 |
| 8 | 돌파 상점 열림 | 통과(서버) | 같은 스킬 3장 → `shop break open V03 n=2 remain=3 extraP=8.0` → 오토가 같은 프레임에 `shop break pick` (6회: V03 3, H22 3·V22 1 등). 마지막 1개 남으면 `n=1` |
| 9 | 카드 설명 줄바꿈 | 미확인 | 클라 `shop tag wrap` 로그 0건. 돌파 상점이 오토에서 같은 서버 프레임에 열리고 닫혀 클라가 돌파 카드를 그릴 일이 없었음. 일반 카드 글자는 모두 한 줄 안(스크린샷 03·04·05·06) |
| 10 | 정예 뒤 갈림길·도박꾼 | 통과 | 정예 뒤 3번 모두 `portals=shop,deal,mystery`. 직접 물음표 선택 → `mystery open gamble`, 클라 `mystery buttons gamble bet=10 can=true`·`fill gamble lines=5`. 화면 3버튼 한 줄·흰 안쪽 여백 안 `05_gambler_after_elite.png`. '안전' → `gamble kind=1 bet=10 p=70 win=false gain=-10 meso=11`, 클라 `gamble fx result=0 sfx=fail`, 다음 보물 방으로 정상 진행 |
| 11 | 레벨업 할인 색 | 통과(규칙 질문 1, 아래 이상 B) | `shop level cost wait=1 cost=3` → `wait=2 cost=2`, 클라 `shop level cost view cost=3 base=4 green=true` |
| 12 | 돌발 미션 | 통과 | `mission start Crit goal=8 stage=6` → `mission ok Crit prog=8`(무료 리롤 보상) |
| 13 | 같은 이벤트 중복 | 이상 없음 | 클리어 22 = `gold meso +` 22 = `level cost` 22. 갈림길 포탈 선택 25회 중복 0(오토와 내 선택이 겹친 자리 없음) |
| 14 | 콘솔 오류 | 통과 | `error`·`exception`·`LEA-` 0건(로그 424줄 전부 Info + 경고 2). 경고는 판 시작 직후 `[LWA-3008] AlreadyExist : 'ATTACK'` 2건(상태 'ATTACK' 이미 있음, `TowerPlayer.MemberAttackState`) — 기존 경고로 보임 |
| 15 | 성능 | 통과 | 전투 중 3초 측정: 클라 `fps=52.1`, 서버 `fps=50.3`(타이머 기준 근사). 프레임 급락 로그 없음. 단 `maker_execute_script`가 전투 중 20~40초 늦게 실행되는 일이 있었음(도구 쪽 지연, 게임 로그 시간은 정상) |
| 16 | 빌드 | 통과 | refresh 뒤 `maker_build_logs` error 0 |

## 이상 발견

| 기호 | 심각도 | 내용 | 재현·근거 | 의심 위치 |
|:-:|:-:|---|---|---|
| A | 중 | **오토에서 황금 진열 연출이 거의 안 보인다.** 서버는 금테 5장(`mask=11111`)을 열었지만 같은 프레임에 `ShopAutoBuy`가 금테 카드를 바로 사서, 클라가 받은 값은 금테 1장(`mask=01000 cards=1`). 별 소리 1번 + 대박 소리, 약 1초로 끝. 몰아 리롤 13번도 한 프레임이라 행운 막대가 차오르는 모습도 없다. 오늘 목표 축 ① 도파민(대박 연출)이 오토 판에서 사라짐 | 보유 30 이상에서 오토로 클리어 → 클라 `[VRF] gold fx start … cards=1` | `TowerRunManager.ShopAutoBuy`(몰아 리롤 → 바로 구매), `RunShopUILogic.StartGoldFx`(도착한 마스크 기준). 후보: 황금이 터지면 오토 구매를 연출 시간(약 1.4초) 뒤로 미루기 |
| B | 중(규칙 판단) | **레벨업 가격이 판 대부분 최저가 2에 붙어 있다.** 기다림 셈(`wait`)은 레벨업을 '사야' 0으로 돌아가는데, 이번 판은 레벨이 클리어 경험치로만 올라(2·3·4·5) 한 번도 사지 않아 `wait=1`→`22`, 스테이지 3부터 끝까지 `cost=2`(기준 4). 오토는 `메소 ≥ 가격+20`일 때만 사서 거의 안 산다. '기다리면 싸진다'는 고민이 사실상 상시 할인이 됨 | `shop level cost wait=` 로그 22줄 | `TowerRunManager.ShopStageClear`·`ShopAddXp`·`ShopUpdateLevelCost`. 자연 레벨업 때도 기다림을 0으로 할지 기획 판단 |
| C | 중(설계 관찰) | **오토는 메소를 거의 0까지 다 써서 이자·몰아 리롤이 일어나지 않는다.** 오토 구간(1~10, 20~22) 클리어 뒤 남은 메소 0~9, 이자 대부분 0. 몰아 리롤 조건(보유 30)은 오토만으로는 한 번도 안 됨(오토를 끄고 모았을 때만 발동) | `shop auto buy meso=0~9 burst=false`(오토 구간 13회) | `ShopAutoBuy`: 살 수 있는 스킬·능력치는 모두 산다. 이자 단계(10단위)를 남기는 규칙이 없음 |
| D | 낮음 | **오토에서 돌파 상점이 화면에 안 보인다.** 열리고 고르는 일이 한 서버 프레임에 끝나서 플레이어는 어떤 돌파를 얻었는지 모름(카드 줄바꿈도 그래서 미확인). 의도일 수 있음 | `shop break open` 직후 같은 시각 `shop break pick` | `ShopAutoBuy` 첫 줄 `ShopBuy(1)` |
| E | 낮음(확인 필요) | 갈림길 포탈 중 붉은 악마 그림 둘레에 검은 네모 조각이 보인다(붉은 길 포탈로 보임). 의도된 픽셀 흩어짐인지 리소스 깨짐인지 확인 필요 | `03_stage7_shop_items_red_figure.png`, `04_shop_piggy_card_route_portals.png` 오른쪽 | 붉은 길(trial) 포탈 그림 |
| F | 참고 | HUD 오토 스위치는 서버만 켠 상태라 꺼짐으로 보였다(이번 테스트에서 저장값을 안 바꾸려고 서버 함수만 부른 탓, 실제 버튼이면 해당 없음) | `BattleHUDLogic`은 `_AutoRunLogic.AutoOn`(저장값) 우선 | 실패 아님 |

## 정상 확인
- 로비 입장(에너지 5 소모·저장) → 탑 이동 → 축복 → 전투 → 클리어 → 하단 상점 → 갈림길 → 다음 스테이지, 22스테이지 끊김 없음.
- 클리어 메소 계산(기본·정예·붉은 길 2배·메소 획득 % 소수 확률 반올림)과 이자, `+n`·이자 점 표시.
- 리롤 k 누적·클리어 때 2%로 복귀·행운 막대 폭, 무료 리롤 확률(5.5%) 당첨.
- 오토 몰아 리롤(보유 ≥ 30, 남김 ≥ 12, 황금에서 멈춤)과 황금 진열 서버 판정(k=13, 26%).
- 저금통·탐욕 카드 진열, 탐욕 구매 누적, 돌파 상점 열림·선택(남은 돌파 수 반영), 돌발 미션, 보물 방, 도박꾼(3버튼·건 메소 10·결과 소리·다음 진행).
- 레벨업 할인 초록 표시, 오류·LEA·예외 0, 프레임 약 50.

## 스크린샷
- `output/verification/integrated/01_bless_start.png` — 판 시작(상점 1등급 카드, 메소 5 `+0`)
- `output/verification/integrated/02_auto_shelf_empty.png` — 오토가 진열을 다 사서 빈 상점(메소 7)
- `output/verification/integrated/03_stage7_shop_items_red_figure.png` — 소비 카드만 남은 진열, 오른쪽 붉은 포탈 그림(이상 E)
- `output/verification/integrated/04_shop_piggy_card_route_portals.png` — 돼지 저금통 카드 진열, 갈림길 포탈 2개
- `output/verification/integrated/05_gambler_after_elite.png` — 정예 뒤 도박꾼 창(70% 두 배 / 30% 다섯 배 / 10 메소, 버튼 3개)
- `output/verification/integrated/06_player_reroll_luck_bar.png` — 리롤 뒤(클리어로 행운 2% 복귀), 메소 22 `+2`
- `output/verification/integrated/07_after_auto_burst_gold_leftover.png` — 오토 몰아 리롤·황금 뒤 남은 금테 소비 카드 1장(가격 1)

## 끝 상태
- Maker stop 확인(edit). 커밋 안 함. 코드 수정 없음.
- 저장에 남은 것: 판 입장 에너지 5 소모(45 → 40)와 입장 층 기록(`SelectedStage=1`). 판을 끝내지 않아 금색 메소·별·결과 보상은 지급되지 않음.

---

## 2차 통합 확인

(테스트 에이전트, 2026-12-10 04:24~04:40. 마지막 다듬기 뒤 회귀 확인. 코드 수정 없음, 커밋 안 함.)

### 환경·방법
- stop 상태에서 refresh → 10초 → 빌드 오류 0 → 로그 비움 → play. 로비 → 서버 `LobbyManager:DoPlay(유저, 1층, 1배)`(로비 맵의 컴포넌트를 찾아 호출). 에너지 정상 소모, `debugRun=false` 실제 판.
- 판 안 확률·메소·등급 값은 하나도 바꾸지 않았다. 바꾼 것: 오토 켜기/끄기(`ServerSetAuto`), 플레이어 입력 대신 호출 — 정예 뒤 포탈(`DoPortal(1)`), 스킬석 책 직업 고르기(`DoBookJob(2)`)·돌파 고르기(`DoPick(1)`), 구역 축복(`DoPick(2)` 흥정꾼), 클라 리롤 버튼(`_RunShopUILogic:DoReroll()` 3번).
- 진행(04:26:15 판 시작 ~ 04:36:55, 약 10분 40초): 스테이지 1~10 오토 → 10 정예 클리어 직후 오토 끔 → 11~13 직접(메소 43 → 74 모음, 리롤 3번) → 13에서 오토 다시 켬 → 14~20. 20스테이지 클리어(정예 4번, 붉은 길 2번, 보물 방 1번). 판을 끝내지 않고 stop.
- 스크린샷: `output/verification/integrated2/` (가로 1400).

### 결과 표
| # | 확인 항목 | 결과 | 근거 |
|:-:|---|---|---|
| 1 | 로비 → 1층 입장 → 판 | 통과 | `run start stage=1 floor=1 … debugRun=false`, `01_run_start_auto_on.png` |
| 2 | 오토 판 황금 진열 연출(금테 카드) | 통과 | 클라 `gold fx start seq=1~9 … cards=5`(9번 모두 5장, 1차 때는 `cards=1`). 화면 `04_auto_gold_fx_mid_head_text_banner.png`(금테 카드 차오르는 중 + 배너 '황금 진열' + 머리 위 '황금 진열!'), `05_auto_gold_fx_five_gold_cards.png`(금테 5장 전부) |
| 3 | 미룬 구매 1.5초 ↔ 스테이지 넘김 | 통과 | `deferred delay=1.5` 9번 = `deferred run` 9번, `skip` 0번, 모두 `run stage=n from=n`(같은 스테이지 안). 구매는 `shop rest end`(6초) 전에 끝남 |
| 4 | 레벨업 자연 상승 뒤 가격 4 | 통과 | `shop level up lv=2/3/4` 직후 매번 `level cost wait=0 cost=4`, 클라 `view cost=4 green=false`. 사이 구간은 3(초록) → 2 |
| 5 | 붉은 길 포탈 새 그림 | 통과 | `03_red_route_portal_new_art_manual_shop.png` 오른쪽 붉은 악마 — 검은 네모 없음(뚫린 자리로 배경이 보임, 알려진 한계 그대로). 붉은 길 배너 2번(`rule banner 붉은 길 compact=false`) |
| 6 | 낮은 배너 | 통과 | 설명 없는 '메소 비 +20'·'황금 진열' `compact=true`, 정예 출현·붉은 길·층의 기운 `compact=false` |
| 7 | 메소 계산 일관성 | 통과 | 클리어 18번 모두 `직전 메소 + 기본 + 이자 = 다음 메소`(보물 +8, 같은 프레임 로그 순서 2건 수동 확인). 붉은 길 `base=12`((5+1)×2), 정예 `base=8~9`. 음수 0건. 무료 리롤 당첨 1번(메소 그대로 75) |
| 8 | 직접 리롤(오토 끔) | 통과 | 서버 `shop reroll k=1~3 luck=4.0→8.0 meso=74→72`(흥정꾼으로 1메소), 클라 `luck bar pct=4.0 w=26 → 6.0 w=39 → 8.0 w=52`, 리롤 소리 3번 |
| 9 | 콘솔 | 통과 | 전체 4,298줄: 게임 오류 0. `Error` 1건은 **내 테스트 스크립트**가 없는 `_LobbyManager`를 불러서 난 `LEA-2007`(게임 코드 아님). 경고 2건은 1차와 같은 `[LWA-3008] AlreadyExist : 'ATTACK'`(상태 'ATTACK' 이미 있음) |
| 10 | 빌드 | 통과 | refresh 뒤 `maker_build_logs` error 0 |

### 알림 빈도 (머리 위 글자 34번, 배너 16번)
| 구간 | 머리 위 글자 | 배너 |
|---|---|---|
| 오토 초반(스테이지 1~10, 04:26:34~04:29:49, 195초) | 15번 = 약 13초에 1번 | 5번 = 약 39초에 1번 |
| 오토 후반(메소 70대 유지, 14~20, 04:34:39~04:36:55, 136초) | 17번 = 약 8초에 1번 | 10번 = 약 14초에 1번 |
| 가장 붐빈 3초(04:36:21~24) | 3번('황금 진열!' 2번 + '공격') | 2번('황금 진열' 1초 간격 2번) |
- 판단: 초반은 스테이지당 1번꼴이라 시끄럽지 않다. 후반은 **황금 진열이 매 스테이지 터져서**(아래 이상 B) 같은 글자·배너가 반복되어 대박 느낌이 빨리 닳는다.

### 이상 발견
| 기호 | 심각도 | 내용 | 재현·근거 | 의심 위치 |
|:-:|:-:|---|---|---|
| A | 중 | **오토에서 클리어 무료 진열이 황금이면, 미룬 구매가 먼저 몰아 리롤을 해서 무료 금테 5장을 사지 않고 버린다.** 클리어 황금은 `ShopAutoBuyLater(false)`(skipBurst=false)로 미뤄지고, 1.5초 뒤 `ShopAutoBuyRun(false)`가 보유 ≥ 30이면 몰아 리롤부터 한다 → 금테 진열이 리롤로 사라짐. 이번엔 4번째 리롤에서 다시 황금이 떠서 손해는 리롤 4메소였지만, 연출이 1초 간격으로 두 번(배너·별 소리·머리 위 글자 2번) 나왔다 | 04:36:21 `shop gold open by=stage seq=7` → `deferred delay=1.5 skipBurst=false` → 04:36:22 `deferred run` → `shop reroll k=1 … gold=0` … `k=4` → `gold open by=reroll seq=8` | `TowerRunManager.ShopStageClear` 끝의 `self:ShopAutoBuyLater(false)`(11776줄 근처). 후보: 클리어 황금이면 `ShopAutoBuyLater(true)`(몰아 리롤 없이 구매만) |
| B | 중(설계 관찰) | **메소를 한 번 모으면 오토가 매 스테이지 황금 진열을 낸다.** 오토는 보유 ≥ 30이면 몰아 리롤(최대 15번, 남김 ≥ 12)하는데, 금테 카드는 1메소씩이라 다 사도 메소가 거의 안 줄고 이자(+5~7)가 계속 붙어 70대가 유지된다. 스테이지 14~20 동안 7번 연속 황금(seq 2~9, 8번). 흥정꾼(리롤 1메소)으로 15번 리롤 비용이 15뿐인 것도 한몫. 대박이 일상이 되어 목표 축 ① 도파민이 무뎌짐 | `shop auto buy meso=77/78/78/76/73/72/63 rerolls=4~15 burst=true gold=true` | `ShopAutoBuyRun` 몰아 리롤 조건(`GoldAutoBurstAt`·`GoldAutoKeep`), 금테 가격. 기획 판단 필요(예: 몰아 리롤에 쿨다운·스테이지 간격, 오토 남김을 이자 단계 기준으로) |
| C | 낮음 | **같은 프레임 알림은 마지막 것만 보여, 의미 있는 알림이 뜻 없는 한 단어에 가려진다.** 오토 구매 한 번에 '피스트 인레이지 습득'·'홀리 워터 습득' 등 4개가 나와도 마지막 능력치 카드 이름 '방어'/'공격'만 머리 위에 뜬다(34번 중 '공격'·'방어' 단독 13번) | 04:36:07 `head msg … 습득` 4줄 → `head msg 방어` | `ShopBuy` 능력치 카드 `SetEnhanceMsg(c.name)`(11502~11516줄). 후보: 능력치 카드는 알림 생략, 또는 습득 알림 우선 |

### 정상 확인
- 로비 입장 → 탑 → 전투 → 클리어 → 하단 상점 → 갈림길(붉은 길·보물·정예·스킬석 책·구역 축복) → 다음 스테이지, 20스테이지 끊김 없음.
- 오토 황금 진열 연출 9번 모두 금테 5장 + 별 소리 5개 + 대박 소리, 그 뒤 1.5초 미룬 구매. 미룬 구매와 스테이지 넘김 꼬임 없음.
- 자연 레벨업마다 가격 4로 초기화, 사이 구간 3·2 할인(초록).
- 붉은 길 포탈 새 그림(검은 네모 없음), 낮은 배너·설명 있는 배너 구분.
- 메소 계산·이자·붉은 길 2배·무료 리롤·흥정꾼 리롤 1메소, 직접 리롤 행운 막대 4 → 6 → 8.
- 돌파 상점(오토)·탐욕 구매·돌발 미션(Guard 성공)·보물 방, 게임 오류 0.

### 스크린샷
- `output/verification/integrated2/01_run_start_auto_on.png` — 판 시작, 1등급 카드, 메소 5
- `output/verification/integrated2/02_elite_portals_gold_leftover.png` — 정예 뒤 갈림길 3개, 오토 몰아 리롤 황금 뒤 남은 금테 엘릭서 1장
- `output/verification/integrated2/03_red_route_portal_new_art_manual_shop.png` — 붉은 길 포탈 새 그림, 오토 끄고 모은 메소 72 `+7`, 리롤 1메소
- `output/verification/integrated2/04_auto_gold_fx_mid_head_text_banner.png` — 오토 황금 진열 연출 중(금테 차오름, 배너·머리 위 글자)
- `output/verification/integrated2/05_auto_gold_fx_five_gold_cards.png` — 금테 5장 전부 보이는 순간(미룬 구매 전)

### 끝 상태
- Maker stop. 커밋 안 함. 코드 수정 없음.
- 저장에 남은 것: 판 입장 에너지 5 소모와 입장 층 기록(정상 흐름). 판을 끝내지 않아 결과 보상은 지급되지 않음.

## 2차 수정

(개발자 에이전트, 2026-12-10 04:40~04:50. 이상 A·C 수정 + Maker 확인. 저장 호출 0, 커밋 안 함, 끝나고 Maker stop.)

### 바꾼 곳 (`RootDesk/MyDesk/Tower/TowerRunManager.mlua`만)
| 이상 | 수정 |
|:-:|---|
| A | `ShopStageClear` 끝: 클리어 무료 진열이 황금이면 `ShopAutoBuyLater(false)` → `ShopAutoBuyLater(true)`(1.5초 뒤 **리롤 없이 금테 구매만**). 새 `_T.goldThisStage`: `ShopGoldOpened`에서 true, 스테이지 클리어 진열 직전에 false. `ShopAutoBuyRun`의 몰아 리롤 조건에 `_T.goldThisStage ~= true` 추가 → 황금을 한 번 본 스테이지는 오토가 더 굴리지 않는다(막히면 `[VRF] shop auto burst skip reason=goldThisStage`). |
| C | 새 `SetEnhanceMsgQuiet(msg)`(메시지 값·순번만 갱신, 머리 위 글자 없음, `[VRF] head msg quiet …`). `ShopBuy` 능력치 카드(탐욕 제외)가 이것을 쓴다 → '공격'·'방어'가 같은 순간의 습득·황금·돌파 알림을 덮지 않는다. 탐욕 카드는 그대로 '탐욕'. |

### Maker 확인 (플레이 1회, 디버그 판)
- 순서: refresh → 10초 → 빌드 오류 0 → 로그 비움 → play → 탑 이동 → `PickBless(1)` → `DebugStartFloor(1)`(저장·지급 없음) → `DebugGod(true)` → 서버 메모리 값만: `GoldStageChance=100`, `GoldTripleChance=0`, `GoldRainChance=0`, `Meso=45`, `AutoMode=true`. 화면 확인용으로 클라 `_BattleHUDLogic.ProcTextTime=5`(머리 위 글자 1초 → 5초, 메모리만, stop으로 원복).
- 스테이지 1~9 오토 클리어(클리어 황금 11번, 보유 45~86으로 늘 몰아 리롤 기준 30 이상).

| # | 확인 | 결과 | 근거 |
|:-:|---|---|---|
| 1 | 클리어 황금이면 리롤 0번 | 통과 | 미룬 구매 11번 모두 `deferred delay=1.5 skipBurst=true` → `shop auto buy … rerolls=0 burst=false`. `shop reroll k=` 0줄 |
| 2 | 금테 구매 로그 | 통과 | 매번 `shop buy gold slot=n cost=1` 3~5줄(예: 04:42:25 slot 3·2·1·4·5) |
| 3 | 연출 1번 | 통과 | `shop gold open by=stage` 11번, `by=reroll` 0번 — 스테이지당 황금 연출·배너 한 번. 화면 `2x_clear_gold_fx_once_before_buy.png`(금테 차오름 + 배너 '황금 진열', 구매 전) |
| 4 | 머리 위 알림이 '공격'에 안 가려짐 | 통과 | 능력치 카드는 모두 `head msg quiet 공격/방어`(머리 위 안 감). 예: 04:44:42 `head msg 어드밴스드 파이널 어택 습득` 뒤 `head msg quiet 방어` → 머리 위는 습득이 남음. 화면 `2x_clear_gold_buy_head_text_greed.png`(04:44:56 구매: 탐욕 → quiet 공격 → 탐욕, 머리 위 '탐욕' — '공격' 아님) |
| 5 | 빌드·콘솔 | 통과 | `maker_build_logs` error 0. 콘솔 `LEA-` 0건, `error` 0건, 서버 로그 1,581줄 전부 Info |

- 참고: 확인 도중 내 스크립트로 `ShopStageClear(false)`를 전투 중에 한 번 직접 불러, 그 직후 자연 클리어와 겹친 1건(`deferred run stage=4 from=3`)이 있다. 테스트 조작 탓이며 실제 흐름(클리어 → 1.5초 → 구매)과 무관.
- 남은 것: 이상 B(오토가 매 스테이지 황금을 내는 설계 문제)는 그대로. 이번 수정으로 클리어 황금 스테이지에서는 몰아 리롤이 없어져 B가 조금 줄 수 있으나 기획 판단은 별도.

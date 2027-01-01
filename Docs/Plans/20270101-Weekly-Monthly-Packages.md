> 최신 기준: 2027-01-01 · 상태: 구현함, Maker 빌드·화면 확인 전 (주간·월간 패키지)

# 주간·월간 패키지

## 1. 목표
사용자 요청(2027-01-01): 주간 3회·월간 1회 제한 패키지를 해금된 콘텐츠에 맞게 판다. 유물 열쇠 / 펫 / 캐릭터 성장 재화, 메소가 필요한 재화에는 메소도 함께 준다.

## 2. 상품
상품 표는 `Docs/Currency-Shop-Design.md` 7-1절, 최종 값은 `RootDesk/MyDesk/Data/ShopTable.csv`(W01~W03, T01~T03).
- 새 칸: `Kind2`·`Amount2` = 둘째 내용물(없으면 빈칸), `Limit` = 기간마다 살 수 있는 횟수. 다른 줄은 빈칸.
- Group을 `pkg`와 나눈 이유: `PkgEnergyCap`이 `pkg` 줄의 Amount를 에너지 최대치로 읽는다. 주간·월간을 `pkg`에 넣으면 에너지 최대치가 300이 된다.

## 3. 규칙
- 주 번호 = 한국 날짜 번호 ÷ 7 (`PlayerQuest.MissionKeys`와 같은 식, `DateTime.Elapsed` 기준일 0001-01-01이 월요일). 월 번호 = 연×100+월.
- 산 횟수 글에 기간 번호가 들어 있어, 지금 번호와 다르면 0회로 읽는다. 접속 중에 월요일이 되어도 따로 처리할 것이 없다.
- 해금 = 상점(`Shop`)이 열려 있고 표 `Unlock` 콘텐츠도 열림. 화면 목록과 서버 판정이 같은 함수(`PkgOpen`).
- 구매 순서(`PlayerRoster.DoShopPkgPeriod`): 해금 → 횟수 → 내용물 전부의 저장 불러오기 확인 → 레드 차감 + 횟수 기록 → 지급 → 저장. 중간에 기다림이 없다.
- 지급 실패: 하나도 못 줬으면 레드와 횟수를 모두 되돌린다. 일부만 줬으면 레드는 돌려주고 횟수는 남긴다(반복 무료 지급 방지).
- 지급은 기존 `ShopGrant`(열쇠 `AddTowerKeys`+`FlushRelics`, 뽑기권 `AddTickets`, 비약 `GiveBooks`, 메소 `AddGoldMeso`+`Flush`).

## 4. 저장
로스터 저장 문자열(`OrbisRosterV1`)의 추가 키. 옛 저장에는 키가 없고 0회로 읽는다.
- `pw=105711,W01:2,W03:1` (주간) · `pm=202701,T01:1` (월간)

## 5. 화면 (`ui/CharGachaUI` `Root/Pkg`)
- `List/PSeg/P1~P3` = [주간][월간][영구] 알약(180×40, 상점 탭과 같은 자리). 탭을 열면 [주간]부터.
- `List/PTime` = 초기화까지 남은 시간("3일 4시간" / "4시간 12분"). 누르면 툴팁. [영구]에서는 숨김.
- 카드 K01~K03은 그대로 쓰고 y만 0 → −24. 내용물이 한 가지면 칸 하나를 가운데에 둔다.
- 큰 그림은 이미 쓰는 재화 그림(원본 메이플 아이콘). 새 그림은 없다.
- 로비·탭에 상점용 빨간 점 규칙이 없어 새로 만들지 않았다.

## 6. 완료 조건
1. 빌드 오류 0건.
2. 옛 저장으로 접속 → `[VRF] shop loaded … pw= pm=` 빈 값, [주간] 카드 이름표 `3/3`.
3. W03 3번 구매 → 비약 +900·메소 +300,000·레드 −900, 이름표 `0/3` + SOLD OUT. 4번째는 `err_limit`이고 레드가 그대로.
4. T03 1번 구매 뒤 다시 사면 `err_limit`.
5. 레드 부족이면 `err_red`이고 횟수가 그대로.
6. Relic·Pet 해금 전에는 해당 카드가 없고 서버 구매는 `err_locked`.
7. 다시 접속해도 산 횟수가 남고, `DebugPkgPeriod("w")` 뒤에는 `3/3`.
8. [영구]의 3배·5배 카드가 전과 같다(그림·구성품·"1회 한정"·보유 표시·에너지 최대치).

## 구현 기록 (2027-01-01)
- 바꾼 파일: `Data/ShopTable.csv`, `Character/PlayerRoster.mlua`, `Shop/ShopUILogic.mlua`, `ui/CharGachaUI`.
- 새 속성: `PlayerRoster.PkgBuysW`·`PkgBuysM`(Sync), `ShopUILogic.PkgPageKeys`·`PkgLineW`·`PkgLineM`·`PkgKindColors`·`PkgIconRatios`·`PkgRewardRUID`·`PkgEnergyRUID`.
- 빌드: `.builder-work/pkg_period/build.cjs --write`(멱등, 안전 여백·겹침 검사). 구조 보기 `dump.cjs`.
- Maker 없이 확인한 것: 스크립트 진단 0건, CSV 검사 통과, 주·월 번호 식을 2020~2109년 날짜로 대조해 전부 일치, 화면 빌드 오류 0.
- 시험(서버 스크립트, `r` = 플레이어의 `script.PlayerRoster`): `r:DebugGiveRed(3000)` → `r:DoShopPkg("W03")` → `r:DebugPkgPeriod("w")`. `DebugPkgPeriod`는 기록의 기간 번호를 하나 앞으로 돌리므로 실제 초기화와 같은 길을 지난다.
- 한계: 레드 차감(로스터)과 열쇠·뽑기권·메소(각자 저장)는 저장 키가 달라, 저장 도중 서버가 꺼지면 어긋날 수 있다. 기존 상점 구매와 같은 조건이다.

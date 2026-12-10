> 최신 기준: 2026-12-09 · 상태: 테스트 결과 — 나이트로드 빌드 돌파 42개 기능 확인 (코드·표 수정 없음)

# 나이트로드 빌드 돌파 테스트 결과

## 0. 환경·방법
- play → 탑(OrbisTower) 이동 → 판 시작. 시험용으로 파티를 `DoSetParty("Hero","NightLord","Bishop")`로 바꿨다. 끝나고 `("Hero","Viper","Bishop")`로 되돌렸다.
- 판 시작 로그는 `slots run job=NightLord tier=3 lv=13 equip=N06,N07,N04,N30`, 고유 패시브 `PassiveLv=7`이다. 차수 3이라 분신 배율이 0보다 크다.
- 무적(`DebugGod`)과 오토를 켰다. 몬스터 체력은 실행 중 값만 바꿨다(표는 그대로, stop으로 원래대로).
- `n:DebugLearn("N06,N07,N10,N04,N30,N11,N15")`로 7스킬을 모두 배우게 했다.
- 빌드마다 `DebugClearBreaks` → `DebugGiveBreaks(빌드 목록)`로 돌파를 줬다(1 → 2 → 3 → 4 → 5 순서).
  - 비전서(N15)는 `StartSecretBook`로 바로 펼쳤다.
- 로그가 없는 수치형 돌파는 `n:Params(스킬)`의 값으로 확인했다.
- 오토 상점이 판 중간에 돌파를 하나 더 고를 수 있다. 빌드 4에서 N04_B1이 다시 붙은 것도 이 때문이다(`build pick NightLord:3 n=1 by N04_B1`, `ShopAutoBuy`). 게임 문제가 아니다.

## 1. 쉐도우 파트너·스로우 블래스팅 `Learned` 검사
- **상점에서 사기 전**: `Learned(N04)=false`, `Learned(N30)=false`, `partnerOn=false`, `PartnerMul()=0`. 분신 그림이 없다.
- **판 중간에 N04를 산 뒤** (`ShopBuySkill("N04")`): `Learned=true`, `PartnerMul()=0.5`. 0.5초 안에 `partnerOn=true`, `TowerPlayer.PartnerOn=true`가 됐다.
  - 화면에도 분신(검은 그림자)이 바로 나타났다(`partner_on.png`).
- 판단: 정상.

## 2. 돌파 42개

| OptionId | 빌드 | 결과 | 근거·메모 |
|---|---|---|---|
| N06_B3 마지막 표식 | 1 | 통과 | `Params(N06).markLast=1` |
| N07_B1 습격 낙인 | 1 | 통과 | `raid brand n=1/4` |
| N10_B3 수확 | 1 | 통과 | `harvest marks=4 bonus=80` |
| N10_B5 수확 순환 | 1 | 통과 | `harvest cd -4 left=9.4` |
| N04_B3 분신 표식 | 1 | 통과 | `partner mark full ch=40.0` |
| N30_B1 블래스팅 표식 | 1 | 통과 | `blast mark n=5` |
| N11_B1 독 표식 | 1 | 통과 | `toxin mark` |
| N15_B1 비전 표식 | 1 | 통과 | `book mark volley=1/4` |
| N06_B6 맹독 표창 | 2 | 통과 | `Params(N06).venom=1` |
| N07_B2 습격 맹독 | 2 | 통과 | `Params(N07).venom=4` |
| N07_B4 맹독 상한 | 2 | 통과 | `venomMaxAdd=5`, `venom cap=15 now=14` |
| N07_B5 치명 맹독 | 2 | 통과 | `fatal venom pct=18.0 stack=10` |
| N04_B6 분신 맹독 | 2 | 통과 | `partner venom skill N07 n=4`, `… basic` |
| N30_B5 블래스팅 맹독 | 2 | 통과 | `blast venom=1` |
| N11_B2 톡신 지속 | 2 | 통과 | `toxin dur=15.0` |
| N11_B4 맹독 강화 | 2 | 통과 | `venom pct=12 stack=10` |
| N11_B5 맹독 폭발 | 2 | 통과 | 톡신이 끝날 때 `venom burst at toxin end` (두 번) |
| N15_B5 독안개 비전서 | 2 | 통과 | `book venom n=1` (펼친 동안 계속) |
| N07_B6 그림자 동조 | 3 | 통과 | `shadow sync till=…`. 직후 분신 배율 `by=B1+B5+sync`, 0.95 → 1.15 |
| N10_B1 그림자 사계 | 3 | 통과 | `shadow season mul=1.00` (0.95×2의 상한 1.0) |
| N04_B1 분신 강화 | 3 | 통과 | `partner mul=0.65 base=0.5 by=B1` |
| N04_B4 두 번째 분신 | 3 | 통과 | `partner2 copy N15` 등 |
| N04_B5 그림자 군주 | 3 | 통과 | `shadow lord body=0.85 mul=0.95` (동조 중 1.15) |
| N30_B3 분신 블래스팅 | 3 | 통과 | `blast partner +1 partner`, `… basic` |
| N15_B2 비전서 분신 | 3 | 통과 | `book partner mul=1.15` |
| N15_B6 그림자 동조 | 3 | 통과 | `shadow sync till=…` (펼칠 때) |
| N06_B4 약점 사격 | 4 | 통과 | `expose sure crit last2 hits=4` |
| N06_B5 약점 포착 | 4 | 통과 | `expose catch crit=4` |
| N10_B2 처형자 | 4·5 | 통과 | `execute hp=330`. 몬스터 체력을 12%로 계속 맞춰 두고 확인했다 |
| N10_B4 약점 표적 | 4 | 통과 | `season expose` |
| N04_B2 분신 약점 | 4 | 통과 | `partner mul=0.75 by=B2`, B1과 함께면 0.90 |
| N30_B6 블래스팅 확정 치명 | 4 | 통과 | `blast sure crit hits=3` |
| N11_B6 톡신 치명 | 4 | 통과 | `toxin crit+10` |
| N15_B4 심판 | 4 | 통과 | `book verdict volley=8` |
| N06_B1 연속 투척 | 5 | 통과 | `Params(N06).hits=6` |
| N06_B2 재발동 | 5 | 통과 | `Params(N06).recast=35` |
| N07_B3 탄막 기습 | 5 | 통과(메모) | `raid barrage count=5 targets=0`. 아래 4-1 참고 |
| N10_B6 사계 연타 | 5 | 통과 | `Params(N10).hits=6` (기본 4) |
| N30_B2 블래스팅 연타 | 5 | 통과 | `blast hits=5` |
| N30_B4 빠른 블래스팅 | 5 | 통과 | `blast every=6` (기본 8) |
| N11_B3 톡신 탄막 | 5 | 통과 | `toxin barrage x2 hits=2` |
| N15_B3 비전 탄막 | 5 | 통과 | `book barrage +6` |

결과: 42개 모두 작동한다.
- 수치형 6개(N06_B1·B2·B3·B6, N07_B2, N10_B6)는 로그가 없어 `Params` 값으로 확인했다.
- 분신 배율 상한 1.2도 지켜진다. 가장 높았던 값은 B1+B5+동조로 1.15였다.

## 3. 이펙트 판단 (스크린샷: `output/preview/build_test/NightLord/`)
- **분신 등장**(`partner_on.png`): N04를 사자마자 나이트로드 옆에 검은 분신이 바로 나타난다. 정상.
- **그림자 동조 기운**(`sync_1.png`, `expose_4.png`)
  - 동조가 시작되면 나이트로드 자리에 붉은 연기 기운이 한 번 나온다.
  - 크기는 캐릭터 정도로 적당하다.
  - 다만 같은 순간 써든레이드·히어로 이펙트가 크게 겹쳐서, 기운이 캐릭터 뒤 층(`OrderInLayer −1`)에 있는지는 화면으로 분명히 가리지 못했다.
  - 코드상으로는 아바타 층 −1, 즉 캐릭터 뒤에 그린다.
- **독안개**(`mist_1.png`)
  - 비전서를 펼친 동안 몬스터 몸 높이에 보라·초록빛 덩어리가 겹친다.
  - 원본 4121054/mob(초록 수리검 원판)이 몬스터 머리 높이(`MonHeadY(e, 1.1)`)에 붙는다.
  - 크기는 몬스터와 비슷하다.
- **비전서 본체**(`mist_2.png`): 파티 머리 위에 큰 두루마리와 초록 원이 뜬다. 캐릭터를 가리지 않는다.
- **약점 노출 머리 위 표시**(`aura_expose*.png`, `expose_5~7.png`, `expose_loop*.png`)
  - `Expose()`를 서버에서 여러 번 직접 불러 8장을 찍었지만, 머리 위 붉은 원 표시를 화면에서 분명히 찾지 못했다.
  - 원인 1: 히어로(레이징 블로우 등)·비숍 이펙트가 화면을 거의 덮는다.
  - 원인 2: 로그와 스크린샷 시각을 맞추기 어려웠다(표시는 8초만 유지).
  - 코드상 위치는 몬스터 머리 높이의 1.1배다(`MonHeadY(e, 1.1)`).
  - 그런데 `PlayEffectAttached`에 정렬 옵션(`SortingLayer`·`OrderInLayer`)을 주지 않는다. 그래서 몬스터나 다른 이펙트 뒤에 묻힐 가능성이 있다.
  - 권장: 나이트로드만 둔 파티로 한 번 더 보거나, 표식처럼 앞 층 옵션을 줄 것.
- 판단: 분신·비전서·독안개는 위치와 크기 문제 없음. 약점 노출 표시는 미확인(가려짐 가능성 있음).

## 4. 따로 본 항목

### 4-1. 탄막 기습(N07_B3) 맞은 적 0명
- 로그가 `count=5 targets=0`이었다.
- 1타째가 맞은 적 수(`_T.raidTargets`)가 0으로 기록된 경우다. 대상이 이미 죽었거나 목록이 비었을 때 생긴다.
- 이때 `math.max(1, 0)=1`이 되어 배수 없이 타수만큼만 센다.
- 코드는 `nil`일 때만 대상 수로 대신 계산하고, `0`일 때는 그렇게 하지 않는다. 그래서 몬스터 교대 순간에는 보너스가 사라진다.
- 큰 문제는 아니다. 0도 `nil`처럼 처리하면 기획 의도("한 번에 최대 24")에 더 가깝다.

### 4-2. N05 다크 플레어 소환 피해 (`TickSummons` 일반화 뒤)
- 실행 중 값: `sk.pct=60 sk.hits=1 p.pct=60 p.hits=1 dmgMul=1 dmg=0 targets=3`.
- 일반화 뒤 식은 `(p.pct or sk.pct) × dmgMul × (1+dmg/100)`이고 타수는 `p.hits or sk.hits`다.
- 이전 식 `sk.pct × dmgMul × (1+dmg/100)`, 타수 `sk.hits`와 같은 값이 나온다. 효과 적용(`ApplyEffects(p)`)도 그대로다.
- 결론: 0.93초마다 적 3명에게 60% × 1타. 정상 범위이며 바뀐 것이 없다.
- 이번 판에서 N05는 배운 상태가 아니었다(`learned=false`). 그래서 실전 피해 숫자는 보지 않고 식과 실행 중 값으로 확인했다.

## 5. 오류
- 게임 코드 오류 없음. 빌드 로그도 Error 0건이다.
- 콘솔 오류 1건은 내 시험 스크립트 실수다.
  - 원문: `[LEA-2007] AttemptToIndex : 'a'을 인덱싱할 수 없습니다. 'a'은 nil입니다.` (`JobCombat.Params` ← `JobCombat.Cooldown` ← `MakerScript`)
  - `Cooldown()`에 스킬 표 대신 문자열 `"N10"`을 넣어서 생겼다. 게임 버그가 아니다.

## 6. 기획 피드백
1. **약점 노출 표시가 묻힐 수 있다.**
   - 정렬 옵션 없이 붙여서, 큰 이펙트가 많은 파티에서는 안 보인다.
   - 표식(`markSerial`)처럼 앞 층에 두거나 크기를 조금 키우는 것을 권한다.
2. **탄막 기습 0명 처리.** 위 4-1 참고.
3. **포 시즌(N10)이 기본 장착이 아니다.**
   - 차수 3 기본 장착(`N06,N07,N04,N30`)에 N10이 없다. 그래서 처형자·약점 표적·그림자 사계·사계 연타 같은 N10 돌파는 N10을 장착해야만 뜻이 있다.
   - 시험에서도 `DebugLearn`으로 N10을 넣어야 발동했다.
   - N10을 장착하지 않았으면 이 돌파 카드가 나오지 않는지 확인이 필요하다(등장 조건).
4. **그림자 사계(N10_B1)는 분신 배율이 높으면 의미가 줄어든다.**
   - `min(1, 배율×2)`라서 분신 강화·그림자 군주로 배율이 0.5를 넘으면 2배 효과가 거의 상한에 막힌다(이번 판 0.95 → 1.00).
   - 다른 분신 돌파와 같이 고르면 효과가 작다.
5. 무적·오토 상태라 실제 플레이 감각(분신 1.15배·맹독 15중첩의 체감)은 따로 봐야 한다.

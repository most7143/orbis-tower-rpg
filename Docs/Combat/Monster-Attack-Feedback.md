> 최신 기준: 2026-12-28 · 상태: 구현됨, Maker 실측 확인 전 (사용자 확정 "권장안으로")

# 몬스터 공격 연출 (돌진 + 캐릭터 피격 반응)

몬스터가 캐릭터를 때릴 때 "맞았다"는 느낌을 주는 화면 연출이다. **전부 화면에서만 움직이고, 서버의 자리·대열·사거리 판정·아바타 상태(StateComponent)는 바꾸지 않는다.**

## 1. 때리는 몬스터: 짧은 돌진
- 근접 몬스터가 공격 순간 캐릭터 쪽으로 `MobLungeDist`(0.4)를 `MobLungeOutSec`(0.09초)에 나갔다가 `MobLungeBackSec`(0.15초)에 제자리로 돌아온다. 공격 동작 그림이 없는 몬스터도 이 움직임으로 공격이 보인다.
- **근접 기준**: `MonsterTable.AttackRange` 1 이고 `Ranged` 가 아닌 몬스터(`TowerMonster.CanLunge`). 사거리 2 이상(784종 중 147종)·원거리·공중으로 뜬 보스는 돌진 없이 제자리 공격 + 맞는 쪽 피격 반응만. 걷는 중·넉백 중에도 돌진하지 않는다.
- 덩치(Scale)와 상관없이 같은 거리. 보스·정예도 같은 규칙.
- **방식**: 서버 `TowerMonster.ShowAttack(대상, 피해까지 시간)` 이 공격 동작을 재생하고 `LungeFx`(Multicast)로 화면에 알린다. 화면 쪽 `OnUpdate(delta)` → `TickLunge` 가 매 프레임 "서버가 준 자리 + 지금 밀린 만큼"으로 그리고, 끝나면 정확히 서버 자리로 돌린다. 서버의 몬스터 위치는 바뀌지 않으므로 자리 정렬(`WalkTo`)·사거리·대상 선택과 충돌하지 않는다. 도중에 서버가 자리를 바꾸면(걷기·넉백) 그 값을 새 기준으로 삼고, 쓰러져도 끝까지 돌아온다.
- **피해 시점**: 돌진이 가장 앞에 온 순간에 맞춘다.
  - 리더가 맞을 때(`TowerMonster.DoAttack`): 돌진하는 몬스터는 피해(엔진 타격 판정)를 `MobLungeOutSec` 만큼 늦춘다. 그 사이 스테이지가 끝났거나 몬스터 엔티티가 사라졌으면 피해 없음. 몬스터가 쓰러지기만 했으면 이미 낸 공격이라 피해는 들어간다.
  - 구성원이 맞을 때: 원래 `CompanionHitDelay`(0.35초) 뒤에 피해가 들어가므로 돌진 출발을 그만큼 늦춘다(0.35 − 0.09초 뒤 출발).
  - 빗나감(암흑)·수호 골렘이 대신 받을 때도 같은 돌진이 나온다.

## 2. 맞는 캐릭터: 피격 반응 (리더·구성원 모두)
`TowerPlayer.HurtReact`(화면 전용). 리더는 서버 `HandleHitEvent` → `HurtFx`(Client), 구성원은 받은 피해 숫자를 띄우는 `ShowTakenDamage` 안에서 부른다. 캐릭터마다 `HurtMinGap`(0.15초)에 한 번까지.

| 항목 | 방식 |
|---|---|
| 피격 이펙트 | 몸 위치(`HurtFxOffset` + 작은 흔들림)에 기본 공격용 원본 공용 히트 이펙트(`MeleeHitClips` 의 바이퍼 그림 두 장을 번갈아, 뒤집지 않음) |
| 붉은 깜빡임 | `AvatarRendererComponent:SetColor(1, t, t, 1)` (t = `HurtFlashTint` 0.45) → `HurtFlashSec`(0.1초) 뒤 원래 색. 판 안 장비 '역전'이 입힌 붉은 색이 있으면 그 색(`TowerPlayer.TintC`)으로 돌아간다 |
| 밀렸다 복귀 | 아바타 **몸 그림 엔티티의 로컬 위치만** 왼쪽으로 `HurtPushDist`(0.1) 밀었다가 `HurtPushSec`(0.12초) 안에 복귀(`DashVisual`, 스킬 돌진 연출 중이면 건너뜀). 캐릭터 엔티티 위치는 그대로 |
| 피격음 | `HurtSoundRUID` 가 있을 때만 화면 쪽에서 재생. **지금은 비어 있음** — 직접 올린 소리 중 캐릭터 피격에 맞는 것이 없다(공용 소리는 무음이라 못 씀) |

- 아바타 피격 동작(HIT 상태)은 쓰지 않는다(굳음 문제 재발 방지).
- 쓰러진 캐릭터·숨겨진 캐릭터는 반응하지 않는다.

## 3. 설정 (`Data/RunConfig.csv`, 표에 없으면 컴포넌트 속성 기본값)
| 키 | 기본 | 뜻 |
|---|---|---|
| `MobLungeOn` | 1 | 돌진 켬/끔 |
| `MobLungeDist` | 0.4 | 돌진 거리(월드 단위) |
| `MobLungeOutSec` | 0.09 | 나가는 시간 = 리더 피해 지연 |
| `MobLungeBackSec` | 0.15 | 돌아오는 시간 |
| `HurtFxOn` | 1 | 피격 반응 전체 켬/끔 |
| `HurtMinGap` | 0.15 | 캐릭터마다 최소 간격 |
| `HurtFlashSec` | 0.1 | 붉은 깜빡임 시간(0 = 끔) |
| `HurtFlashTint` | 0.45 | 붉은 정도(0 새빨강 ~ 1 원래 색) |
| `HurtPushDist` | 0.1 | 밀림 거리(0 = 끔) |
| `HurtPushSec` | 0.12 | 밀림 전체 시간 |
| `HurtSoundRUID` | (줄 없음) | 피격음 RUID. 줄을 추가하면 재생 |
| `HurtSoundVolume` | 0.6 | 피격음 크기 |

몬스터 쪽 값은 서버(`TowerMonster.LungeCfg`), 캐릭터 쪽 값은 화면(`TowerPlayer.HurtCfg`)이 표를 직접 읽는다(엔티티마다 한 번).

## 4. 확인 방법
- 로그: 서버 `[VRF] mob lunge m=... dx=-0.40 out=0.09 back=0.15 hitDelay=...`(맨 앞 몬스터의 첫 돌진마다 한 줄), 화면 `[VRF] mob lunge client m=...`, 화면 `[VRF] hurt fx <캐릭터> n=1..3 flash=0.10 push=0.10 sound=false`.
- 화면: 1층 판을 시작해 몬스터가 붙으면 ① 근접 몬스터가 왼쪽으로 튀어나왔다 돌아오는지 ② 맞은 캐릭터가 붉게 깜빡이며 살짝 밀리고 히트 이펙트가 뜨는지 ③ 사거리 2 몬스터는 제자리인지 ④ 스테이지가 끝난 뒤·몬스터가 죽은 뒤 자리가 어긋나 있지 않은지 ⑤ 구성원이 굳지 않는지.
- 끄고 비교: `MobLungeOn`·`HurtFxOn` 을 0으로.

## 5. 다음 단계 (미구현)
- 원거리 몬스터 발사체.
- 캐릭터 피격음(원본 소리를 골라 ogg 로 올린 뒤 `HurtSoundRUID` 줄 추가).

## 피해 숫자 자리·몬스터 이름표 (2026-12-31, 사용자 확정)
- **피해 숫자는 몬스터 머리(head) 좌표 바로 위**에 뜬다. 보통 판·심연·시뮬레이션 공통이다.
  - `TowerMonster.TickNumPos`(서버, 0.25초마다)가 `MonHeadX/Y` × 크기를 `NumX`·`NumY`로 동기화한다. 기본 공격 숫자는 `DamageSkinSpawnerComponent.DamageSkinOffset`, 스킬·지속 피해·MISS는 `TowerPlayer.NumAt`이 같은 자리를 쓴다.
  - 높이 조절: `TowerMonster.NumHeadGap`(0.3). `NumSkinBase`(0.88)는 데미지 스킨이 오프셋 0일 때 발에서 뜨는 높이를 잰 값이라 바꾸지 않는다.
  - 연타 숫자는 `TowerPlayer.NumRise`(0.54) 폭 안에서만 위로 어긋난다. 예전에는 발에서 1.7부터 시작해 7연타면 1.9 더 올라갔다.
  - 캐릭터가 받는 피해(보라색)는 리더와 동료가 같은 높이다.
- **몬스터 이름표는 띄우지 않는다.** 발밑 이름(`BattleHUDLogic.ShowMonsterName`)과 정예·황금 이름표(`TowerRunManager.ShowMonsterTag`)를 껐다. 정예·보스 이름은 상단 큰 체력바에 나온다.

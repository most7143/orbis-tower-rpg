# 전투 오류 수정 확인 결과 (2026-11-27)

## 환경
- Maker 플레이 멈춤 → `maker_refresh_workspace` → 빌드 로그 오류 0건(경고 60건은 기존 LWA-1110~1112) → 플레이.
- 로비에서 실제 흐름으로 입장: `_RegionSelectLogic:Open(1)` → `Enter()` (구역 선택 화면 → 1층 입장).
- 1층 1스테이지(일반) → 돌파 카드 2번 선택 → 갈림길 포탈 1번 → 1층 2스테이지(정예) 클리어까지 진행.
- 파티: 크루세이더(사거리 1), 클레릭/비숍(사거리 2), 해적(사거리 1). **사거리 3 직업은 없어서 3칸 위치 공격은 확인하지 못했다.**
- 확인용 로그(개수 제한)를 `TowerRunManager.mlua`에 넣음: `reach first`(7399행, 최대 30개), `first dmg`(5163행, 최대 20개), `dmg blocked outside zone`(5154행, 최대 10개), `front killed`(5224행, 최대 20개), `new front monster`(4298행, 최대 20개).
- 칸 경계(MonsterPos.x=-0.4, CellWidth=1): 1칸 x≤0.10, 2칸 ≤1.10, 3칸 ≤2.10(=피해 구역 끝 zoneX).

## A. 사거리 진입 판정 — 통과 (사거리 1·2)
- 사거리 판정(`CanReach`)은 경계를 넘는 그 프레임에 바로 참이 되고, 새 몬스터 첫 진입 때 기본 공격 대기(cd)도 0으로 비워진다.
```
[VRF] reach first actor=Companion monster=TowerMonster_1 x=1.08 cell=2 range=2 busy=false cd=0.00
[VRF] reach first actor=2037...(메인) monster=TowerMonster_1 x=0.10 cell=1 range=1 busy=false cd=0.00
[VRF] reach first actor=Companion monster=TowerMonster_7 x=1.09 cell=2 range=2 busy=false cd=1.78
```
- 실제 피해가 들어가는 위치는 진입 위치보다 조금 안쪽이다. 원인은 판정이 아니라 연출 시간이다: 공격 동작의 타격 시점(약 0.13~0.47초) + 비숍 발사체 비행 시간.
```
[VRF] hit apply reason=client seq=4 wait=0.330
[VRF] first dmg monster=TowerMonster_11 x=1.10 cell=2 zoneX=2.10 dmg=34   (비숍, 2칸 들어오자마자)
[VRF] first dmg monster=TowerMonster_1 x=-0.20 cell=1 zoneX=2.10 dmg=111
```
- 피해 구역 밖 피해 차단도 정상: `[VRF] dmg blocked outside zone x=4.68` (비숍 홀리 오브가 걸어오는 중인 몬스터에게 나감 → 무적 처리).
- 추가 수정 없음.

## B. 스킬 끝난 뒤 새 몬스터 급사 — 통과
- `hero carry` / `carry` 로그 0건 (1·2스테이지 전체).
- 새 몬스터가 1초 안에 죽는 경우는 모두 **이미 피해 구역 안(1~2칸)에 서 있던 다음 몬스터**가 히어로 연타(`HeroCombat.TickShots → ApplyHit`)의 남은 타격을 받은 경우다. 3칸 밖에서 죽은 몬스터는 없다.
```
[VRF] front killed monster=TowerMonster_2 life=0.05 x=-0.02 cell=1 lastDmg=210   (HeroCombat.ApplyHit)
[VRF] front killed monster=TowerMonster_6 life=0.02 x=1.08 cell=2 lastDmg=210
[VRF] front killed monster=TowerMonster_11 life=2.29 x=1.10 cell=2 (멀리서 새로 걸어온 몬스터는 정상 시간)
```

## C. 새 몬스터 디버프 — 통과
- 새 맨 앞 몬스터 23마리 모두 등장 순간 `burn=false stun=false vuln=false`.
```
[VRF] new front monster=TowerMonster_22 x=-0.11 cell=1 hp=39.0/39.0 burn=false stun=false vuln=false
```
- `burn on` 로그 0건(1층 파티에 화상 스킬 없음 → 화상 부여 경로 자체는 이번 판에서 실행되지 않음).
- 스크린샷: `output/verification/combat_new_monster_c.png` (2스테이지 전투 중, 새 몬스터 머리 위 상태 아이콘·화상 이펙트 없음).

## 돌파 카드 화면 (TarotUI) 실제 게임 스크린샷
- `output/verification/break_card_ingame_1.png` — 1스테이지 클리어 후 (남은 선택 2).
- `output/verification/break_card_ingame_2.png` — 2스테이지 클리어 후.

## 그 밖에 본 것 (고치지 않음)
1. 카드 화면 1번에서 "남은 선택 2" 글자가 가운데 카드 위쪽 테두리에 가려 반쯤만 보인다 (TarotUI 배치 — 이번 작업에서 화면 파일 수정 금지라 기록만).
2. 비숍 홀리 오브(`BishopCombat.ApplyCast → RollHolyHits → HolyOrb`)가 사거리 밖(x=4.68)에서 걸어오는 몬스터에게 발동돼 피해가 버려진다. 규칙상 정상(구역 밖 무적)이지만 오브 1발이 낭비된다.
3. 사거리 3 직업이 파티에 없으면 몬스터가 3칸(1.10<x≤2.10)을 지나는 동안 아무도 공격하지 못한다 — 설계대로.

## 남은 확인
- 사거리 3 직업(궁수·나이트로드 등)으로 3칸 진입 순간 판정.
- 화상·약화·빙결을 거는 직업으로 C 재확인 (이번 파티에는 해당 발동이 없었음).

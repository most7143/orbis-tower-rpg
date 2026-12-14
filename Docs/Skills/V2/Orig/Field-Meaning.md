> 최신 기준: 2026-12-08 · 상태: 참고 자료 — 원본 스킬 XML 필드 뜻 분석

# 원본 스킬 데이터 필드 뜻 (A단계 분석)

작성 2026-11-26 · 데이터 에이전트. 원본: `2026_KMS_v1.2.421/Packs/Skill/Skill/_root.xml`(약 10,900 스킬), 설명: `_Strings/Skill.xml`.
"근거"는 같은 필드를 가진 스킬을 비교한 결과다. 숫자 옆 (n)은 전체 원본에서 그 필드가 나온 횟수. **추정**이라고 쓴 것은 데이터 비교로 정한 것이고 클라이언트 코드로 확인한 것은 아니다.
대상 스킬 전체 값은 `skill_orig.json`(기계용)과 `RootDesk/MyDesk/Data/SkillOrigTable.csv`(표)에 있다. 맨 아래 부록 A(스킬별 x·y… 뜻), 부록 B(사거리 요약)는 `tools/gen_meaning.py`가 자동으로 만든다.

## 0. 좌표·단위 기본

| 항목 | 뜻 | 근거 |
|---|---|---|
| 좌표 단위 | px. MSW는 100px = 1 월드 단위 | 프로젝트 platform 규칙, 원본 그림 크기와 MSW 팩 클립 크기가 같음(Skill-FX-Tech §0) |
| 방향 | 원본 그림·범위는 **캐릭터가 왼쪽을 볼 때** 기준. x 음수 = 앞(공격 방향), y 음수 = 위 | 레이징 블로우 1121008 lt(-350,-220) rb(20,70) + 설명 "전방의 적 다수", 브랜디쉬 1101011 lt(-290,-180) rb(10,40) "눈 앞의 적". 주위 공격인 힐 2301002 는 lt(-225,-200) rb(225,200)으로 좌우 대칭 |
| `origin` (그림마다) | 그림 안에서 붙는 기준점(px). 시전 이펙트는 캐릭터 발밑, hit 는 몬스터 위치에 이 점을 맞춘다. MSW 피벗 = (origin.x/w, 1−origin.y/h) | 레이징 블로우 effect 4번 프레임 740×440, origin(375,293) → 캐릭터 중심에 큰 베기가 겹침(Skill-FX-Tech §1). 이번 업로드도 이 식으로 피벗을 넣었다 |
| `delay` (그림마다) | 그 프레임을 보여 주는 시간(ms). 비어 있으면 100ms 로 본다. 음수 delay 는 캐릭터 동작(Character) 쪽 타격 시점 표시이고 스킬 그림에는 거의 없다 | Skill-FX-Tech §0-1 (동작 음수 delay 합 = 타격 순간) |
| 빈 프레임 (1×1, `_outlink` 없음) | 그림 없이 시간만 차지하는 대기 프레임. 시작을 늦추는 용도 | 헤븐즈 도어 2321052 special 첫 프레임, 콤보 데스폴트 400011027 screen 21장. 업로드 때 4×4 투명 그림(`tools/blank4.png`)으로 넣었다 |
| `_outlink` | 실제 PNG 경로(`_Resources/` + 값 + `.png`). 다른 스킬 그림을 빌려 쓰는 경우도 있다 | 전 노드 공통 |
| `uol` (`target="../move/0"`) | 같은 스킬 안의 다른 프레임을 가리키는 링크(그림 재사용) | 4837개, 대상 스킬 49프레임. 추출 때 원래 그림으로 풀어서 기록 |

## 1. 그림 노드 (스킬 바로 아래)

| 노드 | 뜻 | 그리는 곳 | 근거(비교 스킬) |
|---|---|---|---|
| `effect` | **시전 이펙트**(캐릭터 앞 층) | 캐릭터 발밑 origin 에 붙임, 캐릭터를 따라감 | 거의 모든 공격 스킬(4546). 레이징 블로우 18f/930ms |
| `effect0`, `effect1`… | 시전 이펙트의 **추가 층**. 번호는 층 순서일 뿐 용도 고정 아님. 보통 `z=-1`(캐릭터 뒤), `fix=1`이면 시전 위치에 고정 | 시전 위치 | 인사이징 1121015 effect0(z-1, fix1, 22f), 레이지 업라이징 1121052 effect0(z-1,fix1)+effect1(fix1), 가이디드 애로우 400031000 effect1~6(화살 6발 각각) |
| `effect/<이름>` (overlay, front 등) | 같은 effect 안에서 층을 나눈 묶음. `type=overCharacter` 면 캐릭터 위 | 캐릭터 | 1140005 effect/overlay type=overCharacter |
| `hit/0`, `hit/1`… | **적중 이펙트**(몬스터 맞은 자리). 번호는 변형(타수별·무작위). `hit/randomHit=1`이면 무작위로 하나 고름 | 맞은 몬스터 위치(몸 중앙 부근), 고정 | 3463개. 바람의 시 3101005 hit/0·1, 가이디드 애로우 hit/1~3 |
| `hit2` | 두 번째 종류 적중 이펙트(다른 판정 범위 `lt2/rb2` 쪽) | 몬스터 | 피스트 인레이지 5121007: hit/0(10f) + hit2(6f), lt2/rb2 따로 있음 |
| `ball` | **발사체 그림**(날아가는 것). 하위가 `ball/0, front, rear`처럼 나뉘면 앞·뒤 층 | 시전 위치 → 대상까지 이동, 루프 | 289개. 엔젤레이 2321007 ball 8f(292×108), 에너지 볼트 2001008 ball, 애로우 플래터 3111013 ball(z3, width120, height18), 피스트 인레이지 5121007 ball/0·front·rear |
| `flipBall` | 반대 방향(오른쪽 볼 때)용 발사체 그림 | ball 과 같음 | 애로우 플래터 3111013 flipBall(z3) — 곡사 화살이라 좌우 그림이 다름 |
| `shootobj` | **신형 발사체 정의**(5차·VI 스킬). `info`(시작 위치 start, 판정 bodyWH, startDelay), `moveList`(경로 점 pos, 속도 v, accel), `layerList/b1·c1·e1`(그림: b=몸통, c=?, e=끝/소멸로 추정) | 시작점에서 경로를 따라 이동 | 오라 블레이드 1111016(layerList/b1, info/useUpWhenMaxMobCount), 풍마수리검 400041020(b1·c1·e1), 피스메이커 400021070(b1), 엔젤레이 VI 2341000(s1·b1) |
| `affected` | **대상(아군·자신)에게 붙는 버프 이펙트**, 1회 | 받는 캐릭터 몸에 붙임(`pos`로 위치) | 657개. 힐 2301002, 홀리 매직쉘 2311009 affected 10f, 타임 리프 5121010 |
| `affected0` | affected 뒤 층(보통 z-1) | 받는 캐릭터 | 홀리 매직쉘 affected0, 리저렉션 2321006 affected0 |
| `affected/1~7` | 결과별 버프 표시(번호 = 결과) | 자신 | 럭키 다이스 5111007 affected/1~7 = 주사위 눈 1~7 (설명 "1 : … 6 : …") |
| `repeat`, `repeat0` | **유지 중 반복 루프**(버프·보호막·키다운 동안). `repeatIdx` = 몇 번째 프레임부터 반복 | 캐릭터에 붙임 | 홀리 매직쉘 repeat 15f, 프레이 400021003 repeat(repeatIdx=8), 블리딩 톡신 4121054 repeat |
| `end`, `end0` | 유지형이 **끝날 때** 1회 | 캐릭터 | 에너지 버스트 400051011 end |
| `special`, `special0~3` | 스킬별 특수 그림(콤보 구슬, 분신 몸, 늦게 나오는 큰 이펙트 등). 뜻은 스킬마다 다름 → 부록 A·스킬 설명으로 판단 | 스킬마다 | 어드밴스드 콤보 1120003 special(repeat12), 헤븐즈 도어 2321052 special(빈 대기 후 등장), 빅뱅 2321001 special/0~2(충전 단계) |
| `special/<동작이름>` | 캐릭터 **분신·잔상의 몸 그림**(동작별) | 캐릭터 옆 | 쉐도우 파트너 4111002 special/stand1·prone·jump·sit·dead…, 실루엣 미라주 400031053 special/prone·jump·sit |
| `mob` | **몬스터에게 붙는 상태 표시**(디버프·표식). `pos=2`가 대부분, `repeat=1`이면 상태 동안 반복 | 몬스터 몸(`pos` 위치) | 418개. 스카링 소드 1111003 mob(pos2, repeat1 = 자상), 블리딩 톡신 mob, 쇼다운 챌린지 4121017 mob |
| `tile/0`, `tile/1`, `tile/2…` | **바닥 설치형**. 0 = 등장(1회), 1·2… = 유지 루프 변형. `tile/repeat` = 가로 반복 개수 | 발판 위 고정 | 홀리 워터 2321015 tile/0+1+2, 홀리 파운틴 2311011 tile/0(repeat 24), 제네시스 2321008 tile/0~5(기둥 6개) |
| `prepare` / `keydown` / `keydownend` | **키다운 스킬**의 준비 / 누르는 동안 루프 / 뗄 때. 노드에 `action`(캐릭터 동작 이름)과 `time`(ms) | 캐릭터 | 폭풍의 시 3121020 prepare 9f·keydown 11f·keydownend 4f, 애로우 플래터 3111013, 하울링 피스트 400051070 |
| `summon/<상태>` | **소환수 그림**(summoned 등장, stand/fly 대기, attack1 공격, die 소멸, hit 피격). `summon/attack1/info`에 소환수 공격 범위(range lt/rb, mobCount, attackAfter) | 소환 위치 | 바하뮤트 2321003, 피닉스 3111005, 다크 플레어 4111007, 애로우 일루전 3221014 |
| `screen` | **화면 전체 연출**(필드를 덮음, `coverField=1`). 하위에 `video`가 있으면 동영상 | 화면 고정 | 콤보 데스폴트 400011027 screen 48f, 전함 노틸러스 5121013 screen 34f, 에너지 버스트 400051011 screen |
| `screen/video` | 동영상(길이만 기록, **추출 데이터에 파일 없음**) | — | 리버레이트 넵투누스 5141500, 홀리 어드밴트 2341500, 생사여탈 4141500, 어센던트 셰이드 3141500, 헤이메이커 5141507 |
| `frameEffect/<n>/pre·loop·end` | 시간차로 나오는 연출 묶음(시작·반복·끝) | 스킬마다 | 홀리 어드밴트 2341500 |
| `afterimage/<무기>/<동작>` | 무기 휘두름 잔상(근접 판정 lt/rb 포함) | 캐릭터 | 트리플 스로우 4111010 afterimage/swordOL, 애로우 봄 80004000 afterimage/bow/shoot1 |
| `mode/0`, `mode/1` | 모드 전환형 표시(퀴버 카트리지 화살 종류) | 캐릭터 | 퀴버 카트리지 3101009 mode/0·1 |
| `icon`, `iconMouseOver`, `iconDisabled`, `icon1~` | 스킬 아이콘(기본·마우스오버·비활성·단계별) | UI | 럭키 다이스 icon1~5 |
| `number/iconN`, `number2/iconN` | **버프 아이콘 위 중첩 숫자**(1~99, 120) | UI | 발할라 1121054 number/icon1~99, 엑스트라 퀴버 카트리지 3141009 number2. 전투 연출 아님 → 업로드 보류 |

## 2. 그림 노드 안의 속성

| 속성 | 들어가는 노드 | 뜻 | 근거 |
|---|---|---|---|
| `z` (프레임) | 모든 프레임 | 그 프레임 정렬값. 거의 0 (effect 72,162/72,300). 노드 단위 z와 따로 쓰임 | 전체 집계 |
| `z` (노드) | effect·effect0·affected0·special0·ball·repeat | **캐릭터 대비 층**. 음수 = 캐릭터 뒤(−1, −2 는 더 뒤), 0 = 기본(앞), 양수 = 더 앞(3~5: 다른 이펙트 위). `effect0`의 z=-1이 대부분 | effect0 z-1 대다수(인사이징·엔젤레이·빅뱅), 애로우 플래터 ball z3(화살이 다른 그림 위), 잔영의 시 400031020 effect·repeat·special z4, 피스메이커 affected z-2, 쇼다운 챌린지 effect z-2(뒤에 큰 표식) |
| `useZ` | hit·effect0·special0 | 노드 z 값을 실제로 적용하라는 표시(1). 없으면 z 무시로 추정 | hit/0 에 useZ=1·z=1 쌍이 1801회(레이징 블로우 제외 대부분) |
| `fix` / `fixed` | effect·effect0·keydownend | **시전 위치에 고정**(캐릭터가 움직여도 그 자리에 남음) | 인사이징 effect0 fix1(바닥 균열이 남음), 플래시 슬래시 1101014 effect fix1, 프레이 400021003 effect fixed1 |
| `noFlip` | effect | 좌우 반전하지 않음 | 쉐도우 파트너 4111002 effect |
| `fixAlpha`, `blendMode`, `maskMode` | effect | 투명도 고정 / 합성 방식(가산 등) | 라이트닝 폼 400051002 effect1 blendMode1 |
| `startDelay` | effect·screen·ball·tile | 시전 후 그 노드를 늦게 시작(ms) | 헤이메이커 screen startDelay 410 |
| `repeat` | special·mob·tile/0·affected | special·mob: 1=상태 동안 반복 / tile/0: 가로 반복 개수 / special 12: 반복 횟수로 추정 | 스카링 소드 mob repeat1, 홀리 파운틴 tile/0 repeat24, 어드밴스드 콤보 special repeat12 |
| `repeatIdx` | repeat·special·affected | 반복을 시작할 프레임 번호(앞부분은 1회만 재생) | 프레이 repeat repeatIdx8, 리저렉션 affected repeatIdx22 |
| `pos` | mob·affected·hit | **붙일 위치**. mob 은 2 가 249/304 로 대부분(머리 위·몸 위쪽으로 추정), 1 = 몸 중앙(아이스 패닉 계열), 3 = 발밑/바닥 고정(소울 페네트레이션 "지면에 고정")으로 추정 | mob pos 분포 2:249, 1:44, 3:9 |
| `randomHitOrigin` | hit | **적중 이펙트 위치를 ±n px 흔듦**(여러 타 겹침 방지) | 슬래시 블러스트 1001005 hit/0 20, 레이징 블로우 25, 쿼드러플 스로우 30 |
| `randomHitAngle` (+ `randomHitAngleRange`) | hit | 적중 이펙트를 무작위 각도로 회전 | 레이징 블로우 hit/0 randomHitAngle1, 엔젤레이 |
| `randomHitOriginX/Y` | hit | x·y 따로 흔드는 폭 | 10001244 등 |
| `delayShowDamage` / `hitAfter` / `delayedTime` | hit | 데미지 숫자·적중 이펙트를 늦게 띄움(ms) | 0001075 delayShowDamage 270·hitAfter −270 |
| `onlyOnce` | hit | 여러 타라도 이펙트는 1번만 | 11111029 hit/5 |
| `width`, `height` | ball | **발사체 판정 크기**(px) | 애로우 플래터 ball width120 height18 (그림 184×40 보다 작음) |
| `radius` | ball·flipBall | 원형 판정 반지름 | 400051039 ball radius 25 |
| `speed`, `count`, `randomAngleRange` | ball | 발사 속도·개수·퍼짐 각도 (원본 전체에 1회만 있음) | 2141504 ball speed50 count200 |
| `start` | ball·shootobj/info | 발사 시작 위치(캐릭터 기준 px) | 80004464 ball start(−88,−32), 2341000 shootobj/info start |
| `v`, `accel`, `pos` (shootobj/moveList) | shootobj | 경로 점마다 위치·속도(v)·가속 | 101141507 moveList/p3/1 pos(−600,150) v50 |
| `bodyWH` | shootobj/info | 신형 발사체 판정 가로×세로 | 101141507 bodyWH(200,200) |
| `action`, `time` | prepare·keydown·keydownend | 그동안 재생할 캐릭터 동작 이름과 시간(ms) | 101110101 prepare whirlWind_pre 180 |
| `a0`, `a1` (프레임) | 일부 프레임 | 프레임 시작·끝 투명도(0~255) → 페이드 | 1221023 effect a0 255 a1 200 |
| `head`, `lt`, `rb` (프레임) | summon·effect 프레임 | 프레임별 머리 위치·몸 판정 상자 | summon/stand 프레임 lt/rb 5407회 |

## 3. common (수치, 레벨 공식)

공식에서 `x` = 스킬 레벨, `u(a)` = 올림, `d(a)` = 내림. 표의 값은 `maxLevel`(만렙)으로 계산했다. `log10(x)` 같은 공식(5차 강화 계열)은 계산하지 않고 원문을 그대로 두었다(`ignoreMobpdpR`, `bdR` 일부).

| 필드 | 뜻 | 근거 |
|---|---|---|
| `maxLevel` | 만렙 | 전 스킬 |
| `mpCon` / `hpCon` | MP / HP 소모 | 설명 "MP #mpCon 소비" |
| `damage` | 1타 데미지 % | "#damage% 데미지로" |
| `attackCount` | 타수(한 대상에 몇 번) | "#attackCount번 공격" |
| `mobCount` | 최대 대상 수 | "최대 #mobCount명의 적" |
| `bulletCount` | 발사 개수(표창·화살 수, 타수 역할) | 쿼드러플 스로우 4121013 "표창 #bulletCount개 소비, … 4번 공격" |
| `bulletConsume` | 소비하는 탄 수 | 4101013 |
| `lt` / `rb` | **공격 범위 상자** 왼쪽 위 / 오른쪽 아래 (캐릭터 발밑 기준, 왼쪽 볼 때) | §0 근거 |
| `lt2/rb2`, `lt3/rb3` | 두 번째·세 번째 판정 상자(추가타·다른 hit) | 피스트 인레이지 5121007 lt2(−550,−100) rb2(−50,40) + hit2 |
| `range` | **사거리(px)** — lt/rb 없이 앞 방향 거리만 쓰는 원거리·발사체 | 엔젤레이 2321007 range 500 "전방을 향해 발사", 폭풍의 시 3121020 range 400 |
| `finalattackrange` | 파이널 어택이 닿는 거리 | 애로우 플래터 1000 |
| `time` | 지속시간(초) | 스카링 소드 1111003 "#time초 동안 지속" |
| `subTime` | 부가 효과 지속시간 또는 간격(초·ms 섞임, 스킬마다 다름) | 애로우 플래터 subTime 120 (설치 화살 발사 간격 ms 로 추정) |
| `cooltime` / `cooltimeMS` | 재사용 대기(초 / ms) | "재사용 대기시간 #cooltime초" |
| `prop` / `subProp` | 발동 확률 % | 스카링 소드 "#prop%의 확률로" |
| `x y z w u v s q t` (+`2,3…`) | **스킬마다 뜻이 다른 범용 값**. 부록 A 에서 설명 문장으로 스킬별 뜻을 확인 | 레이징 블로우 x=강화 데미지·y=강화 타수, 애로우 플래터 u=설치 시간·v=설치 화살 데미지, 홀리 워터 u·w·q·z 전부 다른 뜻 |
| `damPlus` | 다른 스킬 데미지 %p 증가(패시브 효과) | 레이징 블로우 "오라 블레이드의 데미지 #damPlus%p 증가" |
| `attackDelay` | 공격 후 다음 행동까지 지연(ms) | 1001010 510 |
| `ballDelay`, `ballDelay1~3` | 발사체 발사 지연(ms, 순번별) | 브랜디쉬 1101011 ballDelay0·ballDelay1 420 (추정: 각 타 발사 시점) |
| `bulletSpeed`, `speed` | 탄속 / 이동속도(원본 40회·119회, 대상 5직업 공격 스킬에는 없음) | 135001018 bulletSpeed 200 |
| `cancelableTime`, `updatableTime` | 동작을 끊을 수 있는 시점 / 재입력 갱신 가능 시점(ms) | 쿼드러플 스로우 cancelableTime 210 |
| `forceCon` | **데몬 직업 포스(DF) 소모량**. 대상 5직업에는 없음 | 100001273 등 데몬 스킬 105회 |
| `indiePad`, `indieDamR`, `indieCr`… | 다른 버프와 따로 합산되는 능력치(공격력·데미지%·치명%) | 스카링 소드 "공격력 #indiePad 증가" |
| `bdR`, `ignoreMobpdpR`, `cr`, `pdR`, `damR`, `mhpR`, `expR`… | 보스 데미지%, 방어율 무시%, 크리티컬 확률%, 방어력%, 데미지%, 최대HP%, 경험치% | 럭키 다이스 5111007 "크리티컬 확률 #cr%… 데미지 #damR%… 경험치 #expR%" |
| `dot`, `dotTime`, `dotInterval` | 도트 데미지 % / 지속 / 간격 | 블리딩 톡신 |
| `dummyStr*` | 설명 문장 숫자 표시용(실제 계산 값 아님으로 추정) | 100001008 dummyStr 175 |

## 4. info (스킬 성격 표시)

| 필드 | 뜻 (추정) | 근거(대상 스킬) |
|---|---|---|
| `type` | 스킬 분류 번호. **1** = 근접·특수 동작 공격(오라 블레이드·레이지 업라이징·애로우 플래터·써머솔트 킥), **2** = 원거리 발사(에너지 볼트·엔젤레이·럭키 세븐·쿼드러플 스로우·폭풍의 시), **10** = 근접 일반 공격·일부 버프(슬래시 블러스트·레이징 블로우·홀리 매직쉘), **11** = 키다운(래피드 스로우·하울링 피스트), **12** = 돌진·특수 이동(콤보 데스폴트·퓨리어스 차지), **31** = 회복·설치 회복(힐·홀리 파운틴), **33** = 소환(바하뮤트·피닉스·다크 플레어), **50~53** = 버프·패시브(발할라·스티뮬레이트·파이널 어택) | 대상 129개 분포(부록 비교) |
| `areaAttack` | 범위 공격(lt/rb 상자 안 전부) | 레이징 블로우·애로우 플래터 |
| `magicDamage` | 마법 데미지 | 비숍 공격 스킬 |
| `piercing` | 관통 | 엔젤레이 2321007 |
| `rapidAttack` | 연사(키다운 반복 발사) | 애로우 플래터·폭풍의 시 |
| `knockbackLimit` | 넉백을 n% 줄임/제한 | 애로우 플래터·폭풍의 시 80 |
| `rectBasedOnTarget` | 범위 상자를 대상 기준으로 잡음 | 7개 |
| `invincible` | 시전 중 무적 | 피스트 인레이지 5121007 |
| `massSpell`, `finalAttack`, `movingAttack`, `pushTarget`, `chargingSkill`, `casterMove`, `rushToPoint` | 파티 버프 / 파이널 어택 / 이동하며 공격 / 밀어내기 / 차지 / 시전자 이동 / 지점 돌진 | 이름 그대로, 대상 각 1~6개 |

## 5. 그 밖의 연출 노드 (스킬 바로 아래)

| 노드 | 뜻 | 근거 |
|---|---|---|
| `trembleEffect` {force, time, delay, reduction, remote} | **화면 흔들림("포스")**. `force` = 세기(1~30), `time` = 지속 ms, `delay` = 시작 ms, `reduction` = 감쇠 비율(1 = 그대로, 0.85 = 점점 약해짐) | 인사이징 1121015 force7/720ms, 레이지 업라이징 1121052 force12/900ms, 인사이징 VI 1141008 delay360·force7 |
| `trembleEffectList/0,1…` | 흔들림 여러 번(시간순) | 전함 노틸러스 5121013 (0ms force1 1080ms 약진동 + 720ms force12), 생사여탈 4141500 force30 두 번, 헤이메이커 5141507 4단 |
| `multiAttackInfo/n/attackTime` | **다단 공격 타격 시각**(ms, 앞 타와의 간격). `x`가 있으면 그 타가 쓰는 하위 스킬 ID | 리버레이트 넵투누스 5141500 (2220ms 첫 타 → 120ms 간격, 4번째부터 5141502), 에너지 버스트 400051011 720 → 90 간격 |
| `effectFlash` | 화면 전체를 색으로 깜빡/어둡게(프레임별 delay·alpha·color) | 콤보 데스폴트·써든레이드·하울링 피스트 |
| `waveEffectInfo` | 화면 물결(충격파) 왜곡: pos, strength, delay, duration, distance | 홀리 어드밴트·생사여탈·어센던트 셰이드·헤이메이커 |
| `finalAttack/<스킬ID>/n` | 이 스킬 뒤에 붙는 파이널 어택 스킬과 무기별 동작 번호 | 히어로 공격 스킬 → 1100002, 보우마스터 → 3100001, 바이퍼 → 5120021 |
| `holding`, `alertTime`, `origin`, `preloadEff` | 시전 중 붙잡힘(궁극기), 경고 시간(ms), 원점 기준 연출, 이펙트 미리 불러오기 | 궁극기(스피릿 칼리버·생사여탈·어센던트 셰이드·리버레이트 넵투누스) |
| `weapon`, `weapon2~5`, `subWeapon` | 쓸 수 있는 무기 종류 번호 | 대부분 |
| `skillList`, `changeSkill`, `psd`, `psdSkill` | 연결된 스킬 목록 / 바뀌는 스킬 / 패시브로 강화되는 스킬 | 대부분 |

## 6. B단계가 바로 쓸 규칙 요약

1. **발사체**: `ball`(또는 `shootobj/layerList/b1`)이 있으면 그 클립을 날린다. 없으면 기본 발사체. 대상 스킬 중 ball 있음: B01 에너지 볼트, B06 엔젤레이, A02 애로우 봄, A05 애로우 플래터(+flipBall), A06 폭풍의 시, A25 폭풍의 시 VI, N21 윈드 탈리스만, V24·V28 피스트 인레이지(ball/0·front·rear). shootobj 있음: H07 오라 블레이드, B14 피스메이커, B22 엔젤레이 VI, N12 래피드 스로우, N14 풍마수리검, N20 슈리켄 버스트, A01 애로우 블로우. (나이트로드 표창 그림은 스킬이 아니라 소비 아이템 쪽)
2. **발사체 속도**: 대상 스킬 원본에 탄속 값이 없다(ball/speed는 원본 전체 1회). `range`(px)와 프레임 합계로 정하거나 공용 기본 속도를 쓴다.
3. **적중 이펙트**: `hit/0`(여러 개면 타수 순서 또는 `randomHit`), 위치는 몬스터 몸 중앙 + `randomHitOrigin` px 흔들기 + `randomHitAngle` 회전.
4. **층**: 노드 z<0 → 캐릭터 뒤, 0 → 앞, ≥3 → 다른 이펙트 위. `fix=1` → 시전 위치 고정.
5. **사거리 변환**: 앞 거리 = `-lt.x` 또는 `range` (부록 B). 1칸 폭은 프로젝트 기준으로 B단계가 정한다.
6. **흔들림**: `trembleEffect(List)`의 force·time·delay 를 MSW 카메라 흔들기로 옮긴다(force 1~30 → Scale 비례).
7. **다단 타이밍**: `multiAttackInfo` 가 있으면 그 attackTime 순서대로 타격.

<!-- 자동 생성 -->

## 부록 A. 스킬별 수치 뜻 (설명 문장 #키 근거, 만렙 값)

`_Strings/Skill.xml` 의 `h`(레벨 설명) 문장에 `#키`로 들어간 자리를 그대로 잘라 붙였다. 같은 x·y·u·v… 라도 스킬마다 뜻이 다르므로 이 표로 확인한다. 문장에 안 나오는 키는 "설명 없음".

- **H01 슬래시 블러스트** (1001005 슬래시 블러스트): `mpCon`=6 «MP #mpCon 소비, #damage%»; `damage`=335 «MP #mpCon 소비, #damage% 데미지로 최대 #mob»; `mobCount명의`=? «소비, #damage% 데미지로 최대 #mobCount명의 적을 공격 / MP를 소»
  - 설명 없음: `mobCount`=6, `attackCount`=1, `lt`=(-285,-145), `rb`=(10,30)
- **H02 브랜디쉬** (1101011 브랜디쉬): `mpCon`=16 «MP #mpCon 소비, #mobCount»; `mobCount명의`=? «MP #mpCon 소비, #mobCount명의 적을 #damage% 데»; `damage`=280 «on 소비, #mobCount명의 적을 #damage% 데미지로 #attack»; `attackCount번`=? «nt명의 적을 #damage% 데미지로 #attackCount번 공격 / 눈 앞의 적 여»
  - 설명 없음: `mobCount`=6, `attackCount`=2, `ballDelay`=0, `ballDelay1`=420, `lt`=(-290,-180), `rb`=(10,40), `q`=120, `q2`=120
- **H03 패닉** (1111003 스카링 소드): `mpCon`=20 «MP #mpCon 소모, #time초 동안»; `time초`=? «MP #mpCon 소모, #time초 동안 지속 지속 중 공격»; `indiePad`=30 «#time초 동안 지속 지속 중 공격력 #indiePad 증가, 적에게 공격 적중»; `prop`=100 «iePad 증가, 적에게 공격 적중 시 #prop%의 확률로 #v초 동안»; `v초`=? «게 공격 적중 시 #prop%의 확률로 #v초 동안 지속되는 자상을 새»
  - 설명 없음: `time`=200, `v`=20
- **H04 코마** (1111003 스카링 소드): `mpCon`=20 «MP #mpCon 소모, #time초 동안»; `time초`=? «MP #mpCon 소모, #time초 동안 지속 지속 중 공격»; `indiePad`=30 «#time초 동안 지속 지속 중 공격력 #indiePad 증가, 적에게 공격 적중»; `prop`=100 «iePad 증가, 적에게 공격 적중 시 #prop%의 확률로 #v초 동안»; `v초`=? «게 공격 적중 시 #prop%의 확률로 #v초 동안 지속되는 자상을 새»
  - 설명 없음: `time`=200, `v`=20
- **H05 인레이지** (1120010 인레이지): `pdR`=25 «최종 데미지 #pdR%, 크리티컬 데미지»; `criticaldamage`=22 «종 데미지 #pdR%, 크리티컬 데미지 riticaldamage% 증가»
  - 설명 없음: `mobCount`=3
- **H06 인사이징** (1121015 인사이징): `mpCon`=36 «MP #mpCon 소비, #mobCount»; `mobCount명의`=? «MP #mpCon 소비, #mobCount명의 적에게 #damage%의»; `damage`=400 «n 소비, #mobCount명의 적에게 #damage%의 데미지로 #attac»; `attackCount번`=? «명의 적에게 #damage%의 데미지로 #attackCount번 공격, 일반 몬스터 공격»; `nbdR`=50 «번 공격, 일반 몬스터 공격 시 데미지 #nbdR% 증가»
  - 설명 없음: `mobCount`=8, `attackCount`=4, `lt`=(-380,-310), `rb`=(120,50)
- **H07 오라 블레이드** (1111016 오라 블레이드): `mpCon`=55 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=180 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 검기 발사 오라»; `u`=180 «블레이드의 일반 몬스터 공격 시 데미지 #u%p 증가 재사용 대기시간»; `cooltime초`=? «데미지 #u%p 증가 재사용 대기시간 ooltime초»
  - 설명 없음: `mobCount`=8, `attackCount`=5, `attackDelay`=120, `cooltime`=7
- **H08 레이징 블로우** (1121008 레이징 블로우): `mpCon`=40 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage% 데»; `damage`=320 «소비, 최대 #mobCount명의 적을 #damage% 데미지로 #attack»; `attackCount번`=? «nt명의 적을 #damage% 데미지로 #attackCount번 공격하고 마지막 공격은»; `c강화`=? «공격하고 마지막 공격은 크리티컬 판정 강화 레이징 블로우# : #x»; `x`=387 «티컬 판정 강화 레이징 블로우# : #x%의 데미지로 #y번 공격»; `y번`=? «레이징 블로우# : #x%의 데미지로 #y번 공격, 마지막 두 번의»; `damPlus`=70 «패시브 효과 : 오라 블레이드의 데미지 #damPlus%p 증가]»
  - 설명 없음: `attackCount`=4, `mobCount`=8, `lt`=(-350,-220), `rb`=(20,70), `y`=4
- **H09 레이지 업라이징** (1121052 레이지 업라이징): `mpCon`=200 «MP #mpCon 소비, #mobCount»; `mobCount명의`=? «MP #mpCon 소비, #mobCount명의 적에게 #damage%»; `damage`=560 «n 소비, #mobCount명의 적에게 #damage% 데미지로 #attack»; `attackCount번`=? «t명의 적에게 #damage% 데미지로 #attackCount번 공격 재사용 대기시간 #»; `cooltime초`=? «ackCount번 공격 재사용 대기시간 ooltime초»
  - 설명 없음: `attackCount`=8, `mobCount`=10, `cooltime`=10, `lt`=(-420,-600), `rb`=(100,20)
- **H10 발할라** (1121054 발할라): `mpCon`=300 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 적의 어떠한 공격에»; `indiePad`=50 «보 최대치로 완충 버프 지속 중 공격력 #indiePad, 크리티컬 확률 #ind»; `indieCr`=30 «격력 #indiePad, 크리티컬 확률 #indieCr%, 상태 이상 내성 #x»; `x`=100 «률 #indieCr%, 상태 이상 내성 #x, 모든 속성 내성 #y%»; `y`=100 «상태 이상 내성 #x, 모든 속성 내성 #y% 증가 일정 시간마다 최»; `mobCount명의`=? «내성 #y% 증가 일정 시간마다 최대 #mobCount명의 적을 #damage%의»; `damage`=520 «간마다 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 검격 #w개씩»; `w개씩`=? «#attackCount번 공격하는 검격 #w개씩 발생, 검격은 최대 #u»; `u2회까지`=? «하는 검격 #w개씩 발생, 검격은 최대 #u2회까지 발생하며 검격이 모두 발»; `cooltime초`=? «더 이상 발생하지 않음 재사용 대기시간 ooltime초»
  - 설명 없음: `time`=30, `cooltime`=120, `z`=167, `w`=3, `mobCount`=6, `u2`=12, `attackCount`=2
- **H11 에픽 어드벤쳐** (1121053 에픽 어드벤쳐): `mpCon`=100 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 데미지 #indie»; `indieDamR`=10 «Con 소비, #time초 동안 데미지 #indieDamR% 증가 재사용 대기시간»; `cooltime초`=? «ndieDamR% 증가 재사용 대기시간 ooltime초»
  - 설명 없음: `time`=60, `cooltime`=120
- **H12 소드 오브 버닝 소울** (400011001 소드 오브 버닝 소울): `mpCon`=350 «MP #mpCon 소비, 시전 시 콤보를»; `cr`=50 «마다 적을 공격, 추가 크리티컬 확률 r% #일반 상태# : #t»; `일반`=? «을 공격, 추가 크리티컬 확률 r% #일반 상태# : #time초»; `time초`=? «리티컬 확률 r% #일반 상태# : #time초 동안 지속, 최대 #mo»; `mobCount명의`=? «태# : #time초 동안 지속, 최대 #mobCount명의 적을 #damage%의»; `damage`=470 «지속, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격 #고정 상태# :»; `고정`=? «데미지로 #attackCount번 공격 #고정 상태# : #dummyS»; `dummyStr4초`=? «ckCount번 공격 #고정 상태# : #dummyStr4초 동안 지속, 최대 #du»; `dummyStr3명의`=? «#dummyStr4초 동안 지속, 최대 #dummyStr3명의 적을 #s2%의 데미지로»; `s2`=252 «속, 최대 #dummyStr3명의 적을 #s2%의 데미지로 #dummy»; `dummyStr2번`=? «yStr3명의 적을 #s2%의 데미지로 #dummyStr2번 공격 재사용 대기시간 #»; `x초`=? «ummyStr2번 공격 재사용 대기시간 #x초»
  - 설명 없음: `time`=20, `x`=120, `w`=420, `attackCount`=12, `mobCount`=8, `dummyStr2`=6, `dummyStr3`=8, `dummyStr4`=120
- **H13 콤보 데스폴트** (400011027 콤보 데스폴트): `mpCon`=500 «MP #mpCon, 최대 #mobCount»; `mobCount명의`=? «MP #mpCon, 최대 #mobCount명의 적을 #damage%의»; `damage`=880 «on, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격, 시전 동작 중 무»; `cooltime초`=? «, 시전 동작 중 무적 재사용 대기시간 ooltime초»
  - 설명 없음: `cooltime`=25, `attackCount`=14, `mobCount`=15, `x`=2, `lt`=(-690,-350), `rb`=(520,190)
- **H14 소드 일루전** (400011124 소드 일루전): `mpCon`=700 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=275 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 참격 #x회 발»; `x회`=? «#attackCount번 공격하는 참격 #x회 발동 후 #w%의 데미지»; `w`=550 «unt번 공격하는 참격 #x회 발동 후 #w%의 데미지로 #y번 공격»; `y번`=? «참격 #x회 발동 후 #w%의 데미지로 #y번 공격하는 폭발 #z회 발»; `z회`=? «#w%의 데미지로 #y번 공격하는 폭발 #z회 발동 콤보 어택 활성화»; `time초`=? «회 발동 콤보 어택 활성화 중 사용 시 #time초 동안 #u개의 콤보 카운»; `u개의`=? «활성화 중 사용 시 #time초 동안 #u개의 콤보 카운터가 증가시키는»; `cooltime초`=? «최종 데미지와 합 적용 재사용 대기시간 ooltime초»
  - 설명 없음: `cooltime`=30, `x`=12, `mobCount`=8, `attackCount`=4, `y`=5, `z`=5, `time`=8, `u`=6
- **H15 콤보 인스팅트** (400011073 콤보 인스팅트): `mpCon`=1000 «터가 1개라도 있어야 사용 가능, MP #mpCon 소비, #time초 동안»; `time초`=? «사용 가능, MP #mpCon 소비, #time초 동안 지속 콤보 카운터로»; `t`=13 «보스 몬스터 공격 시 데미지, 공격력 #t% 증가 콤보 카운터가 충»; `x`=50 «#t% 증가 콤보 카운터가 충전될 확률 #x% 감소 공간의 상처#»; `c공간의`=? «콤보 카운터가 충전될 확률 #x% 감소 공간의 상처# : 일정 시간마다»; `mobCount명의`=? «c공간의 상처# : 일정 시간마다 최대 #mobCount명의 적을 #damage%의»; `damage`=400 «간마다 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 균열 #s회 발»; `s회`=? «#attackCount번 공격하는 균열 #s회 발동 영혼의 잔흔#»; `c영혼의`=? «Count번 공격하는 균열 #s회 발동 영혼의 잔흔# : 스피릿 칼리버»; `dummyStr`=870 «: 스피릿 칼리버에 적중된 모든 적에게 #dummyStr%의 데미지로 공격 공간의»; `cooltime초`=? «콤보 카운터 충전 불가 재사용 대기시간 ooltime초»
  - 설명 없음: `time`=20, `cooltime`=120, `mobCount`=6, `attackCount`=6, `s`=3
- **B01 에너지 볼트** (2001008 에너지 볼트): `mpCon`=24 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=78 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격»
  - 설명 없음: `lt`=(-120,-75), `rb`=(120,75), `range`=340, `mobCount`=4, `attackCount`=4, `u`=420, `x`=100, `w`=5
- **B02 홀리 애로우** (2301005 홀리 애로우): `mpCon`=36 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적에게 #damage%의»; `damage`=185 «비, 최대 #mobCount명의 적에게 #damage%의 데미지로 #attac»; `attackCount번`=? «명의 적에게 #damage%의 데미지로 #attackCount번 공격 / 성스러운 화살을»
  - 설명 없음: `mobCount`=4, `attackCount`=3, `lt`=(-440,-130), `rb`=(-20,20)
- **B03 샤이닝 레이** (2311004 샤이닝 레이): `mpCon`=45 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage% 데»; `damage`=254 «소비, 최대 #mobCount명의 적을 #damage% 데미지로 #attack»; `attackCount번`=? «nt명의 적을 #damage% 데미지로 #attackCount번 공격, #prop% 확률»; `prop`=60 «미지로 #attackCount번 공격, #prop% 확률로 #time초 동»; `time초`=? «Count번 공격, #prop% 확률로 #time초 동안 기절»
  - 설명 없음: `attackCount`=4, `mobCount`=6, `time`=5, `lt`=(-250,-230), `rb`=(250,140), `hcTime`=1, `hcProp`=5
- **B04 홀리 매직쉘** (2311009 홀리 매직쉘): `mpCon`=70 «MP #mpCon 소비, 최대 HP의 #z»; `z`=50 «MP #mpCon 소비, 최대 HP의 #z% 회복, #time초 동»; `time초`=? «on 소비, 최대 HP의 #z% 회복, #time초 동안 마법의 보호막 생성»; `x번의`=? «막 생성. 보호막이 유지되는 동안 최대 #x번의 피해를 방어 최대 HP의»; `w`=10 «비율로 피해를 입히는 공격에 피격 시 #w% 피해 감소 발동 시 #»; `y초`=? «에 피격 시 #w% 피해 감소 발동 시 #y초 동안 보호막 재생성 및»
  - 설명 없음: `time`=15, `x`=15, `y`=80, `cooltime`=90, `lt`=(-400,-300), `rb`=(400,300), `hcHp`=20, `s`=1
- **B05 트라이엄프 페더** (2311015 트라이엄프 페더): `mpCon`=150 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 지속 지속 중 자신»; `w초`=? «중 자신이 직접 공격하는 스킬 적중 시 #w초 동안 적을 찾아 #dam»; `damage`=230 «스킬 적중 시 #w초 동안 적을 찾아 #damage%의 데미지로 #attac»; `attackCount번`=? «적을 찾아 #damage%의 데미지로 #attackCount번 공격하는 천사의 날개 깃»; `bulletCount개`=? «Count번 공격하는 천사의 날개 깃털 #bulletCount개 생성 날개 깃털 재생성»; `u2초`=? «nt개 생성 날개 깃털 재생성 대기시간 #u2초 재사용 대기시간 oo»; `cooltime초`=? «생성 대기시간 #u2초 재사용 대기시간 ooltime초»
  - 설명 없음: `time`=120, `u`=3000, `cooltime`=60, `attackCount`=4, `bulletCount`=4, `w`=5, `u2`=3
- **B06 엔젤레이** (2321007 엔젤레이): `mpCon`=56 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage% 데»; `damage`=182 «소비, 최대 #mobCount명의 적을 #damage% 데미지로 #attack»; `attackCount번`=? «nt명의 적을 #damage% 데미지로 #attackCount번 공격하고 나를 포함한 파»; `hp`=8 «를 포함한 파티원의 HP를 최대 HP의 #hp% 만큼 회복»
  - 설명 없음: `range`=500, `mobCount`=1, `attackCount`=14, `x`=6, `t`=1, `y`=30, `u`=240, `w`=240
- **B07 빅뱅** (2321001 빅뱅): `mpCon`=50 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage% 데»; `damage`=480 «소비, 최대 #mobCount명의 적을 #damage% 데미지로 #attack»; `attackCount번`=? «nt명의 적을 #damage% 데미지로 #attackCount번 공격 일반 몬스터 공격»; `nbdR`=50 «t번 공격 일반 몬스터 공격 시 데미지 #nbdR% 증가»
  - 설명 없음: `attackCount`=4, `mobCount`=10, `lt`=(-300,-230), `rb`=(300,160)
- **B08 바하뮤트** (2321003 바하뮤트): `mpCon`=120 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 바하뮤트 소환 바하»; `mobCount명의`=? «초 동안 바하뮤트 소환 바하뮤트는 최대 #mobCount명의 적을 #damage%의»; `damage`=170 «뮤트는 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격»
  - 설명 없음: `time`=600, `mobCount`=3, `attackCount`=3
- **B09 인피니티** (2320004 인피니티): `x초마다`=? «#x초마다 기본 HP, MP의 #s»; `s`=10 «#x초마다 기본 HP, MP의 #s% 회복 최종 데미지 #m»; `mdR`=91 «HP, MP의 #s% 회복 최종 데미지 #mdR% 증가»
  - 설명 없음: `x`=5
- **B10 헤븐즈 도어** (2321052 헤븐즈 도어): `mpCon`=500 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage% 데»; `damage`=670 «소비, 최대 #mobCount명의 적을 #damage% 데미지로 #attack»; `attackCount번`=? «nt명의 적을 #damage% 데미지로 #attackCount번 공격, 동시에 주위 파티»; `cooltime초`=? «번 무시하는 버프 지급 재사용 대기시간 ooltime초 버프를 받은 파티원은 #»; `time초`=? «cooltime초 버프를 받은 파티원은 #time초 동안 헤븐즈 도어의 버프»
  - 설명 없음: `attackCount`=8, `mobCount`=15, `cooltime`=60, `lt`=(-550,-550), `rb`=(550,130), `time`=600
- **B11 어드밴스드 블레스** (2321005 어드밴스드 블레스): `mpCon`=52 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 공격력 #x, 마력»; `x`=30 «Con 소비, #time초 동안 공격력 #x, 마력 #y, 방어력 #»; `y`=30 «#time초 동안 공격력 #x, 마력 #y, 방어력 #z, 최대 H»; `z`=550 «동안 공격력 #x, 마력 #y, 방어력 #z, 최대 HP #indie»; `indieMhp`=750 «마력 #y, 방어력 #z, 최대 HP #indieMhp, 최대 MP #indie»; `indieMmp`=750 «대 HP #indieMhp, 최대 MP #indieMmp 증가, MP 소비량 #m»; `mpConReduce`=20 «#indieMmp 증가, MP 소비량 #mpConReduce% 감소»
  - 설명 없음: `time`=240, `u`=550, `v`=300, `w`=300
- **B12 프레이** (400021003 프레이): `mpCon`=1000 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 데미지 #indie»; `indieDamR`=100 «Con 소비, #time초 동안 데미지 #indieDamR%, 최종 데미지 #ind»; `indiePMdR`=33 «지 #indieDamR%, 최종 데미지 #indiePMdR% 증가 재사용 대기시간»; `cooltime초`=? «ndiePMdR% 증가 재사용 대기시간 ooltime초»
  - 설명 없음: `cooltime`=120, `time`=30
- **B13 엔젤 오브 제미니** (400021032 엔젤 오브 제미니): `mpCon`=1000 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 쌍둥이 천사 최대»; `x회`=? «, #time초 동안 쌍둥이 천사 최대 #x회 소환 가능 스킬 사용 시»; `mobCount명의`=? «트 소환 천사 등장 시 각 천사가 최대 #mobCount명의 적을 #damage%의»; `damage`=231 «천사가 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 연속 공격, 천사 재등장»; `t초`=? «t번 연속 공격, 천사 재등장 대기시간 #t초 두 천사의 공격을 모두»; `dummyStr`=280 «두 천사의 공격을 모두 맞은 적에게는 #dummyStr%의 데미지로 #dummy»; `dummyStr2번`=? «적에게는 #dummyStr%의 데미지로 #dummyStr2번 공격하는 추가 응징 발생»; `cooltime초`=? «격하는 추가 응징 발생 재사용 대기시간 ooltime초»
  - 설명 없음: `time`=60, `x`=30, `cooltime`=120, `mobCount`=4, `attackCount`=5, `t`=0.1, `dummyStr2`=8
- **B14 피스메이커** (400021070 피스메이커): `mpCon`=350 «MP #mpCon 소비, 일정 시간마다 최»; `mobCount명의`=? «#mpCon 소비, 일정 시간마다 최대 #mobCount명의 적을 #damage% 데»; `damage`=770 «간마다 최대 #mobCount명의 적을 #damage% 데미지로 #attack»; `attackCount번`=? «nt명의 적을 #damage% 데미지로 #attackCount번 공격 한명의 적에게는 최»; `dummyStr회까지만`=? «Count번 공격 한명의 적에게는 최대 #dummyStr회까지만 공격, 신성한 빛 적중»; `hp`=45 «함한 파티원의 HP를 비숍 최대 HP의 #hp% 만큼 회복, 1명당 1»; `s회`=? «1회 회복 가능, 최대 회복 가능 횟수 #s회 신성한 빛# : 최대»; `c신성한`=? «복 가능, 최대 회복 가능 횟수 #s회 신성한 빛# : 최대 #q명의»; `q명의`=? «횟수 #s회 신성한 빛# : 최대 #q명의 적을 #dot%의 데미지»; `dot`=770 «신성한 빛# : 최대 #q명의 적을 #dot%의 데미지로 #z번 공격»; `z번`=? «대 #q명의 적을 #dot%의 데미지로 #z번 공격 재사용 대기시간 #»; `cooltime초`=? «데미지로 #z번 공격 재사용 대기시간 ooltime초»
  - 설명 없음: `mobCount`=6, `attackCount`=4, `attackDelay`=120, `cooltime`=10, `y`=350, `s`=6, `u`=3, `q`=15, `z`=12, `dummyStr`=3
- **B15 디바인 퍼니시먼트** (400021086 디바인 퍼니시먼트): `mpCon`=1000 «MP #mpCon 소비, #dummyStr»; `dummyStr초`=? «MP #mpCon 소비, #dummyStr초 동안 키다운 가능 최대»; `mobCount명의`=? «ummyStr초 동안 키다운 가능 최대 #mobCount명의 적을 #damage%의»; `damage`=670 «가능 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 연속 공격 키다운 중 최»; `s5`=50 «해를 입히는 공격을 포함한 피격 데미지 #s5% 감소 재사용 대기시간»; `cooltime초`=? «데미지 #s5% 감소 재사용 대기시간 ooltime초»
  - 설명 없음: `mobCount`=6, `attackCount`=10, `cooltime`=120, `updatableTime`=4000, `attackDelay`=180, `lt`=(-570,-380), `rb`=(40,30), `dummyStr`=4
- **N01 럭키 세븐** (4001344 럭키 세븐): `mpCon`=14 «MP #mpCon 소비, 표창 #bulle»; `bulletConsume개`=? «MP #mpCon 소비, 표창 #bulletConsume개 소비, #mobCount»; `mobCount명의`=? «창 #bulletConsume개 소비, #mobCount명의 적을 #damage% 데»; `damage`=110 «e개 소비, #mobCount명의 적을 #damage% 데미지로 #attack»; `attackCount번`=? «nt명의 적을 #damage% 데미지로 #attackCount번 공격»
  - 설명 없음: `lt`=(-300,-145), `rb`=(10,5), `mobCount`=5, `bulletConsume`=2, `attackCount`=3, `cancelableTime`=210
- **N02 드레인** (21101005 드레인): `mpCon`=20 «MP #mpCon 소비, 자신이 직접 공격»; `x`=1 «접 공격하는 스킬 적중 시 최대 HP의 #x% 회복 [패시브 효과 :»; `mhpR`=10 «x% 회복 [패시브 효과 : 최대 HP #mhpR% 증가]»
- **N03 트리플 스로우** (4111010 트리플 스로우): `mpCon`=20 «MP #mpCon 소비, 표창 #bulle»; `bulletCount개`=? «MP #mpCon 소비, 표창 #bulletCount개 소비, #damage%»; `damage`=290 «표창 #bulletCount개 소비, #damage% 데미지로 3번 공격 /»
  - 설명 없음: `bulletCount`=3, `x`=90, `y`=90, `cancelableTime`=120
- **N04 쉐도우 파트너** (4111002 쉐도우 파트너): `mpCon`=64 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 모든 공격에 최종»; `x`=70 «me초 동안 모든 공격에 최종 데미지의 #x%로 추가 타격을 하는 그»
  - 설명 없음: `time`=200
- **N05 다크 플레어** (4111007 다크 플레어): `mpCon`=100 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 거대한 수리검 소환»; `mobCount명의`=? «거대한 수리검 소환 일정 간격마다 최대 #mobCount명의 적을 #damage%의»; `damage`=360 «격마다 최대 #mobCount명의 적을 #damage%의 데미지로 공격»
  - 설명 없음: `mobCount`=3, `time`=60, `subTime`=930
- **N06 쿼드러플 스로우** (4121013 쿼드러플 스로우): `mpCon`=26 «MP #mpCon 소비, 표창 #bulle»; `bulletCount개`=? «MP #mpCon 소비, 표창 #bulletCount개 소비, #damage%»; `damage`=443 «표창 #bulletCount개 소비, #damage% 데미지로 4번 공격 /»
  - 설명 없음: `bulletCount`=4, `x`=90, `y`=30, `cancelableTime`=210
- **N07 써든레이드** (4121016 써든레이드): `mpCon`=290 «MP #mpCon 소비, 표창 1개 소비,»; `mobCount명의`=? «pCon 소비, 표창 1개 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=314 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격, 일반 몬스터 공격»; `x`=178 «번 공격, 일반 몬스터 공격 시 데미지 #x%p 증가 재사용 대기시간»; `cooltime초`=? «데미지 #x%p 증가 재사용 대기시간 ooltime초»
  - 설명 없음: `mobCount`=15, `attackCount`=7, `cooltime`=30, `cancelableTime`=210, `lt`=(-400,-350), `rb`=(400,250), `attackDelay`=540
- **N08 쇼다운 챌린지** (4121017 쇼다운 챌린지): `mpCon`=50 «MP #mpCon, 표창 #bulletCo»; `bulletConsume개`=? «MP #mpCon, 표창 #bulletConsume개 소비 최대 #mobCou»; `mobCount명의`=? «#bulletConsume개 소비 최대 #mobCount명의 적을 #damage%의»; `damage`=605 «소비 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하며 도발 도발당한»; `time초`=? «ount번 공격하며 도발 도발당한 적은 #time초 동안 부딪히지 않는»; `c부딪히지`=? «도발 도발당한 적은 #time초 동안 부딪히지 않는 상태 지속#, 획득»; `x`=5 «지속#, 획득 경험치 및 아이템 드롭률 #x% 증가, 보스 몬스터일»; `w`=24 «몬스터일 경우 효과 절반으로 감소 이후 #w%의 데미지로 #z번 공격»; `z번`=? «절반으로 감소 이후 #w%의 데미지로 #z번 공격하는 수리검 #u개»; `u개`=? «w%의 데미지로 #z번 공격하는 수리검 #u개 생성, 수리검은 마크 오»; `u2`=50 «경우 두 번째 수리검부터 최종 데미지 #u2% 감소, 일반 몬스터 공»; `w2`=200 «% 감소, 일반 몬스터 공격 시 데미지 #w2% 증가 수리검 재생성 대»; `s2초`=? «#w2% 증가 수리검 재생성 대기시간 #s2초»
  - 설명 없음: `mobCount`=6, `attackCount`=2, `bulletConsume`=3, `cancelableTime`=210, `time`=140, `y`=5000, `nbdR`=200, `lt`=(-480,-220), `rb`=(5,40), `u`=6, `z`=6, `s2`=5
- **N09 다크 사이트** (4001003 다크 사이트): `mpCon`=5 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 그림자에 몸을 숨김»; `cooltime초`=? «었을 때 회피한 횟수당 재사용 대기시간 ooltime초 적용, 최대 #y번까지»; `y번까지`=? «기시간 ooltime초 적용, 최대 #y번까지 중첩»
  - 설명 없음: `time`=200, `speed`=0, `x`=1, `hcCooltime`=15, `cooltime`=3, `y`=5, `w2`=20
- **N10 포 시즌** (4121052 포 시즌): `mpCon`=300 «MP #mpCon 소비, 표창 1개 소비,»; `mobCount명의`=? «pCon 소비, 표창 1개 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=358 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격 재사용 대기시간 #»; `cooltime초`=? «ackCount번 공격 재사용 대기시간 ooltime초 [패시브 효과 : 마크»; `damPlus`=100 «효과 : 마크 오브 나이트로드의 데미지 #damPlus%p 증가]»
  - 설명 없음: `mobCount`=8, `attackCount`=7, `cooltime`=14, `cancelableTime`=210, `lt`=(-300,-330), `rb`=(300,80)
- **N11 블리딩 톡신** (4121054 블리딩 톡신): `mpCon`=200 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 공격력 #indie»; `indiePad`=50 «Con 소비, #time초 동안 공격력 #indiePad 증가 공격 시 #prop»; `prop`=100 «공격력 #indiePad 증가 공격 시 #prop% 확률로 매 초 #dot»; `dot`=2000 «가 공격 시 #prop% 확률로 매 초 #dot% 데미지가 #dotTim»; `dotTime초`=? «p% 확률로 매 초 #dot% 데미지가 #dotTime초 동안 유지되는 출혈 효과»
  - 설명 없음: `dotInterval`=1, `dotTime`=3, `time`=90
- **N12 래피드 스로우** (400041059 래피드 스로우): `mpCon`=1000 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=858 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 그림자 표창을»; `t초`=? «ckCount번 공격하는 그림자 표창을 #t초 동안 연속 투척한 후 최»; `z명의`=? «창을 #t초 동안 연속 투척한 후 최대 #z명의 적을 #u%의 데미지로»; `u`=1980 «안 연속 투척한 후 최대 #z명의 적을 #u%의 데미지로 #v번 공격»; `v번`=? «최대 #z명의 적을 #u%의 데미지로 #v번 공격하는 거대 그림자 표»; `v2초`=? «거대 그림자 표창으로 마무리 사용 시 #v2초 동안 다크 사이트 상태»; `u2`=300 «피어 발동 중 연속 투척 공격의 데미지 #u2%p 증가 공격 중 최대»; `s5`=50 «해를 입히는 공격을 포함한 피격 데미지 #s5% 감소 재사용 대기시간»; `cooltime초`=? «데미지 #s5% 감소 재사용 대기시간 ooltime초»
  - 설명 없음: `cooltime`=120, `attackCount`=5, `updatableTime`=2400, `t`=2.4, `attackDelay`=120, `time`=120, `q`=3, `z`=10, `v`=13, `mobCount`=8, `v2`=4
- **N13 쉐도우 스피어** (400041008 쉐도우 스피어): `mpCon`=1000 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 쉐도우 스피어 및»; `damage`=792 «공격 시 그림자 창 생성 그림자 창은 #damage%의 데미지로 #attac»; `attackCount번`=? «그림자 창은 #damage%의 데미지로 #attackCount번 공격하며, 그림자 창이»; `dummyStr번째로`=? «ckCount번 공격하며, 그림자 창이 #dummyStr번째로 발동하는 경우 거대한 그»; `q`=1848 «동하는 경우 거대한 그림자 창으로 변해 #q%의 데미지로 #y번 공격»; `y번`=? «그림자 창으로 변해 #q%의 데미지로 #y번 공격, 한명의 적에게는»; `dummyStr2번까지만`=? «로 #y번 공격, 한명의 적에게는 최대 #dummyStr2번까지만 그림자 창 발생 쉐도우»; `nbdR`=25 «든 공격은 일반 몬스터 공격 시 데미지 #nbdR% 증가 재사용 대기시간»; `cooltime초`=? «미지 #nbdR% 증가 재사용 대기시간 ooltime초»
  - 설명 없음: `cooltime`=60, `time`=30, `attackCount`=2, `y`=6, `dummyStr`=6, `dummyStr2`=75
- **N14 풍마수리검** (400041020 풍마수리검): `mpCon`=800 «MP #mpCon 소비, 표창 1개 소비,»; `mobCount명의`=? «표창 1개 소비, 일정 주기마다 최대 #mobCount명의 적을 #damage%의»; `damage`=676 «기마다 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 거대 수리검 투»; `z초`=? «수리검은 일정 거리 날아간 후 제자리에 #z초 동안 머물며 추가 공격하»; `w`=40 «크 오브 어쌔신 공격 발동 확률 기존의 #w%만 적용 재사용 대기시간»; `cooltime초`=? «기존의 #w%만 적용 재사용 대기시간 ooltime초»
  - 설명 없음: `mobCount`=6, `attackCount`=7, `attackDelay`=100, `cooltime`=25, `subTime`=180, `z`=2, `cancelableTime`=210
- **N15 다크로드의 비전서** (400041038 다크로드의 비전서): `mpCon`=1000 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 최대 #mobCou»; `mobCount명의`=? «pCon 소비, #time초 동안 최대 #mobCount명의 적에게 #damage%의»; `damage`=1510 «동안 최대 #mobCount명의 적에게 #damage%의 데미지를 주는 표창»; `bulletCount개`=? «ge%의 데미지를 주는 표창 적 1명당 #bulletCount개 사출 표창 #x개가 적의»; `x개가`=? «당 #bulletCount개 사출 표창 #x개가 적의 수와 관계없이 추가»; `bdR`=30 «추가 사출 보스 몬스터 공격 시 데미지 #bdR% 증가 지속 시간 종료»; `z명의`=? «시간 종료 시 두루마리가 폭발하며 최대 #z명의 적을 #selfDestr»; `selfDestruction`=3430 «두루마리가 폭발하며 최대 #z명의 적을 #selfDestruction%의 데미지로 #w번 추가»; `w번`=? «elfDestruction%의 데미지로 #w번 추가 공격 재사용 대기시»; `cooltime초`=? «지로 #w번 추가 공격 재사용 대기시간 ooltime초»
  - 설명 없음: `time`=12, `mobCount`=7, `bulletCount`=6, `x`=7, `subTime`=990, `cooltime`=60, `lt`=(-450,-650), `rb`=(450,150), `lt2`=(0,-315), `rb2`=(0,0), `w`=12, `z`=12, `lt3`=(-300,-50), `rb3`=(300,300)
- **A01 애로우 블로우** (3001004 애로우 블로우): `mpCon`=11 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=160 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 공격하는 화»; `x발`=? «amage%의 데미지로 공격하는 화살을 #x발 발사»
  - 설명 없음: `u`=5, `bulletConsume`=3, `mobCount`=5, `x`=3
- **A02 애로우 봄** (80004000 애로우 봄): `mpCon`=28 «MP #mpCon 소비하여 #x% 확률로»; `x`=60 «MP #mpCon 소비하여 #x% 확률로 스턴, 데미지»; `damage`=105 «소비하여 #x% 확률로 스턴, 데미지 #damage% 17레벨에 습득#»; `c17레벨에`=? «확률로 스턴, 데미지 #damage% 17레벨에 습득#»
  - 설명 없음: `hs`=h1, `prop`=60, `lt`=(-130,-100), `rb`=(130,100), `time`=2, `mobCount`=6, `range`=380
- **A04 피닉스** (3111005 피닉스): `mpCon`=70 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 피닉스 소환 피닉스»; `mobCount명의`=? «me초 동안 피닉스 소환 피닉스는 최대 #mobCount명의 적을 #damage%의»; `damage`=390 «닉스는 최대 #mobCount명의 적을 #damage%의 데미지로 공격, #p»; `prop`=95 «적을 #damage%의 데미지로 공격, #prop% 확률로 기절 [패시브»; `pddR`=30 «확률로 기절 [패시브 효과 : 방어력 #pddR% 증가]»
  - 설명 없음: `time`=600, `mddR`=30, `attackDelay`=3000, `mobCount`=4
- **A05 애로우 플래터** (3111013 애로우 플래터): `mpCon`=7 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=181 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 공격 시전»; `v`=85 «공격 시전 중 채집/NPC 대화 키로 #v%의 데미지의 화살을 발사»; `u초`=? «데미지의 화살을 발사하는 애로우 플래터 #u초 동안 설치»
  - 설명 없음: `mobCount`=4, `attackCount`=1, `lt`=(-60,-60), `rb`=(60,60), `subTime`=120, `time`=3000, `x`=160, `y`=50, `z`=80, `w`=10, `u`=60, `finalattackrange`=1000, `u2`=0, `v2`=-30
- **A06 폭풍의 시** (3121020 폭풍의 시): `mpCon`=9 «MP #mpCon 소비, 발 당 #dama»; `damage`=350 «MP #mpCon 소비, 발 당 #damage% 데미지 [패시브 효과»; `damPlus`=50 «브 효과 : 언카운터블 애로우의 데미지 #damPlus%p 증가]»
  - 설명 없음: `range`=400, `u`=6, `w`=10, `y`=100
- **A07 애로우 일루전** (3221014 애로우 일루전): `mpCon`=70 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 HP #x인 환상»; `x인`=? «pCon 소비, #time초 동안 HP #x인 환상 화살 소환 환상 화»; `ignoreMobpdpR`=30 «유혹 [패시브 효과 : 몬스터의 방어율 #ignoreMobpdpR% 무시]»
  - 설명 없음: `time`=60, `x`=100000, `mobCount`=8, `lt`=(-350,-135), `rb`=(350,5)
- **A08 샤프 아이즈** (3121002 샤프 아이즈): `mpCon`=45 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 크리티컬 확률 #x»; `x`=20 «소비, #time초 동안 크리티컬 확률 #x%, 크리티컬 데미지 #y»; `y`=15 «크리티컬 확률 #x%, 크리티컬 데미지 #y% 증가»
  - 설명 없음: `time`=300
- **A09 일루전 스텝** (3120007 일루전 스탭): `dexX`=80 «민첩성 #dexX 증가, #x% 확률로 추»; `x`=30 «민첩성 #dexX 증가, #x% 확률로 추가 회피, 받»; `ignoreMobDamR`=20 «#x% 확률로 추가 회피, 받는 피해 #ignoreMobDamR% 감소, 스탠스 #sta»; `stanceProp`=60 «gnoreMobDamR% 감소, 스탠스 #stanceProp% 증가»
- **A10 애로우 레인** (400031002 애로우 레인): `mpCon`=1000 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 데미지 #indie»; `indieDamR`=30 «Con 소비, #time초 동안 데미지 #indieDamR% 증가, 자신의 스킬로»; `x초`=? «amR% 증가, 자신의 스킬로 공격 시 #x초 마다 주변에 #t초 동안»; `t초`=? «의 스킬로 공격 시 #x초 마다 주변에 #t초 동안 화살이 쏟아지는 영»; `y개까지`=? «지는 영역 생성, 영역은 한 번에 최대 #y개까지 생성 가능하나 영역이 중»; `z명의`=? «음 쏟아지는 화살은 일정 시간마다 최대 #z명의 적을 #q%로 #w번 공»; `q`=1320 «살은 일정 시간마다 최대 #z명의 적을 #q%로 #w번 공격, 현재»; `w번`=? «시간마다 최대 #z명의 적을 #q%로 #w번 공격, 현재 공격하는 적»; `v번`=? «을 초과하면 초과한 적 마다 공격 횟수 #v번 증가하여 최대 #s번까지»; `s번까지`=? «마다 공격 횟수 #v번 증가하여 최대 #s번까지 추가 증가 영역의 공격에»; `cooltime초`=? «화살 확률 2배로 적용 재사용 대기시간 ooltime초»
  - 설명 없음: `time`=70, `cooltime`=120, `t`=2.5, `x`=5, `w`=7, `z`=10, `y`=6, `s`=8, `v`=2
- **A11 콘센트레이션** (3110012 컨센트레이션): `time초`=? «공격 시 일정 간격마다 #time초 동안 상태 이상 내성 #»; `x씩`=? «마다 #time초 동안 상태 이상 내성 #x씩 증가하여 최대 100까지»; `asrR`=20 «기화 [패시브 효과 : 상태 이상 내성 #asrR, 모든 속성 내성 #te»; `terR`=20 «이상 내성 #asrR, 모든 속성 내성 #terR% 증가]»
  - 설명 없음: `x`=5, `cooltime`=0, `time`=90, `y`=300
- **A12 퀴버 풀버스트** (400031028 퀴버 풀버스트): `mpCon`=1000 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 모든 종류의 화살촉»; `indiePMdR`=15 «화살촉을 한 번에 사용하고 최종 데미지 #indiePMdR%, 공격력 #indieP»; `indiePadR`=20 «데미지 #indiePMdR%, 공격력 #indiePadR% 증가, 화염 화살촉 추»; `c화염`=? «adR% 증가, 화염 화살촉 추가 사용 화염 화살# : 공격 시 #u»; `u초`=? «추가 사용 화염 화살# : 공격 시 #u초 동안 적을 찾아 #mob»; `mobCount명의`=? «# : 공격 시 #u초 동안 적을 찾아 #mobCount명의 적을 #damage%의»; `damage`=550 «적을 찾아 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 화염 화살을 #»; `y발`=? «ackCount번 공격하는 화염 화살을 #y발 연속 발사, 화염 화살은»; `y발씩`=? «화살을 #y발 연속 발사, 화염 화살은 #y발씩 총 #u2회까지 발사되며»; `u2회까지`=? «연속 발사, 화염 화살은 #y발씩 총 #u2회까지 발사되며, 준비된 화염»; `z초`=? «공격 발동하지 않음, 재발동 대기시간 #z초 재사용 대기시간 oo»; `cooltime초`=? «재발동 대기시간 #z초 재사용 대기시간 ooltime초»
  - 설명 없음: `time`=40, `cooltime`=120, `x`=2000, `z`=2, `y`=6, `w`=90, `attackCount`=9, `mobCount`=6, `range`=550, `u`=5, `u2`=18
- **A13 가이디드 애로우** (400031000 가이디드 애로우): `mpCon`=350 «MP #mpCon 소비, 자신의 주위에 영»; `damage`=880 «화살은 적을 공격하면 주변의 적 1명을 #damage%의 데미지로 공격하며 일»; `nbdR`=20 «공격하며 일반 몬스터 공격 시 데미지 #nbdR% 증가»
  - 설명 없음: `lt`=(-500,-350), `rb`=(500,350), `attackCount`=1
- **A14 실루엣 미라주** (400031053 실루엣 미라주): `u초`=? «#u초 마다 환영 생성, 최대»; `x개까지`=? «#u초 마다 환영 생성, 최대 #x개까지 생성 가능 한번에 최대»; `y`=50 «x개까지 생성 가능 한번에 최대 HP의 #y% 이상의 피해를 입거나»; `q`=90 «입으면 환영 1개 소멸 후 해당 피해 #q% 감소 환영이 1개라도»; `damage`=1670 «주변에 공격할 적이 있다면 환영으로부터 #damage%의 데미지로 #attac»; `attackCount번`=? «환영으로부터 #damage%의 데미지로 #attackCount번 공격하는 환영 화살 #b»; `bulletCount개`=? «tackCount번 공격하는 환영 화살 #bulletCount개 발사, MP #v 소비,»; `v`=80 «#bulletCount개 발사, MP #v 소비, 재발동 대기시간»; `t초`=? «사, MP #v 소비, 재발동 대기시간 #t초 재사용 대기시간 oo»; `cooltimeMS초`=? «재발동 대기시간 #t초 재사용 대기시간 ooltimeMS초»
  - 설명 없음: `x`=2, `w`=7500, `t`=7.5, `subTime`=50000, `u`=50, `z`=70, `cooltimeMS`=1500, `s`=1500, `lt`=(-20,0), `rb`=(0,0), `bulletCount`=5, `attackCount`=3
- **A15 잔영의 시** (400031020 잔영의 시): `mpCon`=800 «MP #mpCon 소비, 최대 #time초»; `time초`=? «MP #mpCon 소비, 최대 #time초 동안 지속, 버프 지속»; `s초`=? «중 사정거리 안에 적이 있다면 잔영이 #s초 동안 #damage%의»; `damage`=880 «안에 적이 있다면 잔영이 #s초 동안 #damage%의 데미지로 #attac»; `attackCount번`=? «#s초 동안 #damage%의 데미지로 #attackCount번 공격하는 화살을 일정 간»; `q2초마다`=? «살을 일정 간격마다 발사 공격 적중 시 #q2초마다 잔영의 공격 시간 #x초»; `x초`=? «적중 시 #q2초마다 잔영의 공격 시간 #x초 증가 공격 지속 시간이»; `cooltime초`=? «잔영은 공격하지 않음 재사용 대기시간 ooltime초 [패시브 효과 : 잔영의»; `u번`=? «의 액티브 효과가 지속 중이지 않을 때 #u번 직접 공격할 때마다 #q»; `q초`=? «지 않을 때 #u번 직접 공격할 때마다 #q초 동안 잔영이 자동 생성되»; `w`=880 «동 생성되어 사정거리 안에 적이 있다면 #w%의 데미지로 #z번 공격»; `z번`=? «리 안에 적이 있다면 #w%의 데미지로 #z번 공격하는 화살을 일정간격»
  - 설명 없음: `attackCount`=3, `subTime`=180, `time`=30, `cooltime`=120, `lt`=(-600,-300), `rb`=(-10,300), `u`=10, `z`=3, `y`=360, `q`=1, `s`=3, `x`=3, `q2`=1
- **V01 써머솔트 킥** (5001002 써머솔트 킥): `mpCon`=16 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=155 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격»
  - 설명 없음: `mobCount`=6, `lt`=(-170,-185), `rb`=(90,5), `attackCount`=2
- **V02 백 스핀 블로우** (5111002 터닝 킥): `mpCon`=27 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=433 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격 #prop%의 확률»; `prop`=50 «데미지로 #attackCount번 공격 #prop%의 확률로 #time초»; `time초`=? «Count번 공격 #prop%의 확률로 #time초 동안 기절»
  - 설명 없음: `attackCount`=4, `mobCount`=8, `time`=7, `lt`=(-230,-170), `rb`=(230,50), `hcTime`=1, `hcProp`=5
- **V03 스크류 펀치** (5111009 스크류 펀치): `mpCon`=34 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=337 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하며 이동 다른 스킬»; `cooltime초`=? «스킬 사용 중 사용하면 재사용 대기시간 ooltime초 적용»
  - 설명 없음: `mobCount`=8, `attackCount`=2, `lt`=(-450,-90), `rb`=(2,2), `cooltime`=4
- **V04 에너지 버스트** (400051011 에너지 버스트): `mpCon`=600 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=880 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 사랑의 폭발 #»; `v회`=? «ackCount번 공격하는 사랑의 폭발 #v회 발생 스킬 시전 후 #t»; `time초가`=? «사랑의 폭발 #v회 발생 스킬 시전 후 #time초가 지나거나 스킬을 다시 사»; `z초`=? «me초가 지나거나 스킬을 다시 사용하면 #z초 동안 무적 재사용 대기시»; `cooltime초`=? «하면 #z초 동안 무적 재사용 대기시간 ooltime초»
  - 설명 없음: `cooltime`=120, `time`=30, `lt`=(-750,-650), `rb`=(750,350), `attackCount`=15, `mobCount`=15, `updatableTime`=2500, `v`=15, `z`=10
- **V07 데몰리션** (151120009 데몰리션): `pdR`=30 «최종 데미지 #pdR%, 방어율 무시 #ign»; `ignoreMobpdpR`=20 «최종 데미지 #pdR%, 방어율 무시 #ignoreMobpdpR% 증가»
- **V08 타임 리프** (5121010 타임 리프): `mpCon`=405 «MP #mpCon 소비, 스킬의 재사용 대»; `cooltime초`=? «재사용 대기시간 초기화 재사용 대기시간 ooltime초»
  - 설명 없음: `cooltime`=120
- **V09 언위어링 넥타** (5221054 언위어링 넥타): `mpCon`=300 «MP #mpCon 소비, 사용 시 최대 H»; `z`=99 «mpCon 소비, 사용 시 최대 HP의 #z% 회복 후 #time초»; `time초`=? «사용 시 최대 HP의 #z% 회복 후 #time초 동안 피격 데미지 #w%»; `w`=15 «회복 후 #time초 동안 피격 데미지 #w% 감소하고 서먼 크루,»; `v`=50 «봄버, 봄바드 템페스트의 최종 데미지 #v% 증가 재사용 대기시간»; `cooltime초`=? «종 데미지 #v% 증가 재사용 대기시간 ooltime초»
  - 설명 없음: `time`=20, `cooltime`=60, `x`=900, `y`=30, `u`=30, `q2`=1500
- **V10 스티뮬레이트** (5121054 스티뮬레이트): `mpCon`=300 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 데미지 #indie»; `indieDamR`=20 «Con 소비, #time초 동안 데미지 #indieDamR% 증가 지속 중 씨 서펜»; `y`=50 «레이지, 서펜트 스크류 재사용 대기시간 #y% 감소 재사용 대기시간»; `cooltime초`=? «대기시간 #y% 감소 재사용 대기시간 ooltime초 [패시브 효과 : 보스»; `bdR`=20 «효과 : 보스 몬스터 공격 시 데미지 #bdR%증가]»
  - 설명 없음: `time`=60, `cooltime`=120
- **V11 가드 크러시** (5120014 가드 크러쉬): `ignoreMobpdpR`=40 «방어율 #ignoreMobpdpR% 무시, 최종 데미지 #»; `pdR`=10 «reMobpdpR% 무시, 최종 데미지 #pdR% 증가, 공격력 #pad»; `padX`=30 «최종 데미지 #pdR% 증가, 공격력 #padX 증가»
  - 설명 없음: `x`=0
- **V12 하울링 피스트** (400051070 하울링 피스트): `mpCon`=1200 «MP #mpCon 소비 힘을 모으며 일정»; `mobCount명의`=? «소비 힘을 모으며 일정 간격마다 최대 #mobCount명의 적을 #damage%의»; `damage`=625 «격마다 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격 정권을 내지르며 최»; `w명의`=? «Count번 공격 정권을 내지르며 최대 #w명의 적을 #x%의 데미지로»; `x`=1005 «격 정권을 내지르며 최대 #w명의 적을 #x%의 데미지로 #y번 공격»; `y번`=? «최대 #w명의 적을 #x%의 데미지로 #y번 공격하는 충격이 #s번»; `s번`=? «x%의 데미지로 #y번 공격하는 충격이 #s번 발동 지속 시간 중 최대»; `s5`=50 «해를 입히는 공격을 포함한 피격 데미지 #s5% 감소 재사용 대기시간»; `cooltime초`=? «미지 #s5% 감소 재사용 대기시간 : ooltime초»
  - 설명 없음: `attackCount`=6, `updatableTime`=2100, `cooltime`=60, `mobCount`=8, `lt`=(-420,-330), `rb`=(100,150), `attackDelay`=240, `y`=14, `w`=15, `s`=14
- **V13 서펜트 스크류** (400051015 서펜트 스크류): `mpCon`=300 «MP #mpCon 소비, 활성화 시 #v회»; `v회`=? «MP #mpCon 소비, 활성화 시 #v회 공격 가능, 보스 몬스터»; `q회`=? «v회 공격 가능, 보스 몬스터 공격 시 #q회 공격 시 1회 카운트 일»; `mobCount명의`=? «카운트 일정 주기마다 주변에 있는 최대 #mobCount명의 적을 #damage%의»; `damage`=780 «있는 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 자동 공격 일반 몬스터»; `w2마리`=? «ckCount번 자동 공격 일반 몬스터 #w2마리 처치 시마다 재사용 대기»; `y초`=? «#w2마리 처치 시마다 재사용 대기시간 #y초 감소, 스킬 종료 시 남»; `u회마다`=? «감소, 스킬 종료 시 남은 공격 횟수 #u회마다 재사용 대기시간 #x초»; `x초`=? «공격 횟수 #u회마다 재사용 대기시간 #x초 감소 재사용 대기시간 #»; `cooltime초`=? «대기시간 #x초 감소 재사용 대기시간 ooltime초»
  - 설명 없음: `cooltime`=60, `subTime`=240, `mobCount`=10, `lt`=(-275,-145), `rb`=(275,55), `attackCount`=3, `v`=100, `w`=10000, `w2`=40, `q`=3, `u`=10, `u2`=6000, `x`=6, `y`=10
- **V14 퓨리어스 차지** (400051042 퓨리어스 차지): `mpCon`=350 «MP #mpCon, 바다의 기운 1개 소비»; `mobCount명의`=? «pCon, 바다의 기운 1개 소비 최대 #mobCount명의 적을 #damage%의»; `damage`=1320 «소비 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격, 보스 몬스터 공격»; `bdR`=30 «번 공격, 보스 몬스터 공격 시 데미지 #bdR% 증가 바다의 기운은 #»; `w초`=? «데미지 #bdR% 증가 바다의 기운은 #w초 마다 1개씩 준비되며 최»; `y개까지`=? «운은 #w초 마다 1개씩 준비되며 최대 #y개까지 소지 가능 재사용 대기시»; `cooltimeMS초`=? «#y개까지 소지 가능 재사용 대기시간 ooltimeMS초»
  - 설명 없음: `attackCount`=10, `mobCount`=8, `lt`=(-550,-165), `rb`=(5,65), `x`=8000, `w`=8, `y`=6, `cooltimeMS`=500, `lt2`=(-360,-360), `rb2`=(30,30)
- **V15 리버레이트 넵투누스** (5141500 리버레이트 넵투누스): `mpCon`=1200 «MP #mpCon 소비, 시전 동작 중 무»; `mobCount명의`=? «최초의 수룡 넵투누스가 깨어나며 최대 #mobCount명의 적을 #damage%의»; `damage`=1380 «어나며 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 파동이 #x회»; `x회`=? «attackCount번 공격하는 파동이 #x회 발생 후, #y%의 데미»; `y`=1140 «t번 공격하는 파동이 #x회 발생 후, #y%의 데미지로 #z번 공격»; `z번`=? «이 #x회 발생 후, #y%의 데미지로 #z번 공격하는 바다의 분노가»; `u회`=? «데미지로 #z번 공격하는 바다의 분노가 #u회 발생 #time초 동안»; `time초`=? «번 공격하는 바다의 분노가 #u회 발생 #time초 동안 격투 스킬과 서펜트»; `c넵투누스`=? «트 스크류를 제외한 5차 스킬 사용 시 넵투누스 인레이지# 발동 넵투»; `dummyStr초`=? «넵투누스 인레이지# : 재발동 대기시간 #dummyStr초, 최대 #dummyStr»; `dummyStr2회까지`=? «동 대기시간 #dummyStr초, 최대 #dummyStr2회까지 공격 발동 가능 1타 :»; `w3명의`=? «2회까지 공격 발동 가능 1타 : 최대 #w3명의 적을 #w%의 데미지로»; `w`=1680 «동 가능 1타 : 최대 #w3명의 적을 #w%의 데미지로 #w2번 공»; `w2번`=? «최대 #w3명의 적을 #w%의 데미지로 #w2번 공격 2타 : 최대 #v»; `v3명의`=? «데미지로 #w2번 공격 2타 : 최대 #v3명의 적을 #v%의 데미지로»; `v`=1800 «번 공격 2타 : 최대 #v3명의 적을 #v%의 데미지로 #v2번 공»; `v2번`=? «최대 #v3명의 적을 #v%의 데미지로 #v2번 공격 3타 : 최대 #s»; `s3명의`=? «데미지로 #v2번 공격 3타 : 최대 #s3명의 적을 #s4%의 데미지로»; `s4`=1920 «번 공격 3타 : 최대 #s3명의 적을 #s4%의 데미지로 #s2번 공»; `s2번`=? «대 #s3명의 적을 #s4%의 데미지로 #s2번 공격 4타 : 최대 #u»; `u4명의`=? «데미지로 #s2번 공격 4타 : 최대 #u4명의 적을 #u2%의 데미지로»; `u2`=1920 «번 공격 4타 : 최대 #u4명의 적을 #u2%의 데미지로 #u3번 공»; `u3번`=? «대 #u4명의 적을 #u2%의 데미지로 #u3번 공격 5타 : 최대 #q»; `q3명의`=? «데미지로 #u3번 공격 5타 : 최대 #q3명의 적을 #q%의 데미지로»; `q`=2180 «번 공격 5타 : 최대 #q3명의 적을 #q%의 데미지로 #q2번 공»; `q2번`=? «최대 #q3명의 적을 #q%의 데미지로 #q2번 공격 재사용 대기시간 #»; `cooltime초`=? «데미지로 #q2번 공격 재사용 대기시간 ooltime초»
  - 설명 없음: `mobCount`=15, `attackCount`=13, `cooltime`=360, `delayedSkillUseRequestTime`=4500, `lt`=(-1200,-800), `rb`=(1200,800), `updatableTime`=6000, `ndTime`=5860, `x`=4, `z`=15, `u`=22, `time`=30, `w2`=12, `w3`=10, `v2`=13, `v3`=10, `s2`=15, `s3`=10, `u3`=15, `u4`=10, `q2`=15, `q3`=10, `dummyStr`=2, `dummyStr2`=8, `ignoreMobpdpR`=log10(x)*20+log30(x)*30, `bdR`=log20(x)*20+log30(x)*30
- **H20 플래시 슬래시** (1101014 플래시 슬래시): `mpCon`=30 «MP #mpCon 소비, 적에게 돌진하며»; `mobCount명의`=? «mpCon 소비, 적에게 돌진하며 최대 #mobCount명의 적을 #damage%의»; `damage`=145 «진하며 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격 플래시 슬래시는 #»; `w2초마다`=? «ackCount번 공격 플래시 슬래시는 #w2초마다 1개씩 준비되며 최대 #»; `w개까지`=? «시는 #w2초마다 1개씩 준비되며 최대 #w개까지 충전 가능»
  - 설명 없음: `attackCount`=5, `mobCount`=6, `range`=600, `v`=80, `updatableTime`=1000, `u`=70, `y`=0, `subTime`=60, `w`=2, `w2`=4, `q`=536, `q2`=268, `s`=65, `s2`=0, `s3`=-10, `s4`=0, `s5`=0, `s6`=30, `s7`=0, `s8`=0
- **H21 브레이브 슬래시** (1111010 브레이브 슬래시): `mpCon`=19 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage% 데»; `damage`=258 «소비, 최대 #mobCount명의 적을 #damage% 데미지로 #attack»; `attackCount번`=? «nt명의 적을 #damage% 데미지로 #attackCount번 공격 / 전방의 적 다수»
  - 설명 없음: `attackCount`=3, `mobCount`=6, `lt`=(-320,-190), `rb`=(10,60)
- **H22 스카링 소드** (1111003 스카링 소드): `mpCon`=20 «MP #mpCon 소모, #time초 동안»; `time초`=? «MP #mpCon 소모, #time초 동안 지속 지속 중 공격»; `indiePad`=30 «#time초 동안 지속 지속 중 공격력 #indiePad 증가, 적에게 공격 적중»; `prop`=100 «iePad 증가, 적에게 공격 적중 시 #prop%의 확률로 #v초 동안»; `v초`=? «게 공격 적중 시 #prop%의 확률로 #v초 동안 지속되는 자상을 새»
  - 설명 없음: `time`=200, `v`=20
- **H23 레이징 블로우 VI** (1141000 레이징 블로우 VI): `mpCon`=51 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=530 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하고 마지막 공격은»; `c강화`=? «버닝 소울 일반 상태의 공격 범위 증가 강화 레이징 블로우# : #x»; `x`=721 «범위 증가 강화 레이징 블로우# : #x%의 데미지로 #y번 공격»; `y번`=? «레이징 블로우# : #x%의 데미지로 #y번 공격, 마지막 두 번의»
  - 설명 없음: `attackCount`=4, `mobCount`=8, `lt`=(-360,-240), `rb`=(40,70), `y`=4
- **H24 인사이징 VI** (1141008 인사이징 VI): `mpCon`=42 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=640 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격, 일반 몬스터 공격»; `nbdR`=50 «번 공격, 일반 몬스터 공격 시 데미지 #nbdR% 증가»
  - 설명 없음: `mobCount`=8, `attackCount`=4, `lt`=(-380,-320), `rb`=(120,70)
- **H25 레이지 업라이징 VI** (1141002 레이지 업라이징 VI): `mpCon`=230 «MP #mpCon 소비 최대 #mobCou»; `mobCount명의`=? «MP #mpCon 소비 최대 #mobCount명의 적을 #damage%의»; `damage`=341 «소비 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 참격 #u회 발»; `u회`=? «#attackCount번 공격하는 참격 #u회 발동 재사용 대기시간 #»; `cooltime초`=? «하는 참격 #u회 발동 재사용 대기시간 ooltime초 [패시브 효과 : 레이징»; `damPlus`=157 «브 효과 : 레이징 블로우 VI 데미지 #damPlus%p 증가]»
  - 설명 없음: `attackCount`=8, `mobCount`=10, `cooltime`=10, `updatableTime`=600, `lt`=(-460,-600), `rb`=(110,140), `u`=4
- **H26 발할라 VI** (1141006 발할라 VI): `mpCon`=360 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 적의 어떠한 공격에»; `indiePad`=50 «보 최대치로 완충 버프 지속 중 공격력 #indiePad, 크리티컬 확률 #ind»; `indieCr`=30 «격력 #indiePad, 크리티컬 확률 #indieCr%, 상태 이상 내성 #x»; `x`=100 «률 #indieCr%, 상태 이상 내성 #x, 모든 속성 내성 #y%»; `y`=100 «상태 이상 내성 #x, 모든 속성 내성 #y% 증가 일정 시간마다 최»; `mobCount명의`=? «내성 #y% 증가 일정 시간마다 최대 #mobCount명의 적을 #damage%의»; `damage`=404 «간마다 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 검격 #w개씩»; `w개씩`=? «#attackCount번 공격하는 검격 #w개씩 발생, 검격은 최대 #u»; `u2회까지`=? «하는 검격 #w개씩 발생, 검격은 최대 #u2회까지 발생하며 검격이 모두 발»; `cooltime초`=? «더 이상 발생하지 않음 재사용 대기시간 ooltime초»
  - 설명 없음: `time`=30, `cooltime`=120, `w`=3, `mobCount`=6, `u2`=12, `attackCount`=5
- **H27 스피릿 칼리버** (1141500 스피릿 칼리버): `mpCon`=1200 «MP #mpCon 소비, 시전 동작 중 무»; `mobCount명의`=? «Con 소비, 시전 동작 중 무적 최대 #mobCount명의 적을 #damage%의»; `damage`=472 «무적 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 참격이 #u회»; `u회`=? «attackCount번 공격하는 참격이 #u회 발생 후, #u2%의 데»; `u2`=470 «t번 공격하는 참격이 #u회 발생 후, #u2%의 데미지로 #v번 공격»; `v번`=? «#u회 발생 후, #u2%의 데미지로 #v번 공격하는 마무리 일격이»; `v2회`=? «데미지로 #v번 공격하는 마무리 일격이 #v2회 발생 재사용 대기시간 #»; `cooltime초`=? «일격이 #v2회 발생 재사용 대기시간 ooltime초»
  - 설명 없음: `mobCount`=15, `attackCount`=14, `cooltime`=360, `lt`=(-1200,-800), `rb`=(1200,800), `updatableTime`=8000, `ndTime`=8080, `u`=33, `ignoreMobpdpR`=log10(x)*20+log30(x)*30, `bdR`=log20(x)*20+log30(x)*30, `v`=15, `v2`=48
- **H30 스피릿 블레이드** (1101006 스피릿 블레이드): `mpCon`=20 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 공격력 #indie»; `indiePad`=30 «Con 소비, #time초 동안 공격력 #indiePad 증가 피격 데미지 #in»; `indiePowerGuard`=30 «력 #indiePad 증가 피격 데미지 #indiePowerGuard% 감소 후 #y% 증폭시»; `y`=500 «indiePowerGuard% 감소 후 #y% 증폭시켜 반사»
  - 설명 없음: `time`=200, `lt`=(-300,-200), `rb`=(300,200)
- **H31 파이널 어택** (1100002 파이널 어택): `prop`=40 «[파이널 어택류 스킬]# #prop%의 확률로 #damage»; `damage`=150 «어택류 스킬]# #prop%의 확률로 #damage%의 데미지로 공격하는 파»
- **H32 어드밴스드 파이널 어택** (1120013 어드밴스드 파이널 어택): `padX`=30 «공격력 #padX, 데미지 #damR% 증»; `damR`=26 «공격력 #padX, 데미지 #damR% 증가 [파이널 어택»; `prop`=60 «R% 증가 [파이널 어택류 스킬]# #prop%의 확률로 #damage»; `damage`=170 «어택류 스킬]# #prop%의 확률로 #damage%의 데미지로 #attac»; `attackCount번`=? «%의 확률로 #damage%의 데미지로 #attackCount번 공격하는 파이널 어택 발»
  - 설명 없음: `ar`=10, `attackCount`=3
- **H33 콤보 인스팅트** (400011073 콤보 인스팅트): `mpCon`=1000 «터가 1개라도 있어야 사용 가능, MP #mpCon 소비, #time초 동안»; `time초`=? «사용 가능, MP #mpCon 소비, #time초 동안 지속 콤보 카운터로»; `t`=13 «보스 몬스터 공격 시 데미지, 공격력 #t% 증가 콤보 카운터가 충»; `x`=50 «#t% 증가 콤보 카운터가 충전될 확률 #x% 감소 공간의 상처#»; `c공간의`=? «콤보 카운터가 충전될 확률 #x% 감소 공간의 상처# : 일정 시간마다»; `mobCount명의`=? «c공간의 상처# : 일정 시간마다 최대 #mobCount명의 적을 #damage%의»; `damage`=400 «간마다 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 균열 #s회 발»; `s회`=? «#attackCount번 공격하는 균열 #s회 발동 영혼의 잔흔#»; `c영혼의`=? «Count번 공격하는 균열 #s회 발동 영혼의 잔흔# : 스피릿 칼리버»; `dummyStr`=870 «: 스피릿 칼리버에 적중된 모든 적에게 #dummyStr%의 데미지로 공격 공간의»; `cooltime초`=? «콤보 카운터 충전 불가 재사용 대기시간 ooltime초»
  - 설명 없음: `time`=20, `cooltime`=120, `mobCount`=6, `attackCount`=6, `s`=3
- **B20 힐** (2301002 힐): `mpCon`=24 «MP #mpCon 소비, 회복력 #hp%,»; `hp`=300 «MP #mpCon 소비, 회복력 #hp%, 회복시킨 파티원 1명»; `y초`=? «파티원 1명마다 힐의 재사용 대기시간 #y초 감소 재사용 대기시간 #»; `cooltime초`=? «대기시간 #y초 감소 재사용 대기시간 ooltime초»
  - 설명 없음: `damage`=410, `mobCount`=6, `lt`=(-225,-200), `rb`=(225,200), `hcCooltime`=30, `hcHp`=18000, `y`=2, `cooltime`=4, `w`=10000
- **B21 제네시스** (2321008 제네시스): `mpCon`=300 «MP #mpCon 소비, 최대 15명의 적»; `damage`=324 «#mpCon 소비, 최대 15명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «5명의 적을 #damage%의 데미지로 #attackCount번 공격, 추가 크리티컬 확»; `cr`=20 «Count번 공격, 추가 크리티컬 확률 r% 재사용 대기시간 o»; `cooltime초`=? «크리티컬 확률 r% 재사용 대기시간 ooltime초»
  - 설명 없음: `lt`=(-400,-350), `rb`=(400,250), `mobCount`=15, `cooltime`=30, `attackCount`=10, `attackDelay`=1080, `u`=0
- **B22 엔젤레이 VI** (2341000 엔젤레이 VI): `mpCon`=70 «MP #mpCon 소비, 최대 r명의»; `cr명의`=? «MP #mpCon 소비, 최대 r명의 적을 #damage%의»; `damage`=321 «mpCon 소비, 최대 r명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «r명의 적을 #damage%의 데미지로 #attackCount번 공격하고 나를 포함한 파»; `hp`=8 «를 포함한 파티원의 HP를 최대 HP의 #hp% 만큼 회복 성검, 엔젤»; `y회`=? «큼 회복 성검, 엔젤릭 터치, 제네시스 #y회 적중 시 심판의 천사가»; `c심판의`=? «심판의 천사가 나타나 적을 추가 공격 심판의 천사# : 최대 #s2명»; `s2명의`=? «추가 공격 심판의 천사# : 최대 #s2명의 적을 #s3%의 데미지로»; `s3`=669 «심판의 천사# : 최대 #s2명의 적을 #s3%의 데미지로 #s4번 공»; `s4번`=? «대 #s2명의 적을 #s3%의 데미지로 #s4번 공격»
  - 설명 없음: `range`=500, `mobCount`=4, `attackCount`=14, `x`=6, `y`=12, `u`=0, `w`=2, `s2`=15, `s4`=10, `cr`=4
- **B23 바하뮤트 VI** (2341013 바하뮤트 VI): `mpCon`=135 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 바하뮤트 소환 바하»; `mobCount명의`=? «초 동안 바하뮤트 소환 바하뮤트는 최대 #mobCount명의 적을 #damage%의»; `damage`=372 «뮤트는 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격 [패시브 효과 :»; `x`=19 «[패시브 효과 : 엔젤레이 VI 데미지 #x%p 증가, 엔젤레이 VI»; `y`=28 «가, 엔젤레이 VI 심판의 천사 데미지 #y%p 증가, 엔젤레이 VI»; `u회`=? «의 천사 발동에 필요한 성검 적중 횟수 #u회 감소]»
  - 설명 없음: `time`=600, `mobCount`=5, `attackCount`=3, `u`=4
- **B24 제네시스 VI** (2341009 제네시스 VI): `mpCon`=330 «MP #mpCon 소비, 최대 15명의 적»; `damage`=495 «#mpCon 소비, 최대 15명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «5명의 적을 #damage%의 데미지로 #attackCount번 공격하는 빛의 심판이 #»; `dummyStr회`=? «ackCount번 공격하는 빛의 심판이 #dummyStr회 발생, 추가 크리티컬 확»; `cr`=20 «myStr회 발생, 추가 크리티컬 확률 r% 재사용 대기시간 o»; `cooltime초`=? «크리티컬 확률 r% 재사용 대기시간 ooltime초 [패시브 효과 : [»; `prop`=65 «]# 직접 공격하는 공격 스킬 적중 시 #prop% 확률로 #x%의 데미지»; `x`=405 «공격 스킬 적중 시 #prop% 확률로 #x%의 데미지로 공격하는 천»
  - 설명 없음: `lt`=(-460,-450), `rb`=(460,250), `mobCount`=15, `cooltime`=60, `attackCount`=10, `updatableTime`=3000, `dummyStr`=5
- **B25 헤븐즈 도어 VI** (2341011 헤븐즈 도어 VI): `mpCon`=560 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage% 데»; `damage`=805 «소비, 최대 #mobCount명의 적을 #damage% 데미지로 #attack»; `attackCount번`=? «nt명의 적을 #damage% 데미지로 #attackCount번 공격, 동시에 주위 파티»; `cooltime초`=? «번 무시하는 버프 지급 재사용 대기시간 ooltime초 버프를 받은 파티원은 #»; `time초`=? «cooltime초 버프를 받은 파티원은 #time초 동안 헤븐즈 도어의 버프»
  - 설명 없음: `attackCount`=10, `mobCount`=15, `cooltime`=60, `lt`=(-580,-550), `rb`=(580,130), `time`=600
- **B26 홀리 어드밴트** (2341500 홀리 어드밴트): `mpCon`=1500 «MP #mpCon 소비, 시전 동작 중 무»; `mobCount명의`=? «동작 중 무적 대천사들이 강림하며 최대 #mobCount명의 적을 #damage%의»; `damage`=570 «림하며 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 참격이 #s3회»; `s3회`=? «attackCount번 공격하는 참격이 #s3회, #s4%의 데미지로 #»; `s4`=475 «Count번 공격하는 참격이 #s3회, #s4%의 데미지로 #q2번 공»; `q2번`=? «참격이 #s3회, #s4%의 데미지로 #q2번 공격하는 참격이 #q3회»; `q3회`=? «%의 데미지로 #q2번 공격하는 참격이 #q3회 발생 #time초 동안»; `time초`=? «#q2번 공격하는 참격이 #q3회 발생 #time초 동안 최종 데미지 #y%»; `y`=5 «회 발생 #time초 동안 최종 데미지 #y% 증가 및 균형, 복수,»; `x명의`=? «, 자애의 대천사가 현현 대천사는 최대 #x명의 적을 공격, 재강림 대기»; `s2초`=? «#x명의 적을 공격, 재강림 대기시간 #s2초 균형의 대천사# :»; `c균형의`=? «적을 공격, 재강림 대기시간 #s2초 균형의 대천사# : 3초마다 #»; `z`=515 «s2초 균형의 대천사# : 3초마다 #z%의 데미지로 #s번 공격»; `s번`=? «대천사# : 3초마다 #z%의 데미지로 #s번 공격 복수의 대천사#»; `c복수의`=? «3초마다 #z%의 데미지로 #s번 공격 복수의 대천사# : 5초마다 #»; `q`=500 «공격 복수의 대천사# : 5초마다 #q%의 데미지로 #u번 공격»; `u번`=? «대천사# : 5초마다 #q%의 데미지로 #u번 공격 자애의 대천사#»; `c자애의`=? «5초마다 #q%의 데미지로 #u번 공격 자애의 대천사# : 4초마다 #»; `v`=600 «공격 자애의 대천사# : 4초마다 #v%의 데미지로 #w번 공격»; `w번`=? «대천사# : 4초마다 #v%의 데미지로 #w번 공격 재사용 대기시간 #»; `cooltime초`=? «데미지로 #w번 공격 재사용 대기시간 ooltime초»
  - 설명 없음: `mobCount`=15, `attackCount`=8, `lt`=(-1200,-800), `rb`=(1200,800), `cooltime`=360, `ndTime`=4660, `updatableTime`=6000, `time`=60, `x`=12, `s`=14, `u`=12, `w`=12, `s3`=25, `q2`=12, `q3`=35, `s2`=3, `ignoreMobpdpR`=log10(x)*20+log30(x)*30, `bdR`=log20(x)*20+log30(x)*30
- **N20 슈리켄 버스트** (4101013 슈리켄 버스트): `mpCon`=18 «MP #mpCon 소비, 표창 #bulle»; `bulletConsume개`=? «MP #mpCon 소비, 표창 #bulletConsume개 소비, 최대 #mobCo»; `mobCount명의`=? «bulletConsume개 소비, 최대 #mobCount명의 적에게 #damage%»; `damage`=560 «비, 최대 #mobCount명의 적에게 #damage% 데미지를 주는 수리검을»; `y`=105 «지를 주는 수리검을 던지고 적중 위치에 #y% 데미지로 최대 #x명의»; `x명의`=? «지고 적중 위치에 #y% 데미지로 최대 #x명의 적을 #u번 공격하는 폭»; `u번`=? «에 #y% 데미지로 최대 #x명의 적을 #u번 공격하는 폭발 발생»
  - 설명 없음: `mobCount`=1, `bulletConsume`=3, `lt`=(-170,-100), `rb`=(80,40), `attackCount`=1, `x`=6, `u`=6, `cancelableTime`=210
- **N21 윈드 탈리스만** (4101010 윈드 탈리스만): `mpCon`=17 «MP #mpCon 소비, 표창 #bulle»; `bulletConsume개`=? «MP #mpCon 소비, 표창 #bulletConsume개 소비, 최대 #mobCo»; `mobCount명의`=? «bulletConsume개 소비, 최대 #mobCount명의 적에게 #damage%»; `damage`=245 «비, 최대 #mobCount명의 적에게 #damage% 데미지를 주며 #ran»; `range`=350 «적에게 #damage% 데미지를 주며 #range 거리만큼 밀어냄»
  - 설명 없음: `bulletConsume`=2, `mobCount`=6, `prop`=100, `hcProp`=30, `x`=30, `y`=180, `cancelableTime`=210
- **N22 슈리켄 챌린지** (4111015 슈리켄 챌린지): `mpCon`=30 «MP #mpCon 소비, 표창 #bulle»; `bulletConsume개`=? «MP #mpCon 소비, 표창 #bulletConsume개 소비, 최대 #mobCo»; `mobCount명의`=? «bulletConsume개 소비, 최대 #mobCount명의 적에게 #damage%의»; `damage`=260 «비, 최대 #mobCount명의 적에게 #damage%의 데미지로 #attac»; `attackCount번`=? «명의 적에게 #damage%의 데미지로 #attackCount번 공격»
  - 설명 없음: `attackCount`=4, `mobCount`=8, `lt`=(-420,-200), `rb`=(-40,40), `bulletConsume`=2, `cancelableTime`=120
- **N23 스로우 블래스팅** (400041061 스로우 블래스팅): `c폭발`=? «폭발 부적# : 수리검을 던지»; `v명의`=? «공격 스킬이 적중한 적 주위에서 최대 #v명의 적을 #z%의 데미지로»; `z`=1045 «적중한 적 주위에서 최대 #v명의 적을 #z%의 데미지로 #q번 공격»; `q번`=? «최대 #v명의 적을 #z%의 데미지로 #q번 공격하는 폭발 발생»; `c패시브`=? «의 데미지로 #q번 공격하는 폭발 발생 패시브 효과# : #u초마다 폭»; `u초마다`=? «격하는 폭발 발생 패시브 효과# : #u초마다 폭발 부적이 1개 준비되»; `c액티브`=? «와 패시브 효과는 동시에 발동되지 않음 액티브 효과# : MP #mpC»; `mpCon`=1000 «동되지 않음 액티브 효과# : MP #mpCon 소비, #time초 동안»; `time초`=? «브 효과# : MP #mpCon 소비, #time초 동안 #x개의 폭발 부적»; `x개의`=? «#mpCon 소비, #time초 동안 #x개의 폭발 부적 사용 가능,»; `s개에서`=? «적 사용 가능, 공격 스킬 1회당 최소 #s개에서 최대 #w개의 부적 사용»; `w개의`=? «공격 스킬 1회당 최소 #s개에서 최대 #w개의 부적 사용, 사용 개수만»; `cooltime초`=? «수만큼 표창 소비, 재사용 대기시간 : ooltime초»
  - 설명 없음: `time`=60, `cooltime`=120, `x`=46, `subTime`=10000, `u`=10, `lt`=(-250,-250), `rb`=(250,250), `lt2`=(-100,-130), `rb2`=(100,90), `w`=4, `s`=2, `q`=5, `v`=6
- **N24 스프레드 스로우** (400041001 스프레드 스로우): `mpCon`=1000 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 스로우류 스킬 사용»; `dummyStr명의`=? «: 4방향 추가, 추가되는 방향은 최대 #dummyStr명의 적을 #u%의 데미지로»; `u`=290 «방향은 최대 #dummyStr명의 적을 #u%의 데미지로 공격 쿼드러»; `dummyStr2명의`=? «: 3방향 추가, 추가되는 방향은 최대 #dummyStr2명의 적을 #damage%의»; `damage`=379 «향은 최대 #dummyStr2명의 적을 #damage%의 데미지로 공격 재사용»; `cooltime초`=? «ge%의 데미지로 공격 재사용 대기시간 ooltime초»
  - 설명 없음: `cooltime`=120, `time`=30, `dummyStr`=4, `dummyStr2`=4
- **N25 쿼드러플 스로우 VI** (4141000 쿼드러플 스로우 VI): `mpCon`=35 «MP #mpCon 소비, 표창 #bulle»; `bulletCount개`=? «MP #mpCon 소비, 표창 #bulletCount개 소비, 최대 #mobCo»; `mobCount명의`=? «#bulletCount개 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=670 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 4번 공격,»; `z번`=? «mage%의 데미지로 4번 공격, 공격 #z번 적중 시 다음 공격 강화»; `c강화`=? «공격 강화 쿼드러플 스로우 VI 발동 강화 쿼드러플 스로우 VI#»; `dummyStr명의`=? «c강화 쿼드러플 스로우 VI# : 최대 #dummyStr명의 적을 #dummyStr2»; `dummyStr2`=890 «# : 최대 #dummyStr명의 적을 #dummyStr2%의 데미지로 #dummy»; `dummyStr3번`=? «적을 #dummyStr2%의 데미지로 #dummyStr3번 공격»
  - 설명 없음: `z`=3, `cancelableTime`=210, `mobCount`=4, `dummyStr`=6, `dummyStr3`=4, `bulletCount`=4, `x`=90, `y`=30, `range`=405
- **N26 쇼다운 챌린지 VI** (4141005 쇼다운 챌린지 VI): `mpCon`=55 «MP #mpCon, 표창 #bulletCo»; `bulletConsume개`=? «MP #mpCon, 표창 #bulletConsume개 소비 최대 #mobCou»; `mobCount명의`=? «#bulletConsume개 소비 최대 #mobCount명의 적을 #damage%의»; `damage`=980 «소비 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하며 도발 도발당한»; `time초`=? «ount번 공격하며 도발 도발당한 적은 #time초 동안 부딪히지 않는»; `c부딪히지`=? «도발 도발당한 적은 #time초 동안 부딪히지 않는 상태 지속#, 획득»; `x`=6 «지속#, 획득 경험치 및 아이템 드롭률 #x% 증가, 보스 몬스터일»; `w`=57 «몬스터일 경우 효과 절반으로 감소 이후 #w%의 데미지로 #z번 공격»; `z번`=? «절반으로 감소 이후 #w%의 데미지로 #z번 공격하는 수리검 #u개»; `u개`=? «w%의 데미지로 #z번 공격하는 수리검 #u개 생성, 수리검은 마크 오»; `u2`=50 «경우 두 번째 수리검부터 최종 데미지 #u2% 감소, 일반 몬스터 공»; `w2`=200 «% 감소, 일반 몬스터 공격 시 데미지 #w2% 증가 수리검 재생성 대»; `s2초`=? «#w2% 증가 수리검 재생성 대기시간 #s2초»
  - 설명 없음: `mobCount`=6, `attackCount`=2, `bulletConsume`=3, `cancelableTime`=210, `u`=6, `time`=140, `z`=6, `s2`=5, `y`=5000, `nbdR`=310, `lt`=(-490,-230), `rb`=(20,80)
- **N27 써든레이드 VI** (4141008 써든레이드 VI): `mpCon`=320 «MP #mpCon 소비, 표창 1개 소비,»; `mobCount명의`=? «pCon 소비, 표창 1개 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=525 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격, 일반 몬스터 공격»; `x`=295 «번 공격, 일반 몬스터 공격 시 데미지 #x%p 증가 재사용 대기시간»; `cooltime초`=? «데미지 #x%p 증가 재사용 대기시간 ooltime초 [패시브 효과 : 마크»; `damPlus`=60 «과 : 마크 오브 어쌔신 VI의 데미지 #damPlus%p 증가]»
  - 설명 없음: `mobCount`=15, `attackCount`=7, `cancelableTime`=210, `cooltime`=14, `lt`=(-400,-375), `rb`=(400,250)
- **N28 포 시즌 VI** (4141009 포 시즌 VI): `mpCon`=330 «MP #mpCon 소비, 표창 1개 소비,»; `mobCount명의`=? «pCon 소비, 표창 1개 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=940 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격 스킬 #x회 적중»; `x회`=? «로 #attackCount번 공격 스킬 #x회 적중 시 다음 공격은 #»; `c포`=? «공격 스킬 #x회 적중 시 다음 공격은 포 시즌 VI : 램펀트#로»; `로`=? «다음 공격은 포 시즌 VI : 램펀트#로 강화 포 시즌 VI»; `w명의`=? «포 시즌 VI : 램펀트# : 최대 #w명의 적을 #w2%의 데미지로»; `w2`=838 «I : 램펀트# : 최대 #w명의 적을 #w2%의 데미지로 #w3번 공»; `w3번`=? «최대 #w명의 적을 #w2%의 데미지로 #w3번 공격 이후 #q%의 데미»; `q`=709 «#w2%의 데미지로 #w3번 공격 이후 #q%의 데미지로 #q2번 공»; `q2번`=? «#w3번 공격 이후 #q%의 데미지로 #q2번 공격하는 섬멸 #q3회»; `q3회`=? «q%의 데미지로 #q2번 공격하는 섬멸 #q3회 발동 재사용 대기시간 #»; `cooltime초`=? «는 섬멸 #q3회 발동 재사용 대기시간 ooltime초»
  - 설명 없음: `mobCount`=8, `attackCount`=7, `cooltime`=14, `x`=1, `cancelableTime`=210, `lt`=(-330,-340), `rb`=(330,100), `w`=8, `w3`=7, `q2`=7, `q3`=6
- **N29 생사여탈** (4141500 생사여탈): `mpCon`=1200 «MP #mpCon 소비, 시전 동작 중 무»; `v2`=20 «드 스로우 지속 중 참격의 최종 데미지 #v2% 증가 최대 #mobCo»; `mobCount명의`=? «참격의 최종 데미지 #v2% 증가 최대 #mobCount명의 적을 #damage%의»; `damage`=1433 «증가 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 참격이 #x회»; `x회`=? «attackCount번 공격하는 참격이 #x회 발생 #time초 동안»; `time초`=? «ount번 공격하는 참격이 #x회 발생 #time초 동안 임의의 경로를 지나»; `y`=1014 «#time초 동안 임의의 경로를 지나며 #y%의 데미지로 최대 #u명»; `u명의`=? «경로를 지나며 #y%의 데미지로 최대 #u명의 적을 #v번 공격하는 거»; `v번`=? «#y%의 데미지로 최대 #u명의 적을 #v번 공격하는 거대 표창 #z»; `z개`=? «u명의 적을 #v번 공격하는 거대 표창 #z개 생성 재사용 대기시간 #»; `cooltime초`=? «거대 표창 #z개 생성 재사용 대기시간 ooltime초»
  - 설명 없음: `mobCount`=15, `attackCount`=7, `lt`=(-1200,-800), `rb`=(1200,800), `updatableTime`=100000, `w`=2820, `w2`=90000, `cooltime`=360, `ndTime`=4300, `time`=60, `x`=33, `u`=15, `v`=7, `z`=5, `q`=81, `ignoreMobpdpR`=log10(x)*20+log30(x)*30, `bdR`=log20(x)*20+log30(x)*30
- **A20 바람의 시** (3101005 바람의 시): `mpCon`=15 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=178 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격»
  - 설명 없음: `lt`=(-420,-160), `rb`=(0,40), `mobCount`=6, `attackCount`=3
- **A21 퀴버 카트리지** (3101009 퀴버 카트리지): `u`=30 «#u% 확률로 #damage%»; `damage`=220 «#u% 확률로 #damage%의 데미지로 적을 공격하»
- **A22 플레시 미라주** (3111015 플레시 미라주): `mpCon`=90 «MP #mpCon 소비, #u번 공격 적중»; `u번`=? «MP #mpCon 소비, #u번 공격 적중 시 잔영이 #»; `w개`=? «n 소비, #u번 공격 적중 시 잔영이 #w개 생성되어 전방의 적 1명»; `u2번`=? «의 시, 퀴버 풀버스트, 애로우 레인은 #u2번 적중 시 1회 공격으로»; `mobCount명까지`=? «적까지 가는 경로에 부딪힌 적을 최대 #mobCount명까지 관통하며 #damage%»; `damage`=420 «최대 #mobCount명까지 관통하며 #damage%의 데미지로 #attac»; `attackCount번`=? «지 관통하며 #damage%의 데미지로 #attackCount번 공격 재사용 대기시간 #»; `cooltime초`=? «ackCount번 공격 재사용 대기시간 ooltime초 [패시브 효과 : 바람의»; `damPlus`=70 «: 바람의 시 공격 범위 증가, 데미지 #damPlus%p 증가]»
  - 설명 없음: `cooltime`=1, `u`=12, `u2`=7, `w`=3, `lt`=(-800,-500), `rb`=(800,500), `s`=400, `s2`=300, `q`=500, `q2`=450, `v`=30, `x`=700, `subTime`=500, `ballDelay`=480, `ballDelay1`=480, `ballDelay2`=480, `ballDelay3`=480, `attackCount`=4, `mobCount`=5, `lt2`=(-425,-180), `rb2`=(0,40)
- **A23 언카운터블 애로우** (3121015 언카운터블 애로우): `mpCon`=32 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적 #damage% 데미»; `damage`=350 «소비, 최대 #mobCount명의 적 #damage% 데미지로 #attack»; `attackCount번`=? «unt명의 적 #damage% 데미지로 #attackCount번 공격»
  - 설명 없음: `mobCount`=8, `attackCount`=5, `lt`=(-450,-200), `rb`=(10,50)
- **A24 윈드 오브 프레이** (3121052 윈드 오브 프레이): `mpCon`=200 «MP #mpCon 소비, #mobCount»; `mobCount명의`=? «MP #mpCon 소비, #mobCount명의 적에게 #damage%»; `damage`=335 «n 소비, #mobCount명의 적에게 #damage% 데미지로 #attack»; `attackCount번`=? «t명의 적에게 #damage% 데미지로 #attackCount번 공격 적중한 적은 #ti»; `time초`=? «ttackCount번 공격 적중한 적은 #time초 동안 이동속도 #s만큼»; `s만큼`=? «적중한 적은 #time초 동안 이동속도 #s만큼 감속 재사용 대기시간 #»; `cooltime초`=? «이동속도 #s만큼 감속 재사용 대기시간 ooltime초 [패시브 효과 : 애로우»; `damPlus`=90 «플래터와 설치 애로우 플래터의 데미지 #damPlus%p 증가]»
  - 설명 없음: `attackCount`=12, `mobCount`=12, `cooltime`=15, `lt`=(-400,-455), `rb`=(400,45), `s`=-30, `time`=20
- **A25 폭풍의 시 VI** (3141000 폭풍의 시 VI): `mpCon`=12 «MP #mpCon 소비, 발당 #damag»; `damage`=575 «MP #mpCon 소비, 발당 #damage%의 데미지 공격 적중 시»; `w2개`=? «획득, 최대 획득 가능한 특수 화살촉 #w2개 특수 화살촉 #s2개 획»; `s2개`=? «능한 특수 화살촉 #w2개 특수 화살촉 #s2개 획득 시 난사 모드 전환»; `c난사`=? «#s2개 획득 시 난사 모드 전환 가능 난사 모드# : MP #u2»; `u2`=12 «드 전환 가능 난사 모드# : MP #u2 소비, 공격 적중 시 특»; `q3`=750 «한 번에 더 많은 화살을 발사, 발당 #q3%의 데미지»
  - 설명 없음: `range`=400, `w`=10, `u`=6, `x`=10, `y`=5, `w2`=75, `s2`=40, `q`=1, `q2`=1, `z`=12
- **A26 엑스트라 퀴버 카트리지** (3141009 엑스트라 퀴버 카트리지): `mpCon`=120 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 특수 화살촉 추가»; `c마법`=? «추가 사용, 화살촉 소진 시 자동 종료 마법 화살# : #s%의 데미»; `s`=240 «소진 시 자동 종료 마법 화살# : #s%의 데미지로 공격 흡»; `c흡혈`=? «마법 화살# : #s%의 데미지로 공격 흡혈 화살# : #dummyS»; `dummyStr`=2910 «%의 데미지로 공격 흡혈 화살# : #dummyStr%의 데미지로 공격 퀴버»; `w2개`=? «데미지로 공격 퀴버 카트리지 당 최대 #w2개 장전 가능 자동 사용 모»; `w개`=? «는 각 카트리지에 장전된 화살의 총합이 #w개 이상일 때 엑스트라 퀴버»; `cooltime초`=? «버 카트리지 자동 발동 재사용 대기시간 ooltime초»
  - 설명 없음: `time`=30, `cooltime`=30, `w`=50, `w2`=50
- **A27 언카운터블 애로우 VI** (3141002 언카운터블 애로우 VI): `mpCon`=37 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=610 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격 강화 언카운터블»; `c강화`=? «데미지로 #attackCount번 공격 강화 언카운터블 애로우# :»; `u`=42 «강화 언카운터블 애로우# : MP #u 소비, 최대 #w명의 적»; `w명의`=? «블 애로우# : MP #u 소비, 최대 #w명의 적을 #v%의 데미지로»; `v`=650 «MP #u 소비, 최대 #w명의 적을 #v%의 데미지로 #s번 공격»; `s번`=? «최대 #w명의 적을 #v%의 데미지로 #s번 공격 재발동 대기시간 #»; `q초`=? «데미지로 #s번 공격 재발동 대기시간 #q초 [패시브 효과 : 어드밴»; `damPlus`=378 «과 : 어드밴스드 파이널 어택의 데미지 #damPlus%p 증가]»
  - 설명 없음: `mobCount`=8, `attackCount`=5, `lt`=(-480,-205), `rb`=(30,130), `w`=12, `s`=5, `q`=6
- **A28 윈드 오브 프레이 VI** (3141015 윈드 오브 프레이 VI): `mpCon`=230 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=570 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격 적중한 적은 #ti»; `time초`=? «ttackCount번 공격 적중한 적은 #time초 동안 이동속도 #s만큼»; `s만큼`=? «적중한 적은 #time초 동안 이동속도 #s만큼 감속 재사용 대기시간 #»; `cooltime초`=? «이동속도 #s만큼 감속 재사용 대기시간 ooltime초»
  - 설명 없음: `attackCount`=12, `mobCount`=12, `cooltime`=15, `lt`=(-400,-455), `rb`=(400,75), `s`=-30, `time`=20
- **A29 어센던트 셰이드** (3141500 어센던트 셰이드): `mpCon`=1000 «MP #mpCon 소비, 시전 동작 중 무»; `mobCount명의`=? «Con 소비, 시전 동작 중 무적 최대 #mobCount명의 적을 #damage%의»; `damage`=1425 «무적 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격하는 화살 세례가 #»; `q회`=? «ackCount번 공격하는 화살 세례가 #q회 발생 마지막 화살 세례»; `time초`=? «례가 #q회 발생 마지막 화살 세례 후 #time초 동안 공격 적중 시 #s»; `s초`=? «례 후 #time초 동안 공격 적중 시 #s초 마다 최대 #z명의 적을»; `z명의`=? «동안 공격 적중 시 #s초 마다 최대 #z명의 적을 #x%의 데미지로»; `x`=1543 «중 시 #s초 마다 최대 #z명의 적을 #x%의 데미지로 #y번 공격»; `y번`=? «최대 #z명의 적을 #x%의 데미지로 #y번 공격하는 화살 세례 #q»; `q2회`=? «의 데미지로 #y번 공격하는 화살 세례 #q2회 발동 재사용 대기시간 #»; `cooltime초`=? «살 세례 #q2회 발동 재사용 대기시간 ooltime초»
  - 설명 없음: `attackCount`=14, `mobCount`=15, `cooltime`=360, `lt`=(-1200,-800), `rb`=(1200,800), `updatableTime`=6000, `ndTime`=5560, `time`=30, `y`=8, `z`=15, `s`=3, `q`=39, `q2`=7, `ignoreMobpdpR`=log10(x)*20+log30(x)*30, `bdR`=log20(x)*20+log30(x)*30, `delayedSkillUseRequestTime`=4560
- **A30 닷지** (3110007 닷지): `er`=30 «#er% 확률로 회피, 회피 성»; `time초`=? «#er% 확률로 회피, 회피 성공 후 #time초 동안 이어지는 모든 공격»; `stanceProp`=40 «는 모든 공격은 크리티컬 판정, 스탠스 #stanceProp% 증가, 최대 HP #m»; `mhpR`=40 «stanceProp% 증가, 최대 HP #mhpR% 증가 / 일정 확률로»
  - 설명 없음: `time`=1, `x`=1
- **V20 쇼크 웨이브** (5101012 쇼크 웨이브): `mpCon`=24 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=370 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격»
  - 설명 없음: `attackCount`=2, `mobCount`=6, `lt`=(-325,-170), `rb`=(10,20)
- **V21 씨 서펜트 버스트** (5101019 씨 서펜트 버스트): `mobCount명의`=? «최대 #mobCount명의 적을 #damage% 데»; `damage`=111 «최대 #mobCount명의 적을 #damage% 데미지로 #attack»; `attackCount번`=? «nt명의 적을 #damage% 데미지로 #attackCount번 공격 재사용 대기시간 #»; `cooltime초`=? «ackCount번 공격 재사용 대기시간 ooltime초»
  - 설명 없음: `mobCount`=6, `attackCount`=4, `lt`=(-540,-190), `rb`=(10,50), `cooltime`=11, `mpCon`=40
- **V22 럭키 다이스** (5111007 럭키 다이스): `mpCon`=60 «MP #mpCon 소비, 주사위 버프 지속»; `time초`=? «mpCon 소비, 주사위 버프 지속시간 #time초 1 : 럭키 다이스 재사»; `pddR`=30 «용 대기시간 50% 감소 2 : 방어력 #pddR% 증가 3 : 공격력 #»; `s`=15 «방어력 #pddR% 증가 3 : 공격력 #s 증가 4 : 크리티컬 확»; `cr`=15 «공격력 #s 증가 4 : 크리티컬 확률 r% 증가 5 : 데미지 #»; `damR`=20 «티컬 확률 r% 증가 5 : 데미지 #damR% 증가 6 : 경험치 획»; `expR`=30 «#damR% 증가 6 : 경험치 획득량 #expR% 증가 재사용 대기시간»; `cooltime초`=? «득량 #expR% 증가 재사용 대기시간 ooltime초»
  - 설명 없음: `time`=180, `cooltime`=180, `mhpR`=20, `mmpR`=20, `u`=17, `v`=17, `w`=15
- **V23 터닝 킥** (5111002 터닝 킥): `mpCon`=27 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=433 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격 #prop%의 확률»; `prop`=50 «데미지로 #attackCount번 공격 #prop%의 확률로 #time초»; `time초`=? «Count번 공격 #prop%의 확률로 #time초 동안 기절»
  - 설명 없음: `attackCount`=4, `mobCount`=8, `time`=7, `lt`=(-230,-170), `rb`=(230,50), `hcTime`=1, `hcProp`=5
- **V24 피스트 인레이지** (5121007 피스트 인레이지): `mpCon`=32 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=280 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격»
  - 설명 없음: `attackCount`=10, `mobCount`=3, `lt`=(-320,-150), `rb`=(20,70), `lt2`=(-550,-100), `rb2`=(-50,40), `v`=200, `time`=360
- **V25 전함 노틸러스** (5121013 전함 노틸러스): `mpCon`=350 «MP #mpCon 소비, #damage%»; `damage`=440 «MP #mpCon 소비, #damage% 데미지로 최대 #mob»; `mobCount명의`=? «소비, #damage% 데미지로 최대 #mobCount명의 적을 #attackCou»; `attackCount번`=? «미지로 최대 #mobCount명의 적을 #attackCount번 공격 [파이널 어택류»; `y`=165 «레이트 넵투누스로 공격 시 단일 적에게 #y% 데미지의 추가 공격 #»; `w번이`=? «단일 적에게 #y% 데미지의 추가 공격 #w번이 #x% 확률로 발동, 넵»; `x`=100 «게 #y% 데미지의 추가 공격 #w번이 #x% 확률로 발동, 넵투누스»; `cooltime초`=? «의해서는 발동하지 않음 재사용 대기시간 ooltime초»
  - 설명 없음: `attackCount`=7, `mobCount`=15, `cooltime`=60, `lt`=(-500,-450), `rb`=(500,250), `attackDelay`=1950, `w`=2
- **V26 훅 봄버** (5121016 훅 봄버): `mpCon`=46 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=565 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격»
  - 설명 없음: `mobCount`=7, `attackCount`=4, `prop`=0, `x`=0, `lt`=(-400,-200), `rb`=(20,80)
- **V27 라이트닝 폼** (400051002 라이트닝 폼): `mpCon`=1000 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 최종 데미지 #in»; `indiePMdR`=26 «소비, #time초 동안 최종 데미지 #indiePMdR% 증가 에너지 오브 최대»; `w회까지`=? «diePMdR% 증가 에너지 오브 최대 #w회까지 사용 가능 에너지 오브는»; `mobCount명의`=? «가능 에너지 오브는 일정 시간마다 최대 #mobCount명의 적을 #damage%의»; `damage`=924 «간마다 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격, 오브 1개당 한명»; `s회까지`=? «격, 오브 1개당 한명의 적에게는 최대 #s회까지 공격 가능 추가 크리티컬»; `cr`=50 «s회까지 공격 가능 추가 크리티컬 확률 r%, 몬스터 방어율 #ig»; `ignoreMobpdpR`=50 «크리티컬 확률 r%, 몬스터 방어율 #ignoreMobpdpR% 추가 무시 재사용 대기»; `cooltime초`=? «bpdpR% 추가 무시 재사용 대기시간 ooltime초»
  - 설명 없음: `time`=30, `cooltime`=120, `y`=1053062, `attackCount`=10, `mobCount`=10, `w`=3, `s`=14
- **V28 피스트 인레이지 VI** (5141000 피스트 인레이지 VI): `mpCon`=52 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=482 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격, 서펜트 어썰트 인»; `x초`=? «공격, 서펜트 어썰트 인레이지 발동 시 #x초 동안 슈퍼 피스트 인레이»; `c슈퍼`=? «동안 슈퍼 피스트 인레이지 사용 가능  슈퍼 피스트 인레이지# : M»; `y`=52 «슈퍼 피스트 인레이지# : MP #y 소비, 최대 #z명의 적»; `z명의`=? «인레이지# : MP #y 소비, 최대 #z명의 적을 #s2%의 데미지로»; `s2`=291 «MP #y 소비, 최대 #z명의 적을 #s2%의 데미지로 #u2번 공»; `u2번`=? «최대 #z명의 적을 #s2%의 데미지로 #u2번 공격 이후 최대 #v2명»; `v2명의`=? «%의 데미지로 #u2번 공격 이후 최대 #v2명의 적을 #w2%의 데미지로»; `w2`=453 «u2번 공격 이후 최대 #v2명의 적을 #w2%의 데미지로 #q2번 공»; `q2번`=? «대 #v2명의 적을 #w2%의 데미지로 #q2번 공격하는 충격파 발생»
  - 설명 없음: `attackCount`=10, `mobCount`=4, `lt`=(-320,-200), `rb`=(20,80), `lt2`=(-550,-100), `rb2`=(-50,40), `v`=200, `time`=360, `u`=1, `x`=10, `z`=4, `u2`=3, `v2`=4, `q2`=10
- **V29 전함 노틸러스 VI** (5141009 전함 노틸러스 VI): `mpCon`=385 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=888 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격 [파이널 어택류»; `x`=100 «피스트, 리버레이트 넵투누스로 공격 시 #x% 확률로 #y%의 데미지»; `y`=535 «이트 넵투누스로 공격 시 #x% 확률로 #y%의 데미지로 #w번 추가»; `w번`=? «격 시 #x% 확률로 #y%의 데미지로 #w번 추가 공격 넵투누스 인레»; `cooltime초`=? «의해서는 발동하지 않음 재사용 대기시간 ooltime초»
  - 설명 없음: `attackCount`=7, `mobCount`=15, `cooltime`=60, `lt`=(-500,-450), `rb`=(500,250), `w`=2, `attackDelay`=1740
- **V30 훅 봄버 VI** (5141015 훅 봄버 VI): `mpCon`=56 «MP #mpCon 소비, 최대 #mobCo»; `mobCount명의`=? «MP #mpCon 소비, 최대 #mobCount명의 적을 #damage%의»; `damage`=946 «소비, 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 공격 [패시브 효과 :»; `u`=75 «효과 : 피스트 인레이지 VI의 데미지 #u%p 증가, 슈퍼 피스트»; `damPlus`=75 «증가, 슈퍼 피스트 인레이지의 데미지 #damPlus%p 증가, 슈퍼 피스트»; `v`=128 «슈퍼 피스트 인레이지 충격파의 데미지 #v%p 증가]»
  - 설명 없음: `mobCount`=8, `attackCount`=4, `lt`=(-460,-230), `rb`=(70,80)
- **V31 헤이메이커** (5141507 헤이메이커): `mpCon`=1000 «MP #mpCon 소비, 시전 동작 중 무»; `mobCount명의`=? «동작 중 무적 스트레이트를 내질러 최대 #mobCount명의 적을 #damage%의»; `damage`=3990 «내질러 최대 #mobCount명의 적을 #damage%의 데미지로 #attac»; `attackCount번`=? «t명의 적을 #damage%의 데미지로 #attackCount번 피해를 주는 여파가 #d»; `dummyStr회`=? «tackCount번 피해를 주는 여파가 #dummyStr회 발생하고, 엑스킥으로 연»; `dummyStr3`=4270 «회 발생하고, 엑스킥으로 연달아 강타해 #dummyStr3%의 데미지로 #dummy»; `dummyStr4번`=? «강타해 #dummyStr3%의 데미지로 #dummyStr4번 데미지를 가하는 치명상»; `dummyStr5회`=? «mmyStr4번 데미지를 가하는 치명상 #dummyStr5회 발생 몬스터 방어율 #d»; `dummyStr6`=60 «dummyStr5회 발생 몬스터 방어율 #dummyStr6% 추가 무시, 보스 몬스»; `dummyStr7`=40 «가 무시, 보스 몬스터 공격 시 데미지 #dummyStr7% 증가, 크리티컬 확률»; `cr`=100 «ummyStr7% 증가, 크리티컬 확률 r%»
  - 설명 없음: `cooltime`=240, `mobCount`=15, `attackCount`=12, `lt`=(-1200,-800), `rb`=(1200,800), `ndTime`=2920, `updatableTime`=5000, `6thCount`=3, `dummyStr`=10, `dummyStr4`=15, `dummyStr5`=19, `ignoreMobpdpR`=60+log10(x)*10+log20(x)*10+log30(x)*20, `bdR`=40+log10(x)*10+log20(x)*10
- **V32 인듀어런스** (5100013 인듀어런스): `w초`=? «HP와 MP가 #w초 마다 #x%씩 회복»; `x`=5 «HP와 MP가 #w초 마다 #x%씩 회복»
  - 설명 없음: `y`=5000, `w`=5
- **B30 홀리 파운틴** (2311011 홀리 파운틴): `mpCon`=40 «MP #mpCon 소비, #time초 동안»; `time초`=? «MP #mpCon 소비, #time초 동안 지속, 사용 시 H»; `x`=40 «#time초 동안 지속, 사용 시 HP #x% 회복, 총 #y번 사용»; `y번`=? «지속, 사용 시 HP #x% 회복, 총 #y번 사용 가능 재사용 대기시»; `cooltime초`=? «총 #y번 사용 가능 재사용 대기시간 ooltime초»
  - 설명 없음: `time`=60, `y`=20, `cooltime`=60, `lt`=(-200,-125), `rb`=(200,30)
- **B31 홀리 워터** (2321015 홀리 워터): `c패시브`=? «패시브 효과# : 엔젤레이 #u»; `u번`=? «패시브 효과# : 엔젤레이 #u번 적중 시 성수 1개 획득»; `w개까지`=? «적중 시 성수 1개 획득, 성수는 최대 #w개까지 획득 가능 액티브 효»; `c액티브`=? «득, 성수는 최대 #w개까지 획득 가능 액티브 효과# : MP #mpC»; `mpCon`=100 «획득 가능 액티브 효과# : MP #mpCon 소비, 성수 최소 1개»; `q초`=? «이 충분하지 않으면 일부만 생성 성수는 #q초 동안 유지되며 지능 #s»; `s2`=2500 «생성 성수는 #q초 동안 유지되며 지능 #s2 당 지속시간 #q2초 증»; `q2초`=? «동안 유지되며 지능 #s2 당 지속시간 #q2초 증가 성수에 닿으면 최대»; `u2`=5 «q2초 증가 성수에 닿으면 최대 HP의 #u2%를 회복하며 지능 #do»; `dot`=2500 «최대 HP의 #u2%를 회복하며 지능 #dot 당 회복량 #w2% 증가»; `w2`=1 «%를 회복하며 지능 #dot 당 회복량 #w2% 증가, 회복량은 합적용»; `z`=50 «량 #w2% 증가, 회복량은 합적용되며 #z%까지 증가 가능 지속시간»; `v2`=50 «성수가 소멸했다면 소멸한 성수 개수의 #v2%만큼 성수 획득 재사용»; `cooltime초`=? «#v2%만큼 성수 획득 재사용 대기시간 ooltime초»
  - 설명 없음: `u`=7, `w`=5, `range`=200, `x`=50, `y`=80, `s`=40, `q`=5, `q2`=1, `v`=60, `cooltime`=10, `lt`=(-60,-100), `rb`=(60,20)
- **B32 리저렉션** (2321006 리저렉션): `mpCon`=150 «MP #mpCon 소비, 범위 내 사망한»; `time초`=? «범위 내 사망한 파티원 전원 부활 후 #time초 동안 무적 재사용 대기시»; `cooltime초`=? «#time초 동안 무적 재사용 대기시간 ooltime초 [패시브 효과 : 데미지»; `damR`=23 «oltime초 [패시브 효과 : 데미지 #damR% 증가]»
  - 설명 없음: `lt`=(-400,-350), `rb`=(400,250), `cooltime`=300, `time`=8
- **N30 스로우 블래스팅** (400041061 스로우 블래스팅): `c폭발`=? «폭발 부적# : 수리검을 던지»; `v명의`=? «공격 스킬이 적중한 적 주위에서 최대 #v명의 적을 #z%의 데미지로»; `z`=1045 «적중한 적 주위에서 최대 #v명의 적을 #z%의 데미지로 #q번 공격»; `q번`=? «최대 #v명의 적을 #z%의 데미지로 #q번 공격하는 폭발 발생»; `c패시브`=? «의 데미지로 #q번 공격하는 폭발 발생 패시브 효과# : #u초마다 폭»; `u초마다`=? «격하는 폭발 발생 패시브 효과# : #u초마다 폭발 부적이 1개 준비되»; `c액티브`=? «와 패시브 효과는 동시에 발동되지 않음 액티브 효과# : MP #mpC»; `mpCon`=1000 «동되지 않음 액티브 효과# : MP #mpCon 소비, #time초 동안»; `time초`=? «브 효과# : MP #mpCon 소비, #time초 동안 #x개의 폭발 부적»; `x개의`=? «#mpCon 소비, #time초 동안 #x개의 폭발 부적 사용 가능,»; `s개에서`=? «적 사용 가능, 공격 스킬 1회당 최소 #s개에서 최대 #w개의 부적 사용»; `w개의`=? «공격 스킬 1회당 최소 #s개에서 최대 #w개의 부적 사용, 사용 개수만»; `cooltime초`=? «수만큼 표창 소비, 재사용 대기시간 : ooltime초»
  - 설명 없음: `time`=60, `cooltime`=120, `x`=46, `subTime`=10000, `u`=10, `lt`=(-250,-250), `rb`=(250,250), `lt2`=(-100,-130), `rb2`=(100,90), `w`=4, `s`=2, `q`=5, `v`=6

## 부록 B. 사거리 요약 (B단계 1·2·3칸 변환용)

원본 그림·좌표는 **캐릭터가 왼쪽을 볼 때** 기준이다. `lt.x` 가 음수일수록 앞(공격 방향)으로 멀다. 앞 거리 = `-lt.x`, 뒤 거리 = `rb.x`, 위 = `-lt.y`, 아래 = `rb.y` (px, 100px = 1 월드 단위).

| 스킬 | 원본 | lt | rb | 앞(px) | 뒤(px) | 위/아래(px) | range | mobCount | attackCount | ball |
|---|---|---|---|---|---|---|---|---|---|---|
| H01 슬래시 블러스트 | 1001005 | (-285,-145) | (10,30) | 285 | 10 | 145/30 |  | 6 | 1 |  |
| H02 브랜디쉬 | 1101011 | (-290,-180) | (10,40) | 290 | 10 | 180/40 |  | 6 | 2 |  |
| H03 패닉 | 1111003 |  |  |  |  |  |  |  |  |  |
| H04 코마 | 1111003 |  |  |  |  |  |  |  |  |  |
| H05 인레이지 | 1120010 |  |  |  |  |  |  | 3 |  |  |
| H06 인사이징 | 1121015 | (-380,-310) | (120,50) | 380 | 120 | 310/50 |  | 8 | 4 |  |
| H07 오라 블레이드 | 1111016 |  |  |  |  |  |  | 8 | 5 |  |
| H08 레이징 블로우 | 1121008 | (-350,-220) | (20,70) | 350 | 20 | 220/70 |  | 8 | 4 |  |
| H09 레이지 업라이징 | 1121052 | (-420,-600) | (100,20) | 420 | 100 | 600/20 |  | 10 | 8 |  |
| H10 발할라 | 1121054 |  |  |  |  |  |  | 6 | 2 |  |
| H11 에픽 어드벤쳐 | 1121053 |  |  |  |  |  |  |  |  |  |
| H12 소드 오브 버닝 소울 | 400011001 |  |  |  |  |  |  | 8 | 12 |  |
| H13 콤보 데스폴트 | 400011027 | (-690,-350) | (520,190) | 690 | 520 | 350/190 |  | 15 | 14 |  |
| H14 소드 일루전 | 400011124 |  |  |  |  |  |  | 8 | 4 |  |
| H15 콤보 인스팅트 | 400011073 |  |  |  |  |  |  | 6 | 6 |  |
| B01 에너지 볼트 | 2001008 | (-120,-75) | (120,75) | 120 | 120 | 75/75 | 340 | 4 | 4 | 있음 |
| B02 홀리 애로우 | 2301005 | (-440,-130) | (-20,20) | 440 | -20 | 130/20 |  | 4 | 3 |  |
| B03 샤이닝 레이 | 2311004 | (-250,-230) | (250,140) | 250 | 250 | 230/140 |  | 6 | 4 |  |
| B04 홀리 매직쉘 | 2311009 | (-400,-300) | (400,300) | 400 | 400 | 300/300 |  |  |  |  |
| B05 트라이엄프 페더 | 2311015 |  |  |  |  |  |  |  | 4 |  |
| B06 엔젤레이 | 2321007 |  |  |  |  |  | 500 | 1 | 14 | 있음 |
| B07 빅뱅 | 2321001 | (-300,-230) | (300,160) | 300 | 300 | 230/160 |  | 10 | 4 |  |
| B08 바하뮤트 | 2321003 |  |  |  |  |  |  | 3 | 3 |  |
| B09 인피니티 | 2320004 |  |  |  |  |  |  |  |  |  |
| B10 헤븐즈 도어 | 2321052 | (-550,-550) | (550,130) | 550 | 550 | 550/130 |  | 15 | 8 |  |
| B11 어드밴스드 블레스 | 2321005 |  |  |  |  |  |  |  |  |  |
| B12 프레이 | 400021003 |  |  |  |  |  |  |  |  |  |
| B13 엔젤 오브 제미니 | 400021032 |  |  |  |  |  |  | 4 | 5 |  |
| B14 피스메이커 | 400021070 |  |  |  |  |  |  | 6 | 4 |  |
| B15 디바인 퍼니시먼트 | 400021086 | (-570,-380) | (40,30) | 570 | 40 | 380/30 |  | 6 | 10 |  |
| N01 럭키 세븐 | 4001344 | (-300,-145) | (10,5) | 300 | 10 | 145/5 |  | 5 | 3 |  |
| N02 드레인 | 21101005 |  |  |  |  |  |  |  |  |  |
| N03 트리플 스로우 | 4111010 |  |  |  |  |  |  |  |  |  |
| N04 쉐도우 파트너 | 4111002 |  |  |  |  |  |  |  |  |  |
| N05 다크 플레어 | 4111007 |  |  |  |  |  |  | 3 |  |  |
| N06 쿼드러플 스로우 | 4121013 |  |  |  |  |  |  |  |  |  |
| N07 써든레이드 | 4121016 | (-400,-350) | (400,250) | 400 | 400 | 350/250 |  | 15 | 7 |  |
| N08 쇼다운 챌린지 | 4121017 | (-480,-220) | (5,40) | 480 | 5 | 220/40 |  | 6 | 2 |  |
| N09 다크 사이트 | 4001003 |  |  |  |  |  |  |  |  |  |
| N10 포 시즌 | 4121052 | (-300,-330) | (300,80) | 300 | 300 | 330/80 |  | 8 | 7 |  |
| N11 블리딩 톡신 | 4121054 |  |  |  |  |  |  |  |  |  |
| N12 래피드 스로우 | 400041059 |  |  |  |  |  |  | 8 | 5 |  |
| N13 쉐도우 스피어 | 400041008 |  |  |  |  |  |  |  | 2 |  |
| N14 풍마수리검 | 400041020 |  |  |  |  |  |  | 6 | 7 |  |
| N15 다크로드의 비전서 | 400041038 | (-450,-650) | (450,150) | 450 | 450 | 650/150 |  | 7 |  |  |
| A01 애로우 블로우 | 3001004 |  |  |  |  |  |  | 5 |  |  |
| A02 애로우 봄 | 80004000 | (-130,-100) | (130,100) | 130 | 130 | 100/100 | 380 | 6 |  | 있음 |
| A03 인플레임 |  |  |  |  |  |  |  |  |  |  |
| A04 피닉스 | 3111005 |  |  |  |  |  |  | 4 |  |  |
| A05 애로우 플래터 | 3111013 | (-60,-60) | (60,60) | 60 | 60 | 60/60 |  | 4 | 1 | 있음 |
| A06 폭풍의 시 | 3121020 |  |  |  |  |  | 400 |  |  | 있음 |
| A07 애로우 일루전 | 3221014 | (-350,-135) | (350,5) | 350 | 350 | 135/5 |  | 8 |  |  |
| A08 샤프 아이즈 | 3121002 |  |  |  |  |  |  |  |  |  |
| A09 일루전 스텝 | 3120007 |  |  |  |  |  |  |  |  |  |
| A10 애로우 레인 | 400031002 |  |  |  |  |  |  |  |  |  |
| A11 콘센트레이션 | 3110012 |  |  |  |  |  |  |  |  |  |
| A12 퀴버 풀버스트 | 400031028 |  |  |  |  |  | 550 | 6 | 9 |  |
| A13 가이디드 애로우 | 400031000 | (-500,-350) | (500,350) | 500 | 500 | 350/350 |  |  | 1 |  |
| A14 실루엣 미라주 | 400031053 | (-20,0) | (0,0) | 20 | 0 | 0/0 |  |  | 3 |  |
| A15 잔영의 시 | 400031020 | (-600,-300) | (-10,300) | 600 | -10 | 300/300 |  |  | 3 |  |
| V01 써머솔트 킥 | 5001002 | (-170,-185) | (90,5) | 170 | 90 | 185/5 |  | 6 | 2 |  |
| V02 백 스핀 블로우 | 5111002 | (-230,-170) | (230,50) | 230 | 230 | 170/50 |  | 8 | 4 |  |
| V03 스크류 펀치 | 5111009 | (-450,-90) | (2,2) | 450 | 2 | 90/2 |  | 8 | 2 |  |
| V04 에너지 버스트 | 400051011 | (-750,-650) | (750,350) | 750 | 750 | 650/350 |  | 15 | 15 |  |
| V05 트랜스폼 |  |  |  |  |  |  |  |  |  |  |
| V06 드래곤 스트라이크 |  |  |  |  |  |  |  |  |  |  |
| V07 데몰리션 | 151120009 |  |  |  |  |  |  |  |  |  |
| V08 타임 리프 | 5121010 |  |  |  |  |  |  |  |  |  |
| V09 언위어링 넥타 | 5221054 |  |  |  |  |  |  |  |  |  |
| V10 스티뮬레이트 | 5121054 |  |  |  |  |  |  |  |  |  |
| V11 가드 크러시 | 5120014 |  |  |  |  |  |  |  |  |  |
| V12 하울링 피스트 | 400051070 | (-420,-330) | (100,150) | 420 | 100 | 330/150 |  | 8 | 6 |  |
| V13 서펜트 스크류 | 400051015 | (-275,-145) | (275,55) | 275 | 275 | 145/55 |  | 10 | 3 |  |
| V14 퓨리어스 차지 | 400051042 | (-550,-165) | (5,65) | 550 | 5 | 165/65 |  | 8 | 10 |  |
| V15 리버레이트 넵투누스 | 5141500 | (-1200,-800) | (1200,800) | 1200 | 1200 | 800/800 |  | 15 | 13 |  |
| H20 플래시 슬래시 | 1101014 |  |  |  |  |  | 600 | 6 | 5 |  |
| H21 브레이브 슬래시 | 1111010 | (-320,-190) | (10,60) | 320 | 10 | 190/60 |  | 6 | 3 |  |
| H22 스카링 소드 | 1111003 |  |  |  |  |  |  |  |  |  |
| H23 레이징 블로우 VI | 1141000 | (-360,-240) | (40,70) | 360 | 40 | 240/70 |  | 8 | 4 |  |
| H24 인사이징 VI | 1141008 | (-380,-320) | (120,70) | 380 | 120 | 320/70 |  | 8 | 4 |  |
| H25 레이지 업라이징 VI | 1141002 | (-460,-600) | (110,140) | 460 | 110 | 600/140 |  | 10 | 8 |  |
| H26 발할라 VI | 1141006 |  |  |  |  |  |  | 6 | 5 |  |
| H27 스피릿 칼리버 | 1141500 | (-1200,-800) | (1200,800) | 1200 | 1200 | 800/800 |  | 15 | 14 |  |
| H30 스피릿 블레이드 | 1101006 | (-300,-200) | (300,200) | 300 | 300 | 200/200 |  |  |  |  |
| H31 파이널 어택 | 1100002 |  |  |  |  |  |  |  |  |  |
| H32 어드밴스드 파이널 어택 | 1120013 |  |  |  |  |  |  |  | 3 |  |
| H33 콤보 인스팅트 | 400011073 |  |  |  |  |  |  | 6 | 6 |  |
| B20 힐 | 2301002 | (-225,-200) | (225,200) | 225 | 225 | 200/200 |  | 6 |  |  |
| B21 제네시스 | 2321008 | (-400,-350) | (400,250) | 400 | 400 | 350/250 |  | 15 | 10 |  |
| B22 엔젤레이 VI | 2341000 |  |  |  |  |  | 500 | 4 | 14 |  |
| B23 바하뮤트 VI | 2341013 |  |  |  |  |  |  | 5 | 3 |  |
| B24 제네시스 VI | 2341009 | (-460,-450) | (460,250) | 460 | 460 | 450/250 |  | 15 | 10 |  |
| B25 헤븐즈 도어 VI | 2341011 | (-580,-550) | (580,130) | 580 | 580 | 550/130 |  | 15 | 10 |  |
| B26 홀리 어드밴트 | 2341500 | (-1200,-800) | (1200,800) | 1200 | 1200 | 800/800 |  | 15 | 8 |  |
| N20 슈리켄 버스트 | 4101013 | (-170,-100) | (80,40) | 170 | 80 | 100/40 |  | 1 | 1 |  |
| N21 윈드 탈리스만 | 4101010 |  |  |  |  |  | 350 | 6 |  | 있음 |
| N22 슈리켄 챌린지 | 4111015 | (-420,-200) | (-40,40) | 420 | -40 | 200/40 |  | 8 | 4 |  |
| N23 스로우 블래스팅 | 400041061 | (-250,-250) | (250,250) | 250 | 250 | 250/250 |  |  |  |  |
| N24 스프레드 스로우 | 400041001 |  |  |  |  |  |  |  |  |  |
| N25 쿼드러플 스로우 VI | 4141000 |  |  |  |  |  | 405 | 4 |  |  |
| N26 쇼다운 챌린지 VI | 4141005 | (-490,-230) | (20,80) | 490 | 20 | 230/80 |  | 6 | 2 |  |
| N27 써든레이드 VI | 4141008 | (-400,-375) | (400,250) | 400 | 400 | 375/250 |  | 15 | 7 |  |
| N28 포 시즌 VI | 4141009 | (-330,-340) | (330,100) | 330 | 330 | 340/100 |  | 8 | 7 |  |
| N29 생사여탈 | 4141500 | (-1200,-800) | (1200,800) | 1200 | 1200 | 800/800 |  | 15 | 7 |  |
| A20 바람의 시 | 3101005 | (-420,-160) | (0,40) | 420 | 0 | 160/40 |  | 6 | 3 |  |
| A21 퀴버 카트리지 | 3101009 |  |  |  |  |  |  |  |  |  |
| A22 플레시 미라주 | 3111015 | (-800,-500) | (800,500) | 800 | 800 | 500/500 |  | 5 | 4 |  |
| A23 언카운터블 애로우 | 3121015 | (-450,-200) | (10,50) | 450 | 10 | 200/50 |  | 8 | 5 |  |
| A24 윈드 오브 프레이 | 3121052 | (-400,-455) | (400,45) | 400 | 400 | 455/45 |  | 12 | 12 |  |
| A25 폭풍의 시 VI | 3141000 |  |  |  |  |  | 400 |  |  | 있음 |
| A26 엑스트라 퀴버 카트리지 | 3141009 |  |  |  |  |  |  |  |  |  |
| A27 언카운터블 애로우 VI | 3141002 | (-480,-205) | (30,130) | 480 | 30 | 205/130 |  | 8 | 5 |  |
| A28 윈드 오브 프레이 VI | 3141015 | (-400,-455) | (400,75) | 400 | 400 | 455/75 |  | 12 | 12 |  |
| A29 어센던트 셰이드 | 3141500 | (-1200,-800) | (1200,800) | 1200 | 1200 | 800/800 |  | 15 | 14 |  |
| A30 닷지 | 3110007 |  |  |  |  |  |  |  |  |  |
| V20 쇼크 웨이브 | 5101012 | (-325,-170) | (10,20) | 325 | 10 | 170/20 |  | 6 | 2 |  |
| V21 씨 서펜트 버스트 | 5101019 | (-540,-190) | (10,50) | 540 | 10 | 190/50 |  | 6 | 4 |  |
| V22 럭키 다이스 | 5111007 |  |  |  |  |  |  |  |  |  |
| V23 터닝 킥 | 5111002 | (-230,-170) | (230,50) | 230 | 230 | 170/50 |  | 8 | 4 |  |
| V24 피스트 인레이지 | 5121007 | (-320,-150) | (20,70) | 320 | 20 | 150/70 |  | 3 | 10 | 있음 |
| V25 전함 노틸러스 | 5121013 | (-500,-450) | (500,250) | 500 | 500 | 450/250 |  | 15 | 7 |  |
| V26 훅 봄버 | 5121016 | (-400,-200) | (20,80) | 400 | 20 | 200/80 |  | 7 | 4 |  |
| V27 라이트닝 폼 | 400051002 |  |  |  |  |  |  | 10 | 10 |  |
| V28 피스트 인레이지 VI | 5141000 | (-320,-200) | (20,80) | 320 | 20 | 200/80 |  | 4 | 10 | 있음 |
| V29 전함 노틸러스 VI | 5141009 | (-500,-450) | (500,250) | 500 | 500 | 450/250 |  | 15 | 7 |  |
| V30 훅 봄버 VI | 5141015 | (-460,-230) | (70,80) | 460 | 70 | 230/80 |  | 8 | 4 |  |
| V31 헤이메이커 | 5141507 | (-1200,-800) | (1200,800) | 1200 | 1200 | 800/800 |  | 15 | 12 |  |
| V32 인듀어런스 | 5100013 |  |  |  |  |  |  |  |  |  |
| B30 홀리 파운틴 | 2311011 | (-200,-125) | (200,30) | 200 | 200 | 125/30 |  |  |  |  |
| B31 홀리 워터 | 2321015 | (-60,-100) | (60,20) | 60 | 60 | 100/20 | 200 |  |  |  |
| B32 리저렉션 | 2321006 | (-400,-350) | (400,250) | 400 | 400 | 350/250 |  |  |  |  |
| N30 스로우 블래스팅 | 400041061 | (-250,-250) | (250,250) | 250 | 250 | 250/250 |  |  |  |  |

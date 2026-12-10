> 최신 기준: 2026-12-09 · 상태: 메이커 업로드 대기 (총괄이 메이커가 빌 때 실행)

# 빌드 돌파 원본 이펙트 업로드 대기열

빌드 돌파에서 임시 그림을 쓰던 자리에 최신 원본 이펙트(애니메이션 클립)를 넣기 위한 준비물이다.
애니메이션 클립은 메이커 콘솔 `upload_sprites` → `upload_animationclips`로만 만들 수 있다(msw-mcp 계정 저장소 업로드는 sprite 한 장씩만 되고 클립은 못 만든다, `Docs/Skills/V2/Skill-FX-Tech.md` §3-1).
코드는 이미 새 속성을 읽도록 고쳐 두었고, 속성 값이 비어 있으면 예전 임시 그림을 쓴다. 따라서 **아래 4단계만 실행하면 교체가 끝난다.**

## 실행할 명령 (순서대로)

준비물 폴더: `Docs/Skills/Builds/fx_upload/` (스프라이트 247장, 클립 20개)

1. 메이커 콘솔 (편집 모드에서) — 프레임 247장 업로드
   `maker_run_command`: `upload_sprites /Users/seogeon-u/orbis-tower-rpg/Docs/Skills/Builds/fx_upload/sprites.json -json`
2. 결과로 클립 목록 만들기 (1번 출력 전체를 `fx_upload/sprite_out.txt`로 저장한 뒤)
   `python3 Docs/Skills/Builds/fx_upload/finish.py sprites Docs/Skills/Builds/fx_upload/sprite_out.txt`
   (출력 저장이 번거로우면 `finish.py sprites log:sprites.json` — 최근 대화 기록에서 결과를 찾는다)
   → `fx_upload/clips.json` 생성. 결과 수(247)·파일 이름 순서가 다르면 멈춘다.
3. 메이커 콘솔 — 클립 20개 업로드
   `maker_run_command`: `upload_animationclips /Users/seogeon-u/orbis-tower-rpg/Docs/Skills/Builds/fx_upload/clips.json -json`
4. 결과로 코드 속성 교체 (3번 출력을 `fx_upload/clip_out.txt`로 저장한 뒤, 또는 `log:clips.json`)
   `python3 Docs/Skills/Builds/fx_upload/finish.py clips Docs/Skills/Builds/fx_upload/clip_out.txt`
   → `BishopCombat.mlua`·`JobCombat.mlua`의 해당 `property string … = "…"` 기본값만 바꾸고, `Docs/Skills/V2/Orig/tools/uploaded.json`에 기록한다.
5. `maker_refresh_workspace` → 짧은 기능 확인(아래 "확인할 것").

## 클립 ↔ 코드 속성

| 클립 이름 | 원본 노드 | 프레임/합계 | 코드 속성 | 지금(임시) |
|---|---|---|---|---|
| FxO_2311012_effect0 | 디바인 프로텍션 effect0 (z −1) | 32f / 1920ms | `BishopCombat.GuardShowRUID` | 옛 팩 `5a36b183…` |
| FxO_2311012_repeat0 | 디바인 프로텍션 repeat0 (z −1, 반복) | 16f / 960ms | `BishopCombat.GuardRepeatRUID` | 옛 팩 돔 `cb29c0f4…` |
| FxO_2311001_affected | 디스펠 affected (신성 낙인) | 16f / 960ms | `BishopCombat.MarkFxRUID` | 옛 팩 `3c2e9332…` |
| FxO_2321054_effect | 벤전스 오브 엔젤 effect (z −1) | 22f / 1980ms | `BishopCombat.VengeanceRUID` | 작은 날개 `ab4ecd84…` |
| FxO_400051003_ball_start | 에너지 오브 shootobj b1 0~7 | 8f / 720ms | `JobCombat.EnergyOrbBallRUID` | (없음) |
| FxO_400051003_ball_loop | 에너지 오브 shootobj b1 8~15 (repeatIdx 8) | 8f / 720ms | `JobCombat.EnergyOrbLoopRUID` | (구체 없음) |
| FxO_400051003_hit_0 | 에너지 오브 hit/0 | 6f / 540ms | `JobCombat.EnergyOrbHitRUID` | 훅 봄버 타격 |
| FxO_400051000_affected_1~6 | 로디드 다이스 affected/1~6 | 각 15f / 1920ms | `JobCombat.LoadedDiceRUIDs` (`|`로 6개) | 럭키 다이스 눈 그림 |
| FxO_3211005_summon_summoned | 프리져 등장 | 14f / 1260ms | `JobCombat.FreezerIntroRUID` | (그림 없음) |
| FxO_3211005_summon_stand | 프리져 대기(반복) | 6f / 720ms | `JobCombat.FreezerLoopRUID` | (그림 없음) |
| FxO_3211005_summon_die | 프리져 사라짐 | 12f / 720ms | `JobCombat.FreezerOutroRUID` | (그림 없음) |
| FxO_3211005_hit_0 | 프리져 hit/0 | 8f / 480ms | `JobCombat.FreezerHitRUID` | A10 hit `d2717e98…` |
| FxO_400030002_tile_0 | 애로우 레인 tile/0 (반복) | 12f / 720ms | `JobCombat.RainTileRUID` | 400031002 repeat `a86541aa…` |
| FxO_400030002_hit_0 | 애로우 레인 hit/0 | 9f / 540ms | `JobCombat.RainHitRUID` | A10 hit `d2717e98…` |
| FxO_4121015_mob | 퍼지 에어리어 mob (약점 노출 표시, 반복) | 8f / 800ms (원본 delay 0 → 100ms) | `JobCombat.ExposeMobRUID` | (표시 없음) |

피벗 = (origin.x / 폭, 1 − origin.y / 높이), delay = 원본 그대로(초 단위). 원본 PNG는 고치지 않았다(수정한리소스 해당 없음).
준비 스크립트: `fx_upload/prepare.py`(원본 노드 `orig_nodes.json` → `sprites.json`·`plan.json`), 원본 추출 `fx_upload/extract.py`, 미리보기 `fx_upload/prev.py`.

## 이미 올라가 있어 이번에 바로 연결한 것 (대기 없음)

- 분신 기운 `FxO_4111002_special_aura` = `d100562a902644b1b06370cce8df460c` → `JobCombat.ShadowAuraRUID`. 그림자 동조(N07_B6·N15_B6) 시작 때 캐릭터 뒤 층에 1회 (`PlayShadowAura`).
- 독안개 `FxO_4121054_mob` = `4125c504c63044b299002fa5f7c4bfcf` → `JobCombat.VenomMistRUID`. 독안개 비전서(N15_B5)로 맹독이 걸린 적 머리 위에 1회. 명세의 `4121054/repeat`와 **같은 그림**이고 기준점만 몬스터 머리용(mob 노드)이라 이쪽을 썼다.

## 확인할 것 (업로드 뒤)

- 신성 낙인: 새 그림은 기준점이 그림 아래쪽 바깥(origin y 182 / 높이 160)이라 지금처럼 머리 높이(`MonHeadY`)에 붙이면 높게 뜰 수 있다. 높으면 `BishopCombat` 598줄 근처 y를 낮춘다.
- 가호·벤전스는 원본 z −1에 맞춰 `PlayBack`(대상 뒤 층)으로 바꿔 두었다 — 캐릭터를 가리지 않는지.
- 애로우 레인 영역은 기준점이 바닥이라 높이 보정(offset y −0.5)을 넣었다 — 발판 위에 서는지.
- 직접 올린 그림 크기가 메이플 리소스와 같은지(예전 메모: 2배로 보인 적 있음).

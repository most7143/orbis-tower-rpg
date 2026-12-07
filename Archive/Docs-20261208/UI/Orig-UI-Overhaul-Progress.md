# 원본 UI 전면 교체 진행 기록

사용자 지시 (2026-11-27):
1. 프로젝트의 모든 UI를 원본 메이플 리소스로 전면 교체한다.
2. 원본 검색은 최대한 많이 한다. 딱 맞는 그림이 없으면 일부만 수정한다(글자 지우기, 색만 바꾸기 등).
3. 기능마다 따로 끼워 넣지 않는다. 공통 규칙(공용 부품)을 정하고 그 규칙대로 적용한다. 나중에 UI를 추가할 때도 가이드만 보고 바로 적용할 수 있어야 한다.
4. 5시간 한도가 끝나면 기다렸다가 이어서 진행한다.
5. 폴더를 잘 정리한다. 공용으로 쓸 만한 리소스는 따로 뺀다(common / screen 분리).
6. 색감과 톤을 전체적으로 맞춘다. 키트 팔레트를 정하고, 원본 색이 다르면 색만 보정한다. 등급색처럼 의미가 있는 색만 예외로 둔다.
7. 이펙트 이미지도 빠짐없이 넣는다. 중요한 상호작용 지점(성장 실행, 보상·뽑기 공개, 알림, 선택 강조, 레벨업·돌파 획득, 팝업 열림 등)에 원본 UI 이펙트를 적용한다.

## 단계

| 단계 | 내용 | 상태 |
|---|---|---|
| 0 | 전투 HUD 교체 (`BattleHUD`) | 파일 작업 완료, Maker 실측 대기 (키트 확정 뒤 팔레트 맞춤 재점검) |
| 1 | 공통 UI 키트 설계: 원본 전수 검색, 부품 목록·규칙, 업로드, manifest | 완료 |
| 2 | 가이드 문서와 적용 도구 (`Docs/UI/UI-Kit-Guide.md`, 키트 적용 스크립트) | 완료 |
| 3-A | 공용 팝업 묶음: ToastGroup, PopupGroup, ConfirmUI, TooltipUI, ResultPopup, LevelUpUI, ScreenFade, DefaultGroup | 파일 작업 완료, 실측 대기 |
| 3-B | 로비·메뉴 묶음: LobbyUI, MainNavUI, MainPanel, AccountUI, OfflineUI | 파일 작업 완료, 실측 대기 |
| 3-C | 성장 묶음: GrowthUI, GraceUI, SymbolUI, SkillUI, EngraveUI, MagicBookUI, GoddessStatusUI | 파일 작업 완료, 실측 대기 |
| 3-D | 캐릭터·뽑기 묶음: CharacterUI, CharGachaUI, GachaUI, PetUI, RelicUI | 파일 작업 완료, 실측 대기(RelicUI 보류) |
| 3-E | 전투 중 화면 묶음: TarotUI, DealUI, WorkshopUI, MysteryUI | 파일 작업 완료, 실측 대기 |
| 4 | 묶음마다 Maker 실측과 수정 | 사용자 허락 대기(Maker 플레이 중) |
| 4.5 | 전 화면 정적 일관성 점검(팔레트·옛 RUID·이펙트 지점·가이드 대조) | 완료 ([점검 보고](Orig-UI-Overhaul-Review.md)), Maker 실측 대기 |
| 5 | 최종 점검과 보고 | 대기 |

- 제외: SkillTestUI(테스트 전용)
- 묶음은 한 번에 하나씩, 쓰는 에이전트는 한 명이다. 같은 파일을 두 명이 동시에 고치지 않는다.

## 기록 (최신이 위)

- 2026-11-27 4.5 정적 점검 완료: 29화면·5,231엔티티 UIBuilder 전수 조사 → 옛 growth_neutral·임시 틀 그림 16곳 키트/전투 부품으로, 팔레트 밖 그림색 86곳·글자색 90곳 팔레트로, Dotum 글꼴 9곳 고침(9화면, 배치·기능 변경 없음). 상태 그림 빈칸·Sliced 누락 0. 남김: 런타임·콘텐츠 색, 옛 별 세트·PlayerHP 임시 게이지 등 틀 그림 6종, mlua 하드코딩, 알림 빠진 2곳(MainPanel·AccountUI). 가이드 §1·§3·§6·§9·§10 보완, manifest `rules.states` 실제와 맞춤. 보고 [Orig-UI-Overhaul-Review.md](Orig-UI-Overhaul-Review.md), 개요 `output/preview/ui_overview.png`.

- 2026-11-27 3-E 파일 작업: TarotUI·DealUI·WorkshopUI·MysteryUI 키트 제자리 교체(창 window_titled + 제목·닫기 머리띠 가운데, 판 panel_inner, 스킬·직업 카드 = 칸 slot 5상태, 진열 카드 = 줄 row, 장착 칸 = slot, 선택지 머리 판 panel_dark, NEW = 키트 new, 확인 버튼 = 공용 초록 long, 옛 growth_neutral RUID 0) + 이펙트(카드 종류별 등급 테두리 grade_*, 마우스 올린 카드·선택 직업 카드 fx_select_loop 맥동, 카드 공개 fx_get / fx_reveal_*, 선택 확정 fx_burst / 새 스킬 fx_levelup, 여신의 제안 열림 fx_burst·고름 fx_get, 정비소 구매·바꿔 끼기·판매 fx_get·다시 뽑기 fx_execute·놓을 칸 깜빡임 = fx_select_loop + UiPulse, 물음표 받기 fx_get, 창 열림 PopupOpen 3곳). 키트 새 부품: 별 star_full/star_empty(Enchant.img/starForce/summaryStar 4배, 업로드 2장). 돌파 선택지 크기(Pick 0.72)·배치·수치·저장 데이터 변경 없음(창 제목·닫기 y만 머리띠 가운데로, 여신의 제안 어둡게 판을 창 아래 순서로). 정비소 구매·안내 기능 유지. 미리보기 `output/preview/batch_E/`. Maker 실측 대기.

- 2026-11-27 3-D 파일 작업: CharacterUI·CharGachaUI·GachaUI(스킬 뽑기)·PetUI 키트 제자리 교체(전체 페이지 window_titled + 차콜 띠, 판 panel_inner, 칸 slot·줄 row·탭·닫기, 잠금 덮개 cooldown_cover, 경험치·뽑기 게이지, 확률·교환·결과·새 스킬 창 window_titled/window_light, 옛 growth_neutral RUID 0) + 이펙트(뽑기 누름 fx_execute, 결과 등급 테두리 grade_* + 등급 공개 fx_reveal_epic/unique/legendary, 낮은 등급 fx_get, 레벨업·전직·새 스킬 fx_levelup, 레벨업 가능 fx_notify, 선택 칸 fx_select_loop, 창 열림 PopupOpen). 키트 새 부품: 좌우 넘김 화살표 arrow_left/right 4상태(UIBoss.img 원본 3배, 업로드 8장). UiFxDef 에 등급 공개 3종 추가. CharacterUI 배치/정보 하위 탭 구조·기능 유지. 배치·수치·저장 데이터 변경 없음(스킬 뽑기 제목·닫기 y만 머리띠 가운데로, 교환·확률 창 제목·닫기도 머리띠 가운데로). RelicUI 는 보류(다른 작업과 겹침). 미리보기 `output/preview/batch_D/`. Maker 실측 대기.

- 2026-11-27 3-C 파일 작업: 7개 화면 키트 제자리 교체(성장 전체 페이지 window_titled + 차콜 탭 줄, 창 window_light/titled, 묶음 panel_inner, 칸 slot·줄 row·선택 버튼 tab·닫기 close, 자물쇠 lock_small, 잠금 덮개 cooldown_cover, 알림 점 reddot, 단계 게이지 gauge_*, 구분선 divider, 툴팁 tooltip_frame, 옛 growth_neutral RUID 0) + 이펙트(성장 실행 fx_execute → fx_success/fx_fail, 스킬 레벨업·새 스킬 fx_levelup, 큐브 구매 fx_get, 선택 칸 fx_select_loop 맥동 4화면, 탭·각인 칸 fx_notify, 마법의 서 팝업 열림). 키트 새 부품 없음. 배치·수치·저장 데이터 변경 없음(마법의 서 머리띠 글자·닫기 y만 머리띠 가운데로). 미리보기 `output/preview/batch_C/`. Maker 실측 대기.

- 2026-11-27 3-B 파일 작업: 5개 화면 키트 제자리 교체(하단 메뉴 발판·선택판 = tab_*, 로비 지역/보스/층 선택 창·줄·칸·탭·닫기·게이지·구분선, 계정창 window_titled + 탭 메뉴, 오프라인 window_light + 칸, MainPanel 창·줄·자물쇠) + 표식(자물쇠 lock_small·NEW·reddot) + 이펙트(fx_notify 알림 3곳, 선택 강조 UiFlash, fx_get, 강화 fx_execute→success/fail). 공통 팝업 열림·이펙트 함수를 MainPanelLogic 에 모음(가이드 §4). 키트 새 그림 없음, `kit.notify` 도우미 추가. 위치·기능·저장 데이터 변경 없음(계정창 제목 y만 머리띠 가운데로). 미리보기 `output/preview/batch_B/`. Maker 실측 대기.

- 2026-11-27 3-A 파일 작업: 6개 화면 키트 제자리 교체(창 window_light·판 panel_inner/dark·칩·칸 slot·게이지·토스트·구분선, 옛 growth_neutral·임시 그림 제거) + 이펙트(ResultPopup fx_burst·fx_get·수령 가능 fx_select_loop 맥동, LevelUpUI fx_levelup·fx_get). UIButtonLogic 에 키트 역할 6종 등록(가이드 §9). ScreenFade·DefaultGroup 은 바꿀 부품 없음. 키트 새 부품 없음. 미리보기 `output/preview/batch_A/`. Maker 실측 대기.

- 2026-11-27 단계 1·2 완료: 공통 키트 부품 46종(창 틀 5·컨트롤 31·표식 10) 업로드 + 기존 재사용 8종(툴팁·게이지 등) + 공용 버튼 36장 합침, UI 이펙트 11종(프레임 36장 업로드). 팔레트·규칙·창 골격 6종·이펙트 필수 지점 정리. manifest·ui_kit.cjs·UI-Kit-Guide.md·kit_sheet.png. 화면 파일·mlua 변경 없음.
- 2026-11-27 전투 HUD: 교체표 37행 중 29행 교체 + 1행 부분 교체. 업로드 66개(`output/ui/battle_hud_orig/manifest.json`). 바꾼 파일은 BattleHUD·MainPanel·GoddessStatusUI(.ui·Logic). Maker가 플레이 중이라 실측은 대기.

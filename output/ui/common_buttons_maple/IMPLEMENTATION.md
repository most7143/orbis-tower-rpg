# 공용 버튼 구현 가이드

작성일: 2026-11-24  
갱신: 2026-11-24 — C06 은회색 계열 추가

사용자가 승인한 G03 초록색·B04 파란색 버튼과, C06 모양에 C02의 밝은 은회색을 적용한 회색 버튼을 세 가지 가로 길이로 만든 패키지입니다. 배경 PNG에는 글자·발광을 굽지 않습니다. 글자는 엔진 TextGUIRendererComponent로 표시합니다.

## 파일과 크기

| 구분 | PNG 크기 | 권장 용도 |
| --- | --- | --- |
| short | 160×80 | 확인·취소 등 짧은 글자 |
| medium | 280×80 | 일반 실행·이동·메뉴 버튼 |
| long | 426×80 | 긴 실행 문구. 승인한 테스트 버튼과 같은 크기 |

- 세 색상 × 세 길이 × 네 상태 = 배경 PNG 36장.
- 파일명: button_{green 또는 blue 또는 gray}_{short 또는 medium 또는 long}_{normal 또는 hover 또는 pressed 또는 disabled}.png
- 모든 PNG는 RGBA 투명 배경, 피벗 (0.5, 0.5). 같은 규격의 네 상태는 캔버스와 알파 외곽 형태가 같습니다.
- 원본 픽셀 단위에서 모서리를 고정한 9-slice 방식으로 길이를 바꾼 뒤 Point/nearest 2배 확대했습니다. 작은 원본 파일은 패키지에 중복 제공하지 않습니다.
- 세 색상 모두 높이 80px입니다. 파란색·회색 원본의 높이 차이는 모서리와 상하 테두리를 보존하고 중앙 영역만 늘려 맞췄습니다.
- PREVIEW_sizes.png: 세 길이 비교. PREVIEW_states.png: 배경 네 상태 비교. 두 파일은 설명용이며 게임 이미지로 사용하지 않습니다.

## 이미지 등록과 렌더러

1. 최종 PNG를 MSW에 업로드하여 RUID를 얻습니다. manifest.json의 ruid는 미등록이므로 null입니다. 앞선 213×40 테스트용 RUID를 이 패키지의 RUID로 오인하지 않습니다.
2. Pivot: (0.5, 0.5), Filter: Point, Wrap: Clamp.
3. 9-slice border: Left 16 / Bottom 12 / Right 16 / Top 12 px. 최종 2배 PNG 기준입니다.
4. SpriteGUIRendererComponent.Type = Sliced, PreserveSprite = None, Color = 흰색 RGBA(1,1,1,1).
5. 버튼 RectSize는 선택한 PNG 크기로 시작합니다. 추가 가로 조정 시 Sliced로 늘리고 모서리를 일반 Stretch로 잡아 늘리지 않습니다.
6. 글자 영역은 버튼 전체 크기 기준 정중앙이며 Padding은 네 방향 모두 0입니다.

## 텍스트 레이어

권장 구조:

- Button: 배경 SpriteGUIRendererComponent + ButtonComponent
- Button/Labels: CanvasGroupComponent, 버튼과 같은 크기
- Button/Labels/Glow: 발광용 복제 텍스트. 앞 글자와 같은 내용·폰트·크기·정렬. 하이라이트에서만 활성.
- Button/Labels/Front: 실제 선명한 텍스트

글자는 강화하기·확인·취소 등 현재 버튼의 내용을 그대로 엔진에서 넣습니다. Glow와 Front의 문자열은 항상 같이 갱신합니다. 설명 라벨·아이콘 등과 겹치지 않도록 글자만 중앙에 배치합니다.

### 기본 Front 설정 — 실제 Maker 테스트 값

| 속성 | 값 |
| --- | --- |
| Font / FontSize / FontStyle | Maple / 32 / Normal(0) |
| FontColor | 흰색 (1,1,1,1) |
| HorizontalAlignment / VerticalAlignment | Center(2) / Middle(512) |
| FaceDilate / FaceSoftness | 0.10 / 0 |
| OutlineWidth | 0.045 |
| OutlineColor | (0.15, 0.23, 0.06, 0.55) |
| Underlay | true |
| UnderlayColor | (0,0,0,0.42) |
| UnderlayDilate / UnderlaySoftness | 0 / 0 |
| UnderlayOffsetX / UnderlayOffsetY | 0.35 / -0.55 |

위 값은 승인받은 초록색 버튼의 실제 엔진 설정입니다. 파란색에는 동일 구조를 쓰되 Front OutlineColor를 중성 짙은색 (0.08,0.18,0.22,0.55)부터 조정할 수 있습니다. 회색은 (0.18,0.18,0.18,0.65)를 권장 시작값으로 사용합니다. 회색 글자색도 기본은 흰색이며 실제 화면에서 가독성을 조정합니다. 크기와 번짐 값은 보이는 화면 배율에 따라 확인합니다.

### Hover Glow 설정 — 실제 Maker 테스트 값

Font와 FontSize, 정렬은 Front와 동일합니다.

| 속성 | 값 |
| --- | --- |
| FontColor | 흰색 (1,1,1,1) |
| FaceDilate / FaceSoftness | 0.12 / 0.15 |
| OutlineWidth / OutlineColor | 0.18 / (1,1,1,0.5) |
| Underlay | true |
| UnderlayColor | (1,1,1,0.9) |
| UnderlayDilate / UnderlaySoftness | 0.35 / 0.75 |
| UnderlayOffsetX / UnderlayOffsetY | 0 / 0 |

Glow를 Front보다 먼저 그려 글자 중심은 선명하고 바깥쪽에만 빛이 번지게 합니다. 별도 사용자 셰이더 머티리얼을 텍스트에 연결하는 방식이 아닙니다.

## 네 상태 동작

| 상태 | 배경 | Labels GroupAlpha | Glow | 글자 위치 |
| --- | --- | --- | --- | --- |
| Normal | normal PNG | 1.0 | 꺼짐 | (0,0) |
| Hover | hover PNG | 1.0 | 켜짐 | (0,0) |
| Pressed | pressed PNG | 1.0 | 꺼짐 | (0,-2) |
| Disabled | disabled PNG | 0.35 | 꺼짐 | (0,0) |

- **disabled PNG는 normal PNG와 완전히 같은 배경입니다. 의도된 구성입니다.** 원본 G03도 비활성일 때 배경·테두리는 유지하고 글자 영역만 달랐습니다. 배경 전체 알파를 내리거나 회색 틴트를 덮지 않습니다.
- 비활성은 Labels의 CanvasGroupComponent.GroupAlpha만 0.35로 낮춥니다. 배경 렌더러와 버튼 컨테이너 GroupAlpha는 1을 유지합니다.
- 입력 차단: ButtonComponent.Enable=false, 버튼 컨테이너 CanvasGroupComponent.Interactable=false. ButtonComponent에 Interactable 속성은 없으므로 그 이름으로 설정하지 않습니다.
- 다시 활성화할 때 ButtonComponent.Enable=true, 컨테이너 Interactable=true, Labels GroupAlpha=1, Glow=false, 글자 위치(0,0), normal 배경으로 복구합니다.
- Pressed에서 손을 뗄 때 포인터가 버튼 안이면 Hover, 밖이면 Normal로 복귀합니다. Disable이 항상 우선합니다.
- ButtonComponent의 기본 ColorTint가 PNG를 중복 착색하지 않도록, 직접 상태 이미지를 처리할 때 Transition=None으로 둡니다. 이미지 Swap과 텍스트 효과의 상태를 한 곳에서 함께 관리합니다.
- 이미 캔버스 전체를 반투명하게 하는 별도 부모가 있으면 알파가 곱해지므로 실제 최종 가독성을 확인합니다.

## 공용 적용 시

- 초록색: 강화·성장·받기 등 주요 실행. 파란색: 탐색·이동·일반 메뉴 등. 회색: 취소·뒤로·보조 동작 등. 화면 기능과 배치는 임의로 바꾸지 않습니다.
- 텍스트·재화·기능 로직을 이미지와 분리합니다. 이 패키지 전달만으로 기존 모든 화면이 교체된 것은 아닙니다.
- .ui 수정은 프로젝트 UIBuilder를 사용합니다. 상태별 크기·피벗·글자 중앙 정렬, 비활성 입력 차단, 클릭 후 Hover 복귀를 확인합니다.
- 160×80에도 32px 기준 확인·취소가 들어갑니다. 글자가 긴 경우 더 긴 규격을 고르고 글자를 여러 줄로 넘기지 않습니다.

## 검수

- 36개 PNG의 크기와 RGBA 형식 확인.
- 각 색상·길이의 네 상태 알파 실루엣 일치 확인.
- 각 규격의 disabled와 normal 배경 파일 동일 확인.
- 같은 색상·상태에서 세 규격의 좌우 모서리 픽셀 일치 확인.
- 앞선 G03의 네 상태는 실제 Maker에서 엔진 텍스트로 렌더링하여 승인받았습니다. 이번 새 규격과 파란색·회색 패키지는 PNG 및 미리보기 검수까지 완료했으며 프로젝트 전체 UI에는 자동 연결하지 않았습니다.

## C06 은회색 추가 규격

- 파일명은 button_gray_short_*.png / button_gray_medium_*.png / button_gray_long_*.png입니다. 각각 normal, hover, pressed, disabled 네 상태를 제공합니다.
- C06의 모서리·외곽 형태를 유지하고, 사용자가 마지막 승인한 C02 밝기의 중성 은회색을 사용합니다. 청남색이나 갈색 틴트를 다시 넣지 않습니다.
- 원본 C06은 84×30px입니다. 모서리와 상하 테두리를 고정하고 내부만 공용 높이에 맞춰 세 길이로 조정했습니다. 최종 크기·피벗·필터·슬라이스 경계는 기존 초록·파랑과 같습니다.
- Hover의 글자 발광, Pressed의 글자 Y=-2, Disabled의 글자 알파 0.35와 입력 차단은 위 공통 설정을 그대로 사용합니다. 배경에는 텍스트와 발광을 굽지 않습니다. 회색 disabled PNG도 normal과 동일한 배경입니다.
- 초록·파랑 기존 24개 PNG는 내용 변경 없이 유지했습니다.

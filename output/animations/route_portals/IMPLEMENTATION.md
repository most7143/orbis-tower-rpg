# 갈림길 포탈 적용 가이드

갱신: 2026-11-26. 사용자 선택 원본 4종을 전투 맵에 적용했다.

## 매핑

| 용도 | 카탈로그 ID | 원본 경로 | 프레임 / 간격 |
|---|---|---|---|
| 보스 | P272 | MapHelper.img/portal/game/pv/9 | 14 / 100ms |
| 정예 | P274 | MapHelper.img/portal/game/pv/11 | 16 / 120ms |
| 물음표 | P271 | MapHelper.img/portal/game/pv/8 | 14 / 100ms |
| 정비소 | P014 | 21stEvent.img/ani/portal/2 | 8 / 90ms |

- P014의 실제 PNG는 원본 outlink가 가리키는 2025DimensionTower.img/2024victoriaCup/ani/portal_2에서 가져왔다.
- 원본에 delay가 없는 프레임은 100ms를 사용한다.
- 일반·거래 포탈은 기존 RUID를 유지한다. 원본 전체 후보 모음은 외장의 portal_originals에 그대로 있다.

## 파일과 등록

- boss / elite / mystery / shop: 적용한 투명 PNG 총 52장. 000.png부터 순서대로 재생한다.
- 각 폴더 source.xml: 원본 메타데이터.
- manifest.json: 프레임별 등록 RUID, 파일 해시, 원본 경로·origin, 캔버스 크기·피벗·배율.
- click_hint_reference.png: 기존 공식 손가락 리소스의 참조 이미지. 새로 등록한 이미지가 아니다.
- runtime_*.png: Maker 실제 화면. shop/mystery/boss와 elite/mystery/normal 조합.
- verification.json: 최종 검증 로그와 결과.

색상·그림을 다시 그리지 않았다. 원본 origin을 기준으로 투명 여백을 추가해 종류별 모든 프레임을 같은 캔버스로 정렬했다. 발밑은 합집합 캔버스 하단으로 고정한다. PNG 자체를 확대하지 않고 엔티티 배율로 전체 높이를 1.65 월드 단위에 맞췄다. 필터는 Point, Wrap은 Clamp다.

## 프로젝트 연결

1. TowerRunManager.PortalRUIDs에서 boss / elite / mystery / shop의 첫 프레임만 교체한다. 일반·거래와 등장 확률·보상·이동 흐름은 유지한다.
2. TowerPortal.Setup은 Index > 0인 갈림길에만 종류별 배율을 적용하고 이름 텍스트를 비운다.
3. 클라이언트 PrepareVisual이 해당 프레임들을 PreloadAsync한 뒤 OnUpdate에서 원본 간격으로 반복 재생한다. 이 패키지는 여러 sprite RUID를 사용하며 native animationclip RUID 한 개가 아니다.
4. NPC·마법의 서 등 Index = 0 재사용에는 새 프레임 재생·손가락 표시를 적용하지 않는다. 기존 이름표를 유지한다.

## 클릭 손가락

- 공식 리소스 RUID: 3930c5d2e85b4bff8467aada64fda7f5.
- TowerPortal.model의 ClickHint 자식에 SpriteRendererComponent + TouchReceiveComponent를 둔다.
- 원본 24×28, 피벗 (0,25px)이므로 그림의 중앙이 포탈 위에 오도록 위치를 보정한다. 포탈별 배율을 역보정해 손가락 크기는 동일하다.
- 기존 문구 위치인 LabelY = 1.9 주변에서 높이 ±0.035만 움직이고 알파 0.88~1로 약하게 맥동한다.
- 손가락과 포탈 본체 모두 같은 OnTouch → RequestPortal(Index) 경로를 사용한다. 기존 클릭 사운드도 유지한다.
- ROUTE 상태에서만 표시·입력을 허용한다. 선택으로 WALK 상태가 되면 모든 포탈의 안내와 입력을 끈다.
- 루트 클릭 영역은 실제 월드 기준 폭 1.35 × 높이 2.2, 중심 오프셋 (0,1.1). 프레임 교체 때 네이티브가 경계를 다시 잡으므로 OnUpdate에서 영역을 재적용한다. 손가락에는 별도 수신기를 연결해 그림 부분도 직접 누를 수 있다.

## 수정한 구현 파일

- RootDesk/MyDesk/Tower/TowerPortal.mlua
- RootDesk/MyDesk/Tower/TowerRunManager.mlua (리소스 매핑 4개만 변경)
- RootDesk/MyDesk/Models/Route/TowerPortal.model (ClickHint 자식 추가, ModelBuilder 사용)
- Docs/Stage-Route-Portal-Design.md (매핑·안내 표현 갱신)

## 검증

Maker OrbisTower, MapleTile = 0에서 실제 OfferRoute를 호출해 두 조합을 검사했다. 네 종류의 프레임 수·선로딩·반복 재생, 문구 제거, 손가락 크기·입력, 선택 후 숨김/입력 차단, 일반 리소스 유지, NPC·펫 재사용을 포함해 55 PASS / 0 FAIL이다. 실제 마우스로 손가락 클릭 → 정비소 선택, 포탈 본체 클릭 → 정예 선택 및 서버 WALK 전환을 확인했다. 최종 실행 오류 0, 빌드 오류 0. 검증용 임시 확률·스테이지·매니저 일시정지는 실행 중에만 변경했고 플레이 종료로 폐기했다. 전체 전투 한 판 완주 검증은 이번 시각 리소스 교체 검증 범위에 포함하지 않았다.

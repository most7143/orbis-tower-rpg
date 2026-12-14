> 최신 기준: 2026-12-08 · 상태: 일부 유효 — 장비 합성·잠재·단계 규칙은 현재 기준. **장비 뽑기는 폐지**(장비 = 탑 드롭, `Run-Shop-Redesign.md` 3절). 주문서는 2026-12-13 게임에서 삭제(지급 없음, 옛 저장의 보유 수량은 읽기만 하고 표시하지 않음)

# 장비 뽑기·합성 (슬롯 강화 대체) — 설계서

2026-12-01. 사용자 지시: 장비 뽑기 + 합성 추가, 슬롯 강화(주문서) 삭제, 슬롯 잠재만 남김, 장비 등급이 오르면 잠재 효과도 조금씩 오름. 세부 수치는 권장안(Claude)으로 정하고 Claude가 혼자 구현·테스트한다.

## 1. 장비 아이템

- **장비 = (직업, 부위, 단계)**. 단계 1~22.
- **부위 5개**: 무기·모자·상의·장갑·망토. 지금 장비 칸(EquipSlotTable)과 같다.
- **직업 5개**: 히어로(양손검), 보우마스터(활), 나이트로드(아대), 비숍(스태프), 바이퍼(너클).
  - 무기·모자·상의·장갑은 직업 전용이다.
  - 망토는 **모든 직업 공용**(직업 = Any) 한 줄이다.
- **그림·이름**: 원본 메이플 장비 아이콘(`2026_KMS_v1.2.421/_Resources/Character/<부위>/_Canvas/<id>.img/info/icon`).
  - 직업·부위·단계별 고른 목록: `output/preview/equip_pick/equip_ladder_final.json`.
  - 같은 기준으로 고른 결과다: 변형·장식 제외, 색만 바꾼 모양 겹침 제거, Lv120 이상은 이름이 같은 세트끼리 같은 단계, 5직업 모두 22단계로 맞춤.
  - 부위별 미리보기: `output/preview/equip_pick/equip_ladder_final_<부위>.png`.

### 1-1. 등급색 (단계 묶음)

| 단계 | 등급 | 색 (칸 테두리·안쪽 배경) |
|---|---|---|
| 1~5 | 일반 | 회색 |
| 6~10 | 레어 | 파랑 #3A9CDD |
| 11~15 | 에픽 | 보라 #9A5CD0 |
| 16~20 | 유니크 | 금 #E0AA1E |
| 21~22 | 레전더리 | 초록 #6CC04A |

- 칸 왼쪽 위에 단계 숫자 표식(원본 `IdleStoryUI.img/ItemIcon/grade` 숫자 배지, 등급색: 1~5 회색·6~10 하늘·11~15 보라·16~20 주황·21~22 초록)을 겹쳐 둔다(2026-12-01 사용자 확정 구간). 등급 이름은 툴팁이나 정보 줄에만 보인다.
- 칸 표시는 확정 초안 A안을 따른다: 원본 컬러 장비 아이콘 + 원본 등급 테두리(`IdleStoryUI.img/fusion/potentialBorder`) + 연한 등급 배경. 일반은 회색이다.

### 1-2. 능력치

- 부위별 능력치 종류는 **지금 슬롯 강화가 주던 것과 같다**(EquipSlotTable 기준).
- 크기는 단계로 정한다: `값(t) = 최대값 × (t/22)^1.15`.
  - 최대값 = 지금 슬롯 강화 최고 단계에서 받던 값과 같게 맞춘다. 전체 밸런스가 크게 흔들리지 않게 하기 위해서다.
- 장착한 구성원에게만 적용한다. 지금 슬롯이 구성원(칸 1·2·3)×부위로 나뉜 구조를 그대로 쓴다.

## 2. 장비 뽑기

- **위치**: 하단 메뉴 '뽑기' 화면에 **장비** 탭을 추가한다(기존 뽑기 탭과 같은 줄).
- **비용**: 다이아. 1회 100, 10회 900.
  - 10회는 10% 할인이고, 10회 중 1개는 그 레벨의 최소 보장 단계 이상이다.
- **풀**: 모든 직업의 장비가 섞여 나온다. 부위는 균등(망토 포함 1/5)이고, 직업은 균등(망토는 직업 없음).
- **뽑기 레벨** 1~10. 뽑을 때마다 경험치 +1(10회 = +10).
  - 레벨업 필요 경험치: `30 × 레벨`(1→2: 30, 9→10: 270).
  - 레벨이 오를수록 높은 단계 확률이 오른다.
  - 뽑기로는 단계 12(에픽 중간)까지만 나온다. 그 위는 합성으로 올린다.
- 레벨별 확률표는 `EquipGachaTable.csv`(레벨 × 단계 1~12 가중치)로 둔다. 권장 값:

| 레벨 | 1~3 | 4~5 | 6~8 | 9~10 | 11~12 |
|---|---|---|---|---|---|
| 1 | 85% | 15% | 0 | 0 | 0 |
| 3 | 65% | 27% | 8% | 0 | 0 |
| 5 | 45% | 33% | 18% | 4% | 0 |
| 7 | 30% | 33% | 25% | 10% | 2% |
| 10 | 15% | 30% | 32% | 17% | 6% |

  - 묶음 안에서는 단계마다 균등하게 나눈다. 레벨 2·4·6·8·9는 위 줄 사이 값으로 채운다.
- 결과 화면은 돌파 선택 카드와 같은 연출 규칙을 쓴다(키트 §11 선택 카드: 올라오며 나타나기, 등급 공개 이펙트 fx_reveal_*, 사운드).
  - 10회는 칸 10개를 차례로 공개한다.

## 3. 합성

- **같은 부위 + 같은 단계 3개 → 같은 부위 + 단계 +1 1개**. 직업은 무작위다(망토는 망토).
  - 재료의 직업은 상관없다. 섞어도 된다.
- 단계 22는 합성할 수 없다.
- 장착 중인 장비는 재료로 쓸 수 없다. 먼저 해제해야 한다.
- **자동 합성** 버튼: 낮은 단계부터 같은 부위·단계 3개 묶음을 모두 합성한다. 장착 중인 장비는 빼고, 한 번 누르면 결과 요약을 보여 준다.
- 연출: 성장 실행 fx_execute → 결과 fx_success. 등급이 바뀌면 fx_reveal_*.

## 4. 장착

- 구성원(칸 1·2·3)마다 부위 5개를 장착한다.
- 직업 전용 장비는 **그 구성원의 직업과 같아야** 장착할 수 있다. 망토는 누구나 장착할 수 있다.
- 성장 > 장비 탭에서 칸을 누르면 그 부위의 보유 장비 목록이 열린다. 장착할 수 있는 것은 위에, 높은 단계 순으로 나온다.
- **자동 장착** 버튼: 구성원마다 부위별로 장착할 수 있는 가장 높은 단계를 끼운다.
- 편성을 바꿔 직업이 달라지면, 맞지 않는 장비는 자동으로 해제해 보관함으로 돌린다.

## 5. 슬롯 강화 삭제, 잠재 유지

- 주문서 강화 탭, 주문서 재화·비용·확률 표, 강화 버튼과 그 서버 처리는 **사용처를 모두 없앤다**.
  - 데이터 표·설정 키는 지우지 않고 쓰지 않게만 한다(되돌리기 쉽게).
  - 주문서를 주던 보상(상점·드롭 등)은 장비 뽑기 경험치나 다이아로 바꾸고, 바꾼 곳을 목록으로 남긴다.
- **잠재능력**은 그대로다. 칸(구성원×부위) 단위, 기존 큐브·등급·옵션 표를 쓴다.
  - **장비 단계 보너스**: 잠재 줄 값 × (1 + 0.025 × (장착 장비 단계 − 1)). 단계 22면 +52.5%이고, 장비가 없으면 ×1이다.
  - 보너스는 장착 장비가 바뀌면 바로 반영되고, 잠재 화면에 "+n%"를 작게 보여 준다.
- **기존 저장 데이터 이전**(한 번만):
  - 칸마다 예전 주문서 강화 +N을 장비로 바꿔 준다. 그 칸 구성원 직업의 그 부위 장비, 단계 = `min(12, 1 + floor(N/2))`.
  - 이전한 뒤 표시를 남겨 다시 이전하지 않는다. 잠재 줄은 그대로 둔다.

## 6. 저장

- 기존 장비 저장 키(OrbisGearV1 등)에 새 섹션을 추가한다. 형식을 깨지 않는다.
  - 보유 목록: `id;job;part;tier`(고유 번호)
  - 장착: 칸×부위 → 고유 번호
  - 뽑기 레벨·경험치
- 보유 상한은 300개. 넘으면 뽑기를 막고 합성을 안내한다.

## 7. 화면 (키트 규칙 그대로)

- **성장 > 장비 탭**: 왼쪽은 지금 인형 칸 배치(오른쪽부터 1·2·3 편성 버튼), 오른쪽 위 탭은 [장비] [잠재능력].
  - [장비] 패널: 고른 칸의 장착 장비 큰 칸 + 능력치, 그 부위 보유 목록(스크롤 격자), [장착/해제] [자동 장착] [합성] 버튼.
  - [잠재능력]은 지금 그대로 두고, 장비 단계 보너스 표시만 더한다.
- **합성 화면**: 부위 탭 5개 + 단계별 보유 수 격자(3개 이상이면 합성 가능 표시) + [자동 합성](파랑, 특수 기능) + [합성](초록).
- **장비 뽑기 탭**: 레벨·경험치 게이지, 레벨별 확률(툴팁), [1회 100](초록), [10회 900](파랑) 버튼, 결과 칸 공개 연출.
- 아이콘 칸: §1-1 등급 표시. 공용 버튼, 탭 붙이기, 닫기 X, 텍스트 최소화, 설명은 툴팁.

## 구현 기록

### 1단계 — 리소스·데이터 (2026-12-01, 완료)
- 아이콘 462장: `output/ui/equip_icons/png/`(96px). 업로드는 파일당 MCP 2회 + 2KB 서명 주소가 들어 462장 개별 업로드 대신 **직업별 묶음 그림 6장**으로 올림(`output/ui/equip_icons/manifest.json` atlases·items). UI는 Mask 칸 + 묶음 그림 자식 이동으로 한 칸만 보인다.
  - RUID: Hero 7a7e4ec4…, Bowmaster b9297626…, NightLord 81c60705…, Bishop 45faca16…, Viper b4ef3700…, Any(망토) add6ae7d…
- 등급 테두리: 키트에 이미 있는 grade_rare/epic/unique/legendary(potentialBorder) 재사용. 연한 등급 배경 4장 새로 업로드(gradebg_*: rare 007f8f75…, epic 4c3ba9cb…, unique 9f09e4ab…, legendary 217b364d…).
- 데이터: `Data/EquipItemTable.csv`(Key,Job,Part,Tier,OrigId,Name,ReqLevel,IconRUID,AtlasCol,AtlasRow), `Data/EquipGachaTable.csv`(Level,NeedExp,GuaranteeTier,W1~W12), GearConfig 키 추가(EquipPull1Cost, EquipPull10Cost, EquipHoldMax, EquipGachaMaxLevel, EquipGachaMaxTier, EquipMaxTier, EquipFuseCount, EquipStatPow, EquipPotStep, ScrollToGachaExp1~3).
- SSD 수정한리소스 `equip_icons/`, `ui_kit_common/mark/gradebg_*` 저장, README 기록.

### 2단계 — 서버·화면 코드 (2026-12-01, 작성 완료)
- 서버 `Character/PlayerGear.mlua`: 보유(ei)·장착(ee)·뽑기 레벨(gl)·경험치(gx)·다음 번호(en)·이전 표시(emig) 저장, Sync InvData/EquipData/GachaLv/GachaExp. 요청 RequestEquipGacha/RequestEquip/RequestAutoEquip/RequestFuse/RequestAutoFuse(Do* 본체, 로비 전용). 1초 점검 CheckEquip = 주문서 +N 이전(1회) + 직업 불일치 자동 해제. RequestScroll 은 err_removed. AddScrolls → 뽑기 경험치(1장 = 1). GearRunData lv = EquivLevel(장착 단계) = 30×(t/22)^1.15. PotSum = 줄 값 × (1+0.025×(t−1)).
- `Tower/TowerRunManager.mlua`: GearSlotLv 반환형 number(소수 단계)만 변경.
- 화면: GrowthUI Slot 아래 주문서 위젯 삭제·Equip 패널 추가, `Slot/SlotUILogic.mlua` 개편, 새 EquipFusionUI(팝업) + `Equip/EquipFusionUILogic.mlua`, CharGachaUI 위 탭·Equip 패널 + `Equip/EquipGachaUILogic.mlua`, 공용 `Equip/EquipUILogic.mlua`. 빌드 스크립트 `.builder-work/equip_gacha/`.
- 주문서 보상 이름: ResultPopupLogic(판 결과 "장비 뽑기 경험치"), BossSelectLogic(보스 보상 미리보기).
- 다음: Maker refresh → 빌드 로그 → 플레이 테스트(3단계).

### 3단계 — 테스트·마무리 (2026-12-01, 완료)
- 아이콘: Maker 콘솔 명령 `upload_sprites`(json 목록)로 462장을 한 장씩 업로드(누락 0). EquipItemTable.IconRUID = 낱장 RUID, AtlasRUID/Col/Row = 예비 묶음 그림. EquipUILogic.SetIcon 은 낱장 그림을 Mask 칸 크기로 채운다.
- 빌드 오류 0. 테스트(서버 스크립트 + 화면): 뽑기 1회 −100·10회 −900, 경험치 51 → Lv2, 10회 보장, Lv10 단계 분포, 장착·직업 불일치 거절(err_job)·편성 바꿈 자동 해제(망토 유지), 자동 장착, 합성 3→1(직업 섞임)·22단계 거절, 자동 합성 12회, 주문서 → 경험치(+3), 잠재 ×1.35(15단계), EquivLevel 15=19.31·22=30, 재접속 후 보유 30·장착 유지, 1층 전투 시작 시 장비 단계 반영(`equip run slot*`)·잠재 보너스(`pot hook`)·오류 0.
- 화면 수정: 늘이기 자식 크기 0 문제 → 칸 자식·버튼 글자·창 틀 고정 크기(patch_grade.cjs, patch_labels.cjs, build_fusion.cjs), 합성 창 머리띠 위치(fix_header.cjs).
- 재화 되돌림: 다이아 40526(31426→40526), 장비 저장 테스트 전 문자열로 복원(보유 0·Lv1·경험치 0·금색 메소 1042943), 에너지 27→30, 편성 Hero/Bishop/Viper 그대로. 주문서 이전 장비는 0개(모든 칸 +0)라 남길 것 없음.
- 스크린샷: `output/verification/equipgacha_{gacha,reveal,reveal_done,result,equip_tab,doll,fusion,fusion_cape,potential}.png`. 미리보기 `output/preview/equip_icons/orig_vs_msw.png`.

### 4단계 — 남은 문제 처리 (2026-12-01, 완료)
- 보유 공용 주문서 → 장비 뽑기 경험치 1회 전환(하급 1·중급 3·상급 10, GearConfig ScrollConvExp1~3), 저장 표시 `usx=1`, 결과 토스트 1번(EquipUILogic, Sync ScrollConvNote). 실제 저장: 338/30/3장 → 경험치 +458, 뽑기 Lv1→6(경험치 8), 주문서 보유 0.
- 금색 메소: 큐브 구매에 쓰이지 않았음 → 큐브를 금색 메소로도 사게 함(RequestBuyCubeGold, GearConfig CubeGoldR 3000 / CubeGoldB 10000 / CubeGoldP 20000, 무료 큐브 제외). 잠재 화면 [다이아 N] 아래 [메소 N] 버튼(초록), 보유 다이아 글자는 끔.
- 잠재 줄 수치 = 장비 단계 보너스 반영 값(PlayerGear.LineLabelMul), 정보 글자 BestFit(14~원래 크기).
- 장비 뽑기 결과 칸: 뽑기 전·다시 뽑기 직전에 빈 칸 틀 + 은은한 물음표(Cell*/Q).
- 등급 테두리: gradethick_*(키트 grade_* 를 nearest 2배 더 키운 80px·9-slice 32, 선 4px) 업로드 — rare 0651eace…, epic 2eecb0de…, unique d000eb9c…, legendary 42a54156…. 장비 칸·인형 칸(132 고정, 2배 확대 제거)·잠재 화면 테두리 모두 이것을 쓴다. SSD 수정한리소스 저장·README 기록.
- 확인: 빌드 오류 0, 전환·토스트 로그, 금색 메소 구매(1042943→1039943, 레드 31→32), 화면 스크린샷 `equipgacha_{potential,border_thick,gacha,result_one}.png`. 테스트 재화(다이아·금색 메소·큐브·장비)는 전환 직후 상태로 되돌림.

### 5단계 — 단계 숫자 표식·등급 구간 변경 (2026-12-01, 완료)
- 단계 표식 22장: `output/ui/equip_tier_badges/tier_01~22.png`(원본 `IdleStoryUI.img/ItemIcon/grade/1~8.png` 14×14 배지 기반, 두 자리는 가로로 넓힘) → nearest 3배(`x3/`) Maker `upload_sprites`(subCategory item). RUID 목록 `output/ui/equip_tier_badges/manifest.json`, SSD `수정한리소스/_Resources/UI/_Canvas/IdleStoryUI.img/ItemIcon/grade_tier/`.
- 칸 자식 `TierBadge`(왼쪽 위, Simple, 높이 28 = 칸 96~132 / 42 = 칸 170~220, 폭은 원본 비율)를 성장 장비 탭 인형 칸·큰 칸·보유 격자, 합성 창 단계 칸, 장비 뽑기 큰 칸·결과 칸 10개에 넣고 옛 숫자 글자 `Tier` 는 지움. 그리기 `EquipUILogic.SetTierBadge`. 보유 격자의 장착 구성원 번호(Eq)는 오른쪽 위로 옮김.
- 등급 구간: 유니크 16~20, 레전더리 21~22 (`PlayerGear.GradeOfTier`). 테두리·연한 배경·등급 글자색이 모두 이 함수를 따른다.

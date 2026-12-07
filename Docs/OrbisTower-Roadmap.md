# 오르비스탑 RPG — 마일스톤 로드맵

> 🔖 Cross-milestone direction: vision · release criteria · one slot per milestone · Backlog.
> This is NOT a GDD — the active milestone's contract is its `-M<n>-GDD.md`. Updated only at controlled moments (see guide).
> 최신 기준: 2026-12-08 · 상태: 현재 유효
> Last updated: 2026-12-08

## 비전 & 출시 기준
- 비전: 메이플 5직업 파티가 자동전투로 지역 스테이지를 오르는 로그라이트. 판마다 다른 상점·돌파·사건으로 성장하고, 판 밖의 캐릭터·장비·유물 성장으로 조금씩 더 높이 올라간다.
- 출시 기준: 모바일·PC에서 한 판이 끝까지 매끄럽게 진행됨 · 판 안 성장과 영구 성장(유물·각인 등)이 모두 동작하고 저장됨 · 실패한 판에도 영구 보상이 남아 "한 판 더" 동기가 생기는 밸런스 · 테스트용 옵션·버튼이 모두 정리됨.

## 마일스톤
| M | 테마 (한 줄) | 상태 |
|---|---|---|
| M1 | 핵심 루프: 자동전투 → 층 상승 → 장비 강화 → 패배 초기화 (계획 밖으로 특성·거래·각인·심볼·은총까지 구현) → `Archive/OrbisTower-M1-GDD.md` | ✅ done |
| M2 | 한 판 더: 5직업 파티 + 지역 스테이지(층당 30)·하단 상점·판 다양화 + 캐릭터 레벨·스킬 메소 강화·장비·장신구·펫·유물 영구 성장 + 재화 탭(상점·패키지)·1년 25층 밸런스 (2026-12-08 갱신) → `OrbisTower-M2-GDD.md` | 🔨 active |
| M3 | 출시 준비: 밸런스 다듬기(`FloorDiffPow` 실측) · 월드샵 상품 등록·실결제 확인 · 실기기 모바일 점검 · 테스트 버튼·디버그 판 정리 · 남은 화면 UI 전환 · 콘텐츠(지역·보스·사건) 확장 | candidate |

## Backlog (원하지만 아직 배정 안 함)
- 업적 — 퀘스트·미션이 일부 대신함. 별도 업적이 필요한지 재검토
- 옛 화면·코드 정리 — 진입 경로 없는 옛 심볼 창(`ui/SymbolUI`·`Symbol/SymbolUILogic`)·옛 스킬 창(`ui/SkillUI`), 폐지 기능의 남은 코드(스킬 뽑기 `PlayerSkillDeck` Draw*, 장비 뽑기 패널 `EquipGachaUILogic`, 캐릭터 뽑기 표 `CharGachaTable`·`CharBannerTable`), 테스트 맵(SkillTest·SkillLab·FloorLookTest·MapImportTest). 지울지 숨길지 출시 준비(M3) 때 결정
- 랭킹 (최고 도달 층) — 솔로 루프가 재미있다고 검증된 뒤 검토
- 2배속 ON/OFF 버튼 — 전투 HUD 왼쪽(화면 9~10시 방향). 공격 속도·모든 애니메이션·데미지 숫자 연출까지 2배. 사용자 요청으로 보류 (2026-10-09)

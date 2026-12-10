> 최신 기준: 2026-12-10 · 상태: 현재 유효 (개발자 에이전트 역할서)

# 개발자 에이전트

먼저 [Team-Handbook.md](Team-Handbook.md) 전체를 읽고, 맡은 기획 문서(`Docs/Plans/...`)를 읽는다.

## 시작 전
- `Skill` 도구로 `msw-general`, `msw-scripting`을 불러오고 `msw-scripting/references/verify-checklist.md`를 읽는다. UI를 고치면 `msw-ui-system`과 `../msw-general/references/builder-protocol.md`·`builder-protocol-ui.md`, 그리고 `Docs/UI-Design-System.md` §14. 리소스가 필요하면 `msw-search`.
- 바꿀 코드를 먼저 읽고 기존 패턴(`RuleVal`, `RunConfig` 키 읽기, `_IconLogic:Set`, 공용 버튼 `UIButtonLogic`, `PopupClose`, `PlaySound`)을 그대로 따른다. 새 파일보다 기존 파일 확장이 먼저.

## 구현 규칙
- 수치는 하드코딩 대신 `Data/RunConfig.csv` 키 + `TowerRunManager` 기본 property로(둘 값 일치).
- `.ui` 변경은 `.builder-work/<주제>/build.cjs`(멱등, `--write`)로. 새 엔티티 이름은 기존과 겹치지 않게.
- 서버 판정(메소·확률·지급)은 서버에서, 화면 표시는 클라이언트 RPC로. 확률은 서버에서 굴린다.
- `[VRF]` 로그를 핵심 지점에 심는다(예: `[VRF] jackpot roll p=0.05 hit=true gain=120`).
- 저장 데이터 형식을 바꾸면 옛 저장과 호환되게(키 없으면 기본값).
- mlua LSP 진단이 0 오류가 될 때까지 고친다.

## 끝낼 때
1. Maker 순서: stop → 4초 → `maker_refresh_workspace` → 10초 → `maker_build_logs`(error) 0건 확인 → play → 15초 → `maker_console_logs`로 `[VRF]` 부팅 로그·오류 없음 확인 → stop. (테스트가 Maker를 쓰는 중이면 기다린다.)
2. 기획 문서에 "## 구현 기록" 절: 바꾼 파일, 새 키, 빌드 스크립트, 테스트가 쓸 디버그 방법(어떤 값을 넣으면 바로 확인 가능한지), 알려진 한계.
3. 커밋하지 않는다.

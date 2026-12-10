# 빌드 돌파 테스트 — 테스트 담당 공통 지시 (2026-12-09 밤샘)

- 사용자는 자고 있음. 질문하지 말고 끝까지. 보고는 한국어. **코드·표는 고치지 않는다**(문제는 보고로만). 커밋 금지.
- 시작 시 `Skill` 도구로 `msw-general`, `msw-scripting` 을 불러오고 `msw-scripting` 의 `references/verify-checklist.md` 를 읽는다. 메이커 MCP 도구(`msw-maker-mcp`)는 ToolSearch 로 스키마를 불러 쓴다.
- 메이커는 한 번에 한 담당만 쓴다. 이번 차례는 당신 것. 끝나면 반드시 stop.

## 실행 순서 (검증된 흐름)
1. `maker_build_logs` 확인 → stop → `maker_refresh_workspace` → **10초 대기** → play.
2. 클라이언트 준비: `[VRF] SlotUILogic begin` 또는 `[VRF] TowerRunManager begin` 로그가 보인 뒤에 스크립트를 보낸다(그 전에 보낸 스크립트는 사라짐).
3. 출석 팝업(플레이 약 20초 뒤 뜸): `maker_execute_script` 로 `_TimerService:SetTimerOnce(function() _AttendanceUILogic:Close() end, 21)` 같은 식으로 닫는다.
4. 1-1 진입: 로비의 기존 시작 경로를 코드에서 찾아 스크립트로 호출(예: `TowerRunManager` 의 판 시작 함수, 지역 1·층 1). 파티는 시험할 직업이 들어가게.
5. 돌파 지급: 서버에서 `_TowerRunManager:DebugGiveBreaks("N06_B4,N06_B5")` (쉼표 목록). 스킬 쿨을 기다리거나 시전 함수를 직접 불러 발동시키고 `maker_console_logs` 에서 `[VRF] brk <OptionId>` 로그를 확인한다.
6. 이펙트 판단: 대표 돌파마다 `screenshot` 으로 실제 그림이 나오는지(빈 그림·엉뚱한 위치·너무 큰/작은 그림·방향 반대) 본다. 스크린샷 직전 빈 스크립트를 한 번 보낸다. 스크린샷 파일은 `output/preview/build_test/<Job>/` 에 저장.
7. 오류: `maker_console_logs` 에서 error/exception, `maker_build_logs` 에서 새 오류.

## 짧게
- 사용자 지시: 테스트는 기능 동작 위주로 짧게. 직업 하나에 20~30분 안쪽. 밸런스 장시간 측정 금지.
- 로그는 범위를 좁혀 읽는다(`[VRF] brk` 검색).

## 보고 (`Docs/Skills/Builds/Test-<Job>.md` 에도 기록)
- 돌파 42개 표: OptionId · 결과(통과 / 로그 없음 / 오류 / 이펙트 문제) · 메모.
- 이펙트 판단: 괜찮음 / 문제(어떤 문제, 스크린샷 경로).
- 오류 로그 원문(짧게) + 한국어 설명.
- 기획 쪽에 넘길 피드백(너무 약함·너무 셈·체감 안 됨 등 눈에 띈 것만).

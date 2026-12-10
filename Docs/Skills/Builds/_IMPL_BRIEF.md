# 빌드 돌파 구현 — 구현 담당 공통 지시 (2026-12-09 밤샘)

- 사용자는 자고 있음. 질문하지 말고 끝까지. 보고·주석은 한국어. 커밋 금지.
- 시작 시 `Skill` 도구로 `msw-general`, `msw-scripting` 을 불러오고 프로젝트 루트 `CLAUDE.md`·`AGENTS.md` 규칙을 따른다(.ui 는 UIBuilder 로만, 셸 명령에 ".ui" 글자 금지).
- **구현 담당은 코드만 짠다.** 메이커(MCP play/refresh 등)는 테스트 담당이 쓰므로 **절대 호출하지 않는다.** 정적 확인은 `.mlua` 저장 시 자동 LSP 진단으로 오류 0을 맞춘다.
- 기획서: `Docs/Skills/Builds/<Job>.md` 의 NEW/CHANGED 구현 명세를 따른다. 실제 돌파 표 `RootDesk/MyDesk/Data/SkillBreakTable.csv` 는 총괄이 이미 합쳐 두었다(이름·설명·UnlockLv·Build 열). **표는 고치지 말 것** — 명세와 표가 어긋나면 보고에 적는다.
- 기획서의 "현재 문제"(호출되지 않는 함수, 효과 없는 돌파, 설명과 다른 동작)도 그 직업 범위면 함께 고친다.
- 자기 직업 파일만 수정. 공용 파일(`TowerRunManager.mlua`, `TowerPlayer.mlua`, `TowerMonster.mlua` 등)을 꼭 고쳐야 하면 **최소 범위**로, 고친 함수 이름을 보고에 적는다(다른 구현 담당과 동시에 작업 중).
- 돌파마다 발동 시점에 `log("[VRF] brk <OptionId> ...")` 형식 로그를 하나씩 심는다(너무 자주 찍히는 효과는 처음 1회 또는 2초에 1회로 제한). 테스트 담당이 이 로그로 확인한다.
- 이펙트는 이미 쓰는 RUID(`Data/SkillFxTable.csv`, 전투 코드 상수)를 우선 재사용. 새 그림이 필요하면 `msw-search` 스킬로 원본 이름의 RUID를 찾는다. 못 찾으면 비슷한 기존 이펙트로 임시 처리하고 보고.
- 시험 방법: 테스트 담당은 1-1에 들어가 `_TowerRunManager:DebugGiveBreaks("id1,id2")` 로 돌파를 넣고 스킬을 쓴다. 이 경로로 효과가 켜지는지 코드에서 확인해 둘 것.
- 최종 보고(짧게): 구현한 OptionId 목록, 못 한 것과 이유, 고친 공용 함수, 테스트 담당이 확인할 `[VRF]` 로그 목록.

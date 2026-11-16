# STATE.md

Current status of this workspace. Overwrite at the end of each session.

## Status

- **Phase:** active bridge
- **Last updated:** 2026-11-17
- **Last touched by:** Pickle (피클, mobile/cloud assistant)

## In progress

- `TASK-20261117-001`: 중국 영상 수집 + 숏폼 공장 3종 설치·연동 (PC Claude 실행 대기). 가이드: `data/shorts_factory/`
- `TASK-20261112-003`: 빈티지 수즈키 사업 기획 및 322종 소싱 데이터 패키지 이관 완료 (PC Claude & Grok Bot 참조용)

## Done

- `TASK-20261112-002` 완료 → PC Claude 작성 완료 (`tasks/done/`, 산출물 `data/남해군_프로그램_제안서_어머님_SNPE.md`)
- `TASK-20261113-004` 완료 → PC Claude 검수 완료 (`tasks/done/`, 산출물 `data/skhynix/클로드_검수보고서.md`)
- `TASK-20261112-001` 완료 → PC Claude 작성 완료 (`tasks/done/`, 산출물 `data/남해군_프로그램_제안서_스마트폰숏폼.md`)

## Next steps

1. **PC Claude:** `tasks/inbox/TASK-20261117-001.md` 실행 — DTK(Docker+MCP) → OpenCreator Desktop → MediaCrawler(`uv sync`까지) → 수즈키 첫 키워드 리포트. 결과는 `data/shorts_factory/runs/2026-11-17.md`.
2. **유진 님 결정 대기:** ① 샤오홍슈/더우인 계정·쿠키 제공 여부(없으면 B站 대체) ② 상품 촬영본 폴더 경로 ③ 첫 숏폼 3편 상품 ④ MediaCrawler 사용 범위(비상업 라이선스).
3. 유진 님/Pickle: SNPE 제안서 검토 → SNPE 2급 자격 갱신·유효 여부 확인(증서 유효기간 2025.12.31), 강사 실명·강사료·재료비 기입 후 기관 제출.
4. Pickle: `TASK-20261113-004` 클로드 검수보고서 피드백을 유진 님과 대조하여 SK하이닉스 v03 반영 준비.

## Quarterly rotation reminder

- **Next review:** 2027-01-09 — review and rotate all connected OAuth tokens and API keys.
- Log the result here when done.

## Connected platforms

| Platform | Connected | Notes |
|----------|-----------|-------|
| Pickle | connected | Native GitHub read/write via @yujin0049 |
| Claude | connected | Claude Code on PC, clone at C:\Users\User\bridge |
| Grok | pending | grok.com/connectors → GitHub |
| ChatGPT | pending | GitHub app |
| Gemini | pending | AI Studio two-way sync |
| Copilot | pending | built-in |

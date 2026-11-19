# STATE.md

Current status of this workspace. Overwrite at the end of each session.

## Status

- **Phase:** active bridge
- **Last updated:** 2026-11-19
- **Last touched by:** Pickle (피클, mobile/cloud assistant)

## In progress

- `TASK-20261119-002`: 황덕연 교수님 재직증명서 발급 이력 확인 + 코러스 5회 잠금 대안 (PC Claude 실행 대기). **11/20 09:00 전 결과 필요**(아침에 총무과·코러스센터 전화 여부 결정). 산출물 위치 `data/korus-cert/`
- `TASK-20261119-001`: 제3회 매경 AI 광고 공모전(2026) 제작·출품 계획 수립 (PC Claude 실행 대기). 마감 11/30 24:00, 사전 제출 목표 11/29(일). 산출물 위치 `data/aimk2026/`
- `TASK-20261118-001`: AI 대시보드 설계법 → `YUJIN HQ`/`bridge` 적용 설계 (PC Claude 실행 대기). 산출물 위치 `data/yujin_hq/`
- `TASK-20261117-001`: 중국 영상 수집 + 숏폼 공장 3종 설치·연동 (PC Claude 실행 대기). 가이드: `data/shorts_factory/`
- `TASK-20261112-003`: 빈티지 수즈키 사업 기획 및 322종 소싱 데이터 패키지 이관 완료 (PC Claude & Grok Bot 참조용)

## Done

- `TASK-20261112-002` 완료 → PC Claude 작성 완료 (`tasks/done/`, 산출물 `data/남해군_프로그램_제안서_어머님_SNPE.md`)
- `TASK-20261113-004` 완료 → PC Claude 검수 완료 (`tasks/done/`, 산출물 `data/skhynix/클로드_검수보고서.md`)
- `TASK-20261112-001` 완료 → PC Claude 작성 완료 (`tasks/done/`, 산출물 `data/남해군_프로그램_제안서_스마트폰숏폼.md`)

## Next steps

**먼저(짧은 건):** `tasks/inbox/TASK-20261119-002.md` — ① 황덕연 교수님 재직증명서를 저번에 뽑은 이력 ② `F:\한성진\2026학년도`의 증명서 발급 루트·'4단계/5단계' 메모 ③ 코러스 잠금 해제·대리 발급·유료 발급 가능성. 피클이 레포·드라이브·노션·Gmail에서 확인한 결과는 TASK 본문 3절에 표로 정리돼 있다(황덕연 건 흔적 없음). **유진 님이 11/20 09:00 전에 결과를 봐야 함.**

1. **PC Claude:** `tasks/inbox/TASK-20261119-001.md` 실행 — 14개 브랜드+MV 과제 전수 조사(`brands.md`) → 학생부/일반부 판단표 → 다작 전략·11/19~11/29 타임라인 → 우선 브랜드 3~4곳 콘셉트·스토리보드 → 탈락 방지 체크리스트. 결과는 보고 형식 A~G로. **마감이 있는 건이라 이 태스크를 먼저 처리.**
2. **PC Claude:** `tasks/inbox/TASK-20261118-001.md` 실행 — `data/yujin_hq/`(README·schema·sample JSON·index.html) + 원문 7역할 → 유진 님 환경 매핑표 + '오늘 결정할 3건' 카드 1단계. 결과는 Pickle 보고 형식(A~E)으로.
3. **유진 님 결정 대기(대시보드):** ① 메일 계정 목록 ② 관리 대상 도메인 3개 ③ 사업자(한·미)·이카운트 ERP ④ Telegram 봇 ⑤ Obsidian.
4. **PC Claude:** `tasks/inbox/TASK-20261117-001.md` 실행 — DTK(Docker+MCP) → OpenCreator Desktop → MediaCrawler(`uv sync`까지) → 수즈키 첫 키워드 리포트. 결과는 `data/shorts_factory/runs/2026-11-17.md`.
5. **유진 님 결정 대기(쇼츠):** ① 샤오홍슈/더우인 계정·쿠키 제공 여부(없으면 B站 대체) ② 상품 촬영본 폴더 경로 ③ 첫 숏폼 3편 상품 ④ MediaCrawler 사용 범위(비상업 라이선스).
6. **유진 님 결정 대기(공모전, 7건):** ① 학생부 vs 일반부 ② 출품 편수·우선 브랜드 ③ 보유 AI 영상 툴·구독 목록 ④ 제작 가능 시간대 ⑤ MV(힛지스·제너스) 도전 여부 ⑥ 고지 문구 표기 ⑦ 촬영본 사용 여부.
7. 유진 님/Pickle: SNPE 제안서 검토 → SNPE 2급 자격 갱신·유효 여부 확인(증서 유효기간 2025.12.31), 강사 실명·강사료·재료비 기입 후 기관 제출.
8. Pickle: `TASK-20261113-004` 클로드 검수보고서 피드백을 유진 님과 대조하여 SK하이닉스 v03 반영 준비.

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

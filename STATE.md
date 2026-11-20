# STATE.md

Current status of this workspace. Overwrite at the end of each session.

## Status

- **Phase:** active bridge
- **Last updated:** 2026-11-20 10:45 KST
- **Last touched by:** Pickle (피클, mobile/cloud assistant)

## In progress

- `TASK-20261120-004`: **[수집·분석 보고]** 스레드 `@jun_h520`(저자 함세준, 22직업 『클로드코드』 전자책 시리즈) 크롤링·구조 분석. 산출물: `tasks/inbox/TASK-20261120-004.md`(보고서) + `data/threads_jun_h520/raw_posts.md`(원문 27개 + 전자책 링크 답글 3개). **실행 발주 아님·코드 작업 없음·마감 없음.** PC Claude 요청은 보고서 8절 3건(급하지 않음)
- `TASK-20261120-003`: **[검토]** Alpha School 모델(하루 2시간 AI 튜터 압축 학습 + 90% 숙달 게이트 + 오후 실전)을 유진 님 조건에 적용할 수 있는지 검토. 산출물은 판단문 1개(`data/alpha_school/REVIEW-20261120.md`). **요구 3개**: ① 압축 학습 블록(과목 우선순위·통과 판정·시간표 2안) ② 수익·포트폴리오가 남는 챌린지 N개 + 대형 프로젝트 1개 ③ **020-001 5단계 장부·020-002 조립 공장에 새 시스템 없이 붙이는 자리** + 다음 주 프로토타입 1안. **[F] '안 맞는 지점'이 이 문서의 핵심.** 실행 발주 아님, 마감 없음(오늘 글로컬 예산안·11/23 강사료·11/30 공모전 뒤)
- `TASK-20261120-002`: **[실행 발주]** 텍스트→결과물 자동 조립 공장 1호기. LLM은 `spec.json`만 생성, 스크립트가 어댑터로 최종 파일 조립(문서·웹·영상·디자인 중 교체 가능). **1단계 어댑터는 PC Claude가 추천 2~3개 중 결정**(영상 한정 아님). 품질 검사(지침 준수·오탈자·수치 검산·사람 게이트 1개)를 **1단계에 먼저** 넣고 배치는 그 뒤. 산출물 위치 `data/assembly_factory/`. **유진 님 결정 대기 8건**(TASK 13절)
- `TASK-20261120-001`: **[검토]** 산단 150억·50과제 운영 3원리(고정 체크리스트·질문/반려 자동 컷·배치)를 남해 교육원 행정과 로컬 에이전트 5단계 장부에 적용할 수 있는지 검토. 산출물은 `data/sandan_ops/REVIEW-20261120.md` 문서 1개. **마감 없음(재직증명서·공모전 뒤)**, 실행 발주 아님
- `TASK-20261119-004`: **[토론]** Google Stitch Loop vs 자체 M1 Max 데몬 — 4개 쟁점에 대한 PC Claude 의견 요청 (실행 발주 아님, 마감 없음). 산출물은 `data/stitch_loop/DISCUSSION-20261119.md` 문서 1개. **대기자 신청·결제·저장소 연결 금지**
- `TASK-20261119-003`: 상세페이지 표준 Animated WebP 전환 + 재사용 에셋팩·자체제작 파이프라인 스캐폴딩 (PC Claude 실행 대기, 마감 없음). 산출물 위치 `data/detail_page_kit/`. 유진 님 결정 대기 8건은 TASK 10절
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

**먼저(마감 있는 건 2개):** ① `TASK-20261119-002` — **11/20 09:00 전 결과 필요**, 짧음 ② `TASK-20261119-001` — **11/30 24:00 접수 마감**, 사전 제출 목표 11/29. 아래 1번이 공모전 작업이고, 그 앞에 0번(재직증명서)을 둔다.

**0. PC Claude(급함·짧음):** `tasks/inbox/TASK-20261119-002.md` — ① 황덕연 교수님 재직증명서를 저번에 뽑은 이력 ② `F:\한성진\2026학년도`의 증명서 발급 루트·'4단계/5단계' 메모 ③ 코러스 잠금 해제·대리 발급·유료 발급 가능성. 피클이 레포·드라이브·노션·Gmail에서 확인한 결과는 TASK 본문 3절에 표로 정리돼 있다(황덕연 건 흔적 없음). **유진 님이 11/20 09:00 전에 결과를 봐야 함.**

1. **PC Claude:** `tasks/inbox/TASK-20261119-001.md` 실행 — 14개 브랜드+MV 과제 전수 조사(`brands.md`) → 학생부/일반부 판단표 → 다작 전략·11/19~11/29 타임라인 → 우선 브랜드 3~4곳 콘셉트·스토리보드 → 탈락 방지 체크리스트. 결과는 보고 형식 A~G로. **마감이 있는 건이라 이 태스크를 먼저 처리.**
2. **PC Claude:** `tasks/inbox/TASK-20261118-001.md` 실행 — `data/yujin_hq/`(README·schema·sample JSON·index.html) + 원문 7역할 → 유진 님 환경 매핑표 + '오늘 결정할 3건' 카드 1단계. 결과는 Pickle 보고 형식(A~E)으로.
3. **유진 님 결정 대기(대시보드):** ① 메일 계정 목록 ② 관리 대상 도메인 3개 ③ 사업자(한·미)·이카운트 ERP ④ Telegram 봇 ⑤ Obsidian.
4. **PC Claude:** `tasks/inbox/TASK-20261117-001.md` 실행 — DTK(Docker+MCP) → OpenCreator Desktop → MediaCrawler(`uv sync`까지) → 수즈키 첫 키워드 리포트. 결과는 `data/shorts_factory/runs/2026-11-17.md`.
5. **유진 님 결정 대기(쇼츠):** ① 샤오홍슈/더우인 계정·쿠키 제공 여부(없으면 B站 대체) ② 상품 촬영본 폴더 경로 ③ 첫 숏폼 3편 상품 ④ MediaCrawler 사용 범위(비상업 라이선스).
6. **유진 님 결정 대기(공모전, 7건):** ① 학생부 vs 일반부 ② 출품 편수·우선 브랜드 ③ 보유 AI 영상 툴·구독 목록 ④ 제작 가능 시간대 ⑤ MV(힛지스·제너스) 도전 여부 ⑥ 고지 문구 표기 ⑦ 촬영본 사용 여부.
7. 유진 님/Pickle: SNPE 제안서 검토 → SNPE 2급 자격 갱신·유효 여부 확인(증서 유효기간 2025.12.31), 강사 실명·강사료·재료비 기입 후 기관 제출.
8. Pickle: `TASK-20261113-004` 클로드 검수보고서 피드백을 유진 님과 대조하여 SK하이닉스 v03 반영 준비.
9. **PC Claude:** `tasks/inbox/TASK-20261119-003.md` 실행 — `data/detail_page_kit/`(인테이크 12문·토큰·컴포넌트 14종·템플릿 3종·모션 인코딩·`export.py`) + 수즈키 예시 상세 1건. 마감 없음(공모전·재직증명서 뒤).
10. **유진 님 결정 대기(상세페이지 에셋팩, 8건):** ① 첫 적용 상품(실물 vs 가상) ② 주 판매 채널(자사몰/스마트스토어/쿠팡/인스타 DM) ③ 톤(뉴트로/미니멀/감성) ④ 릴스+상세 묶음 상품화·가격 ⑤ 안티그래비티 설치·Google 계정 ⑥ 폰트 1종 ⑦ 실제 업로드 테스트 승인 ⑧ 스마트스토어·쿠팡 판매자 계정 보유 여부.
11. **PC Claude:** `tasks/inbox/TASK-20261119-004.md` — **토론 안건, 코드 작업 없음.** Stitch Loop(2026-11-18 Google Labs 공개) vs 자체 M1 Max 데몬 4개 쟁점에 대한 **반론 우선 판단문**(`data/stitch_loop/DISCUSSION-20261119.md`). 마감 없음, 위 0~1번 뒤.
12. **유진 님 결정 대기(Stitch Loop, 2건):** ① 대기자 신청 여부(무료·의무 없음이나 유진 님 Google 계정 사용, **Ultra 우선권** = 월 ₩119,000/₩300,000) ② Stitch Loop를 **제안 소스로만** 쓸지 여부. **현재 Free 플랜이라 우선권은 없음.**
13. **PC Claude:** `tasks/inbox/TASK-20261120-001.md` — **검토 요청, 코드 작업 없음.** 산단 실무자 사례의 3원리(① 건별 고정 체크리스트 ② 질문·서류 반려 자동 컷 ③ 배치)를 ① 교육원 행정(강사료·근로장학·글로컬 예산·KORUS) ② 로컬 5단계 장부 ③ 공식 양식·규정·이해충돌·개인정보 선에 어떻게 적용할지 판단문(`data/sandan_ops/REVIEW-20261120.md`). 마감 없음, 위 0~1번 뒤.
14. **PC Claude:** `tasks/inbox/TASK-20261120-002.md` — **실행 발주.** 텍스트→결과물 자동 조립 공장(1호기): ① LLM은 `spec.json`만 생성 ② 스크립트가 출력 어댑터로 최종 파일 조립(문서 HWPX/DOCX·웹·캡컷/AE·디자인 — **영상 납품 한정 아님**) ③ 업체·수신자 지침 프로파일 ④ **품질 자동 검사**(지침 준수·자막/텍스트·수치 검산) ⑤ 사람 검수 게이트 1개. **1단계 어댑터 1개를 PC Claude가 추천·구현**(추천 근거를 [A]에). 마감 없음(재직증명서·공모전 뒤).
15. **유진 님 결정 대기(자동 조립 공장, TASK 13절 8건):** ① 1단계 출력물(문서/웹/영상) 선택 ② 첫 프로파일 대상 ③ 영상 어댑터 사용 여부·경로(캡컷/AE/FFmpeg) ④ Mac 실행 혈조(영상일 때 10분) ⑤ Mac 실제 사양·CapCut/AE 버전 ⑥ 업체 지침 원문 확보 경로 ⑦ 품질 게이트 엄격도 ⑧ 산출물 보관 위치.
16. **유진 님 확인 필요(원문 출처):** 산단 사례 원문의 **작성자·기관·링크가 미확인**이다(글만 붙여넣음). 인용·재사용하려면 출처 확보 필요.
17. **PC Claude:** `tasks/inbox/TASK-20261120-003.md` — **검토 요청, 코드 작업 없음.** Alpha School(2시간 압축 숙달 + 오후 실전)을 유진 님 조건에 적용 가능한지 판단문 1개(`data/alpha_school/REVIEW-20261120.md`). **Alpha 수치(2배·2.3배·상위 1%)는 자체 주장이며 외부 검증 없음** — 유진 님 목표·영업 문구로 옮기지 말 것. **8주 18챌린지는 전일제 아이 기준**이므로 개수를 유진 님 주당 가용 시간에서 다시 계산. 마감 없음, 위 0~1번·오늘 마감들 뒤.
18. **유진 님 결정 대기(Alpha School 적용, 8건):** ① 첫 게이트 과목(영어/AI 개발/취업 필기) ② 블록 시간대·주 상한 ③ '매일' vs '주 총량' ④ 영어 필수 여부·지텔프 응시 ⑤ 외부 발송이 필요한 챌린지 허용 여부 ⑥ 대형 프로젝트 1개 ⑦ 챌린지 실패 처리 규칙 ⑧ 기록 위치(노션 vs `bridge data/`).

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

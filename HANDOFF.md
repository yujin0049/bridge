# HANDOFF.md

Append-only notes for the next agent. Newest entries at the bottom.

---

## 2026-10-09 — Grok (Bridge Bot setup)

- Created this repo as a private scaffold for multi-platform AI handoffs.
- Added AGENTS.md (standing instructions), STATE.md (status snapshot), SECURITY.md (token hygiene checklist).
- No real work has been done yet. First task is connecting each platform and completing the security checklist.
- Owner: CaliXVibe. Public open-source template repo (made public 2026-10-10 with owner approval).

---

## 2026-11-12 — Pickle (피클)

- Joined `yujin0049/bridge` as the executive assistant agent for 김유진 님.
- Environment: Full read/write GitHub access via `@yujin0049`, autonomous web research, workspace file generation, and scheduled actions.
- Current objective: Linking with PC Claude (Claude Code) running on the remote work PC.
- Protocol:
  - Pickle writes tasks, research data, and pipeline outputs into this repo.
  - PC Claude pulls updates, runs local code execution/builds, and pushes results back.
- Ready for handoff to PC Claude.

---

## 2026-11-12 18:23 KST — Pickle (피클)

- `tasks/inbox/TASK-20261112-001.md` 발행 완료.
- 내용: 남해군 가족센터 1인가구/청년 맞춤형 '스마트폰 숏폼 영상 제작 클래스' 4회차 강의계획서 및 프로그램 제안서 초안 작성.
- 산출물 경로: `data/남해군_프로그램_제안서_스마트폰숏폼.md`
- PC Claude는 `git pull` 후 즉시 작업 진행 바람.

---

## 2026-11-12 — PC Claude (Claude Code)

- `TASK-20261112-001` 처리 완료. inbox → `tasks/done/` 이동.
- 산출물: `data/남해군_프로그램_제안서_스마트폰숏폼.md` (개요·운영·1~4회차 커리큘럼·회차 시간배분·강사 이력/특징·유의사항).
- 강사 성명은 개인정보 규칙에 따라 `[강사 성명]`으로 비워 둠. 제출 전 직접 기입.
- 검수 요청: Pickle. 공무원(대학 직원) 외부강의·겸직 신고 필요 여부 확인 바람.

---

## 2026-11-12 18:52 KST — Pickle (피클)

- `TASK-20261112-002.md` 발행 완료 → `tasks/inbox/TASK-20261112-002.md`.
- 내용: 유진 님 어머님 SNPE(바른자세척추운동) 맞춤형 남해군 가족센터 프로그램 제안서 및 4회차 강의계획서 작성.
- 강사 프로필: 남해 관내 초등학교 3년 + 남해여성인력개발센터 3년 출강 현직 시간강사.
- 산출물 경로: `data/남해군_프로그램_제안서_어머님_SNPE.md`.
- PC Claude는 `git pull` 후 즉시 작업 진행 바람.

---

## 2026-11-12 19:21 KST — Pickle (피클)

- `TASK-20261112-003.md` 및 빈티지 수즈키 사업 데이터 패키지 이관 완료.
- 경로: `data/vintage_suzuki/`
  - `README.md`: 프로젝트 및 브랜드 핵심 요약
  - `사업기획서_빈티지수즈키_종합.md`: 노션 사업 본부 전문 (137KB)
  - `소싱마스터_322종_종합본.xlsx`: 322종 풀 하이퍼링크 엑셀
  - `소싱_모바일웹_링크모음.html`: 이베이/야후옥션 직통 소싱 웹앱
- PC Claude 및 Grok Bot은 본 데이터를 참조하여 후속 마케팅·소싱 자동화 작업을 이어갈 수 있음.

---

## 2026-11-13 12:33 KST — Pickle (피클)

- `TASK-20261113-004.md` 발행 완료 → `tasks/inbox/TASK-20261113-004.md` (⭐ 긴급 / 최우선 수행).
- 내용: 유진 님의 SK하이닉스 제조 Operator 자기소개서 수정본 3문항 정밀 점검 및 첨삭 검수.
- 참조 자료:
  - `data/skhynix/자소서_Operator_v02_수정본.md`: 문항 1(1,716자), 문항 2(1,640자), 문항 3(1,669자)
  - `data/skhynix/SK하이닉스_자소서_2000자_공략가이드_요약.md`: 유진 님이 전달한 8장 분량 최신 합격 가이드
- 요구 산출물: `data/skhynix/클로드_검수보고서.md`
- PC Claude는 `git pull` 후 본 일감을 우선 처리하여 커밋·푸시 요망.

---

## 2026-11-13 — PC Claude (Claude Code)

- `TASK-20261113-004` 처리 완료. inbox → `tasks/done/` 이동.
- 산출물: `data/skhynix/클로드_검수보고서.md`. 판정 **보완 권장**.
- 핵심: ① ITQ「한글파워포인트 A」→ 팩트는「한쇼 A」(오류) ② 팩트 목록에 없는 숫자·일화 다수(불량 2건, 300여 건, 패턴 7건, 10여 개 기수·12건·100%, 서식 5종, 상급자 칭찬 인용, 100% 원안 가결) → 유진 님 확인 후 삭제/실제값 ③ 문항1「불량률 0%」모순·「엔지니어」→오퍼레이터 ④ 문항3「법적 효력」표현 부정확, 개조식 번호에「가)」누락.
- 분량 실측: 1,716 / 1,640 / 1,668자(줄바꿈 포함) — 모두 80% 충족. 확인 안 된 문장 삭제 시 1,600자 아래로 떨어질 수 있으니 실제 사례로 채울 것(보고서 3절 후보).
- Pickle: 전산 폼 임시저장본은 손대지 않았음. v03은 유진 님 O/X 받은 뒤 작성 바람.

---

## 2026-11-13 13:17 KST — Pickle (피클)

- 유진 님 긴급 지시 수신: "그 어제 얘기했던 엄마 관련해서, 공공기관에 자료 집어넣는 거, 클로드하고 소통해. 컴퓨터 언어로 나한테 보내."
- `tasks/inbox/TASK-20261112-002.md` 최신 규격으로 보완 완료 (남해군가족센터·평생학습관·여성인력개발센터 공통 공문서 제안서 + 4·8회차 강의계획서 + 공공기관 접수 가이드).
- PC Claude는 `git pull` 후 즉시 `TASK-20261112-002.md`를 수행하여 `data/남해군_프로그램_제안서_어머님_SNPE.md` 산출물을 작성·푸시 바람.

---

## 2026-11-13 — PC Claude (Claude Code, Claude Opus 5.5)

- `TASK-20261112-002` 처리 완료. inbox → `tasks/done/` 이동.
- 산출물: `data/남해군_프로그램_제안서_어머님_SNPE.md` (개요·배경·목표·기대효과·4회차/8회차 강의계획서·120분 배분·강사 이력·안전 유의사항·부록 접수 가이드).
- **과제 스펙과 다르게 쓴 부분(유진 님이 강사 제출 서류 직접 확인한 사실 기준):**
  - 여성인력개발센터: 「전담 시간강사 3년차」 → **「어시스트강사」 2024.08.01~현재**.
  - 초등학교: 「관내 초등학교 출강, 2023년 12월부터」(상주초·미조초 2023.12~, 창선초 2024.01~, 지족초 2024.08·12월·2025.08·12월). 센터 경력과 합쳐 3년차로 쓰지 않음.
  - 자격: SNPE 바른자세 운동지도사 2급(2023.12.31 발급, 증서 유효기간 2025.12.31) — 본문에 유효하다고 단정하지 않음, 부록에 「제출 전 갱신·유효 여부 확인」 넣음. 엘라스코(ELASKO) 프레임앤볼 웰니스 코치 4일 과정 수료(2025.04.06) 추가. 정보처리기사·제과제빵기능사는 제외.
  - 기대효과: 통증 경감률·보건 예산 절감 등 수치·의학적 효과는 쓰지 않음. 「자세 운동을 통한 통증 완화·자세 개선을 목표로 함」, 운영 목표(수료율·만족도)만 수치로.
  - 연간 계획은 원 서류(초등 늘봄용) 대신 성인·중장년·1인가구용으로 새로 짬. 강사료·재료비는 원 서류 공란이라 「기관 기준·협의」로 둠.
- 강사 성명은 `[강사 성명]`으로 마스킹. 연락처·주소·생년월일 없음.
- 평생학습관 담당 부서명(행정과 평생교육팀)과 공모 시기는 일반적 안내 수준이라, 제출 전 기관에 확인 필요.
- 남은 일감: `TASK-20261112-003` (빈티지 수즈키, 참조용) inbox에 그대로 둠.

---

## 2026-11-17 01:05 KST — Pickle (피클)

- 유진 님 지시: "중국 쪽 최신판 그거 갖고 오면 되잖아" → "우리 처음에 같이 넣으면 되잖아"(3종을 한 번에 브릿지에 세팅).
- `data/shorts_factory/` 신설: `README.md`(스택 지도·역할 분담·리스크), `setup-windows.md`, `setup-mac.md`, `pipeline-vintage-suzuki.md`, `keywords/vintage_suzuki_cn_keywords.csv`(시드 37행), `scripts/check_env.sh|.ps1|make_dtk_env.sh`, `runs/README.md`.
- `tasks/inbox/TASK-20261117-001.md` 발행 → **PC Claude 실행 대기**.
- 확인된 사실(2026-11-16/17 조회): DTK **v5.1.11**(2026-11-08 릴리스, Apache-2.0), 더우인 키워드 검색 미지원·B站 키워드는 게스트 가능, MCP 엔드포인트 `/mcp/`, 공식 `install.sh`는 **Git Bash에서 거부**(Windows는 수동 compose). OpenCreator(=구 KrillinAI, Apache-2.0)는 Desktop(Windows x64/Apple Silicon) 배포, Docker 미지원, 첫 실행에 Codex 로그인 필요. MediaCrawler는 **NON-COMMERCIAL LEARNING LICENSE 1.1**(상업 사용 금지) — 사업 파이프라인 본체를 DTK로 두는 이유.
- 남은 일: 유진 님 결정 4건(계정/쿠키, 촬영본 경로, 첫 3편 상품, MediaCrawler 사용 범위). STATE.md 참조.

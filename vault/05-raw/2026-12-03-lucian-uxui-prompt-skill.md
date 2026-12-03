---
type: raw
status: promoted
promoted_to: M-3d-minitool
promoted_at: 2026-12-03
source: "유진 님 공유 2026-12-03 11:26 (@lucian__03 Lucian UX/UI Prompt 480개 & Seokwoooo/lucian-uxui 스킬)"
module: M-3d-minitool
tags: [raw, ui-ux, skill, claude-code, codex, lucian-uxui]
created: 2026-12-03
---

# 2026-12-03 — Lucian UX/UI Prompt 480종 & 에이전트 스킬 (`Seokwoooo/lucian-uxui`)

## 원문·소스

- 갤러리: `https://lucianlabs.dev/uxui-prompt/`
- 스킬 저장소: `https://github.com/Seokwoooo/lucian-uxui` (MIT)
- 컴포넌트 저장소: `https://github.com/Seokwoooo/lucian-uxui-prompt` (MIT, 480개 인터랙티브 UI)
- X 게시물: `https://x.com/lucian__03/status/2124854790765334973` / `2124854792828961214`

## 핵심 요약

- **구성(총 480개, 무의존성 HTML/CSS/JS, 라이트·다크 모드, 한국어/영어 지원)**
  - `401~480`: Essentials 80종(로그인·결제·쿠키·약관·프롬프트 입력창·에이전트 작업 단계·도구 실행 승인·서명 패드 등)
  - `201~400`: 웹사이트 섹션·모션 200종(`#231 스크롤하면 펴지는 기울어진 제품 화면`, `#294 스크롤로 조립되는 기기`, `#345 돌려 보고 따는 음료 캔` 등)
  - `001~200`: 버튼·토글·차트·워크플로우 등 인터페이스 부품 200종
- **에이전트 스킬 설치 (Claude Code / Codex 공용)**
  - 범용: `npx skills add Seokwoooo/lucian-uxui`
  - Claude Code 플러그인: `/plugin marketplace add Seokwoooo/lucian-uxui` → `/plugin install lucian-uxui@lucian-uxui`
- **API/정적 데이터 구조**
  - `https://lucianlabs.dev/uxui-prompt/api/v1/index.json`
  - `{en,ko}/catalog.tsv`, `{en,ko}/e/{id}.txt`, `{en,ko}/tokens.css`
  - 에이전트 CLI(`scripts/lucian-uxui.mjs`)로 키워드 검색(`search`), 목록(`list`), 코드 추출(`get 056 062`), 토큰(`tokens`) 조회 가능.

## 활용 포인트

- [[M-3d-minitool]] 랜딩페이지·제품 인터랙션·유진 님 미니앱 제작 시 "AI 냄새 나는 기본 UI" 대신 `#231`, `#294`, `#345`, `#454`, `#455` 등 검증된 인터랙션 즉시 이식 가능.

## 판정 메모 (2026-12-03 21:00)

- **판정: 승격** → [[M-3d-minitool]] 「도구 상자」 표. **도구 등재만 · 설치 0건**(`npx skills add`/`/plugin install` 모두 유진 님 G1 사항).
- **검증(직접 확인):** GitHub API — **`lucian-uxui` MIT · ★54(푸시 2026-11-23)** · **`lucian-uxui-prompt` MIT · ★461**. → 원문의 "480개"는 **컴포넌트 수**이고 스킬 저장소 별 수는 **54**다(참고: 이번에 처음 확인된 사실이라 기록).
- **반론 1개:** 스킬을 **통째로 설치하면 에이전트가 우리 규격(800px·1MB·한국어 띄어쓰기·접근성)을 무시하고 코드를 뿌릴 수 있다**. → **`get`으로 코드만 추출해 검수 후 이식**하는 방식만 쓴다(스킬 설치 대신 **정적 데이터 조회**). 상업 이용은 MIT지만 **컴포넌트별 라이선스는 저장소 단위 확인만 됨** `[미확인]`.
- **미확인:** 480종 전수 품질(랜덤 5개만 봄) · 각 컴포넌트의 라이선스 표기 · 다크/라이트 토큰의 대비율(WCAG AA 통과 여부).

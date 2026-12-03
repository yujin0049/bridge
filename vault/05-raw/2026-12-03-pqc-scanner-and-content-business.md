---
type: raw
status: promoted
promoted_to: R-pqc-readiness-scanner-20261203
promoted_at: 2026-12-03
source: "Cloudflare CEO(@eastdakota) PQC 경고 기반 2개 트랙 MVP 제작·실측 결과 (2026-12-03)"
module: M-3d-minitool
tags: [raw, pqc, security-saas, cloudflare-workers, lead-gen, x-threads, business]
created: 2026-12-03
---

# 2026-12-03 — PQC 준비도 무료 스캐너 MVP & X·스레드 트래픽 사업 패키지

## 1. 사업 구조 (2-Track 결합)
1. **트랙 1 (제품/리드 수집): Cloudflare Worker + D1 PQC 준비도 무료 스캐너 (`downloads/pqc-scanner-mvp/`)**
   - **무료 진단 → 유료 전환 퍼널**: 도메인 입력 → DoH DNS·응답 헤더·CT 로그 **실제 인증서 DER 원문 파싱(RSA/ECDSA/ML-DSA)** → 등급 카드(A~D / `?`) + 3단 세팅 대행 견적(**10만 / 19만 / 30만 원**) → D1 상담 리드 저장 + `/api/leads?token=` CSV 추출.
   - **정직성 설계**: Worker에서 직접 확인 불가한 키교환(`X25519MLKEM768`)은 거짓 판정 대신 `"확인 불가"` 표기 + `openssl s_client -groups X25519MLKEM768` 1줄 복사 버튼 제공.
   - **검증 상태**: JS 단위/통합 테스트 27개 통과, `wrangler deploy --dry-run` 번들 71.8KiB 통과, 데스크톱/모바일 레이아웃 검증 완료.

2. **트랙 2 (유입/어필리에이트): X·스레드 Post-AI 보안 트래픽 (`downloads/pqc_x_threads_pack_20261203.md`)**
   - **구조**: 8사 PQC 공동성명 + Cloudflare CEO 원문(`"Assume anything that uses RSA or Elliptic Curve cryptography"`) 인용 → Harvest-Now-Decrypt-Later(HNDL) 공포 → 30초 자가진단 링크(스캐너) → 세팅 대행 또는 하드웨어 월렛 제휴 CTA.
   - **제작 완료**: X 타래 6편(280자 가중치 실측 통과), 스레드 A/B(500자 이내), CTA 3종, 반박 대응 템플릿.

## 2. 실제 인터넷 스캔 실측 데이터 (후속 콘텐츠·영업 무기)
- **8대 빅테크 스캔 결과**: `amazon C(60)`, `anthropic B(85)`, `apple C(35)`, `cloudflare B(85)`, `google C(35)`, `microsoft C(35)`, `openai B(85)`, `oracle C(20)` (+ `naver D(35)`, `coupang C(35)`, `github D(35)`).
- **핵심 인사이트**: 2026-12-03 기준 **조사한 8개 빅테크 모두 인증서 자체는 아직 RSA 2048 / ECDSA P-256이며 ML-DSA는 0곳** → "빅테크도 아직 인증서 전환 전, 지금 무료 진단부터 찍어보라"는 강력한 후속 훅으로 활용 가능.

## 3. 배포 잔여 4단계 (PC Cloudflare 계정 실행)
```bash
cd downloads/pqc-scanner-mvp
npx wrangler d1 create pqc-scanner          # 나온 DB ID를 wrangler.toml에 반영
npx wrangler d1 execute pqc-scanner --remote --file=schema.sql
npx wrangler secret put IP_SALT && npx wrangler secret put ADMIN_TOKEN
npx wrangler deploy
```
- 배포 후 `downloads/pqc_x_threads_pack_20261203.md`의 `[스캐너 링크]` 치환 및 발행.

## 판정 메모 (2026-12-03 21:00)

- **판정: 승격** → **[[R-pqc-readiness-scanner-20261203]] 신설**(+ [[M-3d-minitool]] 후보 5). **배포·발행·도메인은 유진 님 게이트** — 이번 회차에 아무것도 배포하지 않았다.
- **외부 근거 보강(내가 직접 확인한 것):** 8사 공동성명 **2026-12-02** · NSA/CISA/ONCD 성명 · **CISA "즉시·광범위한 위협은 아니다"** · Anthropic *"깬 것이 아니라 공백 지적"* · **Cloudflare ML-DSA는 AOP/COTS(2026-07-29)이고 공개 WebPKI MTC는 2027 Q1 목표** `[확인·1차·공식]`.
- **반론 1개(중요):** *"빅테크 모두 ML-DSA 0곳"* 은 **공개 인증서 한정**이고, **키교환(ML-KEM 하이브리드)은 이미 배포**됐다. Cloudflare는 **오리진 구간에 ML-DSA를 이미 지원**한다 → **"빅테크는 PQC를 안 쓴다"는 틀린 문장**. 등급 A~D도 **우리 규칙**이며 업계 표준이 아니다.
- **미확인:** 3단 견적(10/19/30만)의 시장 수용도 · 리드→전환율 · 등급 규칙의 설명 가능성 · 재스캔 주기.

---
title: "atelier-sourcing — 취향 특수 소싱 데스크 발행 팩 (공개분)"
kind: publish-pack
updated: 2026-12-18
audience: "유진 님 로컬 봇(버드/Orca/Claude Code) — 네이버 블로그·릴스·스레드·X 발행용"
status: draft
---

# atelier-sourcing 발행 팩 — 공개분만

취향 특수 소싱 데스크(`https://yujin0049.github.io/atelier-sourcing/`)의 **공개 원고·발행 큐·규칙·사실표**다. 로컬 봇이 이 폴더만 읽고 **블로그 20편 + 릴스·스레드·X 20종**을 순서대로 발행할 수 있게 정리했다.

> **경계 1줄:** 이 폴더에는 **공개해도 되는 것만** 있다. 중국 공장 협상 문구(C01~C10) · 공장 직링크 · 매입 원가 원본 · 마진 구조 · 내부 링크는 **여기에 없다**(내부 전용, `downloads/sourcing_share_master_package_20261218.md` §🔒).

## 1. 읽는 순서

| 순서 | 파일 | 무엇 |
|---|---|---|
| ① | `rules.md` | 발행 규칙·금지·검수 5줄. **먼저 읽는다** |
| ② | `publish-queue.csv` | 30행 발행 큐(블로그 20 + 릴스·스레드·X 10쌍) · `planned_date`·`status` |
| ③ | `blog-20/01-*.md` ~ `20-*.md` | 네이버 블로그 20편. 각 파일 프론트매터에 제목·키워드·타깃·CTA |
| ④ | `reels-sns-20.md` | 릴스 15초 대본 10종(R01~R10) + 스레드·X 10종(S01~S10) |
| ⑤ | `fear-hooks.md` | 공포·결핍 후킹 F01~F05(릴스·캡션·스레드·X 각 5벌) |
| ⑥ | `facts.md` | 공개 가능한 수치·출처·확인일 표. **여기 없는 수치는 쓰지 않는다** |
| ⑦ | `public-package.md` | 외부 공개 4종 목록·자가점검 5줄·내부 전용 제외 목록 |

## 2. 발행 규칙 요약

- **하루 1편**(블로그) · **2~3주 분산** — 20편 동시 발행은 저품질이다.
- **릴스·스레드·X는 같은 번호를 짝으로**(R01 ↔ S01) 같은 날 1토픽.
- **CTA 링크는 글당 1개**: `https://yujin0049.github.io/atelier-sourcing/`
- **익명 톤**: 실명·재직 기관·학교·연락처·계좌를 쓰지 않는다.
- **숫자**: `facts.md`에 있는 값만, 기준일과 함께. 환율은 `1위안 = 199.62원`(2026-12-18 11:23 하나은행) — 발행일 환율이 다르면 다시 계산하거나 «예시» 표기.
- **사진 2~3장**(검색 화면·상세 사양·포장/검수) · 글 끝에 **다음 편 예고 한 줄**.
- **블로그 톤 = X식 훅**(2026-12-18 유진 님 «x식으로 올려»): 첫 1~2줄은 단정·숫자로 꽂는 훅, 본문은 1~2줄마다 줄바꿈한 짧은 구어체(반말), 어려운 용어·한자어는 빼고 숫자 비교만. 중국어는 복붙 한 줄만.

## 3. 이 폴더에 없는 것 (의도적으로)

| 내부 전용 | 이유 |
|---|---|
| 중국 공장 협상 복붙 문구 **C01~C10**(+보너스 3줄) | 공장과 조건을 조율하는 «일하는 방식» — 외부 공개 금지 |
| **공장 직링크·매입 원가 원본·마진율** | 우리 견적의 근거. 공개하면 협상력이 사라진다 |
| **내부 링크**(의뢰 폼 편집 주소·응답 ID 등) | 계정·권한 |
| **개인 신상** | 실명·연락처·계좌·직장·학교 — 공개물 어디에도 쓰지 않는다 |

## 4. 자동화 경계

로컬 봇이 해도 되는 것과 안 되는 것을 나눈다.

- **해도 된다(읽기·준비)**: 원고 읽기, 큐 갱신(`status`, `planned_date`), 초안 복사, 사진 파일 경로 정리, 발행 전 검사 5줄 실행.
- **사람 승인이 필요하다(H1)**: **실제 게시·예약 발행**, 댓글·DM 응답, 계정 로그인·2차 인증, 광고 집행.
- **하지 않는다**: 자동 댓글·자동 DM, 다계정 운영, 자동 로그인·세션 재사용, 타인 게시물·이미지 복제.

## 5. 검증

```
python3 scripts/vault_index.py --strict      # 링크·상태값 (이 폴더는 vault 밖이라 영향 없음)
python3 scripts/golden_check.py              # 10/10
ls projects/atelier-sourcing/blog-20 | wc -l  # 20
python3 -c "import csv;print(sum(1 for _ in csv.DictReader(open('projects/atelier-sourcing/publish-queue.csv'))))"  # 30
```

## 6. 원본·정본

- 원고 원본: 워크스페이스 `downloads/naver_blog_sourcing_20posts.md` · `downloads/sourcing_sns_hooks_and_china_prompts.md`(§0~②, §④, §⑤) · `downloads/sourcing_share_master_package_20261218.md`
- 반영 결정·근거: `vault/70-research/R-fear-scarcity-offer-ladder-20261218.md`
- 사이트 소스: `projects/yujin0049.github.io/atelier-sourcing/index.html` (별도 레포)
- 이 팩은 `downloads/naver_blog_sourcing_20posts.md`의 **현재 본문(X식 훅 버전)**을 그대로 옮긴다. 문구를 바꾸려면 원본을 먼저 고치고 여기로 다시 옮긴다(2026-12-18 2차 리라이트 반영).

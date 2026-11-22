---
type: raw
status: promoted
topic: render-workflow
source: https://www.instagram.com/reel/DgALq70BvgG/
promote_to: M-gov-modular-furniture
promoted_to: M-gov-modular-furniture
promoted_at: 2026-11-22
created: 2026-11-22
tags: [raw, d5-render, archidogam, kpf, render, shorts-format, windows-only]
---

# 원문 — `@archidogam` KPF × D5 Render 사례 + D5 3.x 워크플로

**수집:** 2026-11-22 00:0x KST(유진 님이 화면으로 확인해 전달) · **파일 작성:** 2026-11-22 00:06 KST
**원문 1(릴스):** `https://www.instagram.com/reel/DgALq70BvgG/` — 건축도감(@archidogam), 게시 2026-11-21 21시경 KST(열람 시점 "3시간 전")
**원문 2(케이스 스터디):** `https://www.d5render.com/case-study/kpfs-innovation-leap-with-d5-render-boosting-efficiency-and-cutting-costs` (D5 Official, 발행 2024-05-02)
**원문 3(D5 릴리스):** `https://www.d5render.com/posts/d5-render-updates`(3.1, 2026-07-14) · `https://forum.d5render.com/t/what-s-new-in-d5-render-3-1/74763`(3.1 릴리스 노트, 2026-07-01) · `https://forum.d5render.com/t/release-notes-of-d5-render/5791`(3.0 = 2026-01-07, 3.1 = 2026-07-08)
**원문 4(요구사양):** `https://docs.d5render.com/user-guide/hardware/system-requirements-for-d5-render` · `https://www.d5render.com/posts/system-requirements-for-d5-render`(2026-11-05 갱신)

## 0. 원문 (정제 전)

릴스 캡션(줄 단위로 끊어 적는다 — 원문은 세로로 쌓인 캡션이다):

> 롯데월드타워 설계사 KPF 렌더 외주비 2만5천 달러 아꼈다
> 앤디 크리스토포로 (Andy Christoforou, KPF)
> 출처: D5 Official · CC BY
> 인터뷰 발췌·한국어 번역 및 편집: 건축도감
>
> #KPF #AI건축 #건축도감 #건축 @archidogam

릴스 지표(2026-11-22 00:05 KST 열람): **좋아요 12 · 댓글 0** · 영상 1편(포스터 이미지) · **릴스 조회수는 비로그인 화면에 표시되지 않아 `[미확인]`**
계정: `@archidogam` = **건축도감** · 팔로워 **2,006** · 팔로우 24 · Threads `archidogam` · 링크 `link.archidogam.com` `[확인·열람]`

KPF 공식 케이스 스터디 원문 인용(D5 Official):

> "With D5's AI Atmosphere Match feature, tasks that used to take a week to produce multiple client drafts can now be completed in an afternoon, cutting iteration time by up to 80%."

> "Reducing reliance on outsourcing for renderings also saved significant time and cost, typically in the tens of thousands of dollars per project."

> "…now over 100 of KPF's 600+ staff members are either users or familiar with the tool."

> "Rather than finding the absolute best tool, focus on finding the one that aligns most with your team." — Andy Christoforou, Senior Applied Technology Specialist at KPF

## 1. 확인한 것 — 사례 수치 `[확인]`

| 항목 | 값 | 태그 |
|---|---|---|
| 회사 | KPF(Kohn Pedersen Fox). 세계 13개 최고층 빌딩 중 6개 설계. **롯데월드타워도 KPF 작품**(릴스가 한국 독자를 겨냥한 이유) | `[확인·공식]` |
| 핵심 수치 | AI Atmosphere Match로 "일주일 걸리던 복수 시안" → "반나절", **시안 반복 시간 최대 80% 단축** | `[확인·공식]` |
| 외주비 | 렌더 외주 의존 감소로 **프로젝트당 "보통 수만 달러"** 절감 | `[확인·공식]` |
| 확산 | 600명+ 중 **100명 이상**이 사용자이거나 숙지 | `[확인·공식]` |
| 도입 효과 | Revit·Rhino 라이브싱크, 프리셋으로 사무소 표준화, D5 Scatter·파노라마 실내 에셋 | `[확인·공식]` |
| 릴스의 "$2만5천" | **D5 공식 문서에는 단일 금액이 없다**("수만 달러" 범위). 2만5천 달러는 **인터뷰 발췌·편집자가 특정한 값** | `[확인·영상 캡션]` / 산정 근거 `[미확인]` |
| 발행 시점 | 케이스 스터디 **2024-05-02** — D5 3.0(2026-01)·3.1(2026-07) **이전** 사례다 | `[확인·공식]` |

## 2. D5 3.x 워크플로 — 어느 버전의 기능인지 `[확인·릴리스]`

브리프에서 한 묶음으로 본 세 기능은 **버전이 다르다.**

| 기능 | 버전 | 내용 |
|---|---|---|
| **AI Image to 3D** | **3.0**(2026-01-07) | 기준 이미지 1장(메인 뷰) + 최대 3장 다중 각도로 3D 재구성. jpg/jpeg/png ≤10MB, 1040×1040 이상 권장. **Beta·클라우드 크레딧 소모**(첫 사용 10회 무료) — 오프라인 아님 |
| **AI PBR Material Snap** | 3.0 도입, **3.1에서 제어 파라미터 추가** | 참조 이미지로 PBR 재질 생성. 3.1에서 **비율(1:1·16:9·3:4)·타일 방향·품질(기본/고화질)** 조절 |
| **Interactive Presentation** ("Presenter") | **3.1**(2026-07-08) | 슬라이드 + **변수 세트 6종(재질·속성·분위기·표시/숨김·변형·카메라)** + 3D 트리거로 **실시간 재질·가구 배치·주야·계절 전환**. VR 지원, **Pixel Streaming은 LAN 전용** |
| Blender 라이브싱크 | 3.1 신규 | `D5 LiveSync Plugin for Blender` — Blender 정본과 연결되는 경로가 생겼다 |
| HeightField Tracing | 3.1 | 변위 재질을 폴리곤 증가 없이 표현(성능 민감한 대형 씬용) |

## 3. 가장 중요한 제약 — 실행 환경과 라이선스 `[확인·공식]`

1. **윈도우 전용.** 렌더 파이프라인이 **Windows DX12/DXR** 기반이라 **네이티브 macOS 빌드가 없다**. D5는 "no estimated date for D5 on Mac"이라고 명시.
2. **전용 GPU 필수**(내장 그래픽 불가). 최소 **GTX 1060 6GB / Intel Arc A3 / AMD RX 6400**, 권장 **RTX 2060 이상**, OS는 **Windows 10 v1809 이상**.
   → **브리프의 "NVIDIA RTX 전용"은 과한 단순화다.** D5 공식 FAQ가 "RTX-only가 아니다"라고 못 박는다(NVIDIA·AMD·Intel 모두, 단 지정 목록의 개별 모델만).
3. **맥으로 가는 길은 별도 제품.** `D5 Lite`가 **SketchUp부터 macOS로 이식 중**, 조건은 **Apple Silicon M3 이상 + macOS Tahoe 이상** — "예정"이고 D5 Render 본체가 아니다.
4. **라이선스:** **Community(무료) = 비상업 전용.** "Any commercial, revenue-generating, or professional work requires a D5 Pro license." → **납품·유료 작업에는 Pro 필요**. Pro 가격은 이번 조회에서 숫자 미확인 `[미확인]`.

## 4. `@archidogam`의 포맷 — 우리 콘텐츠 레퍼런스 `[확인·열람]`

- **운영:** 건축도감 = **1인 운영** 지도 서비스(`archidogam.com`). 수상 기록·공식 자료를 직접 확인해 **1,619곳**을 지도에 올리고, 사무소·건축가 165팀을 연결한다. 등록 무료.
- **계정 포지셔닝:** 프로필 문구 그대로 **"건축가가 직접 말하는 '왜 이렇게 지었나' — 인터뷰는 한국어 자막으로"**. 슬라이드(정보 카드)와 클립(자막 인터뷰)을 섞는다.
- **이번 릴스의 제작법:** ⑴ **공식 케이스 스터디에서 인터뷰 발췌** ⑵ **한국어 번역·편집은 본인** ⑶ 캡션에 **출처(D5 Official)·라이선스(CC BY)·편집자(건축도감)를 3줄로 명시** ⑷ 한국 독자가 아는 건물(롯데월드타워)로 연결.
- **우리에게 의미:** 원문을 새로 만들지 않고 **공식 자료를 한국어로 정확히 옮기는 것만으로 콘텐츠가 된다.** [[M-b2b-reels]]의 "소재를 받아 가공한다"와 같은 구조이고, **출처·라이선스 표기 3줄**은 그대로 계약·납품 문안에 쓸 수 있는 형식이다. 유진 님이 선호하는 "사람이 직접 만든 느낌"과도 충돌하지 않는다(자동 생성 영상이 아니라 편집·번역 노동이 보인다).

## 5. 우리 적용 후보 (판정은 09:00/21:00 회차)

- **[[M-gov-modular-furniture]]** — 관공서·대학 제안서·쇼룸 시안용 **실사 렌더 경로 후보**. 우리 정본은 Blender `.glb`이고 **3.1의 Blender 라이브싱크**가 그 연결점. 단 ⑴ **윈도우 RTX PC 필요**(보유 사양 `[미확인]`) ⑵ **상업 사용은 Pro** ⑶ 겸업 판정(F1) 전 **지출 금지** → 지금은 "후보 기록"만.
- **[[M-b2b-reels]]** — §4의 **공식 자료 → 인터뷰 발췌 → 한국어 자막 → 출처·라이선스 3줄** 포맷을 제작 표준에 1줄 추가할 후보. 이건 **0원**이고 지금 바로 쓸 수 있다.
- **[[M-3d-minitool]]** — Image-to-3D는 **클라우드·크레딧·Beta**라 우리 3D 정본 파이프라인(GLB+steps.json)과 방향이 다르다. 참고만.

## 6. 미확인

1. **릴스 조회수·영상 길이·컷 구성** — 비로그인 화면에 수치가 없다.
2. **원본 D5 영상의 실제 CC BY 표기** — 캡션이 "CC BY"라고 적었을 뿐, 원 영상의 라이선스 문구를 직접 확인하지 않았다. **재사용 전 원본 라이선스 확인 필수.**
3. **"$2만5천"의 산정 근거** — 공식 문서는 "수만 달러" 범위.
4. **D5 Pro 가격** — 페이지에서 숫자 미확인(계정·지역별일 수 있음).
5. **유진 님 보유 PC의 GPU 사양** — 레포 기록에는 윈도우 PC(PC 클로드 실행 환경)와 맥이 함께 나오나 GPU는 어디에도 없다. **D5 실행 가능성 자체가 미확인.**
6. **AI Atmosphere Match의 현재 버전 명칭·요금** — 2024년 사례의 기능명이고, 3.x에서 AI 기능은 크레딧/Pro 티어에 묶여 있다.

## 7. 판정 메모

- **폐기 아님.** 1차 출처(공식 케이스 스터디·릴리스 노트·요구사양)가 있고, 붙일 자리(제안서 렌더 경로 / 릴스 포맷)를 한 줄로 쓸 수 있다.
- **주의 2개:** ⑴ **케이스 스터디(2024)와 3.x 기능을 한 사례로 섞지 않는다** ⑵ **"RTX 전용"·"맥에서 돈다"는 둘 다 틀린 단순화**다 — 각각 "전용 GPU 필요"·"네이티브 맥 없음(D5 Lite 별도)"로 적는다.
- **형태 후보:** 릴스 포맷 3줄은 [[M-b2b-reels]] 보강, 렌더 경로는 [[M-gov-modular-furniture]] 「추가 선택지」 또는 새 절. **F1~F18 결정은 건드리지 않는다.**

## 8. 변경 이력

- 2026-11-22 00:0x 수집(유진 님 확인·전달) → 같은 날 00:06 `05-raw/` 편입, 릴스 캡션·계정 지표·케이스 스터디·릴리스 노트·요구사양 직접 열람. **판정 전.**
- **2026-11-22 09:00 회차 판정 → `promoted`** — [[M-gov-modular-furniture]] 「레퍼런스」 ③(렌더 경로) + [[M-b2b-reels]] 「크리에이티브 공급 리듬」 마지막 줄(공식 자료 → 인터뷰 발췌 → 한국어 자막 → 출처·라이선스 3줄).

## 판정 메모 (2026-11-22 09:00 회차)

- **승격 3조건**: ⑴ 실행 가치 — 제안서 렌더 경로 / 0원 릴스 포맷 두 자리 ⑵ 근거 — 공식 케이스 스터디·릴리스 노트·요구사양 3종 ⑶ 중복 아님 — 볼트에 D5·`archidogam` 0건.
- **브리프 대로 꼭 지킨 구분**: ⑴ **케이스(2024-05)와 3.x 기능을 한 사례처럼 쓰지 않았다**(Blender LiveSync는 3.1 신규로 명시) ⑵ **"RTX 전용"·"맥에서 돈다" 둘 다 틀린 단순화**로 적었다(전용 GPU 필요 / 네이티브 맥 없음) ⑶ **Community = 비상업** → **납품은 Pro**, 가격은 `[미확인]` 유지.
- **승격하지 않은 것**: D5 도입·설치(유진 님 PC GPU 사양 `[미확인]` · **F1 겸임 판정 전 지출 금지**) · Image-to-3D(3.0, Beta·클라우드 크레딧)를 우리 정본 파이프라인으로 오해하게 하는 서술.
- **릴스 포맷은 0원**이므로 바로 쓸 수 있지만, **원본 영상의 실제 CC BY 표기는 여전히 미확인**(재사용 전 확인 필수).

연결: [[00-raw-inbox]] · [[M-gov-modular-furniture]] · [[M-b2b-reels]] · [[M-3d-minitool]]

# 조립 공장 1호기 (TASK-20261120-002)

클로드는 `spec.json`(글·구조)만 쓰고, 이 폴더의 스크립트가 최종 파일을 만든다. 2026-11-20 PC Claude가 만든 최소판이다.

원칙(002 9-0절 그대로): 편수·속도는 지표가 아니다 / 목표는 재수정 없이 받아가는 결과물 / 검사는 산출물에 실제로 반영됐는지를 잰다 / 자동 조립은 검수를 대체하지 않는다 / 리포트 없는 산출물은 납품이 아니다.

## 한 건 돌리기 (명령 2줄)

```
cd C:\Users\User\bridge\data\assembly_factory
python -I -X utf8 run.py build ..\proposal_kit\examples\geo_card_sample\spec.json
python -I -X utf8 run.py gate out\20261120-deck-geo-card-sample
```

1. 첫 줄이 `out/<job_id>/`에 산출물 + `qa_report.json` + `human_checklist.md`를 만든다. `verdict=block`이면 exit 1.
2. `human_checklist.md`를 열어 H1~H5를 직접 확인하고 `[ ]`를 `[x]`로 바꾼다.
3. 둘째 줄이 `delivered`를 정한다. 전부 체크 + block 아님일 때만 true(exit 0).

새 건을 만들려면: 원고(`manuscript.md`)를 쓰고 → 예시 `spec.json`을 복사해 `job_id`와 글을 바꾼다. 글은 원고에 있는 문장을 그대로 옮기고 `source`를 단다.

## 흐름

| 단계 | 파일 | 실패하면 |
|---|---|---|
| validate | `factory/validate.py` | block이면 build에 들어가지 않는다(건너뛰는 플래그 없음) |
| text_qa | `factory/qa/text_qa.py` | 이 결과가 없으면 `build_artifact`가 `BuildRefused` — 파일을 쓰지 않는다 |
| build | `factory/adapters/<이름>/adapter.py` | preflight 실패(폰트·키트 없음)면 거부 |
| qa | 어댑터 `measure` + `factory/qa/report.py` | block이면 파일명에 `_NEEDS_REVIEW`, delivered 불가 |
| 사람 게이트 | `run.py gate` | 미체크면 delivered=false |

## 어댑터

| 이름 | 산출물 | 재료 | 상태 |
|---|---|---|---|
| `deck` | `deck.pdf` + `deck.html` + `preview_sNN.png` | `data/proposal_kit/tokens/` | 레이아웃 `triad_problem_solution_kpi` 1종만 |
| `web` | `index.html` + `master/*.png` + `export/<채널>/*` + `export/report.json` | `data/detail_page_kit/` (복사하지 않고 그대로 읽음) | 컴포넌트 7종, 컷 이미지 내보내기까지 |
| hwpx·docx·pptx·capcut·ae | — | — | 안 만듦. hwpx는 `python-hwpx` 설치 필요 |

어댑터 계약은 `factory/adapters/base.py`(preflight / build / measure / open_check). 지침 값은 `profiles/<id>/profile.json`에서만 온다.

## 판정 어휘 (002 9-1절 + 008 2-4절)

- 규칙 결과는 `pass` / `warn` / `block` / **`not_checked`**.
- `qa_report.json`에 `coverage: {rules_total, rules_measured, rules_not_checked}`가 있다.
- **측정 안 한 규칙이 하나라도 있으면 verdict는 pass가 될 수 없다**(최대 warn). `common.validate_report`가 리포트를 쓰기 전에 검사하고, 어긋나면 리포트 생성 자체가 실패한다.
- `not_checked`는 `{rule_id, reason}`으로 적는다. 측정값 없는 pass도 거부한다.
- 지금은 사람만 볼 수 있는 규칙(글꼴 사용 조건·브라우저 확인·편법 5·6번)이 항상 `not_checked`라서 **verdict pass가 나오지 않는다.** 알고 둔 것이다(리뷰 문서 「유진님이 정할 것」 참조).

## 검증 자체의 무결성 (TASK-20261120-008)

- `tests/SPEC_LOCK.json` — 테스트·fixture·baseline의 해시. 잠근 뒤 바뀌면 `meta.test_integrity`가 block(편법 8번).
- `factory/qa/test_integrity.py` — 편법 9종 중 1·2·3·4·7·8·9를 정적으로 잡는다. 5·6은 못 잡는다(`meta.gaming.5/6`이 늘 not_checked).
- `tests/fixtures/gaming/` + `tests/baseline_gaming.json` — 검사기가 실제로 잡는지 매 build마다 자기 시험. 어긋나면 block.
- `tests/evidence/*.json` — Red→Green 증거(구현 전 실패 exit·구현 후 통과 exit·테스트 해시 불변).

테스트를 정당하게 고쳐야 할 때: 고친다 → `python -I -X utf8 run.py integrity lock "사유"`로 다시 잠근다 → `SPEC_LOCK.json`이 바뀐 것이 커밋에 보이므로 사람이 사유와 함께 확인한다. 다시 잠그는 것 자체는 막지 못한다.

```
python -I -X utf8 run.py test                      # 테스트 27개
python -I -X utf8 run.py integrity selftest        # 편법 fixture 표
python -I -X utf8 run.py integrity scan <경로>     # 임의 폴더의 테스트 파일 훑기
python -I -X utf8 run.py integrity verify-lock
```

## 자주 깨지는 것

- `-I`로 돌리므로 현재 폴더가 모듈 경로에 없다. 반드시 `run.py`를 거친다.
- `deck`은 `C:/Windows/Fonts/malgun.ttf`·`malgunbd.ttf`를 쓴다(프로파일 `assets`). 다른 PC면 경로를 바꾼다.
- 한글이 어절 중간에서 끊긴다(조판 엔진 한계). `deck.orphan`이 warn으로 알려 준다 — 원고 문장을 줄여서 고친다.
- PDF가 장당 약 1.7MB다(글꼴이 박스마다 들어감). 3장 시험에서 5.0MB.
- `out/`은 `.gitignore`에 있다. 남길 것은 직접 복사한다.

## 안 한 것

배치(2단계), 다중 프로파일 상속, hwpx/docx/pptx/capcut/ae 어댑터, 맞춤법 도구 연동(규칙 사전 11개뿐), PDF 뷰어·브라우저로 여는 확인, 변이 테스트.

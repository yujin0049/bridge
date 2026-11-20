# 상세페이지 에셋팩 (TASK-20261119-003) — 최소판

한 번 만든 재료(토큰·컴포넌트·채널표)를 두고, 답변 → spec → 페이지 → 채널별 내보내기를 기계로 돌리기 위한 폴더다. 조립은 조립 공장(`data/assembly_factory/`)의 `web` 어댑터가 하고, 이 폴더는 재료와 내보내기 도구를 가진다.

**지금 되는 것:** 답변 JSON → spec → `index.html` 1장 + 컷 이미지의 채널별 규격화·재측정. 움직임은 GIF·Animated WebP 실측까지.
**안 되는 것:** 글 섹션을 통이미지로 굽기(브라우저 렌더 필요) → 스마트스토어·쿠팡에 올릴 통이미지 세트는 아직 안 나온다. MP4(ffmpeg 필요). 화면 캡처.

## 다음 상품 1건 만드는 순서

1. `intake/questionnaire.md`의 12문에 답해 `intake/<상품>.json`으로 저장한다(모양은 `answers.schema.json`, 예시는 `example_answers_suzuki.json`). 모르면 `null`.
2. 실물 사진을 `examples/<상품>/photos/`에 넣는다.
3. `examples/sample-suzuki/spec.json`을 복사해 `job_id`·`inputs`·글·`image_slots[].file`을 바꾼다. 글은 답변에 있는 문장만, `source`를 단다.
4. 돌린다.
   ```
   cd C:\Users\User\bridge\data\assembly_factory
   python -I -X utf8 run.py build ..\detail_page_kit\examples\<상품>\spec.json
   ```
5. `out/<job_id>/index.html`을 브라우저로 열어 보고, `export/report.json`의 `open_questions`를 채운 뒤 다시 돌린다.
6. `human_checklist.md`를 체크하고 `run.py gate out\<job_id>`.

내보내기만 따로:
```
python -I -X utf8 export\export.py --master <컷 폴더> --out <출력 폴더> --channels own_site,coupang_detail
python -I -X utf8 export\export.py --check --out <출력 폴더>      # 한도 초과·형식 위반이면 exit 1
python -I -X utf8 motion\encode.py --demo --out out\motion_demo   # GIF·WebP 실측 CSV
```

## 들어 있는 것 / 003 4-1절 대비

| 경로 | 있음 | 4-1절 요구 대비 |
|---|---|---|
| `intake/` 질문 12개·스키마·수즈키 예시 답 | 3 | 전부 |
| `tokens/` color·type·space·motion | 4 | 전부(값은 초안) |
| `components/` css + C01·C04·C05·C07·C09·C12·C14 | 7종 | **14종 중 7종**(t1 템플릿에 쓰이는 것만). C02·C03·C06·C08·C10·C11·C13 없음 |
| `backgrounds/backgrounds.css` | 8종 | 전부(CSS 한 줄씩, 눈으로 확인 안 함) |
| `templates/t1-retro-resale.json` | 1 | **3종 중 1종**, HTML이 아니라 컴포넌트 조합표 |
| `pipeline/stages.md` | 1 | 4개 문서를 1장으로 줄임 |
| `export/channels.json`·`export.py` | 2 | 전부. MP4 제외 |
| `motion/encode.py` | 1 | `encode.ps1`(ffmpeg) 대신 Pillow 경로. 프리셋 3종 없음 |
| `fonts/README.md` | 안내만 | 글꼴 파일 없음(내려받지 않음) |
| `unverified.md` | 1 | 3-2절 미확인 목록 |
| `examples/sample-suzuki/spec.json` | 1 | 결과물은 `assembly_factory/out/20261120-web-suzuki-sample/` (gitignore) |

## 규칙

- 컴포넌트는 `{{슬롯}}`으로만 값을 받는다. 제품 정보를 HTML에 쓰지 않는다.
- 색·크기는 `tokens/`에서만 온다. `components.css`에 값을 박지 않는다.
- 채널 규격은 `export/channels.json` 한 곳에만 둔다. `verified:false`인 채널을 쓰면 리포트가 warn을 낸다.
- GIF는 `--allow-gif`를 줘야만 나온다. 실측용 GIF(`motion/encode.py`)는 비교 숫자를 내기 위한 것이다.
- 답변에 없는 가격·후기·인증은 만들지 않는다. `null` → 화면에 `[확인 필요]`.
- 남의 브랜드 로고·사진을 넣지 않는다. 수즈키 예시도 제조사명·모델 번호를 뺐다.

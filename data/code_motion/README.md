# code_motion — spec.json 하나로 9:16 모션 릴스를 뽑는 자리

정본 설계: `vault/70-research/R-code-motion-pipeline-20261123.md` · 상품 정의: `vault/10-modules/M-b2b-reels.md` 「코드 기반 모션 파이프라인」
실행 태스크: `tasks/inbox/TASK-20261123-002.md`

이 폴더는 **렌더러와 입력만** 둔다. 렌더 결과물(mp4)은 커밋하지 않는다(`.gitignore`의 `data/code_motion/out/`).

```
specs/                     입력 spec (한 편 = 파일 1개)
render_pillow.py           Python 백엔드 — Pillow 프레임 합성 → ffmpeg 파이프
evidence/                  검수용 증거 PNG(컷 시트) — 커밋한다
out/                       렌더 결과(mp4·중간 PNG) — 커밋 금지
```

## 명령 4줄

```
python3 data/code_motion/render_pillow.py data/code_motion/specs/demo-6plus1.json --lint
python3 data/code_motion/render_pillow.py data/code_motion/specs/demo-6plus1.json --dry-run
python3 data/code_motion/render_pillow.py data/code_motion/specs/demo-6plus1.json --out data/code_motion/out/x.mp4 --sheet
CODE_MOTION_FONT=/path/to/NotoSansCJKkr-Regular.otf python3 data/code_motion/render_pillow.py <spec>
```

- `--lint` — **V5 상당**. 금지 문구(조회수·1위·효능 보장)가 spec 문자열에 있거나, `badges[].source`(근거)가 없으면 **exit 4**.
- `--dry-run` — 1프레임만 PNG로. 배선·폰트 확인용.
- `--sheet` — 5컷 대표 프레임을 1장 PNG로.

## spec.json 규격 (백엔드 공통 계약)

| 키 | 필수 | 뜻 |
|---|---|---|
| `id` · `size` · `fps` · `duration_s` | ✔ | 파일 이름·해상도·프레임률·길이(초) |
| `palette` | ✔ | `bg_top`·`bg_bottom`·`fg`·`dim`·`accent`·`gold`·`line` (hex) |
| `brand` | — | 좌상단 표시 이름(납품 시 고객사명) |
| `cuts[]` | ✔ | 15초면 5컷. `kind` 5종 중 하나 |
| `cuts[].kind` | ✔ | `type`(타이포) · `badge`(숫자 카운트업) · `compare`(Before/After) · `grid`(6+1 선반) · `cta` |
| `cuts[].sec` | — | 컷 길이(초). 없으면 `duration_s / 컷수` |
| `badges[].value` · `unit` · `label` · `source` | ✔ | **`source` 없으면 렌더 차단** — 뱃지 숫자는 실물 카운트만 |

- **스키마에 없는 것은 그리지 않는다.** 화면에 무엇이 나갈지가 입력만으로 정해져야 검수·재현이 성립한다.
- 15초 구조와의 대응(훅 → 사실 → 제품 → 유도)은 [[M-b2b-reels]] 표에 있다.

## 실측 (2026-11-23 · 이 작업 환경)

| 항목 | 값 |
|---|---|
| 렌더 시간(15초 1080×1920 30fps, Pillow+FFmpeg) | **8.9 / 9.7 / 10.4 / 11.3초** (4회) |
| 결정성 | 같은 spec 3회 → `sha256` 동일 |
| 파일 | 225,906바이트(221KB) · H.264 High · yuv420p · 30fps |
| 의존성 | Python 3.12 · Pillow 13.0.0 · FFmpeg 4.4-static |

- **컨테이너 CPU 값이다.** 맥(M1 Pro)·회사컴·Remotion 경로는 미측정 — 재측정치를 여기에 덧붙인다(추정 금지).
- ffmpeg 경로는 `FFMPEG_BIN`, 폰트는 `CODE_MOTION_FONT` 환경변수로 지정한다.

## 이 폴더가 하지 않는 것

- 업로드·공개·광고(정지 **H1**) · 등록·판매(정지 **H2**) · 유료 API(**H4** 현재 0원).
- 실사 질감·사람 흉내 — 그 칸은 AI 영상·촬영이다.
- 회사컴(업무 PC)에 Node·Chrome·ffmpeg 설치.

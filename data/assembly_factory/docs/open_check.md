# 열림 확인 기록 (2026-11-20, PC Claude) — 실제로 확인한 값만

| 무엇 | 어떻게 | 결과 |
|---|---|---|
| `deck.pdf` 다시 열기 | PyMuPDF 1.28.2로 저장된 파일을 다시 열어 글 추출 | 1쪽, 글 노드 35개 전부 추출됨 |
| `deck.pdf` 그림으로 굽기 | PyMuPDF `get_pixmap(dpi=110)` → `preview_s01.png` | 1467x825 PNG. PC Claude가 그림을 직접 봄: 3단 카드·글 잘림 없음, 어절 중간 줄바꿈 3곳 |
| `deck.pdf` 글꼴 | `get_page_fonts` | Malgun Gothic Regular/Bold, 전부 임베드(32/32) |
| 상세페이지 내보낸 파일 9개 | Pillow 12.3.0으로 다시 열어 폭·높이·형식·바이트 재측정 | 위반 0건 |
| 애니메이션 WebP | Pillow로 저장 후 다시 열어 프레임 수 확인 | 12장 넣고 12장 읽힘 |

## 안 한 것 (실행 안 함)

- PDF 뷰어(Acrobat·Edge)로 `deck.pdf` 열기
- 브라우저로 `deck.html`·`index.html` 열기, 390px·1280px 캡처
- 한/글·워드·캡컷·After Effects 관련 전부 (어댑터가 없다)
- 유진님 Mac 사양·앱 버전 확인

환경: Windows 11, Python 3.12.10, PyMuPDF 1.28.2, Pillow 12.3.0, openpyxl 3.1.5. ffmpeg·img2webp 없음.

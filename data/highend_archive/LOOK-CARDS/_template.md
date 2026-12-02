# 룩 카드 템플릿 (12필드)

- 파일명: `NN-slug.md` · 마감은 `../CMF-SPEC.md` 사전 이름 · 수치마다 태그.
- C는 `base_tone`(K·HEX), M은 `surface`/`cmf_material`, F는 `cmf_finish` — 같은 정보 두 번 쓰지 않는다.
- 1호 리빙 카드는 송대 미학 축을 `base_tone`·`key_light`·`bg`·`negative`에 넣는다.

| 필드 | 적는 법 |
|---|---|
| `base_tone` | 색온도(K)·저채도 HEX 2~3개 + 태그 |
| `key_light` | 광원 개수(1~2)·방향·거리 |
| `surface` | 살릴 질감 3개(사전 공정명) |
| `lens` | 35mm / 50mm / 100mm macro |
| `bg` | 배경 재질 1종·여백 비율 |
| `post` | Clarity/Texture/블랙 눌림 범위 `[설계]` |
| `negative` | 금지어(8k·hyperrealistic 등) + 마감 붕괴어 + 축 금지어 |
| `refs` | 레퍼런스 3(출처·라이선스, 사진 미사용 표기) |
| `cmf_color` | C — HEX 역할(주/보조/금지) |
| `cmf_material` | M — 소재·두께(mm)·성형 방식 |
| `cmf_finish` | F — 사전 공정명 + 파라미터 + 목표 GU/Ra |
| `fail` | 실패 컷 1장 + 이유 |

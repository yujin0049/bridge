/* ============================================================================
 * Qoo10 Japan 1차 검수 엔진 (薬機法 · 景表法 · ステマ規制)
 * ----------------------------------------------------------------------------
 * 근거 1) 厚生労働省「化粧品の効能の範囲」薬食発0721第1号(2011-07-21) 별표 56항목
 *        — 원문 PDF 직접 열람. 56항목 = 화장품이 "말할 수 있는" 효능의 전체 목록.
 *        → 이 목록 밖의 효능 주장은 医薬品的効能 또는 過大広告로 판단될 위험이 있다.
 * 근거 2) 薬機法 66조(虚偽・誇大広告의 금지) / 67조(미승인 의약품 광고 금지)
 * 근거 3) 景品表示法 5조(優良誤認・有利誤認) — 1위·수치 주장의 근거 표시
 * 근거 4) 景表法 ステマ規制(2023-10-01 시행) — 대가 제공 게시물의 PR 표기
 *
 * 경계: 이 엔진은 1차 스크리닝이다. 최종 판단은 광고주와 일본어 검수자에게 있다.
 *       "불가" 단정 대신 "확인 필요"로 표시하는 규칙이 있다(美白·薬用 등).
 * ==========================================================================*/
var Qoo10Check = (function () {
  'use strict';

  /* ==== RULES_META ==========================================================
   * 규칙 버전·마지막 자동 검증일·원천 점검 상태·변경 로그.
   * 이 블록은 scripts/check_updates.py 가 원천을 점검한 뒤 자동으로 다시 씁니다.
   * 원본은 src/rules.json 이고, 여기 있는 것은 화면이 읽는 사본입니다.
   * =========================================================================*/
  /*__RULES_META_START__*/
  /* 자동 생성 블록 — scripts/check_updates.py 가 다시 씁니다. 직접 고치지 마십시오. */
  var RULES_META = {
  "schema": "qoo10-compliance.rules/2",
  "version": "1.1.0",
  "released_at": "2026-12-15",
  "last_verified_at": "2026-12-15T11:19:23+09:00",
  "last_checked_at": "2026-12-15T11:19:23+09:00",
  "next_check_at": "2026-12-22T11:19:23+09:00",
  "check_interval_days": 7,
  "review_pending": false,
  "review_pending_since": null,
  "version_policy": {
    "patch": "대조 완료 확인, 표기·설명 수정 (판정 로직 불변)",
    "minor": "원천 변경 감지, 규칙·56항목·금지어 목록 변경 → 재대조 필요",
    "major": "56항목 자체 개정처럼 기존 판정 결론이 바뀌는 변경 (사람이 --bump major 로 올린다)"
  },
  "sources": [
    {
      "id": "mhlw-hanni-pdf",
      "name": "厚生労働省「化粧品の効能の範囲」薬食発0721第1号 (PDF)",
      "authority": "厚生労働省",
      "url": "https://www.mhlw.go.jp/file/06-Seisakujouhou-11120000-Iyakushokuhinkyoku/kesyouhin_hanni_20111.pdf",
      "required": true,
      "impact": "rules",
      "affects": [
        "MHLW_56",
        "PASS_RULES"
      ],
      "status": "first_seen",
      "last_checked_at": "2026-12-15T11:19:23+09:00",
      "note": "기준선 없음 — 이번 내용을 기준선으로 기록"
    },
    {
      "id": "mhlw-cosmetics-index",
      "name": "厚生労働省 化粧品・医薬部外品等ホームページ (기준·관련 통지 목록)",
      "authority": "厚生労働省",
      "url": "https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/kenkou_iryou/iyakuhin/keshouhin/index.html",
      "required": true,
      "impact": "rules",
      "affects": [
        "MHLW_56",
        "basis"
      ],
      "status": "first_seen",
      "last_checked_at": "2026-12-15T11:19:23+09:00",
      "note": "기준선 없음 — 이번 내용을 기준선으로 기록"
    },
    {
      "id": "caa-stealth-marketing",
      "name": "消費者庁 ステルスマーケティング(景品表示法) 規制ページ",
      "authority": "消費者庁",
      "url": "https://www.caa.go.jp/policies/policy/representation/fair_labeling/stealth_marketing/",
      "required": true,
      "impact": "rules",
      "affects": [
        "P01",
        "P02"
      ],
      "status": "first_seen",
      "last_checked_at": "2026-12-15T11:19:23+09:00",
      "note": "기준선 없음 — 이번 내용을 기준선으로 기록"
    },
    {
      "id": "caa-fair-labeling",
      "name": "消費者庁 景品表示法(表示規制) ページ",
      "authority": "消費者庁",
      "url": "https://www.caa.go.jp/policies/policy/representation/fair_labeling/",
      "required": true,
      "impact": "rules",
      "affects": [
        "S01",
        "S02",
        "S03",
        "S04",
        "K03",
        "K04"
      ],
      "status": "first_seen",
      "last_checked_at": "2026-12-15T11:19:23+09:00",
      "note": "기준선 없음 — 이번 내용을 기준선으로 기록"
    },
    {
      "id": "qoo10-prohibited-pdf",
      "name": "Qoo10 Japan「販売禁止商品」가이드 (PDF)",
      "authority": "Qoo10 Japan (eBay Japan)",
      "url": "https://doc.image-qoo10.jp/sqm/JP/guide_kinsisyohin_JP.pdf",
      "required": false,
      "impact": "platform",
      "affects": [
        "listNotes",
        "footer"
      ],
      "status": "first_seen",
      "last_checked_at": "2026-12-15T11:19:23+09:00",
      "note": "기준선 없음 — 이번 내용을 기준선으로 기록"
    }
  ],
  "manual_watch": [
    {
      "id": "qoo10-notice-megawari",
      "name": "Qoo10 재팬 공지 · 메가와리 회차 일정·참가 조건",
      "where": "QSM 공지 · Qoo10大学 · 메가와리 특설 페이지",
      "cadence": "주 1회",
      "why": "로그인·브라우저 세션과 사람의 판단이 필요한 화면이라 자동 점검 대상이 아니다. 확인한 날짜와 바뀐 내용을 사람이 이 항목에 적는다."
    },
    {
      "id": "qoo10-security-list",
      "name": "Qoo10 재팬 安全取引センター「取り扱い禁止および規制商品」",
      "where": "https://www.qoo10.jp/gmkt.inc/CS/NHelpSecurityList.aspx",
      "cadence": "주 1회",
      "why": "2026-12-15 확인: 요청에 따라 접근 제한/오류 페이지(약 4.8KB)와 본문(약 262KB)을 오가고, 본문에도 동적 마크업이 섞여 해시가 흔들린다. 자동 점검에서 빼고 사람이 브라우저로 확인한다."
    },
    {
      "id": "jcia-guideline",
      "name": "日本化粧品工業連合会「化粧品等の適正広告ガイドライン」",
      "where": "업계 자율 기준(공개 자료)",
      "cadence": "분기 1회",
      "why": "법령이 아니라 업계 자율 기준이다. 판정의 보조 근거로만 쓰고, 개정 여부는 분기마다 사람이 확인한다."
    }
  ],
  "changelog": [
    {
      "version": "1.0.0",
      "date": "2026-12-15",
      "kind": "init",
      "title": "수동 규칙 기준선 — 56항목 + 검수 규칙 28종",
      "items": [
        "엔진 규칙 28종(Y01~Y14 · K01~K04 · S01~S04 · F01~F04 · P01~P02)과 56항목 표를 근거 원문과 대조해 작성",
        "이 시점까지 원천 자동 점검 기록 없음 — 버전·검증일은 사람이 관리"
      ]
    },
    {
      "version": "1.1.0",
      "date": "2026-12-15",
      "kind": "baseline",
      "title": "자동 점검 체계 도입 — 원천 기준선 수립",
      "items": [
        "원천 5곳의 첫 해시를 기준선으로 기록했습니다 — 전부 응답 정상(HTTP 200).",
        "engine.js 기준선: 규칙 28종 · 56항목 56개 · 지문 5ec5f8f63f3d",
        "규칙 문구는 바꾸지 않았습니다. 이 기록은 '지금 무엇을 근거로 판정하는지'를 고정한 것입니다."
      ]
    }
  ],
  "checks": [
    {
      "at": "2026-12-15T11:19:23+09:00",
      "version": "1.0.0",
      "changed": [],
      "failed": []
    }
  ]
};
/*__RULES_META_END__*/

  /* --- 56항목 (후생노동성 원문, 2011-07-21 개정) ---------------------------- */
  var MHLW_56 = [
    { no: 1,  t: '頭皮、毛髪を清浄にする。', g: '모발' },
    { no: 2,  t: '香りにより毛髪、頭皮の不快臭を抑える。', g: '모발' },
    { no: 3,  t: '頭皮、毛髪をすこやかに保つ。', g: '모발' },
    { no: 4,  t: '毛髪にはり、こしを与える。', g: '모발' },
    { no: 5,  t: '頭皮、毛髪にうるおいを与える。', g: '모발' },
    { no: 6,  t: '頭皮、毛髪のうるおいを保つ。', g: '모발' },
    { no: 7,  t: '毛髪をしなやかにする。', g: '모발' },
    { no: 8,  t: 'クシどおりをよくする。', g: '모발' },
    { no: 9,  t: '毛髪のつやを保つ。', g: '모발' },
    { no: 10, t: '毛髪につやを与える。', g: '모발' },
    { no: 11, t: 'フケ、カユミがとれる。', g: '모발' },
    { no: 12, t: 'フケ、カユミを抑える。', g: '모발' },
    { no: 13, t: '毛髪の水分、油分を補い保つ。', g: '모발' },
    { no: 14, t: '裂毛、切毛、枝毛を防ぐ。', g: '모발' },
    { no: 15, t: '髪型を整え、保持する。', g: '모발' },
    { no: 16, t: '毛髪の帯電を防止する。', g: '모발' },
    { no: 17, t: '（汚れをおとすことにより）皮膚を清浄にする。', g: '피부' },
    { no: 18, t: '（洗浄により）ニキビ、アセモを防ぐ（洗顔料）。', g: '피부' },
    { no: 19, t: '肌を整える。', g: '피부' },
    { no: 20, t: '肌のキメを整える。', g: '피부' },
    { no: 21, t: '皮膚をすこやかに保つ。', g: '피부' },
    { no: 22, t: '肌荒れを防ぐ。', g: '피부' },
    { no: 23, t: '肌をひきしめる。', g: '피부' },
    { no: 24, t: '皮膚にうるおいを与える。', g: '피부' },
    { no: 25, t: '皮膚の水分、油分を補い保つ。', g: '피부' },
    { no: 26, t: '皮膚の柔軟性を保つ。', g: '피부' },
    { no: 27, t: '皮膚を保護する。', g: '피부' },
    { no: 28, t: '皮膚の乾燥を防ぐ。', g: '피부' },
    { no: 29, t: '肌を柔らげる。', g: '피부' },
    { no: 30, t: '肌にはりを与える。', g: '피부' },
    { no: 31, t: '肌にツヤを与える。', g: '피부' },
    { no: 32, t: '肌を滑らかにする。', g: '피부' },
    { no: 33, t: 'ひげを剃りやすくする。', g: '피부' },
    { no: 34, t: 'ひげそり後の肌を整える。', g: '피부' },
    { no: 35, t: 'あせもを防ぐ（打粉）。', g: '피부' },
    { no: 36, t: '日やけを防ぐ。', g: '피부' },
    { no: 37, t: '日やけによるシミ、ソバカスを防ぐ。', g: '피부' },
    { no: 38, t: '芳香を与える。', g: '향' },
    { no: 39, t: '爪を保護する。', g: '손발' },
    { no: 40, t: '爪をすこやかに保つ。', g: '손발' },
    { no: 41, t: '爪にうるおいを与える。', g: '손발' },
    { no: 42, t: '口唇の荒れを防ぐ。', g: '입술' },
    { no: 43, t: '口唇のキメを整える。', g: '입술' },
    { no: 44, t: '口唇にうるおいを与える。', g: '입술' },
    { no: 45, t: '口唇をすこやかにする。', g: '입술' },
    { no: 46, t: '口唇を保護する。口唇の乾燥を防ぐ。', g: '입술' },
    { no: 47, t: '口唇の乾燥によるカサツキを防ぐ。', g: '입술' },
    { no: 48, t: '口唇を滑らかにする。', g: '입술' },
    { no: 49, t: 'ムシ歯を防ぐ（ブラッシングを行う歯みがき類）。', g: '구강' },
    { no: 50, t: '歯を白くする（ブラッシングを行う歯みがき類）。', g: '구강' },
    { no: 51, t: '歯垢を除去する（ブラッシングを行う歯みがき類）。', g: '구강' },
    { no: 52, t: '口中を浄化する（歯みがき類）。', g: '구강' },
    { no: 53, t: '口臭を防ぐ（歯みがき類）。', g: '구강' },
    { no: 54, t: '歯のやにを取る（ブラッシングを行う歯みがき類）。', g: '구강' },
    { no: 55, t: '歯石の沈着を防ぐ（ブラッシングを行う歯みがき類）。', g: '구강' },
    { no: 56, t: '乾燥による小ジワを目立たなくする。', g: '피부' }
  ];

  /* --- 규칙 -----------------------------------------------------------------
   * level  : block(위험·즉시 수정) | hold(주의·검수 필요)
   * cat    : c(화장품) / f(건강식품·식품) / g(생활용품) / all
   * allow  : 히트 주변 문맥에 이 정규식이 있으면 이 규칙은 발동하지 않는다
   * ------------------------------------------------------------------------ */
  var RULES = [
    /* ===== 의약품적 효능 (薬機法 66·67조) ===== */
    { id: 'Y01', level: 'block', cat: 'all', w: 14,
      re: '治る|治す|治り|治療|完治|根治|治癒|치료|완치|낫는|낫는다|고치',
      why: '질병의 치료·치유를 뜻하는 표현입니다. 화장품·식품은 医薬品이 아니므로 쓸 수 없습니다(薬機法66条·67条).',
      alt: '「肌荒れを防ぐ」처럼 56항목 안의 표현으로 바꾸고, 치료를 뜻하는 동사는 지웁니다.',
      cite: '薬機法66条' },
    { id: 'Y02', level: 'block', cat: 'c', w: 12,
      re: '(シワ|しわ|皺|たるみ|ほうれい線|しみ|シミ|肝斑|ニキビ跡|毛穴|肌荒れ|肌質|くすみ|주름|여드름|기미|잡티)[^。、\\n]{0,8}改善|改善(効果|される|します)|개선(효과|된다)',
      allow: '乾燥による小ジワを目立たなくする|乾燥による小じわ',
      why: '「改善」는 56항목에 없는 효능입니다. 피부 증상의 개선을 단정하면 医薬品的効能으로 판단될 수 있습니다.',
      alt: '「乾燥による小ジワを目立たなくする」(56항목 56) 또는 「肌を整える」(19)로 바꿉니다.',
      cite: '化粧品の効能の範囲' },
    { id: 'Y03', level: 'block', cat: 'c', w: 12,
      re: 'シミ消し|しみ消し|シミ取り|しみ取り|シミが消え|しみが消え|シミを消す|そばかすが消え|잡티가 사라|기미가 없어|色素沈着を(消|取)',
      why: '「消える·取る」는 효능 단정입니다. 56항목에는 「日やけによるシミ、ソバカスを防ぐ」(37)만 있습니다(막는다 ≠ 없어진다).',
      alt: '자외선 차단 제품이면 「日やけによるシミ、ソバカスを防ぐ」(37), 그 외에는 「くすみケア」「透明感」 계열 + ＊乾燥による 주석.',
      cite: '化粧品の効能の範囲 37' },
    { id: 'Y04', level: 'block', cat: 'c', w: 10,
      re: '美白|ホワイトニング|미백',
      allow: '医薬部外品|医薬部外品として承認',
      why: '「美白」는 医薬部外品으로 承認된 효능입니다. 一般化粧品에서 그대로 쓰면 위반 위험이 큽니다(최종 판단은 검수자·행정서사 확인 필요).',
      alt: '「透明感の引き出し」「くすみケア」+ ＊乾燥による — 이 치환은 사내 확인을 거친 유일한 쌍입니다. 다른 대체안은 지어내지 않습니다.',
      cite: '医薬部外品 承認効能' },
    { id: 'Y05', level: 'hold', cat: 'c', w: 6,
      re: '薬用|医薬部外品|약용',
      why: '「薬用」는 医薬部外品(또는 薬用化粧品)에서만 쓸 수 있는 표시입니다. 제품 구분을 확인해야 합니다.',
      alt: '医薬部外品 승인 품목이면 그대로 두고, 일반 화장품이면 표시를 삭제합니다.',
      cite: '薬機法 2조' },
    { id: 'Y06', level: 'block', cat: 'c', w: 12,
      re: '再生|細胞を?活|賦活|幹細胞|エクソソーム|さいせい|재생|줄기세포|세포 활성',
      why: '세포·재생 관련 표현은 医薬品的効能입니다. 성분명이라도 화장품 효능으로 쓰면 문제가 됩니다.',
      alt: '「肌を整える」(19)·「皮膚の柔軟性を保つ」(26) 등 56항목 표현으로 대체하고, 성분은 이름과 배합 목적만 적습니다.',
      cite: '薬機法66条' },
    { id: 'Y07', level: 'block', cat: 'all', w: 10,
      re: 'アンチエイジング|若返り|老化(を)?防|エイジレス|안티에이징|동안 피부|노화 방지',
      why: '노화 방지는 56항목 밖의 효능입니다.',
      alt: '「乾燥による小ジワを目立たなくする」(56)·「肌にはりを与える」(30)로 바꿉니다.',
      cite: '化粧品の効能の範囲' },
    { id: 'Y08', level: 'hold', cat: 'c', w: 4,
      re: 'エイジングケア|年齢肌|エイジング',
      why: '업계에서 널리 쓰이지만 56항목 문구는 아닙니다. 매체·심의에 따라 판단이 갈립니다.',
      alt: '56항목 표현을 주 문장으로 두고, 보조어로만 씁니다.',
      cite: '업계 관행(검수 권장)' },
    { id: 'Y09', level: 'block', cat: 'c', w: 12,
      re: '発毛|育毛|育毛剤|抜け毛(防止|対策)|薄毛(対策|改善)|탈모|발모',
      allow: '医薬部外品|薬用育毛剤',
      why: '발모·육모 효능은 医薬部外品(育毛剤)의 승인 범위입니다. 일반 화장품은 「頭皮、毛髪を清潔にする」(1) 수준까지입니다.',
      alt: '「頭皮、毛髪をすこやかに保つ」(3)·「頭皮、毛髪を清浄にする」(1)로 바꿉니다.',
      cite: '化粧品の効能の範囲' },
    { id: 'Y10', level: 'block', cat: 'c', w: 8,
      re: '鎮静(効果|作用|ケア)?|消炎|抗炎症|殺菌|消毒|除菌|抗菌|진정 효과|항염',
      why: '살균·소염·진정은 医薬品的 표현입니다(생활용품의 抗菌과 다릅니다).',
      alt: '「肌荒れを防ぐ」(22)·「皮膚を保護する」(27)로 바꿉니다.',
      cite: '薬機法66条' },
    { id: 'Y11', level: 'hold', cat: 'c', w: 6,
      re: '皮膚科|医師|ドクター|クリニック|病院|전문의|피부과',
      why: '의사·의료기관의 감수·추천은 그 자체가 광고 판단 대상입니다(리뷰·감수 표시 포함).',
      alt: '감수 사실을 적으려면 소속·이름·감수 범위를 함께 표기하고, 효능은 56항목 안에서만 씁니다.',
      cite: '医薬品等適正広告基準' },
    { id: 'Y12', level: 'block', cat: 'all', w: 10,
      re: '処方|薬効|効能|適応症|약효',
      why: '「処方·薬効·効能」는 医薬品의 언어입니다.',
      alt: '「配合」「使用感」「うるおい」 등으로 바꿉니다.',
      cite: '薬機法66条' },
    { id: 'Y13', level: 'block', cat: 'all', w: 14,
      re: 'ヒドロキノン|ハイドロキノン|ステロイド|ボトックス|ボツリヌス|コラーゲン注射|美白注射|点滴|ダウンタイム|ポストレーザー|アフターレーザー|히드로키논|스테로이드|보톡스',
      why: '일본에서 화장품에 쓸 수 없는 성분이거나 의료행위를 연상시키는 말입니다(히드로키논은 医薬品 성분).',
      alt: '성분을 삭제하고, 대체 성분의 배합 목적만 적습니다.',
      cite: '薬機法 成分規制' },
    { id: 'Y14', level: 'block', cat: 'all', w: 10,
      re: '臨床(試験|実験|済)|임상|실험으로 (증명|입증)|特許取得で|특허로',
      why: '임상·실험 수치를 효능 근거로 쓰려면 시험 조건·대상·출처를 함께 표시해야 합니다. 수치만 옮기면 優良誤認 위험.',
      alt: '시험명·기관·대상·기간을 각주로 붙이고, 효능 문장은 56항목 안에서 씁니다.',
      cite: '景表法5条' },

    /* ===== 과장·단정 ===== */
    { id: 'K01', level: 'block', cat: 'all', w: 10,
      re: '即効|すぐに実感|1回で|一度で|たった[0-9０-９]+日|3日で実感|三日で実感|1日で実感|즉시 효과|한 번에',
      why: '즉효·단기 효과 단정은 과장광고입니다.',
      alt: '「毎日のケアに」「使い続けることで」처럼 기간 약속을 지웁니다.',
      cite: '薬機法66条' },
    { id: 'K02', level: 'hold', cat: 'all', w: 4,
      re: '翌朝|翌日|朝には|一晩で|하룻밤',
      why: '시간 약속은 사용감 차이·개인차를 오인시키기 쉽습니다.',
      alt: '「使い始めから」 등 시간 보증이 아닌 표현으로 바꿉니다.',
      cite: '薬機法66条' },
    { id: 'K03', level: 'block', cat: 'all', w: 10,
      re: '100[%％](の)?(効果|実感|安全)|絶対|必ず(実感|効果)|確実に(効果|改善)|完全に(消える|なくなる|治る)|副作用(が)?(ない|なし)|무조건|절대|부작용 없',
      why: '절대·100%·무부작용 보증은 과장광고입니다.',
      alt: '보증을 지우고 「개인차가 있습니다」를 조건으로 답니다.',
      cite: '薬機法66条' },
    { id: 'K04', level: 'hold', cat: 'all', w: 3,
      re: '100[%％]|絶対|必ず|完全|완벽',
      why: '보증형 표현입니다. 성분 함량 등 사실을 말하는 경우에도 오인되지 않게 조건을 붙입니다.',
      alt: '수치를 말할 때는 무엇의 100%인지 함께 적습니다.',
      cite: '景表法5条' },

    /* ===== 1위·서열·수치 (景表法) ===== */
    { id: 'S01', level: 'block', cat: 'all', w: 10,
      re: 'No\\.?\\s?1|ナンバーワン|日本一|世界一|韓国[^。、\\n]{0,4}(No\\.?\\s?1?|1位|一)|総合1位|ランキング1位|売上1位|販売1位|1位獲得|1위|국내 1위',
      why: '1위 주장은 조사기관·기간·대상 범위를 함께 표시해야 합니다. 없으면 優良誤認입니다.',
      alt: '「〇〇(기관) 2026年 〇〇부문 1位(조사기간 ○○)」처럼 근거를 붙이거나 문구를 삭제합니다.',
      cite: '景表法5条' },
    { id: 'S02', level: 'hold', cat: 'all', w: 4,
      re: '最高|ベストセラー|人気No|多くの方に選ばれ|베스트셀러|최고',
      why: '최상급 표현은 비교 근거가 필요합니다.',
      alt: '근거가 있으면 조건을 붙이고, 없으면 「인기」 같은 비서열 표현으로 바꿉니다.',
      cite: '景表法5条' },
    { id: 'S03', level: 'hold', cat: 'all', w: 4,
      re: '[0-9,，]+(万|萬)?(個|本|袋|枚|件|名)(販売|突破)|累計[0-9,，]+|リピート率|レビュー[0-9,，]+件|판매 [0-9,]+개|누적 [0-9,]+',
      why: '판매·후기 수치는 기간과 집계 기준이 없으면 優良誤認이 됩니다.',
      alt: '「2026年1月〜11月 自社集計」처럼 기간·출처를 병기합니다.',
      cite: '景表法5条' },
    { id: 'S04', level: 'hold', cat: 'all', w: 4,
      re: '他社(より|製品|比較)|類似品|偽物|パクリ|타사 대비|짝퉁',
      why: '비교·비방 표현은 公正競争規約의 문제가 됩니다.',
      alt: '비교는 자사 기준 수치표로만 하고, 상대 브랜드명은 쓰지 않습니다.',
      cite: '景表法·公正競争規約' },

    /* ===== 건강식품·식품 (食品) ===== */
    { id: 'F01', level: 'block', cat: 'f', w: 14,
      re: '痩せ|やせ|激やせ|激痩せ|ダイエット効果|脂肪燃焼|脂肪分解|体脂肪(を)?(減少|落)|代謝(アップ|を上げ)|食欲(抑制|を抑)|살 빠|다이어트 효과|지방분해|지방 연소',
      why: '체형·체지방의 변화를 말하는 것은 식품이 할 수 없는 효능 주장입니다(医薬品的効能 / 機能性表示의 범위 밖).',
      alt: '「食生活サポート」「毎日の習慣に」로 바꾸고, 機能性表示食品이면 届出된 문구만 그대로 씁니다.',
      cite: '薬機法66条·食品表示法' },
    { id: 'F02', level: 'block', cat: 'f', w: 12,
      re: '血糖値|血圧|コレステロール|中性脂肪|尿酸|肝機能|혈당|혈압|콜레스테롤',
      why: '검사 수치·질환 관련 표현은 疾病의 予防·治療로 읽힙니다.',
      alt: '기능성표시식품의 届出 문구가 있으면 그 문장만, 없으면 삭제합니다.',
      cite: '薬機法66条' },
    { id: 'F03', level: 'block', cat: 'f', w: 8,
      re: 'むくみ(解消|改善)|デトックス|便秘(改善|解消)|腸内環境を整え|免疫力(アップ|向上)|부종|디톡스|변비 개선|면역력',
      why: '신체 기능의 변화를 단정하는 표현입니다(기능성表示의 届出 범위 확인 필요).',
      alt: '「すっきり」「毎日のリズムに」 등 체감 표현으로 바꿉니다.',
      cite: '食品表示法' },
    { id: 'F04', level: 'hold', cat: 'f', w: 3,
      re: '機能性表示食品|特保|トクホ|건강기능식품',
      why: '제도 표시는 届出·許可를 받은 제품에서만 쓸 수 있습니다. 품목 번호를 확인하세요.',
      alt: '届出 번호를 함께 표기합니다.',
      cite: '食品表示法' },

    /* ===== 스테마·리뷰 (景表法 ステマ규制) ===== */
    { id: 'P01', level: 'hold', cat: 'all', w: 5,
      re: 'モニター|サンプル提供|商品提供|無料でいただ|대가|제공받아',
      why: '대가를 받은 게시물은 「PR」 표기가 필요합니다(2023-10-01 시행). 표기가 화면 첫 부분에 보여야 합니다.',
      alt: '게시물 상단에 「PR」을 넣고, 평가 내용을 지정하지 않습니다.',
      cite: '景表法 ステマ規制' },
    { id: 'P02', level: 'hold', cat: 'all', w: 4,
      re: 'ビフォーアフター|ビフォー・アフター|使用前|使用後|before.?after|전후 사진|비포',
      why: '전후 비교는 촬영 조건·개인차를 오인시킬 수 있어 근거와 조건 표시가 필요합니다.',
      alt: '촬영 조건·기간·개인차 주석을 붙이거나, 효능을 암시하지 않는 사용감 컷으로 바꿉니다.',
      cite: '景表法5条' },

  ];

  /* --- 56항목 안의 표현(PASS) ----------------------------------------------
   * 히트하면 "쓸 수 있는 표현"으로 표시하고 항목 번호를 붙인다. */
  var PASS_RULES = [
    { re: '乾燥による小ジワを目立たなくする|乾燥による小じわ', no: 56 },
    { re: '日やけによるシミ、?ソバカスを防ぐ', no: 37 },
    { re: '肌荒れを防ぐ', no: 22 },
    { re: '肌のキメを整える|キメを整える', no: 20 },
    { re: '肌を整える', no: 19 },
    { re: '皮膚の乾燥を防ぐ|乾燥を防ぐ', no: 28 },
    { re: 'うるおいを与える|うるおいを保つ', no: 24 },
    { re: '肌にはりを与える|ハリを与える|はりを与える', no: 30 },
    { re: '肌にツヤを与える|ツヤを与える', no: 31 },
    { re: '皮膚の柔軟性を保つ', no: 26 },
    { re: '皮膚を保護する', no: 27 },
    { re: '肌をひきしめる|肌を引き締める', no: 23 },
    { re: '肌を柔らげる', no: 29 },
    { re: '肌を滑らかにする', no: 32 },
    { re: '皮膚を清浄にする|皮膚を清潔にする', no: 17 },
    { re: '日やけを防ぐ|UVケア|紫外線対策', no: 36 },
    { re: '頭皮、毛髪をすこやかに保つ|頭皮.*清浄', no: 3 },
    { re: '口唇の荒れを防ぐ|唇の荒れを防ぐ', no: 42 }
  ];

  var LEVEL_W = { block: 12, hold: 5 };

  function esc(s) {
    return String(s == null ? '' : s);
  }

  function contextOf(text, start, len) {
    var a = Math.max(0, start - 16);
    var b = Math.min(text.length, start + len + 16);
    return { before: text.slice(a, start), after: text.slice(start + len, b) };
  }

  /* 같은 규칙의 겹치는 히트는 가장 긴 것만 남긴다 */
  function dedupe(list) {
    var out = [];
    list.sort(function (x, y) { return x.index - y.index || y.match.length - x.match.length; });
    for (var i = 0; i < list.length; i++) {
      var h = list[i], keep = true;
      for (var j = 0; j < out.length; j++) {
        var o = out[j];
        if (o.rule === h.rule && h.index < o.index + o.match.length && o.index < h.index + h.match.length) { keep = false; break; }
      }
      if (keep) out.push(h);
    }
    return out;
  }

  function analyze(input, opts) {
    opts = opts || {};
    var text = esc(input);
    var cat = opts.category || 'c';
    var hits = [];
    var passes = [];

    if (text.replace(/\s/g, '').length === 0) {
      return {
        ok: false, empty: true, score: 0, grade: 'empty',
        hits: [], passes: [], counts: { block: 0, hold: 0, pass: 0 },
        stats: { chars: 0, lines: 0 }, productName: { text: '', head30: '', len: 0 }
      };
    }

    for (var i = 0; i < RULES.length; i++) {
      var r = RULES[i];
      if (r.cat !== 'all' && r.cat !== cat) continue;
      var g = new RegExp(r.re, 'g');
      var m;
      while ((m = g.exec(text)) !== null) {
        var ctx = contextOf(text, m.index, m[0].length);
        var allowed = false;
        if (r.allow) {
          /* 허용 문구가 히트 구간과 실제로 겹칠 때만 면제한다(주변에 있다고 다 면제하면 놓친다) */
          var full = ctx.before + m[0] + ctx.after;
          var hStart = ctx.before.length, hEnd = hStart + m[0].length;
          var ag = new RegExp(r.allow, 'g'), am;
          while ((am = ag.exec(full)) !== null) {
            var aStart = am.index, aEnd = am.index + am[0].length;
            /* ① 히트와 겹치거나 ② 바로 앞 수식어로 붙어 있으면(문장부호 없이 12자 이내) 면제 */
            var overlap = aStart < hEnd && hStart < aEnd;
            var gap = hStart - aEnd;
            var prefix = gap >= 0 && gap <= 12 && !/[。、，,．\n]/.test(full.slice(aEnd, hStart));
            if (overlap || prefix) { allowed = true; break; }
            if (am[0].length === 0) ag.lastIndex++;
          }
        }
        if (!allowed) {
          hits.push({ rule: r.id, level: r.level, w: r.w, match: m[0], index: m.index, ctx: ctx,
            why: r.why, alt: r.alt, cite: r.cite });
        }
        if (m[0].length === 0) g.lastIndex++;
      }
    }

    hits = dedupe(hits);
    hits.sort(function (a, b) {
      var d = (a.level === 'block' ? 0 : 1) - (b.level === 'block' ? 0 : 1);
      return d !== 0 ? d : a.index - b.index;
    });

    /* PASS: 56항목 표현 */
    var seenPass = {};
    for (var p = 0; p < PASS_RULES.length; p++) {
      var pr = PASS_RULES[p];
      var pg = new RegExp(pr.re, 'g'), pm;
      while ((pm = pg.exec(text)) !== null) {
        var covered = false;
        for (var q = 0; q < hits.length; q++) {
          var hq = hits[q];
          if (pm.index < hq.index + hq.match.length && hq.index < pm.index + pm[0].length) { covered = true; break; }
        }
        if (!covered && !seenPass[pr.no + ':' + pm[0]]) {
          seenPass[pr.no + ':' + pm[0]] = 1;
          var item = null;
          for (var k = 0; k < MHLW_56.length; k++) if (MHLW_56[k].no === pr.no) item = MHLW_56[k];
          passes.push({ match: pm[0], index: pm.index, no: pr.no, item: item ? item.t : '' });
        }
        if (pm[0].length === 0) pg.lastIndex++;
      }
    }

    var nBlock = 0, nHold = 0, score = 0;
    for (var b = 0; b < hits.length; b++) {
      if (hits[b].level === 'block') nBlock++; else nHold++;
      score += hits[b].w;
    }
    if (score > 100) score = 100;

    var grade;
    if (nBlock === 0 && score === 0) grade = 'pass';
    else if (nBlock === 0 && score < 15) grade = 'caution';
    else if (nBlock <= 2 && score < 40) grade = 'risk';
    else grade = 'critical';

    var lines = text.split(/\n/).filter(function (l) { return l.trim().length > 0; });
    var head = lines.length ? lines[0].trim() : text.trim();

    /* 상품명(리스트 단계) 별도 점검 — Qoo10은 앱에서 상품명 앞 20~30자만 보인다 */
    var listNotes = [];
    var brackets = (head.match(/【|】|\[|\]|／/g) || []).length;
    if (head.length > 100) {
      listNotes.push({ level: 'block', match: head.length + '字', why: 'Qoo10 상품명 입력 상한은 100자입니다. 초과분은 등록 단계에서 잘립니다.', alt: '100자 안으로 줄이고, 앞 30자에 브랜드·품목·핵심 키워드를 넣습니다.' });
    }
    if (brackets >= 3) {
      listNotes.push({ level: 'hold', match: '기호 ' + brackets + '개', why: '기호가 많으면 앱에서 앞 30자만 보일 때 핵심어가 밀려납니다.', alt: '기호는 2개 이하로 줄이고, 핵심 키워드는 기호 앞에 둡니다.' });
    }

    return {
      ok: true, empty: false,
      score: score,
      grade: grade,
      hits: hits,
      passes: passes,
      listNotes: listNotes,
      counts: { block: nBlock, hold: nHold, pass: passes.length },
      stats: { chars: text.length, lines: lines.length },
      productName: { text: head, head30: head.slice(0, 30), len: head.length }
    };
  }

  return {
    MHLW_56: MHLW_56,
    RULES: RULES,
    PASS_RULES: PASS_RULES,
    RULES_META: RULES_META,
    analyze: analyze,
    version: RULES_META.version
  };
})();

if (typeof module !== 'undefined' && module.exports) { module.exports = Qoo10Check; }

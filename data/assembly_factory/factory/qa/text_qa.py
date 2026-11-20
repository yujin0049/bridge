"""텍스트 품질 (002 9-2절). build 전에 돌고, 이 결과 없이는 build가 파일을 쓰지 않는다.
자동으로 고치지 않는다: 찾은 것·위치·제안·규칙 이름만 남기고 고치는 것은 원고 쪽에서 한다."""
from ..spec import texts

# 명백한 오류만(규칙 사전). 문맥이 필요한 것(결재/결제, 로서/로써)은 넣지 않았다.
TYPO_RULES = [
    ("됬", "됐", "됬→됐"), ("되요", "돼요", "되요→돼요"), ("몇일", "며칠", "몇일→며칠"),
    ("할께", "할게", "-ㄹ께→-ㄹ게"), ("금새", "금세", "금새→금세"), ("오랫만", "오랜만", "오랫만→오랜만"),
    ("어떻해", "어떡해", "어떻해→어떡해"), ("않됩", "안 됩", "않→안"), ("않되", "안 되", "않→안"),
    ("뵈요", "봬요", "뵈요→봬요"), ("일일히", "일일이", "일일히→일일이"),
]


def run(spec, profile):
    ts = texts(spec)
    typos = []
    for where, t in ts:
        for bad, good, name in TYPO_RULES:
            if bad in t:
                typos.append({"where": where, "found": bad, "suggest": good, "rule": name, "text": t})
    return {
        "checked_nodes": len(ts),
        "rules": len(TYPO_RULES),
        "typos": typos,
        "line_overflow": [],      # 줄 단위 검사는 조판 뒤 어댑터 measure가 채운다
        "sync": [],               # 영상 전용 — 문서·웹에는 해당 없음
        "changed_from_llm": [],   # 자동 수정 안 함(항상 빈 목록). 고친 것은 원고에서 고친다
    }


def as_result(tq):
    return (not tq["typos"], {"text_nodes": tq["checked_nodes"], "rules": tq["rules"], "typos": len(tq["typos"])},
            tq["typos"])

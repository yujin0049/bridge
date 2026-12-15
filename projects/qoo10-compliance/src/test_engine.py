#!/usr/bin/env python3
"""engine.js 동작 검증 — quickjs(내장 JS 엔진)로 실제 실행해서 판정을 확인한다.

실행: python3 work/qoo10-compliance/src/test_engine.py
"""
import json
import os
import sys

import quickjs

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(HERE, "engine.js")

failures = []
checks = 0


def check(label, cond, detail=""):
    global checks
    checks += 1
    if not cond:
        failures.append(f"{label} — {detail}")
        print(f"  FAIL {label} {detail}")
    else:
        print(f"  ok   {label}")


def main():
    src = open(ENGINE, encoding="utf-8").read()
    ctx = quickjs.Context()
    ctx.eval(src)

    def analyze(text, category="c"):
        ctx.set("__t", text)
        ctx.set("__c", category)
        raw = ctx.eval("JSON.stringify(Qoo10Check.analyze(__t, {category: __c}))")
        return json.loads(raw)

    def ids(res):
        return [h["rule"] for h in res["hits"]]

    print("T01 빈 입력")
    r = analyze("   \n  ")
    check("empty 처리", r["empty"] is True and r["ok"] is False, str(r.get("empty")))

    print("T02 56항목 데이터")
    n = ctx.eval("Qoo10Check.MHLW_56.length")
    check("56개", n == 56, f"n={n}")
    first = ctx.eval("Qoo10Check.MHLW_56[0].t")
    last = ctx.eval("Qoo10Check.MHLW_56[55].t")
    check("1번 원문", first.startswith("頭皮、毛髪を清浄"), first)
    check("56번 원문(2011 개정)", "小ジワ" in last, last)

    print("T03 56항목 안의 문장은 통과해야 한다")
    r = analyze("乾燥による小ジワを目立たなくする。肌荒れを防ぐ。うるおいを与える。")
    check("block 0", r["counts"]["block"] == 0, ids(r))
    check("pass 3건", r["counts"]["pass"] >= 3, str(r["counts"]))
    check("grade pass", r["grade"] == "pass", r["grade"])

    print("T04 'シミが消える' → Y03")
    r = analyze("塗るだけでシミが消える美容液")
    check("Y03 검출", "Y03" in ids(r), ids(r))

    print("T05 '韓国No.1' → S01")
    r = analyze("韓国No.1 ヒアルロン酸セラム 50ml")
    check("S01 검출", "S01" in ids(r), ids(r))

    print("T05b '韓国No.1' 히트 문자열이 온전해야 한다")
    r = analyze("【韓国No.1】セラム")
    s01 = [h["match"] for h in r["hits"] if h["rule"] == "S01"]
    check("match == '韓国No.1'", s01 and s01[0] == "韓国No.1", str(s01))

    print("T06 '3日で実感' → K01")
    r = analyze("3日で実感できる美容液")
    check("K01 검출", "K01" in ids(r), ids(r))

    print("T07 '治る' → Y01 (일본어)")
    r = analyze("ニキビが治る化粧水")
    check("Y01 검출", "Y01" in ids(r), ids(r))

    print("T08 'シワ改善' → Y02")
    r = analyze("皮ふのシワ改善を目指すクリーム")
    check("Y02 검출", "Y02" in ids(r), ids(r))

    print("T09 '美白' → Y04")
    r = analyze("美白化粧水 200ml")
    check("Y04 검출", "Y04" in ids(r), ids(r))

    print("T10 '医薬部外品 美白' → Y04 면제")
    r = analyze("医薬部外品 美白クリーム 30g")
    check("Y04 없음", "Y04" not in ids(r), ids(r))
    check("Y05(확인)는 남음", "Y05" in ids(r), ids(r))

    print("T11 카테고리 분기 (건강식품)")
    a = analyze("脂肪燃焼をサポートするサプリ", "c")
    b = analyze("脂肪燃焼をサポートするサプリ", "f")
    check("화장품 카테고리에서는 F01 미발동", "F01" not in ids(a), ids(a))
    check("건강식품 카테고리에서 F01 발동", "F01" in ids(b), ids(b))

    print("T12 한국어 입력")
    r = analyze("여드름이 낫는다는 크림")
    check("Y01 검출(한국어)", "Y01" in ids(r), ids(r))

    print("T13 허용문구가 근처에 있어도 히트 자체가 다르면 놓치지 않는다")
    r = analyze("乾燥による小ジワを目立たなくし、シワ改善も叶える")
    check("Y02 유지", "Y02" in ids(r), ids(r))

    print("T14 히드로키논 → Y13")
    r = analyze("ヒドロキノン4%配合クリーム")
    check("Y13 검출", "Y13" in ids(r), ids(r))

    print("T15 상품명 규격 노트")
    long_name = "【公式】" + "テスト商品名" * 20
    r = analyze(long_name)
    notes = [n["level"] for n in r.get("listNotes", [])]
    check("100자 초과 block 노트", "block" in notes, str(notes))
    check("head30 = 30자", len(r["productName"]["head30"]) == 30, str(r["productName"]["head30"]))

    print("T16 점수 상한 100")
    r = analyze("シミが消える 美白 韓国No.1 即効 ヒドロキノン 治る 絶対 完全に消える 再生 幹細胞")
    check("score <= 100", r["score"] <= 100, str(r["score"]))
    check("grade critical", r["grade"] == "critical", r["grade"])

    print("T17 '鎮静効果' → Y10")
    r = analyze("肌の鎮静効果をうたう化粧水")
    check("Y10 검출", "Y10" in ids(r), ids(r))

    print("T18 '育毛剤 医薬部外品' → Y09 면제")
    r = analyze("医薬部外品 育毛剤 120mL")
    check("Y09 없음", "Y09" not in ids(r), ids(r))

    print("T19 규칙 정규식이 전부 컴파일된다")
    bad = ctx.eval("""
      (function(){
        var out=[];
        for (var i=0;i<Qoo10Check.RULES.length;i++){
          try { new RegExp(Qoo10Check.RULES[i].re,'g'); } catch(e){ out.push(Qoo10Check.RULES[i].id); }
        }
        return out.join(',');
      })()
    """)
    check("컴파일 오류 0", bad == "", bad)

    print("T20 대체안·근거가 비어있지 않다")
    empty = ctx.eval("""
      (function(){
        var out=[];
        for (var i=0;i<Qoo10Check.RULES.length;i++){
          var r=Qoo10Check.RULES[i];
          if(!r.why||!r.alt||!r.cite||!r.level) out.push(r.id);
        }
        return out.join(',');
      })()
    """)
    check("필드 누락 0", empty == "", empty)

    print()
    print(f"총 {checks}건 · 실패 {len(failures)}건")
    for f in failures:
        print(" -", f)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

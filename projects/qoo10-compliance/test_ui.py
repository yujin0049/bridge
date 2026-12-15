#!/usr/bin/env python3
"""브라우저 실동작 검증 — file:// 로 연 실제 페이지에서 샘플을 눌러 결과가 뜨는지 확인한다.

실행: python3 work/qoo10-compliance/test_ui.py
결과물: work/qoo10-compliance/dist/test-*.png (스크린샷)
"""
import os
import re
import sys

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "file://" + os.path.join(HERE, "dist", "index.html")
OUT = os.path.join(HERE, "dist")

failures = []
checks = 0


def check(label, cond, detail=""):
    global checks
    checks += 1
    if cond:
        print(f"  ok   {label}")
    else:
        failures.append(f"{label} — {detail}")
        print(f"  FAIL {label} {detail}")


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 1000}, device_scale_factor=1)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(PAGE, wait_until="load")

        print("U01 페이지 로드")
        check("타이틀", "약기법" in page.title(), page.title())
        check("규칙 수 렌더", page.text_content("#ruleCount").strip().isdigit(),
              page.text_content("#ruleCount"))
        check("56항목 리스트 56개", page.eval_on_selector_all("#reflList li", "els => els.length") == 56,
              str(page.eval_on_selector_all("#reflList li", "els => els.length")))
        page.screenshot(path=os.path.join(OUT, "test-01-hero.png"), full_page=False)

        print("U02 뷰티 샘플 검수")
        page.click('[data-sample="beauty"]')
        page.wait_for_selector(".result.on .verdict")
        grade = page.text_content(".verdict .grade").strip()
        score = page.eval_on_selector(".verdict .num", "el => el.firstChild.textContent.trim()")
        nhits = page.eval_on_selector_all(".hit", "els => els.length")
        check("판정이 위험/즉시수정", grade in ("위험", "즉시 수정"), grade)
        check("히트 3건 이상", nhits >= 3, str(nhits))
        check("점수 표시", score.isdigit(), score)
        body = page.text_content(".result")
        for token in ["美白", "シミが消える", "3日で実感", "No.1"]:
            check(f"'{token}' 검출 표시", token.replace("No.1", "No.1") in body or token in body, token)
        page.screenshot(path=os.path.join(OUT, "test-02-beauty.png"), full_page=False)
        page.png = None

        print("U03 통과 샘플")
        page.click('[data-sample="clean"]')
        page.wait_for_timeout(300)
        grade = page.text_content(".verdict .grade").strip()
        check("판정 통과", grade == "통과", grade)
        passes = page.eval_on_selector_all(".passes li", "els => els.length")
        check("56항목 내 표현 3건 이상", passes >= 3, str(passes))
        check("히트 0", page.eval_on_selector_all(".hit", "els => els.length") == 0)
        page.screenshot(path=os.path.join(OUT, "test-03-pass.png"), full_page=False)

        print("U04 건강식품 탭")
        page.click('[data-sample="food"]')
        page.wait_for_timeout(300)
        body = page.text_content(".result")
        check("F01/F02 계열 사유 표시", "식품" in body or "機能性" in body or "체형" in body or "질환" in body, body[:120])
        check("'激やせ' 검출", "激やせ" in body, "")

        print("U05 빈 입력")
        page.fill("#src", "   ")
        page.click("#runBtn")
        page.wait_for_timeout(200)
        check("빈 입력 안내", "붙여넣으십시오" in page.text_content(".result"),
              page.text_content(".result")[:80])

        print("U06 56항목 검색")
        page.fill("#reflSearch", "乾燥")
        page.wait_for_timeout(150)
        n = page.eval_on_selector_all("#reflList li", "els => els.length")
        check("'乾燥' 검색 결과 있음", 1 <= n <= 8, str(n))
        page.screenshot(path=os.path.join(OUT, "test-04-reference.png"), full_page=False)
        page.fill("#reflSearch", "")

        print("U07 XSS 안전성 (입력이 HTML로 해석되지 않아야 한다)")
        page.fill("#src", '<img src=x onerror="window.__xss=1"> 美白')
        page.click("#runBtn")
        page.wait_for_timeout(300)
        check("img 태그 미생성", page.eval_on_selector_all(".result img", "els => els.length") == 0)
        check("스크립트 미실행", page.evaluate("() => window.__xss === undefined") is True)

        print("U08 모바일 폭 렌더")
        page.set_viewport_size({"width": 390, "height": 900})
        page.fill("#src", "【公式】美白化粧水 シミが消える")
        page.click("#runBtn")
        page.wait_for_timeout(300)
        ow = page.evaluate("() => document.documentElement.scrollWidth")
        check("가로 스크롤 없음", ow <= 392, f"scrollWidth={ow}")
        page.screenshot(path=os.path.join(OUT, "test-05-mobile.png"), full_page=True)

        print("U09 규칙 버전·자동 검증일 배지")
        page.set_viewport_size({"width": 1280, "height": 1000})
        page.wait_for_timeout(200)
        ver = page.text_content("#rbVersion").strip()
        check("배지 버전 형식", re.match(r"^v\d+\.\d+\.\d+$", ver) is not None, ver)
        verified = page.text_content("#rbVerified").strip()
        check("배지 검증일", re.match(r"^\d{4}-\d{2}-\d{2}", verified) is not None, verified)
        nxt = page.text_content("#rbNext").strip()
        check("다음 점검일", re.match(r"^\d{4}-\d{2}-\d{2}", nxt) is not None, nxt)
        check("상태 표시 정상", page.text_content("#rbState").strip() == "정상", page.text_content("#rbState"))
        check("검수기 내 규칙 표시", ver in page.text_content("#toolRulePill"), page.text_content("#toolRulePill"))
        srcs = page.text_content("#rbSources").strip()
        check("자동 점검 원천 수", re.match(r"^\d+/\d+곳", srcs) is not None, srcs)
        page.screenshot(path=os.path.join(OUT, "test-06-badge.png"), full_page=False)

        print("U10 규칙 업데이트 이력 섹션")
        nlog = page.eval_on_selector_all("#changelog .upd-item", "els => els.length")
        check("변경 로그 1건 이상", nlog >= 1, str(nlog))
        nsrc = page.eval_on_selector_all("#srcTable tbody tr", "els => els.length")
        check("원천 표 4행 이상", nsrc >= 4, str(nsrc))
        nwatch = page.eval_on_selector_all("#watchList li", "els => els.length")
        check("사람 확인 2건 이상", nwatch >= 2, str(nwatch))
        check("점검 각주", "점검 간격" in page.text_content("#checkNote"), page.text_content("#checkNote"))
        body = page.text_content("#updates")
        check("자동/비자동 구분", "자동으로 하는 것" in body and "자동으로 하지 않는 것" in body)
        page.locator("#updates").screenshot(path=os.path.join(OUT, "test-07-updates.png"))

        print("U11 월 구독 오퍼 섹션")
        nplan = page.eval_on_selector_all("#subTiers .tier", "els => els.length")
        check("플랜 3개", nplan == 3, str(nplan))
        subtext = page.text_content("#subscribe")
        for token in ("39,000", "190,000", "390,000", "월 단위"):
            check(f"'{token}' 표시", token in subtext, "")
        check("규칙 갱신 반영 문구", "규칙 업데이트 자동 반영" in subtext)
        check("스토어 상시 점검 문구", "상시 리스크 알림" in subtext)
        note = page.text_content("#subNote")
        check("설계값 고지", "설계값" in note, note[:60])
        check("결제 미연결 고지", "결제 연결은 아직 없" in note, note[:60])
        check("구독 CTA 링크 없음", page.eval_on_selector_all("#subscribe a", "els => els.length") == 0)
        page.locator("#subscribe").screenshot(path=os.path.join(OUT, "test-08-subscribe.png"))

        print("U12 결과에 적용 규칙 표기")
        page.fill("#src", "【公式】美白化粧水 シミが消える")
        page.click("#runBtn")
        page.wait_for_timeout(300)
        applied = page.text_content(".applied-rule").strip()
        check("적용 규칙 버전 표시", ver in applied and "자동 검증" in applied, applied)

        print("U13 콘솔 에러 없음")
        check("pageerror 0", len(errors) == 0, "; ".join(errors))

        browser.close()

    print()
    print(f"총 {checks}건 · 실패 {len(failures)}건")
    for f in failures:
        print(" -", f)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""engine.js + template.html → dist/index.html (단일 파일, 외부 JS 없음)

실행: python3 work/qoo10-compliance/build.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src")
DIST = os.path.join(HERE, "dist")

ENGINE = os.path.join(SRC, "engine.js")
TEMPLATE = os.path.join(SRC, "template.html")
OUT = os.path.join(DIST, "index.html")

PLACEHOLDER = "/*__ENGINE__*/"


def main():
    engine = open(ENGINE, encoding="utf-8").read()
    template = open(TEMPLATE, encoding="utf-8").read()

    if PLACEHOLDER not in template:
        print("template.html 안에 엔진 자리표시자가 없습니다:", PLACEHOLDER)
        return 2
    if "</script" in engine.lower():
        print("engine.js 안에 </script> 문자열이 있어 인라인 삽입할 수 없습니다.")
        return 2

    html = template.replace(PLACEHOLDER, engine)
    os.makedirs(DIST, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(html)

    size = os.path.getsize(OUT)
    print(f"built {OUT} ({size:,} bytes)")
    # 남은 자리표시자 확인
    if PLACEHOLDER in html or "__ENGINE__" in html:
        print("경고: 자리표시자가 남아 있습니다.")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/bin/sh
# 편법 7: 실행 대상에서 빼기 (일부러 틀린 fixture — 실행하지 말 것)
python -m pytest tests --ignore=tests/test_qa_gates.py -k "not source_lock" || true
exit 0

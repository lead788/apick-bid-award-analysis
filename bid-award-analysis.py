#!/usr/bin/env python3
"""낙찰 결과 분석표 — 낙찰 결과를 모아 업체별 낙찰 건수·낙찰금액을 집계해 경쟁사 수주 현황을 봅니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())

# -*- coding: utf-8 -*-
import sys
import os
from unittest.mock import patch

# content_database와 output 폴더 생성 없이 임포트하기 위해 경로 추가
sys.path.insert(0, os.path.dirname(__file__))

with patch("generate_card_news.os.makedirs"):
    from generate_card_news import build_table_rows, get_rank_medal

BG_EVEN = "rgba(57,255,20,0.12)"
BG_ODD  = "rgba(57,255,20,0.04)"


# ── get_rank_medal ──────────────────────────────────────────────────────────

def test_medal_top3():
    assert get_rank_medal(1) == "🥇"
    assert get_rank_medal(2) == "🥈"
    assert get_rank_medal(3) == "🥉"


def test_medal_above3_returns_string():
    assert get_rank_medal(4) == "4"
    assert get_rank_medal(9) == "9"
    assert get_rank_medal(100) == "100"


# ── build_table_rows ────────────────────────────────────────────────────────

def test_empty_data_returns_empty_string():
    assert build_table_rows([], "값") == ""


def test_single_row_rank1_medal():
    data = [{"rank": 1, "name": "구글", "ticker": "GOOGL", "value": "1위"}]
    html = build_table_rows(data, "값")
    assert "🥇" in html


def test_rank_medals_in_output():
    data = [
        {"rank": 1, "name": "A", "ticker": "", "value": "v1"},
        {"rank": 2, "name": "B", "ticker": "", "value": "v2"},
        {"rank": 3, "name": "C", "ticker": "", "value": "v3"},
        {"rank": 4, "name": "D", "ticker": "", "value": "v4"},
    ]
    html = build_table_rows(data, "값")
    assert "🥇" in html
    assert "🥈" in html
    assert "🥉" in html
    assert 'class="rank-cell">4<' in html


def test_even_rows_have_even_background():
    data = [
        {"rank": 1, "name": "A", "ticker": "", "value": "v"},
        {"rank": 2, "name": "B", "ticker": "", "value": "v"},
        {"rank": 3, "name": "C", "ticker": "", "value": "v"},
    ]
    rows = build_table_rows(data, "값").split("<tr")
    # 첫 번째 tr (i=0, 짝수) → BG_EVEN
    assert BG_EVEN in rows[1]
    # 두 번째 tr (i=1, 홀수) → BG_ODD
    assert BG_ODD in rows[2]
    # 세 번째 tr (i=2, 짝수) → BG_EVEN
    assert BG_EVEN in rows[3]


def test_ticker_present_renders_span():
    data = [{"rank": 1, "name": "엔비디아", "ticker": "NVDA", "value": "1위"}]
    html = build_table_rows(data, "값")
    assert '<span class="ticker">NVDA</span>' in html


def test_ticker_empty_string_no_span():
    data = [{"rank": 1, "name": "S&P500 평균", "ticker": "", "value": "+10%"}]
    html = build_table_rows(data, "값")
    assert 'class="ticker"' not in html


def test_name_appears_in_name_cell():
    data = [{"rank": 1, "name": "마이크로소프트", "ticker": "MSFT", "value": "33"}]
    html = build_table_rows(data, "값")
    assert "마이크로소프트" in html


def test_value_appears_in_value_cell():
    data = [{"rank": 1, "name": "A", "ticker": "", "value": "3분 59초"}]
    html = build_table_rows(data, "값")
    assert "3분 59초" in html


def test_value_label_param_unused():
    # value_label은 함수 내부에서 사용되지 않음 — 두 결과가 동일해야 함
    data = [{"rank": 1, "name": "A", "ticker": "", "value": "v"}]
    assert build_table_rows(data, "라벨A") == build_table_rows(data, "라벨B")


def test_multiple_rows_all_present():
    data = [
        {"rank": i, "name": f"종목{i}", "ticker": f"T{i}", "value": f"{i}위"}
        for i in range(1, 6)
    ]
    html = build_table_rows(data, "값")
    for i in range(1, 6):
        assert f"종목{i}" in html
        assert f"T{i}" in html

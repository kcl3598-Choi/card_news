# -*- coding: utf-8 -*-
"""
카드뉴스 HTML 생성기 — 인스타그램 1:1 비율 (1080x1080)
다크 + 네온그린 스타일
"""

import os
import sys
from datetime import date, timedelta
from content_database import CARD_CONTENTS

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def get_rank_medal(rank):
    medals = {1: "🥇", 2: "🥈", 3: "🥉"}
    return medals.get(rank, str(rank))


def build_table_rows(data, value_label):
    rows_html = ""
    for i, item in enumerate(data):
        bg = "rgba(57,255,20,0.12)" if i % 2 == 0 else "rgba(57,255,20,0.04)"
        rank_display = get_rank_medal(item["rank"])
        ticker_html = f'<span class="ticker">{item["ticker"]}</span>' if item["ticker"] else ""
        rows_html += f"""
        <tr style="background:{bg};">
          <td class="rank-cell">{rank_display}</td>
          <td class="name-cell">{item['name']}{ticker_html}</td>
          <td class="value-cell">{item['value']}</td>
        </tr>"""
    return rows_html


def generate_html(content, output_date):
    title_lines = content["title"].split("\n")
    title_line1 = title_lines[0]
    title_line2 = title_lines[1] if len(title_lines) > 1 else ""

    table_rows = build_table_rows(content["data"], content["value_label"])
    date_str = output_date.strftime("%Y.%m.%d")

    html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1080">
<title>카드뉴스 Day {content['day']}</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;900&display=swap');

  * {{ margin: 0; padding: 0; box-sizing: border-box; }}

  body {{
    width: 1080px;
    height: 1080px;
    background: #000;
    font-family: 'Noto Sans KR', 'Apple SD Gothic Neo', sans-serif;
    overflow: hidden;
    position: relative;
  }}

  /* 배경 그라디언트 효과 */
  body::before {{
    content: '';
    position: absolute;
    top: -200px; left: -200px;
    width: 600px; height: 600px;
    background: radial-gradient(circle, rgba(57,255,20,0.08) 0%, transparent 70%);
    pointer-events: none;
  }}
  body::after {{
    content: '';
    position: absolute;
    bottom: -150px; right: -150px;
    width: 500px; height: 500px;
    background: radial-gradient(circle, rgba(57,255,20,0.06) 0%, transparent 70%);
    pointer-events: none;
  }}

  .container {{
    width: 1080px;
    height: 1080px;
    display: flex;
    flex-direction: column;
    padding: 48px 52px 36px;
    position: relative;
    z-index: 1;
  }}

  /* 상단 브랜드 바 */
  .top-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 24px;
  }}
  .brand {{
    font-size: 22px;
    font-weight: 900;
    color: #39FF14;
    letter-spacing: 3px;
    text-transform: uppercase;
    text-shadow: 0 0 12px rgba(57,255,20,0.6);
  }}
  .date-tag {{
    font-size: 16px;
    color: rgba(255,255,255,0.4);
    font-weight: 400;
    letter-spacing: 1px;
  }}

  /* 제목 영역 */
  .title-section {{
    margin-bottom: 20px;
  }}
  .title-line1 {{
    font-size: 62px;
    font-weight: 900;
    color: #fff;
    line-height: 1.05;
    letter-spacing: -1px;
  }}
  .title-line2 {{
    font-size: 62px;
    font-weight: 900;
    color: #39FF14;
    line-height: 1.05;
    letter-spacing: -1px;
    text-shadow: 0 0 20px rgba(57,255,20,0.4);
  }}

  /* 부제목 */
  .subtitle-bar {{
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 22px;
  }}
  .subtitle-line {{
    flex: 1;
    height: 1px;
    background: linear-gradient(to right, #39FF14, transparent);
  }}
  .subtitle-text {{
    font-size: 20px;
    font-weight: 700;
    color: rgba(255,255,255,0.85);
    white-space: nowrap;
  }}
  .subtitle-line-r {{
    flex: 1;
    height: 1px;
    background: linear-gradient(to left, #39FF14, transparent);
  }}

  /* 테이블 */
  .table-wrapper {{
    flex: 1;
    overflow: hidden;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    border: 1.5px solid rgba(57,255,20,0.3);
    border-radius: 12px;
    overflow: hidden;
  }}
  thead tr {{
    background: rgba(57,255,20,0.15);
  }}
  thead th {{
    padding: 14px 16px;
    font-size: 17px;
    font-weight: 700;
    color: #39FF14;
    text-align: center;
    letter-spacing: 0.5px;
    border-bottom: 1.5px solid rgba(57,255,20,0.3);
  }}
  thead th.name-th {{ text-align: left; padding-left: 20px; }}
  thead th.value-th {{ text-align: right; padding-right: 20px; }}

  tbody tr {{
    transition: background 0.2s;
  }}
  td {{
    padding: 13px 16px;
    font-size: 19px;
    vertical-align: middle;
    border-bottom: 1px solid rgba(57,255,20,0.08);
  }}
  td:last-child {{ border-bottom: 1px solid rgba(57,255,20,0.08); }}
  tr:last-child td {{ border-bottom: none; }}

  .rank-cell {{
    text-align: center;
    width: 70px;
    font-size: 20px;
    font-weight: 900;
    color: #fff;
  }}
  .name-cell {{
    text-align: left;
    color: #fff;
    font-weight: 700;
    padding-left: 20px;
  }}
  .ticker {{
    display: inline-block;
    margin-left: 10px;
    font-size: 13px;
    color: #39FF14;
    font-weight: 400;
    background: rgba(57,255,20,0.1);
    border: 1px solid rgba(57,255,20,0.3);
    padding: 1px 7px;
    border-radius: 4px;
    letter-spacing: 0.5px;
    vertical-align: middle;
  }}
  .value-cell {{
    text-align: right;
    padding-right: 20px;
    color: #39FF14;
    font-weight: 700;
    font-size: 18px;
    white-space: nowrap;
  }}

  /* 하단 푸터 */
  .footer {{
    margin-top: 18px;
    display: flex;
    align-items: center;
    gap: 14px;
    background: rgba(57,255,20,0.1);
    border: 1.5px solid rgba(57,255,20,0.35);
    border-radius: 12px;
    padding: 14px 22px;
  }}
  .footer-icon {{
    font-size: 28px;
    flex-shrink: 0;
  }}
  .footer-text {{
    font-size: 19px;
    font-weight: 700;
    color: #fff;
    line-height: 1.4;
  }}
  .footer-text span {{
    color: #39FF14;
  }}

  /* 하단 워터마크 */
  .watermark {{
    position: absolute;
    bottom: 18px;
    right: 52px;
    font-size: 15px;
    font-weight: 900;
    color: rgba(57,255,20,0.35);
    letter-spacing: 3px;
  }}

  /* 네온 테두리 장식 */
  .corner-tl {{
    position: absolute;
    top: 30px; left: 30px;
    width: 40px; height: 40px;
    border-top: 2px solid rgba(57,255,20,0.5);
    border-left: 2px solid rgba(57,255,20,0.5);
  }}
  .corner-br {{
    position: absolute;
    bottom: 30px; right: 30px;
    width: 40px; height: 40px;
    border-bottom: 2px solid rgba(57,255,20,0.5);
    border-right: 2px solid rgba(57,255,20,0.5);
  }}
</style>
</head>
<body>
  <div class="corner-tl"></div>
  <div class="corner-br"></div>

  <div class="container">
    <div class="top-bar">
      <div class="brand">bull</div>
      <div class="date-tag">📅 {date_str}</div>
    </div>

    <div class="title-section">
      <div class="title-line1">{title_line1}</div>
      <div class="title-line2">{title_line2}</div>
    </div>

    <div class="subtitle-bar">
      <div class="subtitle-line"></div>
      <div class="subtitle-text">{content['subtitle']}</div>
      <div class="subtitle-line-r"></div>
    </div>

    <div class="table-wrapper">
      <table>
        <thead>
          <tr>
            <th>순위</th>
            <th class="name-th">회사명</th>
            <th class="value-th">{content['value_label']}</th>
          </tr>
        </thead>
        <tbody>
          {table_rows}
        </tbody>
      </table>
    </div>

    <div class="footer">
      <div class="footer-icon">{content['footer_icon']}</div>
      <div class="footer-text">
        {format_footer(content['footer'])}
      </div>
    </div>
  </div>

  <div class="watermark">@bull_invest</div>
</body>
</html>"""
    return html


def format_footer(text):
    # "텍스트" 형식의 따옴표 안 내용을 초록색으로 강조
    import re
    result = re.sub(r'"([^"]+)"', r'<span>"\1"</span>', text)
    return result


def generate_day(day_number=None, target_date=None):
    start = date(2026, 5, 10)

    if day_number is None:
        # 오늘 날짜 기준으로 day 자동 계산 (1~30 순환)
        today = date.today()
        delta = (today - start).days
        day_number = (delta % 30) + 1
        if target_date is None:
            target_date = today

    if target_date is None:
        # day_number에 대응하는 정규 날짜 사용 (today가 아님)
        target_date = start + timedelta(days=day_number - 1)

    content = next((c for c in CARD_CONTENTS if c["day"] == day_number), None)
    if not content:
        print(f"Day {day_number} 콘텐츠를 찾을 수 없습니다.")
        return

    html = generate_html(content, target_date)
    filename = f"day{day_number:02d}_{target_date.strftime('%Y%m%d')}.html"
    filepath = os.path.join(OUTPUT_DIR, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"[OK] 생성 완료: {filepath}")
    return filepath


def generate_all():
    """30일치 전부 생성"""
    start = date(2026, 5, 10)
    for content in CARD_CONTENTS:
        target_date = start + timedelta(days=content["day"] - 1)
        generate_day(content["day"], target_date)
    print(f"\n[DONE] 총 {len(CARD_CONTENTS)}개 카드뉴스 생성 완료!")
    print(f"[DIR] 저장 위치: {OUTPUT_DIR}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        if arg == "all":
            generate_all()
        else:
            try:
                day_num = int(arg)
                generate_day(day_number=day_num)
            except ValueError:
                print("사용법: python generate_card_news.py [day번호|all]")
    else:
        # 인수 없으면 오늘 자동 생성
        generate_day()

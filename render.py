"""주식차트분석 카드뉴스 렌더러
- 1080x1350 PNG 출력 (인스타 세로)
- 브랜드 컬러: #6D4AFF / #C7F860
- 폰트: Pretendard
- 브랜드명/핸들/캡션 등 콘텐츠는 content.json에서 동적으로 받음
"""
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE_DIR = Path(__file__).parent
CONTENT_FILE = BASE_DIR / "content.json"
OUTPUT_DIR = BASE_DIR / "output"

PRIMARY = "#6D4AFF"
ACCENT = "#C7F860"
DARK = "#15152A"
INK = "#3D3D55"
LIGHT = "#F7F6FB"

PRETENDARD = "https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css"


def _css() -> str:
    return f"""
    @import url('{PRETENDARD}');
    * {{ margin: 0; padding: 0; box-sizing: border-box; }}
    html, body {{
      font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, sans-serif;
      -webkit-font-smoothing: antialiased;
      text-rendering: optimizeLegibility;
    }}
    .slide {{
      width: 1080px; height: 1350px;
      position: relative; overflow: hidden;
      display: flex; flex-direction: column;
      padding: 90px 80px;
    }}

    /* ===== 표지 ===== */
    .cover {{ background: {PRIMARY}; color: #fff; justify-content: space-between; }}
    .cover::before {{
      content: ''; position: absolute; right: -120px; top: -120px;
      width: 420px; height: 420px; border-radius: 50%;
      background: {ACCENT}; opacity: 0.18;
    }}
    .cover .brand {{
      font-size: 30px; font-weight: 800; letter-spacing: -0.6px;
      display: flex; align-items: center; gap: 14px;
    }}
    .cover .brand .dot {{
      display: inline-block; width: 14px; height: 14px;
      background: {ACCENT}; border-radius: 50%;
    }}
    .cover .brand .issue {{
      font-size: 22px; font-weight: 600; opacity: 0.7;
      margin-left: auto;
    }}
    .cover .title-wrap {{ margin-top: auto; margin-bottom: 80px; }}
    .cover .title-top {{
      font-size: 88px; font-weight: 900;
      line-height: 1.05; letter-spacing: -3.5px;
    }}
    .cover .title-hl {{
      display: inline-block; margin-top: 14px;
      font-size: 110px; font-weight: 900;
      line-height: 1.0; letter-spacing: -4px;
      background: {ACCENT}; color: {PRIMARY};
      padding: 6px 28px 12px; border-radius: 12px;
    }}
    .cover .subtitle {{
      font-size: 38px; font-weight: 600;
      line-height: 1.4; margin-top: 36px;
      opacity: 0.92; letter-spacing: -0.8px;
    }}
    .cover .footer {{
      display: flex; align-items: center; gap: 16px;
      font-size: 28px; font-weight: 700; letter-spacing: -0.5px;
    }}
    .cover .footer .arrow {{
      display: inline-flex; align-items: center; justify-content: center;
      width: 64px; height: 64px; border-radius: 50%;
      background: {ACCENT}; color: {PRIMARY};
      font-size: 36px; font-weight: 900;
    }}

    /* ===== 본문 ===== */
    .content {{ background: {LIGHT}; color: {DARK}; }}
    .content::before {{
      content: ''; position: absolute; left: 0; top: 0;
      width: 100%; height: 14px; background: {ACCENT};
    }}
    .content .top-row {{
      display: flex; justify-content: space-between; align-items: center;
      font-size: 22px; font-weight: 700; color: {PRIMARY};
      letter-spacing: -0.3px; margin-bottom: 28px;
    }}
    .content .num-block {{
      display: flex; align-items: flex-end; gap: 16px; margin-top: 10px;
    }}
    .content .num {{
      font-size: 240px; font-weight: 900;
      color: {PRIMARY}; line-height: 0.9;
      letter-spacing: -10px;
    }}
    .content .num-tag {{
      font-size: 28px; font-weight: 800; color: {PRIMARY};
      background: {ACCENT}; padding: 8px 18px; border-radius: 30px;
      margin-bottom: 24px;
    }}
    .content .head {{
      font-size: 76px; font-weight: 900;
      line-height: 1.18; letter-spacing: -2.4px;
      margin-top: 28px;
    }}
    .content .head-hl {{
      background: linear-gradient(transparent 60%, {ACCENT} 60%);
      padding: 0 4px;
    }}
    .content .body {{
      font-size: 36px; font-weight: 500;
      line-height: 1.55; letter-spacing: -0.6px;
      color: {INK}; margin-top: 40px;
    }}
    .content .footer-row {{
      position: absolute; bottom: 60px; left: 80px; right: 80px;
      display: flex; justify-content: space-between; align-items: center;
      font-size: 22px; font-weight: 700; color: {PRIMARY};
      letter-spacing: -0.3px;
    }}
    .content .accent-line {{
      flex: 1; height: 6px; background: {PRIMARY};
      margin: 0 20px; opacity: 0.15; border-radius: 3px;
    }}

    /* ===== 마무리 ===== */
    .outro {{
      background: {ACCENT}; color: {PRIMARY};
      justify-content: center; align-items: center; text-align: center;
    }}
    .outro::before {{
      content: ''; position: absolute; left: -100px; bottom: -100px;
      width: 360px; height: 360px; border-radius: 50%;
      background: {PRIMARY}; opacity: 0.08;
    }}
    .outro .brand-mini {{
      position: absolute; top: 80px;
      font-size: 26px; font-weight: 800; color: {PRIMARY};
      letter-spacing: -0.5px;
    }}
    .outro .big-top {{
      font-size: 88px; font-weight: 900;
      letter-spacing: -3px; line-height: 1.05;
    }}
    .outro .big-hl {{
      display: inline-block; margin-top: 14px;
      font-size: 124px; font-weight: 900;
      letter-spacing: -4.5px; line-height: 1.0;
      background: {PRIMARY}; color: {ACCENT};
      padding: 8px 32px 16px; border-radius: 14px;
    }}
    .outro .sub {{
      font-size: 36px; font-weight: 600; color: {DARK};
      margin-top: 56px; letter-spacing: -0.6px;
    }}
    .outro .cta {{
      display: inline-flex; align-items: center; gap: 16px;
      margin-top: 60px; font-size: 36px; font-weight: 800;
      padding: 28px 56px; background: {PRIMARY}; color: {ACCENT};
      border-radius: 100px; letter-spacing: -0.6px;
    }}
    .outro .handle {{
      position: absolute; bottom: 80px;
      font-size: 26px; font-weight: 700; color: {PRIMARY};
      opacity: 0.7; letter-spacing: -0.3px;
    }}
    """


def _wrap(body_html: str, slide_class: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="UTF-8">
<style>{_css()}</style></head>
<body><div class="slide {slide_class}">{body_html}</div></body></html>"""


def render_cover(s: dict, brand: str, issue: str) -> str:
    body = f"""
      <div class="brand">
        <span class="dot"></span>
        <span>{brand}</span>
        <span class="issue">{issue}</span>
      </div>
      <div class="title-wrap">
        <div class="title-top">{s['title_top']}</div>
        <div><span class="title-hl">{s['title_highlight']}</span></div>
        <div class="subtitle">{s['subtitle']}</div>
      </div>
      <div class="footer">
        <span class="arrow">›</span>
        <span>{s['footer']}</span>
      </div>
    """
    return _wrap(body, "cover")


def render_content(s: dict, page: int, total: int, brand: str) -> str:
    body = f"""
      <div class="top-row">
        <span>{brand}</span>
        <span>{page:02d} / {total:02d}</span>
      </div>
      <div class="num-block">
        <div class="num">{s['num']}</div>
        <div class="num-tag">POINT</div>
      </div>
      <div class="head">
        {s['head_top']}<br>
        <span class="head-hl">{s['head_highlight']}</span>
      </div>
      <div class="body">{s['body']}</div>
      <div class="footer-row">
        <span>다음 장 →</span>
        <span class="accent-line"></span>
        <span>{page:02d}</span>
      </div>
    """
    return _wrap(body, "content")


def render_outro(s: dict, brand: str, handle: str) -> str:
    body = f"""
      <div class="brand-mini">{brand}</div>
      <div>
        <div class="big-top">{s['big_top']}</div>
        <div><span class="big-hl">{s['big_highlight']}</span></div>
        <div class="sub">{s['sub']}</div>
        <div><span class="cta">{s['cta']} →</span></div>
      </div>
      <div class="handle">{handle}</div>
    """
    return _wrap(body, "outro")


def render_slide(s: dict, page: int, total: int, brand: str, issue: str, handle: str) -> str:
    t = s["type"]
    if t == "cover":
        return render_cover(s, brand, issue)
    if t == "content":
        return render_content(s, page, total, brand)
    if t == "outro":
        return render_outro(s, brand, handle)
    raise ValueError(f"Unknown slide type: {t}")


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    data = json.loads(CONTENT_FILE.read_text(encoding="utf-8"))
    brand = data["brand"]
    issue = data.get("issue", "")
    handle = data.get("handle", "")
    slides = data["slides"]
    total = len(slides)

    content_total = sum(1 for s in slides if s["type"] == "content")
    content_counter = 0

    print(f"[총 {total}장 렌더링 시작]")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(
            viewport={"width": 1080, "height": 1350},
            device_scale_factor=2,  # 레티나 화질
        )
        for i, slide in enumerate(slides, start=1):
            if slide["type"] == "content":
                content_counter += 1
                html = render_slide(slide, content_counter, content_total, brand, issue, handle)
            else:
                html = render_slide(slide, i, total, brand, issue, handle)
            page = context.new_page()
            page.set_content(html, wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            out = OUTPUT_DIR / f"slide_{i:02d}.png"
            page.screenshot(path=str(out), full_page=False)
            print(f"  [{i:02d}/{total:02d}] {out.name}")
            page.close()
        context.close()
        browser.close()
    print(f"[완료] {OUTPUT_DIR}")


if __name__ == "__main__":
    main()

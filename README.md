# card_news

주식차트분석 인스타그램 카드뉴스 생성기

## 개요

두 개의 독립적인 렌더러로 구성됩니다.

| 파일 | 용도 | 출력 크기 | 스타일 |
|------|------|-----------|--------|
| `render.py` | 메인 파이프라인용 렌더러 (content.json → PNG) | 1080×1350 | #6D4AFF / #C7F860 |
| `generate_card_news.py` | 미국 주식 랭킹 카드뉴스 독립 생성기 | 1080×1080 | 다크 / 네온그린 |

## 설치

```bash
pip install -r requirements.txt
playwright install chromium
```

## 사용법

### render.py (메인 파이프라인)

`content.json`을 읽어 슬라이드 PNG를 `output/`에 저장합니다.

```bash
python render.py
```

`content.json` 구조:

```json
{
  "brand": "브랜드명",
  "handle": "@계정명",
  "issue": "VOL.1",
  "slides": [
    { "type": "cover", "title_top": "...", "title_highlight": "...", "subtitle": "...", "footer": "..." },
    { "type": "content", "num": "01", "head_top": "...", "head_highlight": "...", "body": "..." },
    { "type": "outro", "big_top": "...", "big_highlight": "...", "sub": "...", "cta": "..." }
  ]
}
```

### generate_card_news.py (랭킹 카드뉴스)

```bash
python generate_card_news.py          # 오늘 날짜 기준 자동 생성
python generate_card_news.py 7        # day 7 생성
python generate_card_news.py all      # 30일치 전체 생성
```

## 출력

생성된 파일은 `output/` 폴더에 저장됩니다. (gitignore 처리)

- `render.py` → `slide_01.png`, `slide_02.png`, ...
- `generate_card_news.py` → `day07_20260516.html`, ...

## 테스트

```bash
pytest test_generate_card_news.py -v
```

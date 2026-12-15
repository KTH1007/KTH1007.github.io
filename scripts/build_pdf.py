"""index.html을 A4 PDF(resume.pdf)로 만든다.

헤드리스 Chromium으로 인쇄하므로 브라우저 인쇄 창이 붙이는 날짜, 제목 머리글과 바닥글이 들어가지 않는다.

사용법:
    pip install playwright
    python -m playwright install chromium
    python scripts/build_pdf.py [출력 경로]
"""
import os
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "index.html"
OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "resume.pdf"


def main() -> None:
    with sync_playwright() as p:
        # CHROME_PATH가 있으면 설치된 Chrome을 쓰고, 없으면 Playwright Chromium을 쓴다.
        browser = p.chromium.launch(
            executable_path=os.environ.get("CHROME_PATH") or None,
            # 리눅스 헤드리스 Chromium은 작은 글자의 자간을 정수 픽셀로 반올림해 숫자 간격이 들쭉날쭉해진다.
            # 글꼴 힌팅을 꺼서 PDF에도 설계된 자간 그대로 들어가게 한다.
            args=["--no-sandbox", "--font-render-hinting=none"],
        )
        page = browser.new_page()
        page.emulate_media(media="print")
        page.goto(SOURCE.as_uri(), wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        loaded = page.evaluate(
            "[...document.fonts].some(f => f.family.includes('Pretendard') && f.status === 'loaded')"
        )
        if not loaded:
            raise SystemExit("Pretendard 폰트를 불러오지 못했습니다. fonts/pretendard 경로를 확인하세요.")
        page.set_viewport_size({"width": 703, "height": 1000})
        height = page.evaluate("document.querySelector('.page').getBoundingClientRect().height")
        page.pdf(
            path=str(OUTPUT),
            format="A4",
            prefer_css_page_size=True,
            print_background=True,
            display_header_footer=False,
        )
        browser.close()
    pages = len(re.findall(rb"/Type\s*/Page[^s]", OUTPUT.read_bytes()))
    print(f"생성: {OUTPUT} ({pages}쪽)")
    if os.environ.get("GITHUB_ACTIONS"):
        print(f"::notice title=resume.pdf::A4 {pages}쪽, 본문 높이 {round(height)}px (한 쪽 약 1039px)")


if __name__ == "__main__":
    main()

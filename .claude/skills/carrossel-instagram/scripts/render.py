"""Versão em Python do render.mjs: gera um PNG por tela (<section class="slide">).

Uso: python3 render.py <carrossel.html> [pasta-de-saida]
Precisa do pacote playwright para Python e do Chromium instalado.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    html = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2] if len(sys.argv) > 2 else "telas").resolve()
    out.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            page = browser.new_page(viewport={"width": 1200, "height": 1500}, device_scale_factor=1)
            page.goto(html.as_uri(), wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            slides = page.query_selector_all("section.slide")
            if not slides:
                sys.exit('Nenhuma <section class="slide"> encontrada.')
            overflows = page.eval_on_selector_all(
                "section.slide",
                "els => els.map((el, i) => (el.scrollHeight > el.clientHeight + 1 || el.scrollWidth > el.clientWidth + 1) ? i + 1 : null).filter(Boolean)",
            )
            for i, slide in enumerate(slides, 1):
                f = out / f"tela-{i:02d}.png"
                slide.screenshot(path=str(f))
                print(f)
            if overflows:
                print(f"Atenção: texto passando da borda nas telas {', '.join(map(str, overflows))}. Encurte o texto.")
        finally:
            browser.close()


if __name__ == "__main__":
    main()

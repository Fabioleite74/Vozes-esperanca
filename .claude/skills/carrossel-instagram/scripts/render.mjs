// Gera um PNG por tela (cada <section class="slide">) de um carrossel em HTML.
// Uso: node render.mjs <carrossel.html> [pasta-de-saida]
import { createRequire } from 'node:module';
import { mkdirSync } from 'node:fs';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const [, , htmlArg, outArg] = process.argv;
if (!htmlArg) {
  console.error('Uso: node render.mjs <carrossel.html> [pasta-de-saida]');
  process.exit(1);
}
const htmlPath = resolve(htmlArg);
const outDir = resolve(outArg || 'telas');
mkdirSync(outDir, { recursive: true });

const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1200, height: 1500 }, deviceScaleFactor: 1 });
  await page.goto(pathToFileURL(htmlPath).href, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);

  const slides = await page.$$('section.slide');
  if (slides.length === 0) throw new Error('Nenhuma <section class="slide"> encontrada.');

  // Avisa se algum texto passou da borda da tela.
  const overflows = await page.$$eval('section.slide', (els) =>
    els.map((el, i) => (el.scrollHeight > el.clientHeight + 1 || el.scrollWidth > el.clientWidth + 1 ? i + 1 : null)).filter(Boolean)
  );

  for (let i = 0; i < slides.length; i++) {
    const file = resolve(outDir, `tela-${String(i + 1).padStart(2, '0')}.png`);
    await slides[i].screenshot({ path: file });
    console.log(file);
  }
  if (overflows.length) console.warn(`Atenção: texto passando da borda nas telas ${overflows.join(', ')}. Encurte o texto.`);
} finally {
  await browser.close();
}

import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const { chromium } = require('/workspace/work/pptx-export/node_modules/playwright');
const PptxGenJS = require('/workspace/work/pptx-export/node_modules/pptxgenjs');

const input = '/workspace/ppt/SLIPE发展战略与商业模式规划/SLIPE发展战略与商业模式规划.html';
const output = '/workspace/ppt/SLIPE发展战略与商业模式规划/SLIPE发展战略与商业模式规划.pptx';
const previewDir = '/workspace/work/slipe-rendered';
await fs.mkdir(previewDir, { recursive: true });

const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1720, height: 1020 }, deviceScaleFactor: 1 });
const consoleErrors = [];
page.on('console', (msg) => { if (msg.type() === 'error') consoleErrors.push(msg.text()); });
page.on('pageerror', (error) => consoleErrors.push(error.message));
await page.goto(pathToFileURL(input).href, { waitUntil: 'networkidle' });
await page.addStyleTag({ content: `
  html, body { margin: 0 !important; background: #f1f1f0 !important; overflow: visible !important; }
  .deck-shell { width: 1600px !important; max-width: none !important; margin: 0 !important; padding: 0 !important; }
  .waterfall { width: 1600px !important; column-count: 1 !important; }
  .deck-card { display: block !important; width: 1600px !important; margin: 0 !important; }
  .slide-frame { width: 1600px !important; height: 900px !important; aspect-ratio: auto !important; }
  .caption, .viewer-tools, .page-badge { display: none !important; }
` });
await page.evaluate(async () => {
  await document.fonts.ready;
  await Promise.all(Array.from(document.images).map(async (img) => {
    if (!img.complete) await new Promise((resolve, reject) => { img.onload = resolve; img.onerror = reject; });
    await img.decode();
  }));
  await new Promise((resolve) => requestAnimationFrame(() => requestAnimationFrame(resolve)));
});

const cards = await page.locator('.deck-card').all();
if (cards.length !== 18) throw new Error(`Expected 18 slides, got ${cards.length}`);

const qa = await page.evaluate(() => {
  return Array.from(document.querySelectorAll('.deck-card')).map((card, index) => {
    const stage = card.querySelector('.slide-stage');
    const stageRect = stage.getBoundingClientRect();
    const issues = [];
    const brokenImages = [];
    stage.querySelectorAll('img').forEach((img) => {
      if (!img.complete || img.naturalWidth === 0) brokenImages.push(img.getAttribute('src'));
    });
    const clipSelectors = '.s-panel, .s-price, .s-flow-step, .s-strip, .s-table-wrap, .slide-title, .slide-lead';
    stage.querySelectorAll(clipSelectors).forEach((el) => {
      const style = getComputedStyle(el);
      if (style.display === 'none' || style.visibility === 'hidden') return;
      const dx = el.scrollWidth - el.clientWidth;
      const dy = el.scrollHeight - el.clientHeight;
      if (dx > 3 || dy > 3) {
        issues.push({ type: 'clipped-container', selector: el.className, text: el.textContent.trim().slice(0, 90), dx, dy });
      }
    });
    const walker = document.createTreeWalker(stage, NodeFilter.SHOW_TEXT);
    let node;
    while ((node = walker.nextNode())) {
      if (!node.textContent.trim()) continue;
      const parent = node.parentElement;
      const style = getComputedStyle(parent);
      if (style.display === 'none' || style.visibility === 'hidden') continue;
      const range = document.createRange();
      range.selectNodeContents(node);
      for (const rect of range.getClientRects()) {
        if (rect.left < stageRect.left - 2 || rect.right > stageRect.right + 2 || rect.top < stageRect.top - 2 || rect.bottom > stageRect.bottom + 2) {
          issues.push({ type: 'text-outside-stage', text: node.textContent.trim().slice(0, 90), rect: { left: rect.left, top: rect.top, right: rect.right, bottom: rect.bottom } });
          break;
        }
      }
    }
    const sr = { width: stageRect.width, height: stageRect.height };
    if (Math.abs(sr.width - 1600) > 1 || Math.abs(sr.height - 900) > 1) issues.push({ type: 'bad-stage-size', ...sr });
    return { slide: index + 1, title: card.querySelector('.slide-frame').getAttribute('aria-label'), issues, brokenImages };
  });
});

const notes = await page.evaluate(() => Array.from(document.querySelectorAll('.caption')).map((el) => el.innerText.trim()));
const previews = [];
for (let i = 0; i < cards.length; i += 1) {
  const filename = `slide-${String(i + 1).padStart(2, '0')}.png`;
  const target = path.join(previewDir, filename);
  await cards[i].locator('.slide-frame').screenshot({ path: target });
  previews.push(target);
}
await browser.close();

await fs.writeFile(path.join(previewDir, 'qa-layout.json'), JSON.stringify({ slides: qa, consoleErrors }, null, 2));
const issueCount = qa.reduce((sum, slide) => sum + slide.issues.length + slide.brokenImages.length, 0);
console.log(`Layout QA: ${issueCount} issue(s), ${consoleErrors.length} console error(s).`);
for (const slide of qa) {
  if (slide.issues.length || slide.brokenImages.length) console.log(JSON.stringify(slide, null, 2));
}

const pptx = new PptxGenJS();
pptx.defineLayout({ name: 'SLIPE_16X9', width: 13.333333, height: 7.5 });
pptx.layout = 'SLIPE_16X9';
pptx.author = 'SLIPE';
pptx.company = 'SLIPE';
pptx.subject = '发展战略与商业模式规划';
pptx.title = 'SLIPE 发展战略与商业模式规划';
pptx.lang = 'zh-CN';
pptx.theme = {
  headFontFace: 'Noto Sans CJK SC',
  bodyFontFace: 'Noto Sans CJK SC',
  lang: 'zh-CN',
};
pptx.creator = 'Trae';
for (let i = 0; i < previews.length; i += 1) {
  const slide = pptx.addSlide();
  slide.background = { color: i === 11 || i === 17 ? '171717' : 'FBFBF8' };
  slide.addImage({ path: previews[i], x: 0, y: 0, w: 13.333333, h: 7.5 });
  if (notes[i]) slide.addNotes(notes[i]);
}
await pptx.writeFile({ fileName: output });
console.log(`Wrote ${output}`);
if (issueCount) process.exitCode = 2;

// Render an HTML source file to a styled A4 PDF with a table of contents that
// carries real page numbers (two-pass: the first pass's PDF outline tells us
// on which page each heading landed).
//
// Usage: node _src/build_pdf.js <input.html> <output.pdf> "<footer title>"
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const path = require('path');
const fs = require('fs');
const os = require('os');

const [, , input, output, footerTitle = ''] = process.argv;
if (!input || !output) {
  console.error('usage: node build_pdf.js <input.html> <output.pdf> "<footer title>"');
  process.exit(1);
}

const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const footer = `
<div style="width:100%;font-family:'Be Vietnam Pro','DejaVu Sans',sans-serif;font-size:7.5pt;color:#7a8394;
            padding:0 16mm;display:flex;justify-content:space-between;">
  <span>${esc(footerTitle)}</span>
  <span>Trang <span class="pageNumber"></span>/<span class="totalPages"></span></span>
</div>`;
const header = '<div></div>';

const pdfOpts = (p) => ({
  path: p,
  format: 'A4',
  printBackground: true,
  displayHeaderFooter: true,
  headerTemplate: header,
  footerTemplate: footer,
  margin: { top: '16mm', bottom: '17mm', left: '16mm', right: '16mm' },
  outline: true,
  tagged: true,
});

const norm = (s) => s.toLowerCase().replace(/\s+/g, '').normalize('NFC');

(async () => {
  // Inline <!--#include file="..."--> directives (e.g. SVG charts) so that the
  // included markup inherits the page fonts. The expanded page is written next
  // to the source so relative links keep working, and removed afterwards.
  const srcDir = path.dirname(path.resolve(input));
  const html = fs.readFileSync(input, 'utf8').replace(
    /<!--#include file="([^"]+)"-->/g,
    (_, f) => fs.readFileSync(path.join(srcDir, f), 'utf8'),
  );
  const built = path.join(srcDir, `.built-${process.pid}-${path.basename(input)}`);
  fs.writeFileSync(built, html);

  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + built, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  fs.unlinkSync(built);

  // Build the TOC from h2/h3 headings that carry an id.
  const entries = await page.evaluate(() => {
    const list = document.querySelector('#toc-list');
    if (!list) return [];
    const hs = [...document.querySelectorAll('h2[id], h3[id]')].filter((h) => !h.closest('.toc'));
    const out = [];
    for (const h of hs) {
      const li = document.createElement('li');
      li.className = h.tagName === 'H2' ? 'l2' : 'l3';
      li.innerHTML = `<a class="tocl" href="#${h.id}"><span class="t"></span><span class="dots"></span><span class="pg">00</span></a>`;
      li.querySelector('.t').textContent = (h.dataset.toc || h.textContent).trim();
      li.dataset.target = h.id;
      list.appendChild(li);
      out.push({ id: h.id, text: h.textContent.trim() });
    }
    return out;
  });

  const tmp = path.join(os.tmpdir(), `pass1-${process.pid}.pdf`);
  await page.pdf(pdfOpts(tmp));

  if (entries.length) {
    // Read the outline (title -> page) of pass 1 with pypdf.
    const py = `
import json, sys
from pypdf import PdfReader
r = PdfReader(sys.argv[1])
res = []
def walk(items):
    for it in items:
        if isinstance(it, list):
            walk(it)
        else:
            try:
                res.append([it.title, r.get_destination_page_number(it) + 1])
            except Exception:
                pass
walk(r.outline)
print(json.dumps(res, ensure_ascii=False))
`;
    const outline = JSON.parse(execFileSync('python3', ['-I', '-c', py, tmp]).toString());
    const pages = {};
    let k = 0;
    for (const e of entries) {
      const target = norm(e.text);
      for (let j = k; j < outline.length; j++) {
        if (norm(outline[j][0]) === target) {
          pages[e.id] = outline[j][1];
          k = j + 1;
          break;
        }
      }
    }
    const missing = entries.filter((e) => !(e.id in pages)).map((e) => e.text);
    if (missing.length) console.warn('TOC: no page found for:', missing);
    await page.evaluate((pages) => {
      document.querySelectorAll('#toc-list li').forEach((li) => {
        const p = pages[li.dataset.target];
        li.querySelector('.pg').textContent = p ? String(p) : '';
      });
    }, pages);
  }

  await page.pdf(pdfOpts(output));
  fs.unlinkSync(tmp);
  await browser.close();
  console.log('wrote', output);
})();

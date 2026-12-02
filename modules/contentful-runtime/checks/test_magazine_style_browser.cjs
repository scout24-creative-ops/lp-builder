const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');
const root = path.resolve(__dirname, '../../..');
const css = version => fs.readFileSync(path.join(root, 'releases/contentful', version, 'lpbuilder-bridge.css'), 'utf8');
const read = page => page.evaluate(() => Object.fromEntries([...document.querySelectorAll('[data-probe]')].map(element => {
  const s = getComputedStyle(element);
  return [element.id, { color: s.color, decoration: s.textDecorationLine, fontSize: s.fontSize, lineHeight: s.lineHeight,
    width: s.width, height: s.height, flexBasis: s.flexBasis, ratio: s.aspectRatio,
    alignSelf: s.alignSelf, paddingTop: s.paddingTop }];
})));
const sample = `<main class="lpb-editorial-ux-root">
  <article class="lpb-editorial-ux lpb-editorial-ux--article">
    <p id="intro" data-probe class="lpb-editorial-article__subline font-body-large-regular">Intro</p>
    <p><a id="body" data-probe href="/test">Article body</a></p>
    <ul class="lpb-editorial-article__sources-list"><li><a id="source" data-probe href="/source">Source</a></li></ul>
    <aside class="lpb-editorial-ux-reading"><ul><li><img src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" id="reading" data-probe class="lpb-editorial-ux-reading__image" width="128" height="72" alt=""></li></ul></aside>
  </article>
  <section class="lpb-editorial-ux--home">
    <article class="lpb-editorial-ux-card lpb-editorial-ux-card--compact"><img src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" id="compact" data-probe class="lpb-editorial-ux-compact__image" width="128" height="72" alt=""></article>
    <article class="lpb-editorial-ux-card--home-lead"><img id="lead" data-probe class="lpb-editorial-ux-card__image" alt=""></article>
    <section class="lpb-editorial-ux-plus"><div id="copy" data-probe class="lpb-editorial-ux-plus__copy">
      <a id="plus" data-probe class="lpb-button lpb-button--filled-brand" href="/plus">Suchen+</a>
    </div></section>
  </section>
</main>
<main><a id="www" data-probe class="lpb-button lpb-button--filled-brand" href="/lp">Normal LP CTA</a></main>`;
(async () => {
  const browser = await chromium.launch({ headless: true, ...(process.env.LPB_CHROMIUM_PATH ? { executablePath: process.env.LPB_CHROMIUM_PATH } : {}) });
  const page = await browser.newPage();
  try {
    for (const width of [392, 1280]) {
      await page.setViewportSize({ width, height: 900 });
      const get = async version => {
        await page.setContent(`<style>:root{--color-text-default:#235d87} a{color:#235d87} .font-body-large-regular{font-size:16px;line-height:26px}${css(version)}</style>${sample}`);
        return read(page);
      };
      const before = await get('layout-v2');
      const after = await get('layout-v3');
      assert.notEqual(before.source.color, 'rgb(51, 51, 51)');
      assert.equal(after.source.color, 'rgb(51, 51, 51)');
      assert.equal(after.source.decoration, 'underline');
      assert.equal(after.intro.fontSize, '20px');
      assert.equal(after.intro.lineHeight, '30px');
      for (const id of ['reading', 'compact']) {
        assert.equal(after[id].width, '128px');
        assert.equal(after[id].height, '72px');
        assert.equal(after[id].flexBasis, '128px');
      }
      assert.equal(after.lead.ratio, '16 / 9');
      assert.equal(after.copy.alignSelf, 'center');
      assert.equal(after.copy.paddingTop, '0px');
      assert.equal(after.plus.color, 'rgb(51, 51, 51)');
      assert.deepEqual(after.body, before.body);
      assert.deepEqual(after.www, before.www);
    }
    console.log('Magazine CSS renders as expected at 392 and 1280 px; article body links and www buttons unchanged.');
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });

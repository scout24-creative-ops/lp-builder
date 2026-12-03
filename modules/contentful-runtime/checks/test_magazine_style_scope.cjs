const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '../../..');
const base = fs.readFileSync(path.join(root, 'releases/contentful/layout-v2/lpbuilder-bridge.css'), 'utf8');
const candidate = process.argv[2] ? fs.readFileSync(process.argv[2], 'utf8') : fs.readFileSync(path.join(root, 'releases/contentful/layout-v3/lpbuilder-bridge.css'), 'utf8');
assert.ok(candidate.startsWith(base), 'The rules must preserve the layout-v2 baseline byte-for-byte');
const patch = candidate.slice(base.length);
const v1 = fs.readFileSync(path.join(root, 'releases/contentful/layout-v1/lpbuilder-bridge.css'));
const originalLength = 58814;
assert.equal(
  require('node:crypto').createHash('sha256').update(v1.subarray(0, originalLength)).digest('hex'),
  '923d6924375d34e9045761d9e9ce6557a27eefa28e00c2e6290c2cb282c657d0'
);
assert.equal(v1.subarray(originalLength).toString('utf8'), patch, 'Same approved Magazine-only block on the existing URL');

const rules = [...patch.matchAll(/([^;{}]+)\{([^{}]+)\}/g)].map(([, selector, declarations]) => ({
  selectors: selector.replace(/\/\*[\s\S]*?\*\//g, '').trim().split(/,\s*/),
  declarations,
}));
const wanted = [
  ['.lpb-editorial-ux--article .lpb-editorial-article__sources-list a', /color:\s*#333333;\s*text-decoration:\s*underline/],
  ['.lpb-editorial-ux--article .lpb-editorial-article__subline', /font-size:\s*20px;\s*line-height:\s*30px/],
  ['.lpb-editorial-ux--article .lpb-editorial-ux-reading__image', /flex-basis:\s*128px;\s*width:\s*128px;\s*height:\s*72px/],
  ['.lpb-editorial-ux--home .lpb-editorial-ux-compact__image', /flex-basis:\s*128px;\s*width:\s*128px;\s*height:\s*72px/],
  ['.lpb-editorial-ux--home .lpb-editorial-ux-card--home-lead .lpb-editorial-ux-card__image', /aspect-ratio:\s*16\s*\/\s*9/],
  ['.lpb-editorial-ux-plus .lpb-editorial-ux-plus__copy', /align-self:\s*center;\s*padding-top:\s*0/],
  ['.lpb-editorial-ux-plus a.lpb-button.lpb-button--filled-brand', /color:\s*#333333\s*!important/],
];
const scope = '.lpb-editorial-ux-root ';
assert.deepEqual(rules.flatMap(rule => rule.selectors).sort(), wanted.map(([selector]) => scope + selector).sort());
for (const [selector, value] of wanted) {
  assert.match(rules.find(rule => rule.selectors.includes(scope + selector)).declarations, value, selector);
}
console.log('Magazine declarations and selector boundaries verified; layout-v2 preserved.');

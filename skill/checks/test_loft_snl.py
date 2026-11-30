"""Offline structural coverage for LOFT SNL and existing landing-page modes."""
import re
import sys
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL / 'scripts'))
from validate_modules import BLOCK, DEMO, validate

REFS = SKILL / 'references'
CORE = ('hero-split', 'benefits-3col', 'teaser-split-image-right',
        'teaser-split-image-left', 'teaser-split-image-right')


def build(names, contact=''):
    blocks = {m[1]: m[0] for m in BLOCK.finditer((REFS / 'component-library.html').read_text())}
    body = ''.join(re.sub(r'(<a\b[^>]*\bhref=")[^"]*', r'\g<1>#loft-contact-form', blocks[name])
                   if contact and (name == 'hero-split' or name.startswith('teaser-split')) else blocks[name]
                   for name in names)
    return '<div class="lpb-explicit-spacing">' + body + contact + '</div>'


class LoftSnlTests(unittest.TestCase):
    def contact(self):
        return (REFS / 'loft-snl-contact-demo.html').read_text()

    def test_loft_accepts_only_approved_sequence_with_optional_counter(self):
        for names in (CORE, CORE + ('counter-animated',)):
            with self.subTest(names=names):
                self.assertEqual(validate(build(names, self.contact()), 'loft-snl'),
                                 list(names) + ['loft-snl-contact-demo'])
        with self.assertRaises(ValueError):
            validate(build(CORE[:-1], self.contact()), 'loft-snl')

    def test_old_modes_keep_their_contract(self):
        for mode in ('blueprint', 'cf'):
            self.assertEqual(validate(build(DEMO), mode), list(DEMO))
            with self.assertRaises(ValueError):
                validate(build(CORE, self.contact()), mode)
        with self.assertRaises(ValueError):
            validate(build(CORE, self.contact()))

    def test_wrong_cta_or_missing_contact_is_rejected(self):
        page = build(CORE, self.contact())
        with self.assertRaises(ValueError):
            validate(page.replace('href="#loft-contact-form"', 'href="#"', 1), 'loft-snl')
        with self.assertRaises(ValueError):
            validate(build(CORE), 'loft-snl')

    def test_contact_uses_canonical_weak_surface(self):
        contact = self.contact()
        self.assertIn('<section id="loft-contact-form" class="lpb-surface--weak"', contact)
        self.assertNotIn('lp-full-bleed--bg-grey-light', contact)

    def test_contact_surface_paints_past_content_edges(self):
        contact = self.contact()
        self.assertIn('box-shadow:0 0 0 100vmax var(--color-background-weak)', contact)
        self.assertIn('clip-path:inset(0 -100vmax)', contact)

    def test_contact_rows_and_button_use_contentful_styles(self):
        contact = self.contact()
        for time in ('morgens', 'mittags', 'abends'):
            self.assertRegex(contact, rf'<label class="[^"]*lpb-radius--card lpb-surface--default border" for="loft-rueckruf-{time}"')
        self.assertRegex(contact, r'<button type="button" class="[^"]*lpb-surface--brand[^"]*"[^>]*disabled>Senden</button>')

    def test_contact_controls_cannot_be_enabled_or_submit(self):
        contact = self.contact()
        self.assertEqual(contact.count('<input '), 7)
        self.assertEqual(contact.count(' disabled'), 8)
        self.assertNotRegex(contact, r'<(?:form|script|iframe)\b|\baction=')
        for modified in (contact.replace(' disabled', '', 1), contact.replace('type="button"', 'type="submit"')):
            with self.assertRaises(ValueError):
                validate(build(CORE, modified), 'loft-snl')


if __name__ == '__main__':
    unittest.main()

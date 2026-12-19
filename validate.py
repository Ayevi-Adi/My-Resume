"""Offline structural checks; these do not replace browser or animation testing."""
from html.parser import HTMLParser
from pathlib import Path
from collections import Counter

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.assets, self.dialogs = [], [], [], 0
    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if 'id' in attrs: self.ids.append(attrs['id'])
        if tag == 'a':
            self.links.append(attrs.get('href', ''))
            if attrs.get('target') == '_blank':
                assert 'noopener' in attrs.get('rel', ''), 'Missing external link protection'
        if tag in ('script', 'img') and attrs.get('src'): self.assets.append(attrs['src'])
        if tag == 'link' and attrs.get('href'): self.assets.append(attrs['href'])
        if tag == 'dialog':
            self.dialogs += 1
            assert attrs.get('aria-labelledby'), 'Dialog needs accessible title'

for directory in (Path('.'), Path('dist')):
    page = Page()
    page.feed((directory / 'index.html').read_text(encoding='utf-8'))
    assert all(count == 1 for count in Counter(page.ids).values()), 'Duplicate IDs'
    for link in page.links:
        assert link and link != '#', 'Empty link'
        if link.startswith('#'): assert link[1:] in page.ids, f'Missing anchor: {link}'
        elif not link.startswith(('https://', 'mailto:')): assert (directory / link).is_file(), f'Missing file: {link}'
    for asset in page.assets: assert (directory / asset).is_file(), f'Missing asset: {asset}'
    assert page.dialogs == 1
    assert (directory / 'Aditya-Sinha_Resume.pdf').read_bytes().startswith(b'%PDF')
    css = (directory / 'styles.css').read_text(encoding='utf-8')
    assert 'prefers-reduced-motion:reduce' in css
    assert css.count('{') == css.count('}'), 'Unbalanced CSS braces'
    assert 'proect1.com' not in (directory / 'index.html').read_text(encoding='utf-8')
    print(f'PASS {directory}: unique IDs, navigation anchors, local assets, resume, external-link attributes, dialog label, CSS structure, reduced-motion rules')
for name in ('index.html', 'styles.css', 'app.js', 'favicon.svg', 'Aditya-Sinha_Resume.pdf'):
    assert Path(name).read_bytes() == (Path('dist') / name).read_bytes(), f'Stale build: {name}'
print('PASS build matches source')

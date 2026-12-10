"""Check documentation and the separate announcement read by the app.

Structural gate only: semantic translation review is a separate obligation.
"""
from __future__ import annotations
from collections import Counter
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_LANGUAGES = {'de','en','es','fr','hu','it','ja','nl','pl','pt_BR','tl'}
DOCUMENTED_VERSION = '4.5.4'
ANNOUNCEMENT_VERSION = '4.5.4'
ANNOUNCEMENT_ID = 'release-4.5.4-2026-12'
ANNOUNCEMENT_ANCHOR = 'versione-' + ANNOUNCEMENT_VERSION.replace('.', '-')
NEWS_LINK = f'news.html#{ANNOUNCEMENT_ANCHOR}'
PAGES = ('index.html','manual.html','news.html','faq.html','contacts.html','privacy-policy.html')
COLOR_DIRECTIVE_RE = re.compile(r'\[([^\]=\s]+)\s*=\s*#[0-9A-Fa-f]{6}\]')

class Page(HTMLParser):
    def __init__(self, path: Path):
        super().__init__(convert_charrefs=True)
        self.text = path.read_text(encoding='utf-8')
        self.ids = Counter()
        self.tags = []
        self.feed(self.text)

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        self.tags.append((tag, attributes))
        if attributes.get('id'):
            self.ids[attributes['id']] += 1

    handle_startendtag = handle_starttag


def audit(root: Path = ROOT) -> list[str]:
    errors = []
    parsed = {}
    def page(path):
        path = path.resolve()
        if path not in parsed:
            parsed[path] = Page(path)
        return parsed[path]

    for language in sorted(EXPECTED_LANGUAGES):
        announcement = root / language / 'communications.html'
        announcement_details = []
        announcement_title = ''
        if not announcement.is_file():
            errors.append(f'{language}/communications.html: missing')
        else:
            text = announcement.read_text(encoding='utf-8')
            if COLOR_DIRECTIVE_RE.findall(text) != ['color']:
                errors.append(f'{language}/communications.html: invalid color directive')
            title = re.search(r'<span class="C9DxTc"><b>([^<]+)</b></span>', text)
            if not title or ANNOUNCEMENT_VERSION not in title[1]:
                errors.append(f'{language}/communications.html: incorrect banner title')
            else:
                announcement_title = unescape(title[1])
            fallback = re.search(r'<noscript>(.*?)</noscript>', text, re.S)
            if f'window.location.href = "{NEWS_LINK}"' not in text or not fallback:
                errors.append(f'{language}/communications.html: missing redirect or fallback to current news')
            else:
                fallback_links = re.findall(r'<a\b[^>]*\bhref="([^"]+)"', fallback[1])
                if not fallback_links or any(link != NEWS_LINK for link in fallback_links):
                    errors.append(f'{language}/communications.html: incorrect fallback destination')
            announcement_details = [unescape(item) for item in re.findall(r'<span class="C9DxTc">([^<]+)</span>', text)
                                    if not COLOR_DIRECTIVE_RE.fullmatch(item)]
            if len(announcement_details) != 1 or not announcement_details[0].strip():
                errors.append(f'{language}/communications.html: expected the current release note')
            for expected in ('jwtime-message-type: update', f'jwtime-target-version: {ANNOUNCEMENT_VERSION}', f'jwtime-message-id: {ANNOUNCEMENT_ID}'):
                if expected not in text:
                    errors.append(f'{language}/communications.html: missing {expected}')
        for name in PAGES:
            path = root / language / name
            label = f'{language}/{name}'
            if not path.is_file():
                errors.append(f'{label}: missing')
                continue
            document = page(path)
            for identifier, count in document.ids.items():
                if count != 1:
                    errors.append(f'{label}: duplicate id {identifier}')
            for asset in ('site-it.css','site-it.js'):
                if asset not in document.text:
                    errors.append(f'{label}: missing shared style/navigation {asset}')
            languages = {attrs.get('data-lang') for _, attrs in document.tags if attrs.get('data-lang')}
            if languages != EXPECTED_LANGUAGES - {language}:
                errors.append(f'{label}: language selector mismatch')
            if name in ('manual.html','news.html') and DOCUMENTED_VERSION not in document.text:
                errors.append(f'{label}: documentation version {DOCUMENTED_VERSION} missing')
            if name == 'index.html':
                announcement_section = re.search(r'<section\b[^>]*id="anteprima-4-5"[^>]*>(.*?)</section>', document.text, re.S)
                section = unescape(announcement_section[1]) if announcement_section else ''
                if not announcement_title or f'<h2>{announcement_title}</h2>' not in section:
                    errors.append(f'{label}: heading does not match app announcement')
                if f'href="{NEWS_LINK}"' not in section or 'href="manual.html#novita"' not in section:
                    errors.append(f'{label}: announcement must link to current news and the manual overview')
                if any(f'<p>{detail}</p>' not in section for detail in announcement_details):
                    errors.append(f'{label}: home announcement must match the release note')
            if name == 'manual.html':
                for required in ('novita','novita-4-5-3','registrazioni-in-attesa','monitor-web','impostazioni-obs','guide-index-drawer'):
                    if required not in document.ids:
                        errors.append(f'{label}: missing section {required}')
                for asset in ('manuale-guida.css','manuale-guida.js'):
                    if asset not in document.text:
                        errors.append(f'{label}: missing {asset}')
            if name == 'news.html':
                first_article = re.search(r'<article\b([^>]*)>(.*?)</article>', document.text, re.S)
                if (not first_article or f'id="{ANNOUNCEMENT_ANCHOR}"' not in first_article[1]
                        or f'JW Time {ANNOUNCEMENT_VERSION}</h2>' not in first_article[2]):
                    errors.append(f'{label}: expected the current release first')
                else:
                    items = [unescape(item) for item in re.findall(r'<li>([^<]+)</li>', first_article[2])]
                    if len(items) != 1 or items != announcement_details:
                        errors.append(f'{label}: the release note must match the app announcement')
                    if 'href="manual.html#registrazioni-in-attesa"' not in first_article[2]:
                        errors.append(f'{label}: missing recording delivery instructions')
                previous = re.search(r'<article\b[^>]*id="versione-4-5-3"[^>]*>(.*?)</article>', document.text, re.S)
                if not previous or len(set(re.findall(r'<li>([^<]+)</li>', previous[1]))) != 7:
                    errors.append(f'{label}: expected the seven 4.5.3 notes')
                elif any(f'href="manual.html#{anchor}"' not in previous[1] for anchor in (
                    'impostazioni-registrazioni', 'resoconto-adunanza', 'media-elenco',
                )):
                    errors.append(f'{label}: missing guide links in the 4.5.3 article')
                for historical_anchor in ('versione-4-5-2', 'versione-4-5-1'):
                    if historical_anchor not in document.ids:
                        errors.append(f'{label}: missing historical article {historical_anchor}')
                article = re.search(r'<article\b[^>]*id="versione-4-5-0"[^>]*>(.*?)</article>',document.text,re.S)
                if not article:
                    errors.append(f'{label}: missing 4.5.0 article')
                else:
                    badges = Counter(re.findall(r'class="feature-badge (new|improved)"',article[1]))
                    if badges != {'new':4,'improved':5}:
                        errors.append(f'{label}: expected four new and five improved badges, found {dict(badges)}')
                for historical in ('4.2.2','4.2.1','4.1.0'):
                    if historical not in document.text:
                        errors.append(f'{label}: historical version {historical} missing')
            for tag, attrs in document.tags:
                for key in ('href','src'):
                    value = attrs.get(key)
                    if not value:
                        continue
                    target = urlsplit(value)
                    if target.scheme or target.netloc:
                        continue
                    if target.path:
                        destination = ((root / unquote(target.path).lstrip('/')) if target.path.startswith('/') else path.parent / unquote(target.path)).resolve()
                    else:
                        destination = path.resolve()
                    if destination.is_dir():
                        destination /= 'index.html'
                    if not destination.is_file():
                        errors.append(f'{label}: missing local target {value}')
                        continue
                    if target.fragment and destination.suffix == '.html' and target.fragment not in page(destination).ids:
                        errors.append(f'{label}: missing anchor {value}')
                if tag == 'img':
                    source = attrs.get('src','')
                    if '/images/manual/' in source and f'/images/manual/{language}/' not in source:
                        errors.append(f'{label}: screenshot belongs to another language: {source}')
    return errors


def main() -> int:
    errors = audit()
    if errors:
        print('Site documentation audit: FAIL',file=sys.stderr)
        for error in errors:
            print(f'- {error}',file=sys.stderr)
        return 1
    print(f'Site documentation audit: OK ({len(EXPECTED_LANGUAGES)} languages, documentation {DOCUMENTED_VERSION}; app announcement {ANNOUNCEMENT_VERSION})')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())

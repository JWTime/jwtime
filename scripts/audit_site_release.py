"""Check documentation and the separate announcement read by the app.

Structural gate only: semantic translation review is a separate obligation.
"""
from __future__ import annotations
from collections import Counter
from html import unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import struct
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_LANGUAGES = {'de','en','es','fr','hu','it','ja','nl','pl','pt_BR','tl'}
DOCUMENTED_VERSION = '4.5.8'
ANNOUNCEMENT_VERSION = '4.5.8'
ANNOUNCEMENT_ID = 'release-4.5.8-2026-12'
RELEASE_GUIDES = ('registrazioni-in-attesa', 'impostazioni-registrazioni', 'monitor-schermo-pubblico')
PREVIOUS_GUIDES = ('scrittura-anno', 'stato-aggiornamenti')
ANNOUNCEMENT_ANCHOR = 'versione-' + ANNOUNCEMENT_VERSION.replace('.', '-')
DOCUMENTED_ANCHOR = 'versione-' + DOCUMENTED_VERSION.replace('.', '-')
DOCUMENT_PREVIEW = DOCUMENTED_VERSION != ANNOUNCEMENT_VERSION
PREVIEW_MARKER = f'data-release-preview="{DOCUMENTED_VERSION}"'
ANNOUNCEMENT_MANUAL = (
    'novita-' + ANNOUNCEMENT_VERSION.replace('.', '-') if DOCUMENT_PREVIEW else 'novita'
)
COMPONENT_GUIDE = 'cloudflare-aggiornamenti'
COMPONENT_GUIDE_IMAGES = (
    'impostazioni-connessioni-versioni-cloudflare-v4-5-5.png',
    'impostazioni-connessioni-ripristino-cloudflare-v4-5-5.png',
)
NEWS_LINK = f'news.html#{ANNOUNCEMENT_ANCHOR}'
PAGES = ('index.html','manual.html','news.html','faq.html','contacts.html','privacy-policy.html')
COLOR_DIRECTIVE_RE = re.compile(r'\[([^\]=\s]+)\s*=\s*#[0-9A-Fa-f]{6}\]')
CATALOG_VERSION_RE = re.compile(r'(0|[1-9][0-9]{0,8})\.(0|[1-9][0-9]{0,8})\.(0|[1-9][0-9]{0,8})')


def audit_release_catalogs(root: Path) -> list[str]:
    errors = []
    manifest = Path('packs/published-release-v1.json')
    try:
        published = json.loads((root / manifest).read_text(encoding='utf-8'))
        if (published != {'schema': 1, 'version': ANNOUNCEMENT_VERSION} or type(published['schema']) is not int
                or not CATALOG_VERSION_RE.fullmatch(ANNOUNCEMENT_VERSION)):
            raise ValueError(f'expected published version {ANNOUNCEMENT_VERSION}')
    except (OSError, ValueError) as error:
        errors.append(f'{manifest.as_posix()}: {error}')
    expected_versions = None
    latest = tuple(map(int, ANNOUNCEMENT_VERSION.split('.')))
    for language in sorted(EXPECTED_LANGUAGES):
        relative = Path('packs') / language / 'release-notes-v1.json'
        try:
            data = json.loads((root / relative).read_text(encoding='utf-8'))
            if (
                not isinstance(data, dict)
                or type(data.get('schema')) is not int
                or data['schema'] != 1
                or data.get('language') != language
            ):
                raise ValueError('incorrect catalog schema or language')
            releases = data.get('releases')
            if not isinstance(releases, list) or not releases:
                raise ValueError('missing releases')
            versions = []
            for release in releases:
                match = CATALOG_VERSION_RE.fullmatch(str(release.get('version'))) if isinstance(release, dict) else None
                if match is None:
                    raise ValueError('incorrect release version')
                version = tuple(map(int, match.groups()))
                if version > latest:
                    raise ValueError(f'{release["version"]} is newer than the website announcement')
                if versions and version >= versions[-1]:
                    raise ValueError('release versions must be unique and in descending order')
                versions.append(version)
                sections = release.get('sections')
                if not isinstance(sections, list) or not sections or not all(isinstance(s, dict) for s in sections):
                    raise ValueError('missing or malformed release sections')
            if versions[0] != latest:
                raise ValueError(f'latest announced version {ANNOUNCEMENT_VERSION} is missing')
            if expected_versions is None:
                expected_versions = versions
            elif versions != expected_versions:
                raise ValueError('versions do not match the other languages')
        except (OSError, ValueError) as error:
            errors.append(f'{relative.as_posix()}: {error}')
    return errors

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


def audit_component_figures(document: Page, root: Path, language: str) -> list[str]:
    label = f'{language}/manual.html'
    detail = re.search(
        rf'<details\b[^>]*id="{COMPONENT_GUIDE}"[^>]*>(.*?)</details>',
        document.text,
        re.S,
    )
    errors = []
    for filename in COMPONENT_GUIDE_IMAGES:
        source = f'../images/manual/{language}/{filename}'
        if not detail or f'src="{source}"' not in detail[1] or f'href="{source}"' not in detail[1]:
            errors.append(f'{label}: {filename} must appear in the Cloudflare instructions')
            continue
        figures = [attrs for tag, attrs in document.tags if tag == 'img' and attrs.get('src') == source]
        if len(figures) != 1 or not figures[0].get('alt', '').strip():
            errors.append(f'{label}: {filename} must appear once with alternative text')
            continue
        try:
            with (root / 'images' / 'manual' / language / filename).open('rb') as image:
                data = image.read(24)
            if not data.startswith(b'\x89PNG\r\n\x1a\n') or data[12:16] != b'IHDR':
                raise ValueError('invalid PNG')
            dimensions = tuple(map(str, struct.unpack('>II', data[16:24])))
            if dimensions != (figures[0].get('width'), figures[0].get('height')):
                raise ValueError('HTML dimensions do not match the PNG')
        except (OSError, ValueError, struct.error) as error:
            errors.append(f'{label}: invalid {filename}: {error}')
    return errors


def audit(root: Path = ROOT) -> list[str]:
    errors = audit_release_catalogs(root)
    parsed = {}
    def page(path):
        path = path.resolve()
        if path not in parsed:
            parsed[path] = Page(path)
        return parsed[path]

    for language in sorted(EXPECTED_LANGUAGES):
        announcement = root / language / 'communications.html'
        catalog_path = root / 'packs' / language / 'release-notes-v1.json'
        try:
            catalog = json.loads(catalog_path.read_text(encoding='utf-8'))
            expected_items = catalog['releases'][0]['sections'][0]['items']
        except (OSError, ValueError, KeyError, TypeError, IndexError):
            expected_items = []
        screen_note = expected_items[2] if isinstance(expected_items, list) and len(expected_items) == 3 else ''
        if not isinstance(screen_note, str) or 'PDF' not in screen_note:
            errors.append(f'{language}: missing public screen note in the release catalog')
        announcement_title = ''
        preview_titles = {}
        if not announcement.is_file():
            errors.append(f'{language}/communications.html: missing')
        else:
            text = announcement.read_text(encoding='utf-8')
            marker = '<!-- jwtime-communications-complete -->'
            if text.count(marker) != 1 or not re.search(re.escape(marker) + r'\s*</body>\s*</html>\s*$', text, re.I):
                errors.append(f'{language}/communications.html: incomplete communications page')
            message = text
            delimiters = re.findall(r'<!--\s*jwtime-message-(start|end)\s*-->', text, re.I)
            if delimiters:
                blocks = re.findall(r'<!--\s*jwtime-message-start\s*-->(.*?)<!--\s*jwtime-message-end\s*-->', text, re.S | re.I)
                updates = [block for block in blocks if re.search(r'<!--\s*jwtime-message-type:\s*update\s*-->', block, re.I)]
                if [d.lower() for d in delimiters] != ['start', 'end'] * len(blocks) or len(updates) != 1:
                    errors.append(f'{language}/communications.html: expected complete message blocks and one release announcement')
                message = updates[0] if updates else ''
            if COLOR_DIRECTIVE_RE.findall(message) != ['color'] or '[color=#2563EB]' not in message:
                errors.append(f'{language}/communications.html: invalid color directive')
            title = re.search(r'<span class="C9DxTc"><b>([^<]+)</b></span>', message)
            if not title or ANNOUNCEMENT_VERSION not in title[1]:
                errors.append(f'{language}/communications.html: incorrect banner title')
            else:
                announcement_title = unescape(title[1])
            fallbacks = re.findall(r'<noscript>(.*?)</noscript>', text, re.S)
            if f'window.location.href = "{NEWS_LINK}"' not in text or not fallbacks:
                errors.append(f'{language}/communications.html: missing redirect or fallback to current news')
            else:
                fallback_markup = '\n'.join(fallbacks)
                refresh_targets = re.findall(r'<meta http-equiv="refresh" content="0; url=([^"]+)">', fallback_markup)
                if refresh_targets != [NEWS_LINK]:
                    errors.append(f'{language}/communications.html: incorrect redirect without JavaScript')
                fallback_links = re.findall(r'<a\b[^>]*\bhref="([^"]+)"', fallback_markup)
                if not fallback_links or any(link != NEWS_LINK for link in fallback_links):
                    errors.append(f'{language}/communications.html: incorrect fallback destination')
            spans = re.findall(r'<span class="C9DxTc">(.*?)</span>', message, re.S)
            expected_heading = f'<b>{title[1]}</b>' if title else ''
            if len(spans) != 2 or not COLOR_DIRECTIVE_RE.fullmatch(spans[0]) or spans[1] != expected_heading:
                errors.append(f'{language}/communications.html: expected only the color and the short app announcement')
            for expected in ('jwtime-message-type: update', f'jwtime-target-version: {ANNOUNCEMENT_VERSION}', f'jwtime-message-id: {ANNOUNCEMENT_ID}'):
                if expected not in message:
                    errors.append(f'{language}/communications.html: missing {expected}')
        for name in PAGES:
            path = root / language / name
            label = f'{language}/{name}'
            if not path.is_file():
                errors.append(f'{label}: missing')
                continue
            document = page(path)
            if not DOCUMENT_PREVIEW and 'data-release-preview=' in document.text:
                errors.append(f'{label}: preview marker on a published page')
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
                if f'href="{NEWS_LINK}"' not in section or f'href="manual.html#{ANNOUNCEMENT_MANUAL}"' not in section:
                    errors.append(f'{label}: announcement must link to current news and the manual overview')
                summary = re.search(r'<p>([^<]+)</p>', section)
                if (not summary or 'WAV' not in summary[1] or 'Cloudflare' in summary[1]
                        or len(re.findall(r'[.。]', summary[1])) < 2):
                    errors.append(f'{label}: expected the recording improvements in {ANNOUNCEMENT_VERSION}')
                if f'<p>{screen_note}</p>' not in section:
                    errors.append(f'{label}: public screen summary differs from the release catalog')
                if DOCUMENT_PREVIEW:
                    preview = re.search(rf'<section\b[^>]*{PREVIEW_MARKER}[^>]*>(.*?)</section>', document.text, re.S)
                    heading = re.search(r'<h2>([^<]+)</h2>', preview[1]) if preview else None
                    if not heading or any(f'href="{link}"' not in preview[1] for link in (
                        f'news.html#{DOCUMENTED_ANCHOR}', 'manual.html#novita',
                    )):
                        errors.append(f'{label}: documented preview must link to its article and manual')
                    else:
                        preview_titles[name] = unescape(heading[1])
            if name == 'manual.html':
                for required in (
                    'novita', 'novita-4-5-7', 'novita-4-5-6', 'lingue-contenuti', 'novita-4-5-5', 'novita-4-5-4', 'novita-4-5-3', COMPONENT_GUIDE, *RELEASE_GUIDES,
                    *PREVIOUS_GUIDES, 'monitor-web', 'impostazioni-obs', 'guide-index-drawer',
                ):
                    if required not in document.ids:
                        errors.append(f'{label}: missing section {required}')
                for asset in ('manuale-guida.css','manuale-guida.js'):
                    if asset not in document.text:
                        errors.append(f'{label}: missing {asset}')
                errors.extend(audit_component_figures(document, root, language))
                overview = re.search(r'id="novita">(.*?)<h3 id="novita-4-5-7">', document.text, re.S)
                if not overview or any(f'href="#{guide}"' not in overview[1] for guide in RELEASE_GUIDES):
                    errors.append(f'{label}: missing release guide link in the overview')
                monitor = re.search(r'id="monitor-schermo-pubblico">(.*?)</details>', document.text, re.S)
                if not monitor or f'<p>{screen_note}</p>' not in unescape(monitor[1]):
                    errors.append(f'{label}: missing public screen instructions for a disconnected monitor')
                previous = re.search(r'id="novita-4-5-7">(.*?)<h3 id="novita-4-5-6">', document.text, re.S)
                if not previous or any(f'href="#{guide}"' not in previous[1] for guide in PREVIOUS_GUIDES):
                    errors.append(f'{label}: missing links to the 4.5.7 instructions')
                recording = re.search(r'id="registrazioni-in-attesa">(.*?)</details>', document.text, re.S)
                if not recording or f'../images/manual/{language}/registrazioni-wav-v4-5-8.png' not in recording[1]:
                    errors.append(f'{label}: missing WAV storage example')
                if not DOCUMENT_PREVIEW and (
                    f'<span>JW Time {DOCUMENTED_VERSION}</span>' not in document.text
                    or f'href="#{COMPONENT_GUIDE}"' not in document.text
                ):
                    errors.append(f'{label}: missing current release heading or Cloudflare instructions link')
                if DOCUMENT_PREVIEW:
                    marker = re.search(rf'<span {PREVIEW_MARKER}>([^<]+)</span>', document.text)
                    preview_title = unescape(marker[1]) if marker else ''
                    title = re.search(r'<title>([^<]+)</title>', document.text)
                    eyebrow = re.search(r'<p class="trial-eyebrow">([^<]+)</p>', document.text)
                    if not preview_title or not all(
                        part and preview_title in unescape(part[1]) for part in (title, eyebrow)
                    ) or f'href="#{COMPONENT_GUIDE}"' not in document.text:
                        errors.append(f'{label}: preview title or Cloudflare instructions link missing')
                    else:
                        preview_titles[name] = preview_title
            if name == 'news.html':
                articles = re.findall(r'<article\b([^>]*)>(.*?)</article>', document.text, re.S)
                if DOCUMENT_PREVIEW and articles:
                    attrs, preview = articles.pop(0)
                    heading = re.search(r'<h2 class="news-version">([^<]+)</h2>', preview)
                    details = re.findall(r'<li>([^<]+)</li>', preview)
                    if (
                        not heading or PREVIEW_MARKER not in attrs or f'id="{DOCUMENTED_ANCHOR}"' not in attrs
                        or len(details) != 2 or len(set(details)) != 2
                        or any(f'href="manual.html#{guide}"' not in preview for guide in RELEASE_GUIDES)
                    ):
                        errors.append(f'{label}: expected the preview article first with two notes and their guide links')
                    else:
                        preview_titles[name] = unescape(heading[1])
                attrs, release = articles[0] if articles else ('', '')
                if (f'id="{ANNOUNCEMENT_ANCHOR}"' not in attrs or 'data-release-preview' in attrs
                        or f'JW Time {ANNOUNCEMENT_VERSION}</h2>' not in release):
                    errors.append(f'{label}: expected the announced release first among published articles')
                else:
                    items = [unescape(item) for item in re.findall(r'<li>([^<]+)</li>', release)]
                    if len(items) != 3 or len(set(items)) != 3 or items != expected_items:
                        errors.append(f'{label}: all three release notes must match the official app catalog')
                    if any(f'href="manual.html#{guide}"' not in release for guide in RELEASE_GUIDES):
                        errors.append(f'{label}: missing release guide link')
                previous = re.search(r'<article\b[^>]*id="versione-4-5-7"[^>]*>(.*?)</article>', document.text, re.S)
                if (not previous or any(f'href="manual.html#{guide}"' not in previous[1] for guide in PREVIOUS_GUIDES)
                        or len(set(re.findall(r'<li>([^<]+)</li>', previous[1]))) != 2):
                    errors.append(f'{label}: missing historical 4.5.7 notes or instructions')
                previous = re.search(r'<article\b[^>]*id="versione-4-5-6"[^>]*>(.*?)</article>', document.text, re.S)
                if (not previous or any(f'href="manual.html#{guide}"' not in previous[1]
                                        for guide in ('stato-aggiornamenti', 'lingue-contenuti'))
                        or len(set(re.findall(r'<li>([^<]+)</li>', previous[1]))) != 2):
                    errors.append(f'{label}: missing historical 4.5.6 notes or instructions')
                cloudflare = re.search(r'<article\b[^>]*id="versione-4-5-5"[^>]*>(.*?)</article>', document.text, re.S)
                if (not cloudflare or f'href="manual.html#{COMPONENT_GUIDE}"' not in cloudflare[1]
                        or len(set(re.findall(r'<li>([^<]+)</li>', cloudflare[1]))) != 3):
                    errors.append(f'{label}: missing historical 4.5.5 notes or Cloudflare instructions')
                previous_recording = re.search(r'<article\b[^>]*id="versione-4-5-4"[^>]*>(.*?)</article>', document.text, re.S)
                if not previous_recording or 'href="manual.html#registrazioni-in-attesa"' not in previous_recording[1]:
                    errors.append(f'{label}: missing historical 4.5.4 recording instructions')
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
        if DOCUMENT_PREVIEW and preview_titles:
            if len(preview_titles) != 3 or len(set(preview_titles.values())) != 1 or any(
                DOCUMENTED_VERSION not in title for title in preview_titles.values()
            ):
                errors.append(f'{language}: the preview must use the same local title on Home, News and Manual')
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
